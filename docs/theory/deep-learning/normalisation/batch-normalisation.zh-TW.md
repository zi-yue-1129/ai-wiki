---
status: draft
last_reviewed: 2026-11-04
translation_reviewed: 2026-12-20
related:
  - theory/deep-learning/normalisation
tags:
  - batch normalisation
  - normalisation
  - convolutional networks
aliases:
  - 批次正規化
  - 批次歸一化
  - Batch normalization
---

# 批次正規化

批次正規化使用當前小批次的平均值與變異數，對每一層的各個通道做正規化，然後套用可學習的縮放與平移。它的提出是為了加速深層影像分類器的訓練，並成為卷積網路的預設元件。

## 概觀

[本章](index.zh-TW.md)涵蓋正規化層這一家族。本頁說明開創此家族的方法。批次正規化在批次中的樣本與空間位置上計算各通道的統計量，因此統計量依賴於批次。

## 問題

深層網路訓練緩慢，對學習率與初始化很敏感，部分原因是每一層的輸入會隨前面各層的變化而持續偏移。論文的目標是在不改變模型容量的前提下，使訓練更快也更穩定。

## 核心想法

對每個通道，在批次與空間軸上計算平均值與變異數，用它們正規化每個激活值，並套用可學習的縮放 $\gamma$ 與平移 $\beta$。啟用移動統計量追蹤時，評估使用訓練期間累積的儲存估計值。[^bn-api]

## 方程式

對於一個通道，其在小批次中的激活值為 $x_1, \ldots, x_m$：

$$
\begin{aligned}
\mu_B&=\frac{1}{m}\sum_{i=1}^{m}x_i,\\
\sigma_B^2&=\frac{1}{m}\sum_{i=1}^{m}(x_i-\mu_B)^2,\\
y_i&=\gamma\frac{x_i-\mu_B}{\sqrt{\sigma_B^2+\epsilon}}+\beta.
\end{aligned}
$$

### 哪些值共用統計量？

對形狀為 $(N,C,H,W)$ 的卷積張量，每個通道在 $(N,H,W)$ 軸上彙整，共有 $m=NHW$ 個值。各通道維持分開，並有自己的可學習縮放與平移。[^bn-paper] 因此，當空間維度大於一時，$N=1$ 仍可提供每通道多個值。

### 批次變異數與移動變異數

PyTorch 2.16 的 BatchNorm2d 在訓練前向運算中使用除以 $m$ 的變異數。啟用移動統計量時，變異數緩衝的更新則使用校正後估計 $s_B^2=m\sigma_B^2/(m-1)$，需要 $m>1$。[^bn-api] 對固定動量值 $a$，緩衝更新為

$$
\begin{aligned}
\mu_{\mathrm{new}}&=(1-a)\mu_{\mathrm{old}}+a\mu_B,\\
v_{\mathrm{new}}&=(1-a)v_{\mathrm{old}}+a s_B^2.
\end{aligned}
$$

此處 $a$ 是**新**統計量的權重，不是最佳化器動量。以人工構造的單一通道數值 $(2,4,6,8)$ 為例：

| 統計量 | 數值 |
|---|---|
| 批次平均值 $\mu_B$ | $5$ |
| 訓練變異數 $\sigma_B^2$ | $5$ |
| 校正後變異數 $s_B^2$ | $20/3$ |

從 $\mu_{\mathrm{old}}=0$、$v_{\mathrm{old}}=1$、$a=0.1$ 開始，得到 $\mu_{\mathrm{new}}=0.5$、$v_{\mathrm{new}}=47/30$。啟用追蹤時，評估使用這些緩衝，而非目前批次的平均值 $5$ 與變異數 $5$；可學習的仿射參數仍會套用。若設為 `track_running_stats=False`，評估也會使用批次統計量。[^bn-api] 這些是教學計算，並非實測激活值。

[^bn-paper]: 參考文獻中的 Ioffe 與 Szegedy（2015）第 3.2 節及算法 1，定義卷積統計量的彙整軸與逐通道仿射參數。
[^bn-api]: 參考文獻中的 PyTorch 2.16 *BatchNorm2d* 文件，說明變異數估計方式、動量權重與評估行為。

