---
translation_reviewed: 2026-11-12
related:
  - theory/paradigms/unsupervised/density-and-generative-models/flow/flow-matching
  - theory/paradigms/unsupervised/density-and-generative-models/flow
  - theory/models/transformer
---

# 修正流（Rectified Flow）

修正流學習一個 ODE，其軌跡盡可能地直，因此即使只用很少的解算器步數，抽樣仍然準確。Liu、Gong 與 Liu（2022）提出了它，並加入能進一步拉直軌跡的修正（reflow）程序。家族比較見[流匹配](index.md)與[流模型](../index.md)頁。

## 概述

以 ODE 解算器抽樣，每一步都需要一次網路評估，因此彎曲的軌跡很難精確積分。修正流以成對雜訊與資料點之間的直線段來訓練漂移項。當學到的軌跡接近直線時，單一步的 Euler 法就能給出可用的樣本。訓練目標與[條件流匹配](conditional-flow-matching.md)使用的直線方向相同，新的部分是改變成對方式的修正程序。

## 關鍵概念

- **線性內插**：\(X_t = t\,X_1 + (1-t)\,X_0\)，其中 \(X_0\) 取自雜訊分布 \(\pi_0\)，\(X_1\) 取自資料分布 \(\pi_1\)。
- **漂移項**：時間相依的向量場 \(v(z,t)\)，定義 ODE \(\mathrm{d}Z_t = v(Z_t,t)\,\mathrm{d}t\)，把樣本從 \(\pi_0\) 帶到 \(\pi_1\)。
- **修正**：以先前修正流模擬出的配對 \((Z^k_0, Z^k_1)\) 進行新一輪訓練。

## 運作方式

獨立抽取 \(X_0\sim\pi_0\) 與 \(X_1\sim\pi_1\)，依上式形成 \(X_t\)，並以最小平方法沿時間擬合漂移項：

\[
\min_v \int_0^1 \mathbb E\big[\lVert (X_1 - X_0) - v(X_t, t)\rVert^2\big]\,\mathrm{d}t
\]

修正時，取第 \(k\) 輪訓練好的流，從 \(\pi_0\) 模擬得到端點配對 \((Z^k_0, Z^k_1)\)，再於這些配對上訓練新的修正流，即

$$
Z^{k+1} = \mathrm{RectFlow}\big((Z^k_0, Z^k_1)\big)
$$

理想化分析中，重複修正能促進路徑變直；有限容量的已學得模型不保證每一輪都改善。論文提醒，修正輪數太多會累積估計誤差。


## 動態圖解：Reflow 的端點配對

<div role="group" tabindex="0" style="max-width:100%;overflow-x:auto" aria-label="流匹配教學動畫；聚焦後可用方向鍵水平捲動">
<div style="width:760px">
<img data-source-asset-urls src="../../../../../../assets/concept-animations/rectified-reflow-coupling-still.svg" data-motion-src="../../../../../../assets/concept-animations/rectified-reflow-coupling-motion.svg" data-still-src="../../../../../../assets/concept-animations/rectified-reflow-coupling-still.svg" width="760" height="410" style="width:760px;min-width:760px;max-width:none;height:auto" alt="左側兩條示意的彎曲 ODE 軌跡產生端點配對，右側顯示下一輪 Reflow 對同一批端點使用的直線訓練目標。">
</div>
</div>

*原創教學圖，CC BY-SA 4.0。* [GitHub 可讀的靜態回退圖](../../../../../../assets/concept-animations/rectified-reflow-coupling-still.svg)。MkDocs 網站可使用具鍵盤操作能力的**播放／暫停**控制；偏好減少動態效果時顯示靜態圖。

左側為**假設性**的前一輪 ODE 傳輸軌跡，虛線是連接端點的弦，**不代表**真實 Euler 更新步驟。Reflow 先模擬上一個模型，保留其起點與終點的配對，再以這些端點之間的線性內插作為下一輪回歸目標；右側呈現的就是這些新目標。Reflow 旨在使學到的路徑更直，但右側直線是**訓練目標**，並不保證下一個模型學出的 ODE 軌跡完全筆直。圖中幾何及軌跡均屬示意，**不是模型實測或取樣加速數據**。研究依據見參考文獻 Liu、Gong 與 Liu（2022）。


兩側的移動點共用示意時間參數 $t\in[0,1]$：左側使用人工設定的三次貝茲曲線，右側使用端點線性內插。靜態圖兩側都取 $t=0.5$，不是各曲線弧長的中點。同步比較不代表訓練的時間順序；必須先得到端點，才能進行下一輪 Reflow 擬合。

## 動態圖解：速度變化與 Euler 誤差

<div role="group" tabindex="0" style="max-width:100%;overflow-x:auto" aria-label="流匹配教學動畫；聚焦後可用方向鍵水平捲動">
<div style="width:640px">
<img data-source-asset-urls src="../../../../../../assets/concept-animations/rectified-euler-error-still.svg" data-motion-src="../../../../../../assets/concept-animations/rectified-euler-error-motion.svg" data-still-src="../../../../../../assets/concept-animations/rectified-euler-error-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto" alt="移動點比較變動速度與固定速度下的精確積分、單步及四步 Euler 解；固定速度時三條路徑重合。">
</div>
</div>

