---
translation_reviewed: 2026-12-22
---

# Lion

Lion 是一種由程式搜尋發現的最佳化器，其更新只使用以動量為基礎之量的符號。非零符號分量的大小相同，但權重衰減會使完整參數步長有所不同。[^update] 它只保存一個動量緩衝，Adam 則保存兩個。Chen 等人（2023）提出此方法，報告在影像、語言與擴散任務上取得準確率與運算量的改善。上層概述見[自適應方法](index.md)。

## 概述

Lion 以符號運算取代 Adam 的逐座標縮放。這移除了二階矩狀態，並使非零符號分量的大小一致，因此學習率的設定方式也隨之改變。

## 問題

Adam 的兩個狀態緩衝使最佳化器所需的記憶體加倍。對大型模型而言，這些狀態可能限制批次大小或模型大小，因此只有一個緩衝且品質相當的方法很有吸引力。

## 核心想法

以動量與目前梯度的內插量之符號來計算更新。符號使每個座標都有相同的步長，而動量緩衝則以另一個衰減率單獨更新。

## 演算法

先使用舊動量 $m_{t-1}$ 形成目前更新方向，再以另一個衰減率儲存新動量。令學習率為 $\eta$、解耦權重衰減為 $\lambda$：[^update]

$$
\begin{aligned}
c_t&=\beta_1m_{t-1}+(1-\beta_1)g_t,\\
\theta_{t+1}&=(1-\eta\lambda)\theta_t\\
&\quad-\eta\operatorname{sign}(c_t),\\
m_t&=\beta_2m_{t-1}+(1-\beta_2)g_t.
\end{aligned}
$$

符號運算逐元素進行，且 $\operatorname{sign}(0)=0$。只有**非零的符號更新分量**大小為 $\eta$；完整更新還包含依參數值而定的 $-\eta\lambda\theta_t$。

### 更新方向與儲存動量可能不同號

在動畫第二步中，舊動量為 $0.26$、梯度為 $-1$，示意衰減率為 $\beta_1=0.8$、$\beta_2=0.7$。此時 $c_t=0.008$，但 $m_t=-0.118$。因此，目前符號分量會讓參數減少，即使新儲存的動量為負。若改取 $m_t$ 的符號，就會實作成另一條規則。[^update]

### 區分符號步長與權重衰減

在一個人工構造的三座標示例中，令 $\theta_t=(2,-3,4)$、$c_t=(0.008,-0.5,0)$、$\eta=0.1$、$\lambda=0.2$：

| 座標 | 符號分量 | 完整更新 |
|---|---|---|
| 1 | $-0.1$ | $-0.14$ |
| 2 | $+0.1$ | $+0.16$ |
| 3 | $0$ | $-0.08$ |

新參數為 $(1.86,-2.84,3.92)$。在座標 3，符號為零仍會留下權重衰減的貢獻。衰減使用舊參數值，並在符號運算之外相加。[^update] 這些是教學計算，不是模型量測或建議超參數。

