---
translation_reviewed: 2026-12-24
---

# Adafactor

Adafactor 是一種以因式分解形式保存二階矩估計的自適應最佳化器。對於權重矩陣，它只保留平方梯度平均的列和與行和，而不是每個參數一個值。Shazeer 與 Stern（2018）提出它，用於在最佳化器狀態過大而無法完整保存時訓練大型模型。上層概述見[自適應方法](index.md)。

## 概述

Adam 對每個參數保存兩個狀態值，即一階矩與二階矩。對大型模型而言，這些狀態可能與模型本身一樣大。Adafactor 把二階矩部分從完整矩陣縮減為一個列向量與一個行向量，並且還可以捨棄一階矩。

## 問題

每個參數的二階矩所用的記憶體，等於參數的數量。對於極大的模型，這可能超過加速器能同時容納權重與啟動值的量，因而迫使使用較小的模型或批次。

## 核心想法

對於矩陣參數 \(W \in \mathbb{R}^{n \times m}\)，梯度的二階矩估計 \(V\) 以秩一分解近似，其由列和 \(R\) 與行和 \(C\) 建構：

\[
\hat V_{ij} = \frac{R_i\, C_j}{\sum_k R_k}.
\]

因此只需儲存 \(n + m\) 個值，而非 \(n m\) 個。向量參數（如偏置）仍保留完整的二階矩，因為這種分解不適用於向量。

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="概念動畫；聚焦後可水平捲動">
<img data-source-asset-urls src="../../../assets/concept-animations/adafactor-factored-moments-still.svg" data-motion-src="../../../assets/concept-animations/adafactor-factored-moments-motion.svg" data-still-src="../../../assets/concept-animations/adafactor-factored-moments-still.svg" alt="Adafactor 將平方梯度矩陣依序轉換成列和、行和，再以外積近似重建二階矩的連續教學動畫" style="width:640px;min-width:640px;max-width:none;height:auto">
</div>