*原創教學圖，CC BY-SA 4.0。* [GitHub 可讀的靜態回退圖](../../../../../../assets/concept-animations/rectified-euler-error-still.svg)。在 MkDocs 網站可使用**播放／暫停**（按鈕聚焦後可用 Enter／空白鍵），偏好減少動態效果時顯示靜態圖。

以兩個從零開始的一維解析 ODE，隔離直線等速軌跡有利於粗略取樣的原因：$v(t)=2t$ 與 $v(t)=1$，精確解分別為 $t^2$ 與 $t$。均勻 $N$ 步的前向 Euler 更新為

$$
x_{k+1}=x_k+\frac1N v(k/N).
$$

速度變動時，終端值為 $1-1/N$：單步得到 0，四步得到 0.75，精確值為 1。固定速度時兩種離散化皆精確到達 1。移動點呈現 Euler 步進節點間的分段線性內插；精確二次曲線的移動點使用 17 個時間取樣點及線性內插。初始點重合與右側三條路徑重合皆為刻意呈現；靜態圖顯示終端值。此控制算例說明修正流的動機（Liu 等人，2022）；即使一維空間的幾何軌跡為直線，速度仍可能變動。單步精確積分的充分條件是沿軌跡速度固定，而非只有幾何上的直線。這些是解析示意 ODE，不是已訓練模型的軌跡或實測取樣品質。

## 關鍵方法

### Flow Straight and Fast: Learning to Generate and Transfer Data with Rectified Flow（Liu、Gong 與 Liu，2022）

- **問題：** 以 ODE 為基礎的生成模型需要很多解算器步數，因為粗糙的積分器無法精確逼近彎曲的軌跡。
- **核心想法：** 沿線性內插把漂移項擬合到直線方向 \(X_1 - X_0\)，再以修正程序讓雜訊與資料沿更直的路徑配對。
- **公式或演算法：** 上述最小平方目標與修正更新。每一輪修正都在前一個流的端點配對上訓練。
- **結果：** 摘要指出，接近直線的流即使只用單一 Euler 步，也能給出高品質的樣本。在 CIFAR-10（無條件生成，DDPM++ 架構）上，論文表 1(a) 列出單步結果。文字引用經蒸餾的兩輪修正流 FID 為 4.85，而表中同一列的單步數值為 12.21，4.85 則以括號附於其旁。單輪流以自適應 RK45 模擬時，約 127 次函數評估即達到 FID 2.58。論文未提供 ImageNet 的 FID，其高解析度結果僅以定性方式呈現。
- **限制：** 修正每一輪都需要模擬前一個模型，計算成本高。輪數太多會累積誤差。第一輪使用獨立配對，因此沒有處理配對方式的選擇，這也是[小批次最優傳輸流匹配](minibatch-ot-flow-matching.md)的動機之一。

## 關聯

- [條件流匹配](conditional-flow-matching.md)使用相同的直線目標，但沒有修正程序。
- [隨機插值](stochastic-interpolants.md)提供一個框架，其中這個線性內插只是其中一個選擇。
- Esser 等人（2024）把修正流以 Transformer 擴展到高解析度的文字到影像生成，見下方參考文獻。

## 開放問題

- 修正輪數要多少才值得其成本，以及如何在誤差累積前停止。
- 直線軌跡對大型條件模型是否仍是最佳目標。

## 參考文獻

### 開創性論文

- Liu, X., Gong, C. & Liu, Q. (2022). *Flow Straight and Fast: Learning to Generate and Transfer Data with Rectified Flow*. arXiv；ICLR 2023. https://arxiv.org/abs/2209.03003 — 提出修正流與本頁描述的修正程序。
- Lipman, Y., Chen, R. T. Q., Ben-Hamu, H., Nickel, M. & Le, M. (2023). *Flow Matching for Generative Modeling*. ICLR. https://arxiv.org/abs/2210.02747 — 修正流所比較的條件流匹配目標。
- Tong, A., Fatras, K., Malkin, N., Huguet, G., Zhang, Y., Rector-Brooks, J., Wolf, G. & Bengio, Y. (2024). *Improving and Generalizing Flow-Based Generative Models with Minibatch Optimal Transport*. TMLR. https://arxiv.org/abs/2302.00482 — 處理第一輪修正留下的雜訊與資料配對問題。

### 規模化與應用

- Esser, P., et al. (2024). *Scaling Rectified Flow Transformers for High-Resolution Image Synthesis*. arXiv. https://arxiv.org/abs/2403.03206 — 以 Transformer 將修正流應用於高解析度文字到影像生成，並報告此方法優於既有的擴散模型公式化方式。

### 背景

- Chen, R. T. Q., Rubanova, Y., Bettencourt, J. & Duvenaud, D. (2018). *Neural Ordinary Differential Equations*. arXiv. https://arxiv.org/abs/1806.07366 — 定義流並以 ODE 解算器抽樣的連續深度框架。
