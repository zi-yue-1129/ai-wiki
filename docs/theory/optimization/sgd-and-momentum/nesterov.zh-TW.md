---
translation_reviewed: 2026-12-29
---

# Nesterov 動量

Nesterov 動量是重球動量的變體，它在前瞻點計算梯度，也就是動量即將帶著參數到達的位置，而不是在目前的點。這會在套用速度前先修正它。它是卷積網路訓練中與 SGD 最常搭配使用的動量形式。概述見 [SGD 與動量](index.md)頁，它所修改的方法是[重球動量](heavy-ball.md)。

## 概述

重球動量可能會過衝，因為速度在計算新點的梯度之前就已套用。Nesterov 提議在速度單獨會到達的點計算梯度。這個方法在光滑凸問題上的最壞情況收斂速率，證明優於普通梯度下降；一般而言，重球法未知能達到這點。

## 核心概念

- **前瞻點**：\(\theta_{t-1} - \eta\beta v_{t-1}\)，即只靠動量時參數會被帶到的位置。
- **梯度累積量**：$v_t$ 儲存累積梯度；依下方慣例，帶符號的參數位移為 $-\eta v_t$。
- **加速**：在光滑凸問題上，比普通梯度下降更快的收斂速率。

## 運作方式

對固定學習率 $\eta>0$ 與動量 $0<\beta<1$，前瞻形式可寫成[^lookahead]

$$
\begin{aligned}
v_t&=\beta v_{t-1}
+\nabla L(\theta_{t-1}-\eta\beta v_{t-1}),\\
\theta_t&=\theta_{t-1}-\eta v_t.
\end{aligned}
$$

此處 $v_t$ 是**梯度累積量**；帶符號的參數位移為 $-\eta v_t$。Sutskever 等人把速度寫成這個位移，因此比較公式時，必須對齊符號與學習率所在的位置。[^lookahead]

### 當前梯度形式所儲存的點

定義前瞻座標 $y_t=\theta_t-\eta\beta v_t$。若 $v_0=b_0=0$ 且 $y_0=\theta_0$，等價的遞迴式為

$$
\begin{aligned}
g_t&=\nabla L(y_{t-1}),\\
b_t&=\beta b_{t-1}+g_t,\\
y_t&=y_{t-1}-\eta(g_t+\beta b_t).
\end{aligned}
$$

這對應 PyTorch 2.16 SGD 在啟用 Nesterov、**衰減動量係數 dampening 為零、不含權重衰減**並執行最小化時的文件形式。其儲存參數對應 $y_t$，動量緩衝區則對應 $b_t=v_t$。[^implementation] 梯度在當前儲存的 $y_{t-1}$ 計算，因此不必為另一個前瞻梯度增加一次前向計算。

將第一組遞迴式代入 $y_t=\theta_t-\eta\beta v_t$，即可核對變數轉換：

$$
y_t=y_{t-1}
-\eta\left[(1+\beta)g_t+\beta^2v_{t-1}\right]
=y_{t-1}-\eta(g_t+\beta v_t).
$$

因此，經座標轉換後，兩種形式的梯度查詢點相符。若直接比較 $\theta_t$ 與框架儲存的 $y_t$，比較的會是不同的點。

### 二次損失的兩步示例

使用**人工構造的損失** $L(z)=z^2/2$，取 $\eta=0.1$、$\beta=0.9$、$\theta_0=y_0=1$，初始狀態為零：

| 步驟 $t$ | 累積量 $v_t=b_t$ | 基準點 $\theta_t$ | 前瞻／儲存點 $y_t$ |
|---|---|---|---|
| 0 | 0 | 1 | 1 |
| 1 | 1 | 0.9 | 0.81 |
| 2 | 1.71 | 0.729 | 0.5751 |

第一種形式在 $0.9-0.1\cdot0.9\cdot1=0.81$ 計算第二次梯度，恰好就是第二種形式儲存的點。因此，第一步儲存值 0.81 與基準點數值 0.9 並不矛盾。這些是算術示例，不是實測網路軌跡。

### 重新排列的適用範圍

此推導假設 $\eta$ 與 $\beta$ 固定、初始狀態對齊，並使用相同的損失梯度。學習率排程、變動動量、dampening 或正則化都需要另外比較遞迴式；不應原封不動套用固定係數的座標映射。座標等價本身不是收斂定理。

