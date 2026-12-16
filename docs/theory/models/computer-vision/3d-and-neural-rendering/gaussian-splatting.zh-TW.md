---
status: draft
last_reviewed: 2026-10-28
translation_reviewed: 2026-12-16
related:
  - theory/models/computer-vision/3d-and-neural-rendering
tags:
  - Gaussian splatting
  - neural rendering
  - real-time rendering
aliases:
  - 3D 高斯潑濺
  - 高斯潑濺
  - 3D Gaussian splatting
---

# 三維高斯潑濺

三維高斯潑濺把場景表示為一組顯式的三維高斯分布，每一個都有位置、協方差、不透明度與依觀看方向而變的顏色。這些高斯投影到影像平面後加以混合，因而能即時渲染。它是隱式 [NeRF](nerf.zh-TW.md) 表示法的顯式替代方案。

## 概觀

[本章](index.zh-TW.md)涵蓋這個領域。本頁說明此方法。場景依據輸入照片與稀疏點雲進行最佳化。

## 問題

像 NeRF 這樣的輻射場方法能產生高品質的渲染，但對每個像素多次評估網路很慢。論文的目標是保留體積渲染的品質，同時改用光柵化器達到即時速率。

## 核心想法

每個高斯有一個均值、一個協方差、一個不透明度，以及以階數最高為 3 的球諧函數表示的顏色，使顏色依觀看方向而變。協方差由旋轉與縮放建構。最佳化期間，方法每 100 次迭代進行一次稠密化：在位置梯度超過 0.0002 的地方新增高斯，並把過大的高斯依縮放除以 1.6 來分裂。它也會移除幾乎透明的高斯，並每 3000 次迭代重設一次不透明度。論文稱之為密度控制。

## 方程式

每個高斯的協方差為

$$\Sigma = R S S^\top R^\top$$

其中 $R$ 為旋轉，$S$ 為對角縮放。[^covariance]

### 維持有效的協方差

論文分別最佳化縮放與旋轉，並正規化旋轉四元數。縮放使用指數活化函數，可寫成 $s_k=\exp(u_k)>0$，其中 $u_k$ 是不受限制的參數。[^covariance]

此分解保證半正定性：對任意向量 $v$，

$$
v^\top\Sigma v=\lVert S^\top R^\top v\rVert_2^2\geq0.
$$

當縮放為正時，對每個非零 $v$，此式都嚴格大於零，因此協方差為正定。只有對稱性並不能提供這項保證。例如，以下**自訂的二維矩陣**

$$
B=\begin{bmatrix}1&2\\2&1\end{bmatrix}
$$

雖然對稱，但取 $v=(1,-1)^\top$ 時，得到 $v^\top Bv=-2$，因此它不能作為協方差矩陣。

### 旋轉與縮放算例

對一個**自訂的三維高斯**，取 $S=\operatorname{diag}(2,1,1/2)$，並繞第三軸旋轉 $45^\circ$：

$$
R=\begin{bmatrix}
1/\sqrt{2}&-1/\sqrt{2}&0\\
1/\sqrt{2}&1/\sqrt{2}&0\\
0&0&1
\end{bmatrix}.
$$

得到的協方差為

$$
\Sigma=R S S^\top R^\top=
\begin{bmatrix}
5/2&3/2&0\\
3/2&5/2&0\\
0&0&1/4
\end{bmatrix}.
$$

它的主軸變異數為 $4$、$1$ 與 $1/4$，也就是三個縮放值的**平方**。旋轉改變主軸方向；非對角元素記錄了前兩個主軸相對座標軸的傾斜。行列式為 $1$，而且所有特徵值都為正。若所有縮放相同，$S=sI$ 會得到 $\Sigma=s^2I$，此時旋轉不會改變協方差。

這些計算說明世界座標中的形狀，並非經擬合的場景或投影後的像素覆蓋範圍。相機投影與逐像素不透明度評估，是合成之前另外需要的步驟。[^covariance]