*原創連續動態教學圖（CC BY-SA 4.0）。* 由左至右閱讀：一個 **人工示意**的 3 × 4 平方梯度矩陣 `S` 先化為三個列和 `R`、四個行和 `C`，再以 `V̂ = R C / ΣR` 重建秩一估計。顏色只表示數值相對大小，不是實測梯度。範例 `S = [[1,2,1,0],[3,1,2,2],[0,2,4,2]]` 對應 `R=(4,8,8)`、`C=(4,5,7,4)`、`ΣR=20`；重建元素 `V̂₂₃ = 8×7/20 = 2.8`，而原本的 `S₂₃ = 2`。因此這是**近似表示而非無損壓縮**，也非模型實測結果。此示例將 12 個儲存值減為 7 個，矩陣更大時節省更明顯。圖中省略指數平均、更新裁剪與學習率排程。可使用 MkDocs Play/Pause 控制，或查看 [GitHub 可閱讀的靜態示意圖](../../../assets/concept-animations/adafactor-factored-moments-still.svg)。參考 [Shazeer 與 Stern（2018）](https://proceedings.mlr.press/v80/shazeer18a.html)。


### 互動運算實驗

<div data-adaptive-lab="adafactor" data-lang="zh"></div>

此實驗提供**播放／暫停、上一步／下一步、進度滑桿及 0.5×／1×／2× 播放速度**，均可透過鍵盤操作。偏好減少動態效果時不會自動播放。所有數值均為**人工示意，並非模型實測**；GitHub 直接顯示靜態 SVG，MkDocs 額外呈現可操作的逐步運算。[觀看連續 SVG 動畫](../../../assets/concept-animations/adafactor-factored-moments-motion.svg)。

## 演算法

每一步以指數平均更新平方梯度的列和與行和，形成因式分解後的估計 \(\hat V\)，再把梯度以 \(1/\sqrt{\hat V}\) 縮放。下方詳述更新裁剪階段；相對步長排程則不完整重現。

### 更新裁剪在自適應縮放之後進行

令 $G$ 為梯度張量、$\hat V$ 為正的二階矩估計。先逐元素形成縮放方向 $U=G/\sqrt{\hat V}$。Adafactor 對每個參數矩陣或向量分別裁剪此方向，再乘上步長。[^clip]

對含有 $N$ 個元素的張量，定義

$$
\operatorname{RMS}(U)
=\sqrt{\frac{1}{N}\sum_{i=1}^{N}U_i^2}.
$$

若門檻 $d>0$，則使用

$$
\widetilde U
=\frac{U}{\max(1,\operatorname{RMS}(U)/d)}.
$$

所得方向的 RMS 不超過 $d$。這不是每個元素的上限，也不是整個模型梯度範數的上限。在自適應縮放之前裁剪原始梯度是另一種運算，因為二階矩分母可能改變各元素的相對大小。[^clip]

### 雙元素示例

在一個**人工構造的示例**中，取 $G=(3,8)$、$\hat V=(1,4)$，得到 $U=(3,4)$、$\operatorname{RMS}(U)=5/\sqrt{2}$。當 $d=1$ 時：

| 元素 | 裁剪前 | 裁剪後 |
|---|---|---|
| 1 | $3$ | $3\sqrt{2}/5$ |
| 2 | $4$ | $4\sqrt{2}/5$ |

裁剪後數值約為 $(0.8485,1.1314)$。即使第二個元素大於 1，其 RMS 仍恰為 1。由於兩者使用相同除數，比例仍為 $3:4$。

後續參數變化為 $-\alpha\widetilde U$，因此對正步長 $\alpha$，其 RMS 不超過 $\alpha d$。論文中的參數尺度與相對步長規則另行決定此步長。全零方向會保持為零，因為裁剪除數為 1。這些是教學計算，不是模型量測。

[^clip]: 參考文獻中的 Shazeer 與 Stern（2018）第 6、6.1 節及算法 4；[完整論文](https://proceedings.mlr.press/v80/shazeer18a/shazeer18a.pdf)定義對自適應縮放後更新的裁剪，並與梯度裁剪區分。

## 主要結果

摘要報告，在捨棄動量的情況下，此方法在 Transformer 的 WMT 2014 英德翻譯任務上，結果與已發表的 Adam 設定相當。摘要也描述其輔助儲存非常少。本頁不引用更具體的數字。

## 限制

- 秩一分解是近似，因此逐參數的縮放比 Adam 不精確。
- 向量參數仍保留完整的二階矩，因此節省主要適用於矩陣。
- 此方法有數項設計選擇，例如裁剪與步長排程，會改變行為，需要謹慎設定。

## 關聯

- [自適應方法](index.md)是上層概述，Adafactor 與 Adam 及其他變體並列於其中。
- [Adam](adam.md)是 Adafactor 在記憶體上所近似的完整狀態方法。
- [AdaGrad](adagrad.md)是較早的逐座標方法，Adafactor 同樣縮減其累加器。
- [Shampoo](../shampoo.md)以矩陣統計量縮放更新，但記憶體成本較高。

## 應用

- 預訓練大型 Transformer 模型，此時最佳化器的記憶體限制了批次大小或模型大小。

## 開放問題

- 在極大規模下，分解會損失多少準確率，與完整二階矩相比？
- 能否讓分解更貼近注意力與前饋層的矩陣結構？

## 參考文獻

### 開創性論文

- Shazeer, N. & Stern, M.（2018）。*Adafactor: Adaptive Learning Rates with Sublinear Memory Cost*。ICML 2018，PMLR 80，頁 4596–4604。https://proceedings.mlr.press/v80/shazeer18a.html — 把矩陣參數的二階矩估計分解為列和與行和，使記憶體相對於參數數量為次線性。
- Kingma, D. P. & Ba, J.（2015）。*Adam: A Method for Stochastic Optimization*。ICLR。https://arxiv.org/abs/1412.6980 — Adafactor 在記憶體上近似的完整二階矩方法。
- Chen, X., 等人（2023）。*Symbolic Discovery of Optimization Algorithms*。arXiv。https://arxiv.org/abs/2302.06675 — Lion，另一種以記憶體使用為動機的最佳化器，與 Adafactor 的節省作比較。
- Duchi, J., Hazan, E. & Singer, Y.（2011）。Adaptive Subgradient Methods for Online Learning and Stochastic Optimization。*Journal of Machine Learning Research*，12，2121–2159。https://jmlr.org/papers/v12/duchi11a.html — Adafactor 的分解估計所推廣的累積逐座標累加器。

### 綜述與教科書

- Bottou, L., Curtis, F. E. & Nocedal, J.（2018）。*Optimization Methods for Large-Scale Machine Learning*。SIAM Review。https://arxiv.org/abs/1606.04838 — 自適應隨機方法及其在大規模訓練中取捨的綜述。
