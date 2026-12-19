---
translation_reviewed: 2026-12-19
---

# RMSProp

RMSProp 依每個參數最近平方梯度的移動平均來縮放其步長，而不是依整個訓練過程的總和。這個平均會降低舊梯度的權重；實際步長仍取決於目前梯度與學習率排程。Hinton 的投影片介紹此方法，並將其歸功於 Tijmen Tieleman 的未發表工作。[^lecture] 上層概述見[自適應方法](index.md)。

## 概述

RMSProp 是對 AdaGrad 的小幅修改：以指數移動平均取代累積總和。Adam 也追蹤平方梯度，但另外使用偏差校正與一階矩估計。因此，單純將 Adam 的動量係數設為零，並不會得到此處的 RMSProp 更新。[^bias]

## 問題

AdaGrad 的累加和不會減少，而且可能持續增長，使有效學習率降低。在非凸的深度網路中，這種衰減可能在找到好解之前就讓學習停止。

## 核心想法

對每個座標保存平方梯度的指數平均，並把梯度除以其平方根。較舊觀測值的權重以指數方式減少，而衰減率決定其影響消退的速度。[^lecture]

## 演算法

以下是**未中心化、不含動量**的變體。令 $g_t$ 為梯度、$\eta$ 為學習率、$0\leq\beta<1$ 為衰減率，並將平方梯度累加器初始化為 $v_0=0$。[^implementation] 逐元素更新為

$$
v_t = \beta v_{t-1} + (1-\beta)g_t\odot g_t,
$$

$$
\theta_{t+1}=\theta_t-\eta\frac{g_t}{\sqrt{v_t}+\epsilon}.
$$

此處 $\epsilon>0$ 用來穩定分母，並加在平方根**之外**，與 PyTorch 的 RMSprop 相同。舊平方梯度的貢獻在後續每一步都乘以 $\beta$，並不是超過固定步數後就被完全刪除。

### 零初始化與最初幾步

對單一座標，假設梯度為固定非零值 $g$、累加器從零開始，且**僅在此計算中令 $\epsilon=0$**，遞迴式給出

$$
\begin{aligned}
v_t&=(1-\beta^t)g^2,\\
|\Delta\theta_t|&=\frac{\eta}{\sqrt{1-\beta^t}}.
\end{aligned}
$$

此處 $\Delta\theta_t=\theta_{t+1}-\theta_t$。以示意設定 $\beta=0.9$、$g=2$、$\eta=0.1$ 為例，第一步累加器為 $v_1=0.4$，更新量大小約為 $0.3162$；隨累加器逐漸穩定，更新量會接近 $0.1$。因此，名目學習率不是逐座標步長的上界。Adam 的二階矩偏差校正會將 $v_t$ 除以 $1-\beta^t$；此 RMSProp 規則並未使用這項校正。[^bias]

下方動畫刻意從 $v_0=(1,1)$ 開始，因此展示的是梯度改變的情況，而不是此零初始化示例。

### Epsilon 位置與實作選項

對相同字面數值的 $\epsilon$，下列兩種分母代表不同算法。在一個**人工構造的純量示例**中，取 $g=10^{-4}$、$v=10^{-8}$、$\epsilon=10^{-8}$、$\eta=1$：

| Epsilon 位置 | 分母 | 更新量大小 |
|---|---|---|
| 平方根之外 | $\sqrt v+\epsilon$ | $0.9999$ |
| 平方根之內 | $\sqrt{v+\epsilon}$ | $0.7071$ |

更新量四捨五入至小數點後四位。PyTorch 的 API 說明明確指出，其位置與 TensorFlow 不同。[^implementation] 重現實驗時，應記錄公式、累加器初始化、衰減率、動量與中心化設定。啟用動量後，縮放後的梯度還會進入動量緩衝；啟用中心化後，則利用梯度的移動平均，在變異數估計中扣除平均值的平方。上述兩條基本更新式並未表示這些變體。

[^lecture]: 參考文獻中的 Hinton、Srivastava 與 Swersky 第 6e 講；RMSProp 投影片將方法歸功於 Tijmen Tieleman 的未發表工作。
[^bias]: 參考文獻中的 Kingma 與 Ba（2015）第 3、5 節，討論零初始化偏差及與 RMSProp 的差異。
[^implementation]: 參考文獻中的 PyTorch 2.13 *RMSprop* API 文件；其算法與說明列出零初始化、可選動量／中心化及 epsilon 位置。

