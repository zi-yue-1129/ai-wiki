---
translation_reviewed: 2026-12-23
---

# AdaGrad

AdaGrad 把每個參數的步長，依其過去所有平方梯度之和的平方根來縮放。累積平方梯度較大的座標會得到較小的縮放增益；實際更新量還取決於目前梯度。Duchi、Hazan 與 Singer（2011）為線上學習與隨機最佳化提出此方法。上層概述見[自適應方法](index.md)。

## 概述

AdaGrad 是最早被廣泛使用的逐座標自適應方法。後來的變體 RMSProp 與 Adam 把累加的總和換成指數移動平均，從而修正了它的主要弱點。

## 問題

若只用一個全域學習率，很少出現的特徵會得到極小的更新，而頻繁出現的特徵則得到很大的更新。在稀疏問題中，例如使用詞袋特徵的文字，學習率必須同時適合兩種座標。

## 核心想法

為每個座標 \(i\) 保存其平方梯度的累加和。該座標的步長除以此總和的平方根。累加器控制縮放增益，再乘上目前梯度形成實際更新量。

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="概念動畫；聚焦後可水平捲動">
<img data-source-asset-urls src="../../../assets/concept-animations/adagrad-coordinate-gain-still.svg" data-motion-src="../../../assets/concept-animations/adagrad-coordinate-gain-motion.svg" data-still-src="../../../assets/concept-animations/adagrad-coordinate-gain-still.svg" alt="AdaGrad 六次觀測中頻繁與稀疏座標的梯度、累積平方梯度及縮放增益隨時間逐步出現的教學動畫" style="width:640px;min-width:640px;max-width:none;height:auto">
</div>

