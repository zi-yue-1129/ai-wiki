---
status: draft
last_reviewed: 2026-10-28
translation_reviewed: 2026-12-18
related:
  - theory/models/computer-vision/video
tags:
  - I3D
  - action recognition
  - 3D convolution
aliases:
  - 膨脹三維卷積
  - I3D
  - Inflated 3D ConvNet
---

# I3D：膨脹的三維卷積網路

I3D 是一個影片動作辨識模型，它把二維影像濾波器膨脹為三維。它的三維濾波器可由二維濾波器初始化，並在 Kinetics 影片資料集上訓練。[^inflation] 摘要報告，在 Kinetics 上預訓練後，HMDB-51 的準確度為 80.9%，UCF-101 為 98.0%。

## 概觀

[影片章節](index.zh-TW.md)描述了這項任務。本頁說明模型：把影像網路的濾波器沿時間膨脹，並重用其預訓練權重。

## 問題

三維卷積網路能直接學習運動，但在影片上從頭訓練很困難。問題在於如何重用影像預訓練，同時仍能建模運動。

## 核心想法

為了重用預訓練權重，將每個二維濾波器沿時間複製，並除以時間長度。論文的「無聊影片不動點」目標，是讓相同影格組成的影片保留影像網路的池化激活。[^inflation] 下方計算將線性卷積步驟及其邊界條件明確展開。

### 視覺解說：複製、縮放與累加

<div class="concept-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="可水平捲動的影片模型示意圖">
<div style="min-width:800px"><img data-source-asset-urls="true" src="../../../../assets/concept-animations/i3d-filter-inflation-still.svg" data-still-src="../../../../assets/concept-animations/i3d-filter-inflation-still.svg" data-motion-src="../../../../assets/concept-animations/i3d-filter-inflation-motion.svg" style="width:800px;min-width:800px;max-width:none;height:auto" alt="一個帶正負權重的二維卷積核，沿時間軸膨脹為三個權重縮小至三分之一的切片，最後累加回原始響應" width="800" height="440"></div>
</div>

