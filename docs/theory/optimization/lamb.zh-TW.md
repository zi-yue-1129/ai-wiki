---
translation_reviewed: 2026-12-27
---

# LAMB

LAMB（用於批次訓練的逐層自適應動量）把 LARS 的逐層信任比套用到類似 Adam 的更新上。You 等人（2019 年預印本；ICLR 2020）以它用極大批次訓練 BERT，把訓練時間從三天縮短到 76 分鐘（在 TPU Pod 上）。上層概述見[梯度裁剪與正規化更新](gradient-clipping-and-normalisation.md)，它所延伸的逐座標方法是 [Adam](adaptive/adam.md)。

## 概述

LARS 以信任比縮放每一層的步長，但它只適用於 SGD 類的更新。Transformer 通常以 Adam 訓練，而 Adam 的逐座標正規化對它們很重要。LAMB 保留 Adam 的更新（包含經偏差校正的一階與二階矩），然後以信任比縮放整層的更新量。其結果是一個自適應的最佳化器，每一層更新的大小與該層的權重範數（經 \(\phi\) 裁剪）成正比。

## 問題

摘要把目標陳述為：在大批次下訓練而不損失效能。對 BERT 而言，作者希望使用足夠大的批次，以大幅縮短訓練時間，並想知道基於 Adam 的方法能否在不損失準確率的情況下做到這一點。

## 核心想法

為每一層計算 Adam 方向，加入衰減貢獻後，再套用依合併方向計算的信任比。[^trust]不裁剪權重範數時，非零的逐層更新幅度才會像 LARS 一樣與該層的權重範數成正比；Adam 項仍採用逐座標正規化。

## 演算法

對單一層，令 $x_t$ 為權重，$r_t=\hat m_t/(\sqrt{\hat v_t}+\epsilon)$ 為逐元素、經偏差校正的 Adam 方向，不含衰減。先與權重衰減合併，**再**計算該層的歐幾里得範數：[^trust]

$$
u_t=r_t+\lambda x_t,\qquad
\rho_t=\frac{\phi(\|x_t\|_2)}{\|u_t\|_2},\qquad
\Delta x_t=-\eta_t\rho_t u_t.
$$

其中 $x_{t+1}=x_t+\Delta x_t$。可選擇 $\phi(z)=\min\{\max\{z,\gamma_l\},\gamma_u\}$，或使用不裁剪的恆等函數 $\phi(z)=z$。衰減不進入 Adam 動差估計，但同一個信任比會**同時**縮放 $r_t$ 與 $\lambda x_t$。[^trust]

### 範數保留什麼、不保留什麼

當 $\eta_t>0$、$\phi(\|x_t\|_2)>0$ 且 $u_t\ne0$ 時，取範數可得

$$
\|\Delta x_t\|_2=\eta_t\phi(\|x_t\|_2).
$$

因此，使用恆等 $\phi$ 且該層權重非零時，相對變化 $\|\Delta x_t\|_2/\|x_t\|_2$ 等於 $\eta_t$。裁剪權重範數會改變這個關係；這不是裁剪原始梯度範數。

縮放後的方向 $\rho_t u_t$ 與 $u_t$ 同向，實際的參數變化 $\Delta x_t=-\eta_t\rho_t u_t$ 則與 $u_t$ 反向。當 $\lambda=0$ 時，縮放後的方向與 Adam 方向 $r_t$ 同向；加入 $\lambda x_t$ 則可能使它轉向。因此，衰減貢獻通常也不是 [AdamW](adaptive/adamw.md) 的固定收縮 $-\eta_t\lambda x_t$。

### 衰減改變方向的示例

使用**人工構造的數值** $x_t=(3,4)$、$r_t=(0,2)$、$\eta_t=0.1$、$\phi(z)=z$：

| 衰減係數 | 合併方向 $u_t$ | 信任比 $\rho_t$ | 更新範數 |
|---|---|---|---|
| $\lambda=0$ | $(0,2)$ | $2.5$ | $0.5$ |
| $\lambda=0.5$ | $(1.5,4)$ | $10/\sqrt{73}$ | $0.5$ |

第二個參數變化為 $(-1.5/\sqrt{73},-4/\sqrt{73})\approx(-0.1756,-0.4682)$。其範數仍為 0.5，但方向與第一個變化 $(0,-0.5)$ 不同。若改用權重範數上限 $\gamma_u=4$、下限 $\gamma_l=0$，兩者的更新範數都變成 0.4。這些是算術示例，不是 BERT 量測或建議超參數。

### 零分母邊界

上述比值要求 $\|u_t\|_2>0$。即使 $r_t$ 非零，也可能抵消衰減：當 $r_t=-\lambda x_t$ 時，$u_t=0$。Adam 逐元素分母中的 $\epsilon$ 不會穩定化這個獨立的層範數。數值實作需要明確的零範數處理政策；上述範數等式不代表任何通用的替代規則。