[^update]: 參考文獻中的 Chen 等人（2023）算法 2 與程式 1；[完整論文](https://arxiv.org/pdf/2302.06675)將符號更新、權重衰減與動量更新分開。參考文獻中的作者實作亦依此順序執行。


<img data-source-asset-urls src="../../../assets/concept-animations/lion-sign-momentum-still.svg" data-motion-src="../../../assets/concept-animations/lion-sign-momentum-motion.svg" data-still-src="../../../assets/concept-animations/lion-sign-momentum-still.svg" alt="Lion 五個時間步的梯度、動量內插量與等長符號更新；遊標沿時間序列移動" width="640" height="360" loading="lazy">

*原創教學動畫（CC BY-SA 4.0）。* 此**單一參數座標的人工示例**設定 $g_t=(-1,-1,1,-1,1)$、$m_0=0.8$、$\beta_1=0.8$、$\beta_2=0.7$。藍色長條代表當前梯度，橘色長條代表 $c_t=\beta_1m_{t-1}+(1-\beta_1)g_t$；下方綠色或琥珀色箭頭表示**尚未計入解耦權重衰減**的更新 $\Delta\theta_t=-\eta\operatorname{sign}(c_t)$。即使梯度與動量內插值的大小不同，非零符號更新的長度仍相同。在 $t=1$ 與 $t=2$，當前梯度為負，但動量使 $c_t$ 仍為正。所有數字與軌跡皆為**人工示意，並非模型實測或預設超參數**。MkDocs 可透過支援鍵盤的播放／暫停控制檢視遊標移動；GitHub 可查看[靜態回退圖](../../../assets/concept-animations/lion-sign-momentum-still.svg)。此圖略去權重衰減及參數位置軌跡，詳見 [Chen 等人（2023）](https://arxiv.org/abs/2302.06675)。

混合值長條採用一致的精確比例：每單位 $c_t$ 對應 100 個 SVG 單位，因此第二步的小正值確實呈現為很短的長條。游標依序走訪各步，在第五步停留後重新開始；欄位之間的移動是閱讀指引，不代表中間的最佳化器狀態。

## 主要結果

摘要報告，Lion 把 ViT 在 ImageNet 上的準確率提高最多 2%，並在 JFT 上節省最多 5 倍的預訓練運算量。它報告擴散模型的 FID 改善，並減少最多 2.3 倍的訓練運算量；在語言任務上，其表現與 Adam 相近或更好。摘要指出，由於符號更新的範數較大，Lion 需要比 Adam 更小的學習率。

## 限制

- 符號捨棄了大小資訊，因此梯度尺度差異很大的座標在每一步中被同等對待。
- 學習率與權重衰減需要相對 Adam 重新調校，因為更新的範數不同。
- 結果涵蓋特定任務，摘要並未對所有架構作出主張。

## 關聯

- [自適應方法](index.md)是上層概述，Lion 與 Adam、AdamW 及省記憶體的變體並列於其中。
- [Adam](adam.md)是 Lion 所簡化的雙緩衝方法。
- [AdamW](adamw.md)提供 Lion 也使用的解耦權重衰減。
- [Adafactor](adafactor.md)是另一種省記憶體的方法，它是分解二階矩而非移除它。

## 應用

- 訓練視覺 Transformer 與擴散模型，論文報告有改善。
- 預訓練大型模型，此時最佳化器記憶體是瓶頸。

## 開放問題

- 符號更新為何有效？它能否推廣到所報告任務以外的情境？
- 在 Adam 與 Lion 之間切換時，學習率應如何縮放？

## 參考文獻

### 開創性論文

- Chen, X., Liang, C., Huang, D., Real, E., Wang, K., Liu, Y., Pham, H., Dong, X., Luong, T., Hsieh, C.-J., Lu, Y. & Le, Q. V.（2023）。*Symbolic Discovery of Optimization Algorithms*。arXiv。https://arxiv.org/abs/2302.06675 — 提出 Lion，一種只保存單一動量緩衝的符號式最佳化器。
- Kingma, D. P. & Ba, J.（2015）。*Adam: A Method for Stochastic Optimization*。ICLR。https://arxiv.org/abs/1412.6980 — Lion 所比較的雙緩衝方法。
- Loshchilov, I. & Hutter, F.（2017）。*Decoupled Weight Decay Regularization*。ICLR。https://arxiv.org/abs/1711.05101 — Lion 更新中所用的解耦權重衰減。
- Shazeer, N. & Stern, M.（2018）。*Adafactor: Adaptive Learning Rates with Sublinear Memory Cost*。ICML 2018，PMLR 80，頁 4596–4604。https://proceedings.mlr.press/v80/shazeer18a.html — 另一種省記憶體的自適應方法，用於比較。

### 綜述與教科書

- Bottou, L., Curtis, F. E. & Nocedal, J.（2018）。*Optimization Methods for Large-Scale Machine Learning*。SIAM Review。https://arxiv.org/abs/1606.04838 — 自適應隨機方法及其在大規模訓練中取捨的綜述。

### 官方實作

- Google Research（2023）。*lion_pytorch.py*。https://github.com/google/automl/blob/master/lion/lion_pytorch.py — 作者實作，將參數衰減、舊動量混合值的符號，以及儲存動量更新分開。查閱日期：2026-12-22。