*原創連續動態教學圖（CC BY-SA 4.0）。* 橘色圓點表示六次**人工設定**的梯度觀測：頻繁更新的座標為 `g = (1, 1, 1, 1, 1, 1)`，稀疏座標為 `g = (1, 0, 0, 0, 1, 0)`。長條代表累積平方梯度 `G_t = Σ g_s²`，折線則代表每一步觀測後的 `1 / √G_t` 縮放增益。前者的增益持續下降，後者直到下一次非零梯度才下降。**縮放增益並不等於實際參數更新量：梯度為零時，更新量仍然是零。** 範例為了呈現趨勢，設定 `η = 1` 並在圖中省略 `ε`，不是模型實測訓練軌跡。可使用 MkDocs 的 Play/Pause 控制，或查看 [GitHub 可閱讀的靜態比較圖](../../../assets/concept-animations/adagrad-coordinate-gain-still.svg)。根據 [Duchi 等人（2011）](https://jmlr.org/papers/v12/duchi11a.html) 的更新規則。


### 互動運算實驗

<div data-adaptive-lab="adagrad" data-lang="zh"></div>

此實驗提供**播放／暫停、上一步／下一步、進度滑桿及 0.5×／1×／2× 播放速度**，均可透過鍵盤操作。偏好減少動態效果時不會自動播放。所有數值均為**人工示意，並非模型實測**；GitHub 直接顯示靜態 SVG，MkDocs 額外呈現可操作的逐步運算。[觀看連續 SVG 動畫](../../../assets/concept-animations/adagrad-coordinate-gain-motion.svg)。

## 演算法

令 \(g_t\) 為第 \(t\) 步的梯度，\(G_{t} = \sum_{s \le t} g_s \odot g_s\) 為累積的平方梯度，其中 \(\odot\) 為逐元素乘積。更新式為

$$
\theta_{t+1}=\theta_t-\eta\frac{g_t}{\sqrt{G_t}+\epsilon}.
$$

其中除法逐元素進行，\(\eta\) 為基礎學習率，\(\epsilon\) 為維持數值穩定的小常數。



### 座標增益不等於更新量大小

對上述不受約束的對角更新規則，取 $G_0=0$、固定 $\eta>0$、$\epsilon>0$，且不加權重衰減。對單一座標，定義增益 $a_t$ 與實際變化 $\Delta\theta_t$：

$$
\begin{aligned}
G_t&=G_{t-1}+g_t^2,\\
a_t&=\frac{\eta}{\sqrt{G_t}+\epsilon},\\
\Delta\theta_t&=-a_tg_t.
\end{aligned}
$$

累加器不會減少，因此增益不會增加。實際變化還取決於目前梯度，不一定每一步都縮小。[^gain] 零梯度使 $G_t$ 不變，且更新量為零。使用正的 epsilon 時，即使尚未出現非零梯度也成立；若此時省略 epsilon，則會得到未定義的 $0/0$。

在一個**教學序列**中，取 $g_t=(1,0,3)$、$\eta=1$。僅在此表令 $\epsilon=0$，且第一個梯度非零：

| 步驟 | 累加器 $G_t$ | 增益 $a_t$ | 實際變化 |
|---|---|---|---|
| 1 | $1$ | $1$ | $-1$ |
| 2 | $1$ | $1$ | $0$ |
| 3 | $10$ | $1/\sqrt{10}$ | $-3/\sqrt{10}$ |

第三步的增益降低，但更新量大小從零增加至約 $0.9487$。這些是人工構造的計算，不是實測訓練軌跡。

### 此基本規則的上界

由於 $G_t$ 包含目前的平方梯度，因此 $\sqrt{G_t}\geq |g_t|$。所以

$$
|\Delta\theta_t|
=\frac{\eta|g_t|}{\sqrt{G_t}+\epsilon}
\leq\eta.
$$

這是在所述規則下的逐座標上界，不是收斂保證，也不是向量總範數的上界。累加器不遞減，也不代表它一定無界增長：最後一個非零梯度之後，累加器與增益都會保持不變。增益持續變小的問題，出現在平方梯度持續累積時。[^gain]

[^gain]: 參考文獻中的 Duchi、Hazan 與 Singer（2011）在[原始論文](https://jmlr.org/papers/volume12/duchi11a/duchi11a.pdf)中提出對角自適應縮放。Zeiler（2012）第 2.2 節討論 AdaGrad 持續累加的分母。此處示例與上界將上述不含正則化的基本更新具體展開。

## 主要結果

Duchi 等人（2011）摘要提出一族次梯度方法，這些方法會動態納入先前迭代中所觀察到之資料幾何的資訊。摘要用「大海撈針」來形容其效果，意即很少出現但有資訊量的特徵不再被頻繁特徵淹沒。摘要未給出數值結果，因此本頁不引用數字。

## 限制

- 累加和從不遞減，因此在固定基礎學習率下，座標增益不會增加。訓練可能在收斂前就停滯，在深度網路中尤其如此，這也是 RMSProp 與 Adam 出現的動機。
- 基礎學習率仍需調校，且最佳值取決於問題。
- 對角規則為每個參數保存一個累加器；另外保存動量的方法則需要更多狀態。

## 關聯

- [自適應方法](index.md)是上層概述，AdaGrad 與 RMSProp、Adam 及後續變體並列於其中。
- [RMSProp](rmsprop.md)把總和換成指數平均，降低舊梯度的權重，而非保留累積總和。
- [Adam](adam.md)把逐座標縮放與動量項及偏差校正結合。
- [Shampoo](../shampoo.md)把逐座標的想法延伸到完整的矩陣預條件子。

## 應用

- 在稀疏特徵上訓練線性模型與嵌入，這正是此方法設計來幫助的場景。
- 早期的深度學習實驗，在指數平均的變體成為標準之前。

## 開放問題

- 累加器能否在不損失稀疏特徵效益的前提下，以有原則的方式重設或衰減？
- AdaGrad 的幾何感知縮放，在深度網路上與 Shampoo 及 SOAP 的矩陣預條件子相比如何？

## 參考文獻

### 開創性論文

- Duchi, J., Hazan, E. & Singer, Y.（2011）。Adaptive Subgradient Methods for Online Learning and Stochastic Optimization。*Journal of Machine Learning Research*，12，2121–2159。https://jmlr.org/papers/v12/duchi11a.html — 提出 AdaGrad，依每個座標累積的平方梯度縮放步長。
- McMahan, H. B. & Streeter, M.（2010）。*Adaptive Bound Optimization for Online Convex Optimization*。arXiv。https://arxiv.org/abs/1002.4908 — 先前針對線上凸最佳化、逐座標自適應步長的分析，與 AdaGrad 屬同一脈絡。
- Zeiler, M. D.（2012）。*ADADELTA: An Adaptive Learning Rate Method*。arXiv。https://arxiv.org/abs/1212.5701 — 以衰減平均取代 AdaGrad 持續增長的總和，且不需手動調校全域學習率。
- Gupta, V., Koren, T. & Singer, Y.（2018）。*Shampoo: Preconditioned Stochastic Tensor Optimization*。arXiv。https://arxiv.org/abs/1802.09568 — 把逐座標的 AdaGrad 想法延伸到完整的矩陣預條件子。
- Kingma, D. P. & Ba, J.（2015）。*Adam: A Method for Stochastic Optimization*。ICLR。https://arxiv.org/abs/1412.6980 — 把逐座標縮放與動量及偏差校正結合。

### 綜述與教科書

- Bottou, L., Curtis, F. E. & Nocedal, J.（2018）。*Optimization Methods for Large-Scale Machine Learning*。SIAM Review。https://arxiv.org/abs/1606.04838 — 自適應隨機方法綜述，以及大規模訓練中的取捨。
