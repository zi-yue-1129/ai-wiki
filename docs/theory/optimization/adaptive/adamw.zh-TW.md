---
translation_reviewed: 2026-12-26
---

# AdamW

AdamW 是帶有解耦權重衰減的 Adam。它把權重衰減懲罰直接作用在參數上，置於自適應步驟之外，而不是在梯度中加入 L2 項。Loshchilov 與 Hutter（2017，2019 年於 ICLR 發表）指出這個差異對自適應方法很重要，如今 AdamW 常用於訓練 Transformer 模型。家族概述見[自適應方法](index.md)頁，它所修改的方法是 [Adam](adam.md)。

## 概述

在普通 SGD 中，在損失中加入 L2 懲罰 \(\frac{\lambda}{2}\|\theta\|^2\) 再做梯度步，等同於衰減係數為 \(\eta\lambda\) 的權重衰減。Loshchilov 與 Hutter 觀察到，在 Adam 下這個等價性會失效。L2 項會進入 Adam 的兩個動差估計，而解耦衰減會繞過它們。這改變了更新規則，而不只是替損失懲罰改名。[^decoupling]

## 核心概念

- **L2 正則化**：加在損失上的懲罰，其梯度會被最佳化器縮放。
- **權重衰減**：每步對參數的收縮，施加在梯度之外。
- **解耦**：以自己的係數 \(\lambda\) 施加衰減，與自適應分母無關。
- **超參數調校**：論文實驗顯示，最佳學習率與衰減設定之間的耦合減少；這不保證每種係數慣例的收縮量都與學習率無關。[^decoupling]

## 運作方式

令 $g_t$ 為不含 L2 懲罰的任務損失梯度。以下為一般 AdamW（不含 AMSGrad），所有運算皆逐元素進行。偏差校正動差 $\hat m_t$ 與 $\hat v_t$ 的定義同 [Adam](adam.md)：[^implementation]

$$
m_t=\beta_1m_{t-1}+(1-\beta_1)g_t,\qquad
v_t=\beta_2v_{t-1}+(1-\beta_2)g_t^2,
$$

$$
\theta_t=(1-\eta_t\lambda)\theta_{t-1}
-\eta_t\frac{\hat m_t}{\sqrt{\hat v_t}+\epsilon}.
$$

收縮使用舊參數 $\theta_{t-1}$；自適應方向則使用任務梯度的動差。帶耦合 L2 正則化的 Adam 會在**兩個動差遞迴式**中，把 $g_t$ 換成 $q_t=g_t+\lambda_{\mathrm{L2}}\theta_{t-1}$，並省略獨立收縮。因此 L2 同時改變分子的歷史與分母，而不只是縮放一個獨立的懲罰項。[^decoupling]

### 第一步示例

取**人工構造的數值** $\theta_0=(1,10)$、$g_1=(0,0)$、$m_0=v_0=0$、$\eta_1=0.1$、$\beta_1=0.9$、$\beta_2=0.999$、$\epsilon=10^{-8}$。僅為比較兩種運算，令 $\lambda=\lambda_{\mathrm{L2}}=0.1$：

| 量 | AdamW | 帶耦合 L2 的 Adam |
|---|---|---|
| 動差的輸入 | $(0,0)$ | $(0.1,1)$ |
| 偏差校正一階動差 | $(0,0)$ | $(0.1,1)$ |
| 偏差校正二階動差 | $(0,0)$ | $(0.01,1)$ |
| 新參數 | $(0.99,9.9)$ | 約為 $(0.9,9.9)$ |

AdamW 從兩個座標移除相同**比例**（1%）；耦合 Adam 的第一個自適應步則各移除約 0.1。這些是算術示例，不是訓練結果或建議設定。若先前仍有動量，當前任務梯度為零不代表自適應步為零；此例明確從零狀態開始。

### 核對係數慣例

此處 $\eta_t$ 同時乘上兩項，符合 PyTorch 文件的慣例：僅考慮衰減時，乘數為 $1-\eta_t\lambda$。解耦讓衰減不進入動差，**不代表**此乘數與學習率無關。[^implementation] 原論文算法 2 則以排程乘數乘上基礎學習率來縮放自適應項，並以排程乘數乘上另一個衰減係數來收縮。跨慣例沿用係數數值前，應先比對完整更新式。[^decoupling] 累積衰減與訓練長度的影響見 [AdamW 權重衰減縮放](../weight-norm-dynamics/adamw-weight-decay-scaling.md)。

