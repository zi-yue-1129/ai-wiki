---
translation_reviewed: 2026-12-31
---

# Shampoo

Shampoo 是針對張量參數的預條件隨機最佳化器。它為每個張量維度保存一個預條件矩陣，並以這些矩陣的乘積重新縮放梯度，因此能捕捉對角方法（如 Adam）所忽略的結構。Gupta、Koren 與 Singer（2018）提出了此方法。上層概述見[二階與擬牛頓方法](second-order.md)，對角式的相對方法則是 [Adam](adaptive/adam.md)。

## 概述

自適應方法分別縮放每個座標，因此忽略了參數之間的相關性。全矩陣的 AdaGrad 使用能捕捉相關性的矩陣預條件子，但對一個有 $d$ 個元素的參數，它需要 $d \times d$ 的矩陣，對神經網路來說太大。Shampoo 把矩陣或張量參數視為每個維度各有一個索引的張量，並為每個維度保存一個小的預條件子。對矩陣參數 $W \in \mathbb{R}^{m \times n}$，它保存一個 $m \times m$ 與一個 $n \times n$ 的矩陣，遠小於完整的預條件子。

## 問題

全矩陣的自適應方法能適應梯度中的相關性，但其成本使它們不適用於深度網路。Gupta 等人想知道，張量參數的結構能否讓預條件子保有大部分好處，同時成本接近對角方法。

## 核心想法

對參數張量的每個維度，累積一個由沿該維度展開的梯度所建構的統計量。對矩陣，在兩側使用反四次方根；對 $k$ 階張量，則對每個索引使用反 $2k$ 次方根。[^shape]更新量即是梯度乘上各維度的預條件子。

## 演算法

對 $W,G_t\in\mathbb{R}^{m\times n}$，將兩個累加器初始化為

$$
L_0=\epsilon I_m,\qquad R_0=\epsilon I_n,\qquad \epsilon>0.
$$

因此 $L_t$ 為 $m\times m$，$R_t$ 為 $n\times n$。正的初值讓它們在梯度秩不足時仍可逆。[^shape] 先累積，再更新：

$$
L_t = L_{t-1} + G_t G_t^\top, \qquad R_t = R_{t-1} + G_t^\top G_t
$$

然後以下式更新參數：

$$
W_{t+1} = W_t - \eta\, L_t^{-1/4}\, G_t\, R_t^{-1/4}
$$

論文採用延遲更新：每 20 到 100 步才重新計算一次逆根，並報告這對精度幾乎沒有影響，同時降低了每步的平均成本。此規則可推廣到張量，做法是對每個維度套用一個這樣的矩陣。


### 張量階數與累加器尺寸

$k$ 階張量含有 $k$ 個索引；這與矩陣的秩不同。算法 2 對每個索引保存一個 $d_i\times d_i$ 累加器，並使用指數 $-1/(2k)$。[^shape]

下列三種**人工構造的形狀**都含 24 個純量參數。計數僅包含密集累加器元素，不含參數、梯度或快取逆根：

| 參數形狀 | 階數 $k$ | 累加器尺寸 | 元素數 | 每個因子的指數 |
|---|---|---|---|---|
| $24$ | 1 | $24\times24$ | 576 | $-1/2$ |
| $6\times4$ | 2 | $6\times6$, $4\times4$ | 52 | $-1/4$ |
| $2\times3\times4$ | 3 | $2\times2$, $3\times3$, $4\times4$ | 29 | $-1/6$ |

密集計數為 $\sum_i d_i^2$；若對攤平向量使用一個完整累加器，則為 $(\prod_i d_i)^2=576$。重塑形狀可能改變縮約方式與預條件子，而不只是改變儲存布局。這些是算術計數，不是記憶體或速度量測。

### 譜逆根示例

矩陣次方作用於特徵值。[^roots] 對一個**人工構造的正定矩陣**，

$$
\begin{aligned}
A&=\frac12\begin{pmatrix}17&15\\15&17\end{pmatrix}
=Q\operatorname{diag}(16,1)Q^\top,\\
Q&=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}.
\end{aligned}
$$

$$
\begin{aligned}
A^{-1/4}&=Q\operatorname{diag}(1/2,1)Q^\top\\
&=\frac14\begin{pmatrix}3&-1\\-1&3\end{pmatrix}.
\end{aligned}
$$

雖然 $A$ 的每個元素都為正，逆根的非對角元素卻為負。若對每一格取純量反四次方根，會得到不同的矩陣。可用矩陣乘法核對 $(A^{-1/4})^4=A^{-1}$。此例與動畫中的重複梯度構造分開。