原論文報告，在一個影像分類模型上，此方法以少 14 倍的訓練步數達到與基準相同的準確度 [(Ioffe and Szegedy, 2015)](https://arxiv.org/abs/1502.03167)。

![批次正規化四階段動畫：訓練時不同批次各自計算統計量，推論時單一樣本使用固定的移動統計量。](../../../assets/concept-animations/batch-norm-train-infer-motion.svg)

*原創四階段教學動畫，CC BY-SA 4.0。* 前兩階段展示訓練時每個小批次以**各通道自己的平均值與變異數**進行正規化，因此輸入分布即使位移，仍可得到中心化且縮放後的激活值。第三階段示意訓練期間更新移動統計量；第四階段則使用**固定的移動估計值**處理單一推論樣本，而不從該樣本重新估計統計量。為凸顯核心機制，圖中省略空間維度及後續可學習的仿射變換（$\gamma$、$\beta$）。所有點位與統計量均為**教學示意，非模型實測激活值**。網站播放器支援播放／暫停及減少動態效果；[GitHub 可顯示的靜態預覽](../../../assets/concept-animations/batch-norm-train-infer-still.svg)。

## 結果

論文的主要成果是先進影像分類模型的訓練加速：批次正規化達到相同準確度所需的訓練步數少了 14 倍 [(Ioffe and Szegedy, 2015)](https://arxiv.org/abs/1502.03167)。摘要也報告，批次正規化網路的集成在 ImageNet 分類上達到 4.9% top-5 驗證錯誤率與 4.8% 測試錯誤率。各項數字的實驗設定見論文的實驗章節。

## 限制

- 統計量依賴於批次。小批次會得到有雜訊的估計，進而損害效能。
- 訓練與推論的行為不同，因為推論使用的是移動平均。
- 具有可變長度輸入的序列模型，難以適用批次統計量，這也是 Transformer 使用層正規化的原因之一。

[群組正規化](group-normalisation.zh-TW.md)處理了小批次的問題，[RMSNorm](rms-normalisation.zh-TW.md)則處理語言模型中平均值與變異數計算的成本問題。

## 關聯

批次正規化的解釋爭論見[本章](index.zh-TW.md)，其中 Santurkar 等人主張它會使最佳化地形更平滑 [(Santurkar et al., 2018)](https://arxiv.org/abs/1805.11604)。流經此層的梯度，依[自動微分](../../math/automatic-differentiation/index.zh-TW.md)中所述計算。

## 應用

使用大批次訓練的影像分類器、物件偵測器與分割網路，以及許多視覺骨幹網路中的卷積堆疊。

## 開放問題

- 批次正規化的好處主要來自批次統計量，還是來自正規化後的尺度？
- 當批次被切分到多個裝置上做大規模訓練時，批次統計量應如何共享？

## 參考文獻

### 奠基性論文

- Ioffe 與 Szegedy，*Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift*（2015）。https://arxiv.org/abs/1502.03167 — 原始方法與報告的訓練加速。
- Santurkar、Tsipras、Ilyas 與 Madry，*How Does Batch Normalization Help Optimization?*（2018）。https://arxiv.org/abs/1805.11604 — 主張其主要效果是使最佳化地形更平滑。
- Ba、Kiros 與 Hinton，*Layer Normalization*（2016）。https://arxiv.org/abs/1607.06450 — 不依賴批次的樣本內替代方案。
- Wu 與 He，*Group Normalization*，European Conference on Computer Vision（2018）。https://arxiv.org/abs/1803.08494 — 小批次的替代方案，並與批次大小為 2 的批次正規化做數值比較。
- Xiong、Yang、He、Zheng、Zheng、Xing、Zhang、Lan、Wang 與 Liu，*On Layer Normalization in the Transformer Architecture*（2020）。https://arxiv.org/abs/2002.04745 — 在初始化時分析 Transformer 區塊中的前置與後置正規化，與正規化在殘差區塊中的位置相關。

### 官方文件

- PyTorch contributors。*BatchNorm2d*，PyTorch 2.16 API 文件。https://docs.pytorch.org/docs/2.16/generated/torch.nn.BatchNorm2d.html — 說明彙整軸、變異數估計、移動統計量更新與評估選項。查閱日期：2026-12-20。