*原創教學視覺（CC BY-SA 4.0）。* 將示意性的二維空間卷積核 \(W\) 複製到三個時間切片，每個權重縮小為 \(1/3\)。當**三個輸入影格完全相同**且不考慮時間邊界補零時，三份線性卷積貢獻相加會還原原本的二維響應 \(R\)，即 \(3(R/3)=R\)。動畫中的發光邊框與累加長條顯示的是**三個概念性貢獻**，不是量測到的激活時間序列或訓練軌跡。後續訓練仍能讓三個時間切片的權重產生差異。MkDocs 提供播放／暫停、鍵盤操作及減少動態效果時的靜態顯示。[檢視 SVG 動畫](../../../../assets/concept-animations/i3d-filter-inflation-motion.svg)。詳見 [Carreira 與 Zisserman（2017）](https://arxiv.org/abs/1705.07750)。

### 互動實驗：恆定影片不動點何時不再成立

這個**人工構造的單一位置線性卷積**使用二乘二空間濾波器 \(W=[1,-1,0.5,0.5]\) 與參考輸入 \(X=[2,1,3,2]\)，二維響應為 \(W\cdot X=3.5\)。沿時間複製三份 \(W/3\) 後，三個相同影格的輸出仍為 \(3.5\)。只把中間影格的第一個像素改變 \(\Delta\)，三維響應就成為 \(3.5+\Delta/3\)。逐步查看各影格的加權貢獻，以及最後的總和如何變化。

每個時間切片的邊框達到最亮時，累加長條才加入總響應的三分之一；循環返回起點只是重設，不代表反向卷積。

<div class="video-arch-lab" data-lab="i3d" data-lang="zh"></div>

可使用「上一步／下一步」、「播放／暫停」、進度與速度控制、重設，或滑桿方向鍵。小型網格與響應都是**教學數值，不是 I3D 模型實測激活或推論結果**；未納入時間邊界補零、訓練後的時間權重變化與網路非線性。此處不動點相等性只針對相同影格的內部線性運算。

## 方程式

### 區分時間長度與空間尺寸

論文描述將 $N\times N$ 濾波器擴展成正方體，並將每個時間副本除以 $N$。[^inflation] 更一般地，將空間尺寸記為 $h\times w$，並選取 $K$ 個時間取樣位置。初始化時使用

$$
\begin{aligned}
W_{\mathrm{3D}}(r,i,j)&=\frac{W(i,j)}{K},\\
r&=0,\ldots,K-1.
\end{aligned}
$$

除數是時間副本數 $K$，而非空間面積 $hw$。這種記法也涵蓋互動實驗中，將二乘二濾波器沿時間複製三份的情況。此處描述的是權重初始化；訓練期間各副本仍可獨立改變。

### 不動點保留的是什麼

令 $X_s$ 為時間 $s$ 的空間輸入，$*$ 表示在同一輸出位置計算的空間卷積。省略偏置與通道索引。由線性可知，初始化後的三維層會平均各個對應的二維響應：[^inflation]

$$
\begin{aligned}
R_s&=W*X_s,\\
Y_t&=\frac{1}{K}\sum_{r=0}^{K-1}R_{t+r},\\
R_{t+r}=R\ \text{for all }r&\implies Y_t=R.
\end{aligned}
$$

因此，完整時間視窗內的相同輸入會保留**二維輸出響應**，而非濾波器 $W$ 本身。如果只複製權重而不除以副本數，輸出會成為 $KR$。若包含偏置，則在時間加總後加入一次複製的偏置。

### 時間邊界的反例

在一個**人工構造的補零示例**中，假設 $K$ 個時間位置只有 $q$ 個包含相同的真實輸入，其餘位置看到零值。省略偏置後，輸出為 $(q/K)R$。使用互動實驗的 $K=3$ 與 $R=3.5$：

| 時間輸入 | 真實輸入數 $q$ | 輸出 |
|---|---|---|
| $X,X,X$ | 3 | $3.5$ |
| $0,X,X$ | 2 | $7/3$ |
| $0,X,0$ | 1 | $7/6$ |

表中的零表示零值輸入，而非另一份 $X$。這些數值來自線性示例，並非 I3D 實測激活。相等性需要完整視窗內的輸入完全相同，或由邊界處理提供這些輸入。此計算說明了動畫與互動實驗中的內部視窗假設，並未證明完整網路中每個補邊層都維持相等性。

[^inflation]: Carreira 與 Zisserman（2017），見參考文獻；依據[完整論文](https://arxiv.org/pdf/1705.07750)第 2.4 節，尤其是「Bootstrapping 3D filters from 2D Filters」。此處的方程式與邊界數值將線性卷積計算具體展開。

## 結果

摘要報告，在 Kinetics 上預訓練後，HMDB-51 為 80.9%，UCF-101 為 98.0%。論文的表格給出完整比較。

## 限制

- 報告的準確度是在 Kinetics 預訓練之後得到的，摘要並未報告沒有此預訓練的結果。
- 不動點計算針對初始化權重與相同輸入。時間輸入改變、邊界補零與後續權重更新都可能改變響應；其他層仍需各自分析。

## 關聯

被膨脹的影像網路是[電腦視覺](../index.zh-TW.md)中涵蓋的卷積骨幹。若要看只使用注意力的影片模型，見 [ViViT](vivit.zh-TW.md)。

## 應用

在 HMDB-51、UCF-101 等影片基準上進行動作辨識，數字見論文報告。

## 開放問題

- 膨脹規則如何套用到論文所用以外的架構？
- 準確度有多少來自 Kinetics 預訓練，又有多少來自膨脹後的架構？

## 參考文獻

### 奠基性論文

- Carreira 與 Zisserman，*Quo Vadis, Action Recognition? A New Model and the Kinetics Dataset*（2017）。https://arxiv.org/abs/1705.07750 — 提出 I3D 與 Kinetics 資料集。
- Szegedy 等人，*Going deeper with convolutions*，IEEE Conference on Computer Vision and Pattern Recognition（2015）。https://doi.org/10.1109/CVPR.2015.7298594 — Inception 架構，即 I3D 所膨脹的影像網路。
- Kay、Carreira、Simonyan、Zhang、Hillier、Vijayanarasimhan、Viola、Green、Back、Natsev、Suleyman 與 Zisserman，*The Kinetics Human Action Video Dataset*（2017）。https://arxiv.org/abs/1705.06950 — 提出 I3D 所用預訓練的 Kinetics 資料集。
- Simonyan 與 Zisserman，*Two-Stream Convolutional Networks for Action Recognition in Videos*（2014）。https://arxiv.org/abs/1406.2199 — 提出用於影片動作辨識的雙流卷積設計。
- Tran、Bourdev、Fergus、Torresani 與 Paluri，*Learning Spatiotemporal Features with 3D Convolutional Networks*（2015）。https://arxiv.org/abs/1412.0767 — 提出 C3D，一個早期的影片三維卷積模型。