[^decoupling]: 參考文獻中的 Loshchilov 與 Hutter（2019）第 2 節及算法 2。
[^implementation]: 參考文獻中的 PyTorch《AdamW》算法框；核對日期為 2026-12-26。

![四階段比較帶 L2 正則化的 Adam 與 AdamW：權重衰減進入自適應動差，或繞過動差直接作用於參數](../../../assets/concept-animations/adamw-decoupled-paths-motion.svg)

*原創教學動畫（CC BY-SA 4.0）。* 上方橘色路徑表示**帶 L2 正則化的 Adam**：正則化梯度先與任務梯度相加，再進入自適應動差。下方青色路徑表示 **AdamW**：自適應梯度步驟與直接的參數收縮分開計算，最後才共同作用於參數。四個階段是運算依賴關係的**教學示意，不是實測梯度、係數或訓練軌跡**。MkDocs 可使用支援鍵盤操作的播放／暫停按鈕；GitHub 可查看[靜態比較圖](../../../assets/concept-animations/adamw-decoupled-paths-still.svg)。圖中省略偏差校正與動差遞迴細節，詳見 [AdamW 原始論文](https://arxiv.org/abs/1711.05101)。

## 關鍵方法

### Decoupled Weight Decay Regularization（Loshchilov & Hutter，2017/2019）

- **問題：** 對自適應方法而言，在損失中加入 L2 懲罰並不等同於權重衰減。懲罰項會進入兩個自適應動差估計，而不是直接收縮參數。[^decoupling]
- **核心想法：** 把權重衰減直接作用在參數上，置於自適應步驟之外，使衰減係數與梯度縮放脫鉤。
- **公式或演算法：** 上述更新式，其中 $\lambda$ 為所述實作慣例下的衰減係數。
- **結果：** 摘要指出，脫鉤後的衰減能大幅改善 Adam 的泛化能力，使其在影像分類上能與帶動量的 SGD 競爭。摘要中未給出具體數字。
- **限制：** 論文的證據主要來自影像分類，在其他任務上的優勢仍取決於調校。AdamW 廣泛用於 Transformer 模型，其相對於帶 L2 正則化的 Adam 的增益，取決於設定。

## 關聯

- [Adam](adam.md) 是此方法所修改的最佳化器。
- [損失函數與最佳化](../../paradigms/supervised/loss-functions-and-optimization/index.md)把權重衰減解釋為損失上的懲罰。
- [SGD 與動量](../sgd-and-momentum/index.md)是 L2 與權重衰減相同的情境。

## 應用

- Transformer 語言模型與視覺 Transformer 的預訓練與微調。
- 許多開源訓練流程中的預設最佳化器設定。

## 開放問題

- AdamW 優於帶 L2 的 Adam 的好處，在影像與語言模型之外還能保持多少？
- 是否有依學習率自動設定衰減係數的規則？

## 參考文獻

### 開創性論文

- Loshchilov, I. & Hutter, F. (2019). Decoupled Weight Decay Regularization. ICLR. https://arxiv.org/abs/1711.05101 — 指出在自適應方法下，L2 正則化與權重衰減不同，並提出 AdamW。
- Kingma, D. P. & Ba, J. (2015). Adam: A Method for Stochastic Optimization. ICLR. https://arxiv.org/abs/1412.6980 — AdamW 所修改的基礎最佳化器。
- Wilson, A. C., Roelofs, R., Stern, M., Srebro, N. & Recht, B. (2017). The Marginal Value of Adaptive Gradient Methods in Machine Learning. NeurIPS. https://proceedings.neurips.cc/paper_files/paper/2017/hash/81b3833e2504647f9d794f7d7b9bf341-Abstract.html — 顯示自適應方法可能找到泛化劣於 SGD 的解，正是解耦衰減所要處理的差距。

### 綜述與教科書

- Bottou, L., Curtis, F. E. & Nocedal, J. (2018). Optimization Methods for Large-Scale Machine Learning. *SIAM Review*. https://arxiv.org/abs/1606.04838 — 隨機梯度方法綜述，包含自適應變體及其取捨。
- Goodfellow, I., Bengio, Y. & Courville, A. (2016). *Deep Learning*，第 7 章正則化。MIT Press。https://www.deeplearningbook.org/ — 將權重衰減作為正則化項的教科書說明，可線上免費閱讀。

### 官方文件

- PyTorch。《AdamW》，2.16 版文件。https://docs.pytorch.org/docs/2.16/generated/torch.optim.AdamW.html — 說明動差更新，以及示例採用的學習率縮放權重衰減慣例。