[^covariance]: Kerbl 等人（2023），見參考文獻；依據[作者提供的論文](https://repo-sam.inria.fr/fungraph/3d-gaussian-splatting/3d_gaussian_splatting_low.pdf#page=5)第 4 節式（6），以及第 5.1 節。

### 像素顏色

對於一個像素，其顏色是覆蓋它的、依深度排序之高斯 $i$ 的 alpha 混合：

$$C = \sum_{i \in N} c_i \,\alpha_i \prod_{j=1}^{i-1}(1 - \alpha_j)$$

這裡 $c_i$ 是高斯 $i$ 依觀看方向而變的顏色，$\alpha_i$ 是在像素處評估其二維投影後的不透明度。

### 視覺化說明：依深度排序的 Alpha 合成

<div style="width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="可用左右方向鍵捲動教學圖"><div style="width:640px"><img style="width:640px;min-width:640px;max-width:none;height:auto;display:block" data-source-asset-urls src="../../../../assets/concept-animations/gaussian-splat-alpha-composite-still.svg" data-still-src="../../../../assets/concept-animations/gaussian-splat-alpha-composite-still.svg" data-motion-src="../../../../assets/concept-animations/gaussian-splat-alpha-composite-motion.svg" alt="3D Gaussian Splatting 動畫：三個按深度排序的高斯投影，在同一像素由近至遠逐層累積顏色貢獻權重。"></div></div>

[GitHub 可閱讀的高斯潑濺靜態預覽](../../../../assets/concept-animations/gaussian-splat-alpha-composite-still.svg)

左側橢圓是**單一像素上的高斯投影形狀示意**，依由近至遠排列。令固定的*像素有效不透明度*為 \(\alpha=(0.50,0.60,0.80)\)，由前往後合成的權重依序為 \(w_1=0.50\)、\(w_2=(1-0.50)(0.60)=0.30\) 與

\[
w_3=(1-0.50)(1-0.60)(0.80)=0.16
\]

，剩餘透射率 \(T_3=0.04\)。右側色帶代表的是**各層貢獻權重**，**不是**最後像素 RGB 的真實混色值；合成顏色為

\[
C=\sum_i w_i c_i+T_3 C_{\mathrm{bg}}
\]

，黑色背景時最後一項為零。

所有不透明度、色彩與橢圓均屬**人工教學示意，並非經訓練的場景參數或實測像素**。此圖單獨說明遮蔽感知的合成步驟；完整 3D Gaussian Splatting 還包含非等向共變異數投影及視角相關的色彩計算。MkDocs 可透過鍵盤操作的**播放／暫停**控制；GitHub 以靜態圖回退顯示。原創視覺，**CC BY-SA 4.0**，參照下方 Kerbl 等人（2023）文獻。

### 互動實驗：逐層 Alpha 合成與剩餘透射率（MkDocs）

<div data-vq-splat-lab="splat" data-lang="zh">
  <p>GitHub 或停用 JavaScript 時，上方原創靜態 SVG 仍可解讀相同的遮蔽權重計算。</p>
</div>

調整三個圖層的「**有效不透明度**」，使用「**上一步／下一步、播放／暫停、進度、速度與重設**」依由近至遠的順序逐層合成。系統會重新計算每層對像素的貢獻權重

\[
w_i=\alpha_i\prod_{j<i}(1-\alpha_j)
\]

、剩餘透射率 $T$，以及人工示例的最終 RGB。三層固定色彩為 (235,93,98)、(79,171,223)、(239,193,100)，背景是 (30,39,60)。**尚未處理的圖層會在中間步驟暫以背景替代**，因此預覽不是完整合成結果。預設 $\alpha=(0.50,0.60,0.80)$ 時，最終權重為 (0.50,0.30,0.16)，且 $T=0.04$。此計算只展示像素 Alpha 合成，並非 3D 高斯投影模擬或實測場景。

聚焦圖表外框後可用左右方向鍵捲動，或在手機左右滑動。 SVG 逐層完成累加後才更新權重與剩餘透射率，最終數值保持不變直到重播。互動實驗列出的 RGB 是 sRGB 編碼值：先解碼至線性光，再以權重加總（包含背景），最後編碼及四捨五入為顯示 sRGB。權重長條是分類色塊，並非混色預覽。深度順序固定；改變順序通常會改變最終色彩。

## 結果

摘要報告，在 1080p 下可以至少每秒 30 幀即時渲染，並具有具競爭力的訓練時間與品質。比較數字見論文的表格。

## 限制

論文的限制章節（第 7.4 節）報告了以下幾點：

- 原型需要的記憶體多於 NeRF，尖峰超過 20 GB。
- 在輸入視角觀察不佳的區域，可能出現瑕疵。
- 大型高斯在與視角相關的區域會造成跳動（popping）。

論文另外報告，在輸入相機附近會出現浮點（floaters，第 5.2 節），並假設輸入場景是靜態的（第 3 節）。

## 關聯

此方法以梯度下降依影像損失訓練，所用的梯度機制見[自動微分](../../../math/automatic-differentiation/index.zh-TW.md)。

## 應用

即時渲染擷取的真實場景，這正是論文評估的情境。

## 開放問題

- 如何在不損失細節的前提下，控制高斯的數量？
- 高斯表示法應如何處理動態場景與光照變化？

## 參考文獻

### 奠基性論文

- Kerbl、Kopanas、Leimkuehler 與 Drettakis，*3D Gaussian Splatting for Real-Time Radiance Field Rendering*，ACM Transactions on Graphics（2023）。https://doi.org/10.1145/3592433 — 介紹此方法、其最佳化與光柵化渲染器。
- Mildenhall、Srinivasan、Tancik、Barron、Ramamoorthi 與 Ng，*NeRF: Representing Scenes as Neural Radiance Fields for View Synthesis*，European Conference on Computer Vision（2020）。https://doi.org/10.1007/978-3-030-58452-8_24 — 此方法所替代的隱式輻射場表示法。
- Barron 等人，*Mip-NeRF: A Multiscale Representation for Anti-Aliasing Neural Radiance Fields*，IEEE/CVF International Conference on Computer Vision（2021）。https://doi.org/10.1109/iccv48922.2021.00580 — 以多尺度表示擴展 NeRF，用於抗混疊。

### 綜述與教科書

- Zwicker、Pfister、van Baar 與 Gross，*EWA Splatting*，IEEE Transactions on Visualization and Computer Graphics（2002）。https://doi.org/10.1109/tvcg.2002.1021576 — 橢圓加權平均潑濺，是經典的潑濺方法。
- Kajiya 與 Von Herzen，*Ray tracing volume densities*，SIGGRAPH（1984）。https://doi.org/10.1145/964965.808594 — 透過體積密度進行光線追蹤的早期公式。