[^shape]: Gupta、Koren 與 Singer（2018）第 1.1 節及算法 1 說明矩陣尺寸與初始化；第 4.2 節及算法 2 說明一般張量規則。見參考文獻中的[完整論文](https://arxiv.org/pdf/1802.09568)。
[^roots]: 參考文獻中的 Gupta、Koren 與 Singer（2018）第 2 節之譜矩陣次方定義。

### 觀察雙側預條件子隨時間改變

<div role="region" tabindex="0" aria-label="可水平捲動的動畫圖表" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img src="../../assets/concept-animations/shampoo-eigenmode-still.svg" data-motion-src="../../assets/concept-animations/shampoo-eigenmode-motion.svg" data-still-src="../../assets/concept-animations/shampoo-eigenmode-still.svg" data-source-asset-urls="true" style="width:640px;min-width:640px;max-width:none;height:auto" alt="重複的二乘二梯度逐步累積 Shampoo 左右兩側的矩陣統計量，預條件後的更新對較大特徵模態有更強的相對抑制。" width="640" height="360" />
</div>
</div>

*原創連續教學動畫（CC BY-SA 4.0）。* 使用刻意簡化的**解析式示例**：每一步皆套用 $G=\left(\begin{smallmatrix}2&1\\1&2\end{smallmatrix}\right)$，初始 $L_0=R_0=I$，因此 $t=0,\ldots,6$ 時有 $L_t=R_t=I+tG^2$。由於 $G$ 對稱，特徵值為 3 與 1，經雙側預條件後的 $U_t=L_t^{-1/4}G R_t^{-1/4}$ 兩個特徵值為

$$
\sigma_1(U_t)=\frac{3}{\sqrt{1+9t}},\qquad \sigma_2(U_t)=\frac{1}{\sqrt{1+t}}.
$$

藍色格子的顏色隨累積統計量加深；橘色更新矩陣與下方兩個模態長條同步縮小，其中較大模態相對於原始值受到更強的壓縮。整數步的數值由公式計算，步與步間僅為動畫插值。**重複相同梯度是教學假設，並非模型訓練、運算吞吐量或收斂速度的實測數據。** MkDocs 可使用支援鍵盤的播放／暫停，減少動態效果的偏好設定則顯示靜態圖；GitHub 可直接查看[靜態預覽](../../assets/concept-animations/shampoo-eigenmode-still.svg)。

窄螢幕可左右滑動；鍵盤聚焦外框後可按左右方向鍵。 矩陣的反四次方根是譜函數，不是逐元素運算；一般 $k$ 階張量使用指數 $-1/(2k)$。正定初值為 $\epsilon I$，此圖取 $\epsilon=1$。圖中 $U_0=G$ 是累積前參考值；實際每步先累積再更新。時間由 0 前進到 6 後停留，再重新播放，不會反向刪除累積量。色彩僅供定性比較，長條每單位為 140 像素。

## 結果

摘要指出，Shampoo 每步的執行時間「與 SGD、AdaGrad、Adam 等簡單的梯度方法相當」，儘管其更新規則較為複雜。在最先進的深度學習模型實驗中，論文報告 Shampoo「收斂速度明顯快於常用的最佳化器」。摘要未給出具體數字，因此比較結果應參考論文的實驗。

## 限制

- 計算逆根很昂貴，因此論文採用延遲的重算排程。更新間隔是額外的超參數，而論文「對精度幾乎沒有影響」的發現，來自其自身的實驗。
- 此方法對矩陣與張量參數最為自然。對一階張量，原始規則使用完整矩陣的反平方根，並非自動退化為對角方法。
- 收斂比較是經驗性的主張。它相對於 Adam 的優勢取決於預條件子調校得好不好。

## 關鍵方法

- [自適應方法](adaptive/index.md)是 Shampoo 所推廣的對角預條件子家族，其中 [Adam](adaptive/adam.md) 是主要代表。
- [K-FAC](kfac/index.md)是相關的結構化預條件子，它由費雪矩陣而非梯度統計量建構。
- [L-BFGS](lbfgs.md)是擬牛頓法，它由短歷史中的梯度差建構曲率。

## 關聯

- [二階與擬牛頓方法](second-order.md)是上層概述，Shampoo 與 L-BFGS、K-FAC 並列於其中。
- [數學](../math/index.md)涵蓋更新式中使用的矩陣平方根與克羅內克結構。

## 應用

- 訓練大型神經網路，其中注意力與前饋層的矩陣參數是自然的目標。
- 針對大型語言模型的較快最佳化器研究，通常與 Adam 比較。

## 開放問題

- 應如何更新逆根，才能在不損失收斂優勢的情況下限制成本？
- 哪些張量形狀最受益於結構化預條件子？在什麼情況下對角方法就已足夠？

## 參考文獻

### 開創性論文

- Gupta, V., Koren, T. & Singer, Y. (2018). *Shampoo: Preconditioned Stochastic Tensor Optimization*. ICML. https://arxiv.org/abs/1802.09568 — 提出 Shampoo，為張量參數的每維度矩陣預條件子，每步執行時間與一階方法相當。
- Martens, J. & Grosse, R. (2015). *Optimizing Neural Networks with Kronecker-factored Approximate Curvature*. ICML. https://arxiv.org/abs/1503.05671 — 針對神經網路的另一種結構化預條件子，由費雪矩陣建構。
- Liu, D. C. & Nocedal, J. (1989). *On the Limited Memory BFGS Method for Large Scale Optimization*. Mathematical Programming, 45, 503–528. https://doi.org/10.1007/BF01589116 — 針對大型問題的擬牛頓法，在不儲存矩陣的情況下利用曲率。
- Amari, S. (1998). *Natural Gradient Works Efficiently in Learning*. Neural Computation, 10(2), 251–276. https://doi.org/10.1162/089976698300017746 — 自然梯度，結構化預條件子的目標即在於近似它。

### 綜述與教科書

- Bottou, L., Curtis, F. E. & Nocedal, J. (2018). *Optimization Methods for Large-Scale Machine Learning*. SIAM Review. https://arxiv.org/abs/1606.04838 — 自適應與預條件隨機方法的綜述及其取捨。