[^lookahead]: 參考文獻中的 Sutskever 等人（2013）第 2 節、公式（3）至（4）。
[^implementation]: 參考文獻中的 PyTorch 2.16《SGD》算法框與動量慣例說明；核對日期為 2026-12-29。

![Nesterov 動量動畫：先預測動量前瞻點，在該點計算梯度，再從原始參數位置執行修正更新。](../../../assets/concept-animations/nesterov-lookahead-motion.svg)

*原創四階段教學動畫，CC BY-SA 4.0。* 橘色虛線表示僅由動量預測的前瞻位移；青綠色箭頭示意前瞻點的負梯度修正，最後藍色箭頭則從**原始參數位置**出發，而非從前瞻點更新。位置與箭頭長度皆為教學示意，並非實際最佳化軌跡。MkDocs 網站支援播放／暫停與減少動態效果的靜態回退；GitHub 可[檢視靜態總覽圖](../../../assets/concept-animations/nesterov-lookahead-still.svg)。

## 關鍵方法

### 加速梯度法（Nesterov，1983；見 Nesterov，2004）

- **問題：** 光滑凸問題上的梯度下降，最壞情況速率為 \(O(1/T)\)，而重球法等動量方法一般不會改善這個速率。
- **核心想法：** 在只靠動量會到達的前瞻點計算梯度，使步伐在執行前就已修正。
- **公式或演算法：** 上述更新式，\(\eta\) 為步長，\(\beta\) 為動量係數；理論成立時，兩者必須依光滑性與凸性常數選擇。
- **結果：** Nesterov（2004）與 Bubeck（2014）指出，對於光滑凸函數，此方法的最壞情況收斂速率優於普通梯度下降。本頁依循他們的呈現方式，數值常數此處不重複。
- **限制：** 理論保證針對光滑凸問題，而深度網路兩者皆非，因此實務上的好處是經驗性的，且取決於調校。

## 關聯

- [重球動量](heavy-ball.md)是此變體所修正的方法。
- 上層的 [SGD 與動量](index.md)頁比較普通 SGD 與動量在實務中的表現。
- [Adam](../adaptive/adam.md) 使用同類的動量項，但沒有前瞻。

## 開放問題

- 對於雜訊很大的隨機梯度，前瞻修正是否重要？
- 在什麼條件下，Nesterov 動量對深度網路會優於重球法？

## 參考文獻

### 開創性論文

- Sutskever, I., Martens, J., Dahl, G. & Hinton, G. (2013). On the importance of initialization and momentum in deep learning. ICML. https://proceedings.mlr.press/v28/sutskever13.html — 顯示在仔細初始化下，Nesterov 式動量可以訓練深層與循環網路。
- Polyak, B. T. (1964). Some methods of speeding up the convergence of iteration methods. *USSR Computational Mathematics and Mathematical Physics*. doi:[10.1016/0041-5553(64)90137-5](https://doi.org/10.1016/0041-5553(64)90137-5) — Nesterov 變體所修改的重球法。

### 綜述與教科書

- Goodfellow, I., Bengio, Y. & Courville, A. (2016). *Deep Learning*，第 8 章。MIT Press。https://www.deeplearningbook.org/ — 動量與 Nesterov 動量在訓練中的教科書說明，可線上免費閱讀。
- Bubeck, S. (2014). Convex Optimization: Algorithms and Complexity. https://arxiv.org/abs/1405.4980 — 呈現加速梯度下降及其複雜度分析的專著。
- Bottou, L., Curtis, F. E. & Nocedal, J. (2018). Optimization Methods for Large-Scale Machine Learning. *SIAM Review*. https://arxiv.org/abs/1606.04838 — 動量變體及其在隨機訓練中行為的綜述。
- Nesterov, Y. (2004). *Introductory Lectures on Convex Optimization: A Basic Course*. Springer. doi:[10.1007/978-1-4419-8853-9](https://doi.org/10.1007/978-1-4419-8853-9) — 加速梯度法及其在光滑凸函數上最壞情況速率的教科書式說明。

### 官方文件

- PyTorch。《SGD》，2.16 版文件。https://docs.pytorch.org/docs/2.16/generated/torch.optim.SGD.html — 說明 Nesterov 緩衝區更新、第一步初始化，以及比較採用的梯度緩衝區慣例。