![RMSProp 四階段動畫：比較各座標的梯度大小、平方梯度指數移動平均與縮放後的步長。](../../../assets/concept-animations/rmsprop-adaptive-memory-motion.svg)

*原創教學動畫，CC BY-SA 4.0。* 兩個座標依序使用梯度 (4, 1)、(4, 1)、(1, 4)、(1, 4)。以示意設定 $\beta=0.5$、$v_0=(1,1)$、$\epsilon=0$、$\eta=1$ 計算，平方梯度移動平均依序為 (8.50, 1.00)、(12.25, 1.00)、(6.63, 8.50)、(3.81, 12.25)。藍色長條表示梯度絕對值，青綠色長條表示 $|g_t|/\sqrt{v_t}$，**尚未加上更新方向的負號**。這些數字不是訓練實測，超參數僅為凸顯變化，並非建議預設值。MkDocs 提供播放／暫停與減少動態效果的靜態回退；GitHub 可[檢視四階段靜態總覽](../../../assets/concept-animations/rmsprop-adaptive-memory-still.svg)。

## 主要結果

本頁不引用基準測試數字。投影片描述平方梯度平均的想法；Kingma 與 Ba（2015）則討論 Adam 在動量建構與偏差校正上的差異。[^lecture][^bias]

## 限制

- 基本規則未對零初始化做偏差校正，因此最初更新量可能大於固定梯度下的穩定極限。
- 不含動量的規則不會平滑更新方向；實作可以另外加入動量。[^implementation]
- 衰減率與學習率都需要調校。

## 關聯

- [AdaGrad](adagrad.md)是 RMSProp 所修改的方法，以平均取代總和。
- [Adam](adam.md)在同樣的縮放上加入動量與偏差校正。
- [自適應方法](index.md)是上層概述，RMSProp 與其他逐座標變體並列於其中。

## 應用

- 在 Adam 成為預設之前，廣泛用於訓練循環網路與早期深度模型。

## 開放問題

- 對於非平穩的梯度，衰減率的選擇是否與學習率同樣重要？
- 當 RMSProp 與 Adam 的偏差校正結合時，行為會如何改變？

## 參考文獻

### 開創性論文

- Hinton, G.，與 Srivastava, N.、Swersky, K.。*Neural Networks for Machine Learning, Lecture 6e: rmsprop — Divide the gradient by a running average of its recent magnitude*。多倫多大學投影片。https://www.cs.toronto.edu/~hinton/coursera/lecture6/lec6.pdf — 介紹平方梯度平均，將方法歸功於 Tieleman 的未發表工作，並討論動量擴展。
- Duchi, J., Hazan, E. & Singer, Y.（2011）。Adaptive Subgradient Methods for Online Learning and Stochastic Optimization。*Journal of Machine Learning Research*，12，2121–2159。https://jmlr.org/papers/v12/duchi11a.html — RMSProp 以平均取代的累積總和方法。
- Kingma, D. P. & Ba, J.（2015）。*Adam: A Method for Stochastic Optimization*。ICLR。https://arxiv.org/abs/1412.6980 — 在 Adam 中使用同樣的平方梯度指數平均，並加入動量與偏差校正。
- Loshchilov, I. & Hutter, F.（2019）。*Decoupled Weight Decay Regularization*。ICLR 2019。https://arxiv.org/abs/1711.05101 — 這一族自適應方法所用的解耦權重衰減。查核：ICLR 2019 海報頁 https://iclr.cc/virtual/2019/poster/935 列出相同標題。

### 官方文件

- PyTorch contributors。*RMSprop*，PyTorch 2.13 API 文件。https://docs.pytorch.org/docs/2.13/generated/torch.optim.RMSprop.html — 列出累加器初始化、可選動量與中心化，以及 epsilon 位置。查閱日期：2026-12-19。

### 綜述與教科書

- Bottou, L., Curtis, F. E. & Nocedal, J.（2018）。*Optimization Methods for Large-Scale Machine Learning*。SIAM Review。https://arxiv.org/abs/1606.04838 — 自適應隨機方法及其取捨的綜述。