[^trust]: 參考文獻中的 You 等人（2020）第 3.2 節及算法 2；[完整論文](https://arxiv.org/pdf/1904.00962)在加入衰減後，對合併方向做正規化。

## 動態演示

<img data-source-asset-urls src="../../assets/concept-animations/lamb-adam-layer-trust-still.svg" data-motion-src="../../assets/concept-animations/lamb-adam-layer-trust-motion.svg" data-still-src="../../assets/concept-animations/lamb-adam-layer-trust-still.svg" alt="LAMB 動畫：逐步顯示兩層 Adam 更新方向、信任比，以及縮放後的更新向量。" width="640" height="360" loading="lazy">

藍色 Adam 方向與綠色正向更新向量 $s=0.1\rho r$ **使用相同尺度**，綠箭長度分別是藍箭的 0.2 與 0.5 倍；實際參數變化是 $\Delta w=-s$，方向與箭頭相反。箭頭尖端隨線段一起伸長，這是固定示例向量的逐步揭示，不是連續的最佳化步驟。

*原創教學動畫，CC BY-SA 4.0。* 假設兩層經 Adam 預調整後的方向範數都為 1，但權重範數分別為 2 與 5。設定 \(\lambda=0\)、\(\phi(z)=z\)（不裁剪）及學習率 \(0.1\)，則逐層信任比分別為 2 與 5，更新範數為 \(0.2\) 與 \(0.5\)。藍色箭頭代表原本的 Adam 方向，青綠色箭頭代表縮放後的更新。**逐層縮放保留 Adam 的更新方向，改變的是整層更新幅度。** 圖中向量及數字是人工示意，並非 BERT 訓練實測；實際 LAMB 仍需計算一、二階動量，亦可能包含權重衰減及裁剪。可使用 MkDocs 播放／暫停控制；GitHub 提供[靜態回退預覽](../../assets/concept-animations/lamb-adam-layer-trust-still.svg)。


## 結果

- 摘要報告以 32,868 的極大批次訓練，且「沒有任何效能退步」。
- 摘要報告 BERT 的訓練時間可以「從三天縮短到只需 76 分鐘」，較短的時間來自把批次大小提高到 TPUv3 Pod 的記憶體上限。
- 摘要提及 BERT 與 ResNet-50 的訓練，並述及 LAMB 與 LARS 的收斂分析。

## 限制

- 所報告的加速依賴大型硬體，並非在單一機器上對演算法做的同條件比較。
- 裁剪函數 \(\phi\) 含有上下界 \(\gamma_l\) 與 \(\gamma_u\)，它們是另外需要選擇的設定。
- 收斂分析是一般性的結果，無法取代對目標模型的實證檢驗。

## 關聯

- [LARS](lars.md)是基於 SGD 的方法，LAMB 採用了它的信任比。
- [Adam](adaptive/adam.md)提供 LAMB 所縮放的更新。
- [AdamW](adaptive/adamw.md)讓衰減不進入動差；LAMB 則另行縮放合併後的自適應與衰減方向。
- [漸進式預熱與線性縮放](gradual-warm-up.md)是大批次預訓練中與它一起使用的排程做法。
- [大批次與分散式訓練](large-batch-and-distributed.md)是此方法在實務中使用的場景。

## 開放問題

- 信任比在不同大小的 Transformer 上是否都有幫助，還是只在所研究的批次大小下有效？
- 在兩者都調校良好的情況下，LAMB 與沒有逐層縮放的自適應方法相比如何？

## 參考文獻

### 開創性論文

- You, Y., et al. (2020; preprint 2019). *Large Batch Optimization for Deep Learning: Training BERT in 76 Minutes*. ICLR. https://arxiv.org/abs/1904.00962 — 提出 LAMB，一種基於 Adam 的逐層最佳化器，用於極大批次的 BERT 預訓練。
- You, Y., Gitman, I. & Ginsburg, B. (2017). *Large Batch Training of Convolutional Networks*. arXiv. https://arxiv.org/abs/1708.03888 — LAMB 延伸到 Adam 的 SGD 版信任比想法。
- Kingma, D. P. & Ba, J. (2015). *Adam: A Method for Stochastic Optimization*. ICLR. https://arxiv.org/abs/1412.6980 — LAMB 逐層縮放的逐座標更新。
- Loshchilov, I. & Hutter, F. (2017). *Decoupled Weight Decay Regularization*. arXiv:1711.05101（ICLR 2019）. https://arxiv.org/abs/1711.05101 — 解耦的權重衰減，與信任比一同用於自適應更新。

### 綜述與教科書

- Bottou, L., Curtis, F. E. & Nocedal, J. (2018). *Optimization Methods for Large-Scale Machine Learning*. SIAM Review. https://arxiv.org/abs/1606.04838 — 大規模訓練中自適應隨機方法及其取捨的綜述。
