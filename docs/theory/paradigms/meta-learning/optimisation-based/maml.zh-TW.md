---
translation_reviewed: 2026-10-29
related:
  - theory/paradigms/meta-learning/optimisation-based
  - theory/paradigms/transfer/fine-tuning-and-adaptation
  - theory/paradigms/continual/regularisation-based
---

# MAML：模型無關元學習

MAML 學習網路參數的初始化，使模型在新任務上只需少數幾次梯度步驟，就能取得良好表現。它在許多小型任務上訓練，其目標函數評估的是適應之後的參數，而非適應之前的參數。它是[基於最佳化的元學習](index.md)家族的代表方法。

## 概述

Finn、Abbeel 與 Levine（2017）在 ICML 2017（PMLR 70）發表 MAML。此方法不依賴特定架構：只要是以梯度下降訓練且損失可微分的模型都能使用。論文將它應用於 Omniglot 與 miniImageNet 上的少樣本分類、正弦函數回歸，以及強化學習。與一般訓練的差異在於，外層更新會對內層適應步驟求導，因此學到的起點是依據它適應的效果來選擇的。

## 核心概念

- **任務** \(\mathcal T_i\)：從任務分布 \(p(\mathcal T)\) 抽出的一個小型學習問題。每個任務有少量用於適應的範例，以及用來衡量結果的其他範例。
- **內層更新**：在單一任務上，從共享參數 \(\theta\) 出發，以步長 \(\alpha\) 做一次或多次梯度步驟。
- **元目標**：對抽樣的各任務，適應之後損失的總和。
- **元梯度**：元目標對 \(\theta\) 的梯度。它會穿過內層更新，因此包含二階導數。論文把它描述為「梯度的梯度」。
- **一階 MAML（FOMAML）**：一種近似，捨棄二階導數項，並使用適應後參數處的梯度。

## 運作方式

對任務 \(\mathcal T_i\)，一次內層步驟得到適應後的參數

\[
\theta_i' = \theta - \alpha\,\nabla_\theta \mathcal L_{\mathcal T_i}(f_\theta)
\]

元目標是各任務上適應後參數的損失總和，

\[
\min_\theta \sum_{\mathcal T_i \sim p(\mathcal T)} \mathcal L_{\mathcal T_i}\big(f_{\theta_i'}\big)
\]

共享參數則以元步長 \(\beta\) 更新：

\[
\theta \leftarrow \theta - \beta\,\nabla_\theta \sum_{\mathcal T_i \sim p(\mathcal T)} \mathcal L_{\mathcal T_i}\big(f_{\theta_i'}\big)
\]

論文的演算法 1 重複這些步驟：抽樣一批任務；對每個任務，用少量範例計算梯度並得到適應後的參數 \(\theta_i'\)；最後以加總的元梯度更新 \(\theta\)。論文實驗中的內層步長包括：miniImageNet 使用 \(\alpha = 0.01\)、訓練時 5 步內層更新；5-way Omniglot 使用 \(\alpha = 0.4\)、訓練時 1 步內層更新。論文並未為每個實驗說明元步長 \(\beta\)。它在不同領域也使用不同的最佳化器：正弦回歸使用 Adam，強化學習使用 TRPO。

### 動態示範：任務內適應與外層元梯度

![MAML 動畫：共享初始化分別使用兩個任務的支援資料進行適應，接著由查詢資料的損失將元梯度回傳至共享參數。](../../../../assets/concept-animations/maml-inner-outer-loop-motion.svg)

[GitHub 可直接閱讀的靜態四階段概覽](../../../../assets/concept-animations/maml-inner-outer-loop-still.svg)

動畫依序呈現**抽樣任務 → 內層適應 → 查詢資料評估 → 外層元梯度**。兩個任務都從同一組初始化參數出發，但分別使用各自的**支援集（support set）**計算適應步驟。外層目標則使用**不同的查詢集（query set）**，在適應後評估損失；完整 MAML 的元梯度會對共享初始化求導，並穿過內層更新。紫色曲線僅概括此依賴關係，並非完整計算圖。任務配置、幾何與箭頭均為**教學示意，非實驗軌跡或實測梯度**。

在 MkDocs 網站可透過**播放／暫停**控制八秒循環；GitHub Markdown 也可開啟靜態概覽。此原創圖以 **CC BY-SA 4.0** 授權，流程依據下方已列出的 Finn、Abbeel 與 Levine（2017）論文。

### 為什麼內層雅可比矩陣很重要

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學圖">
  <img data-source-asset-urls src="../../../../assets/concept-animations/maml-chain-rule-sign-still.svg" data-motion-src="../../../../assets/concept-animations/maml-chain-rule-sign-motion.svg" data-still-src="../../../../assets/concept-animations/maml-chain-rule-sign-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="純量內層更新將參數由 0 移至 -3；查詢梯度 +1 乘上內層雅可比因子 -0.5，得到完整元梯度 -0.5。外層步長為 1 時，完整 MAML 更新至 +0.5，一階 MAML 更新至 -1。">
</div>

對一次內層更新，令 $L_S$ 為支持集損失、$L_Q$ 為查詢集損失。依鏈鎖律，

$
\nabla_\theta L_Q(\theta')=(I-\alpha H_S(\theta))^\top\nabla_{\theta'}L_Q(\theta'),\qquad H_S=\nabla_\theta^2 L_S.
$

完整 MAML 保留此雅可比因子，一階 MAML 則以單位矩陣近似（Finn 等人，2017；Nichol 等人，2018）。在純量教學算例中，令 $L_S(\theta)=(\theta+2)^2$、$L_Q(u)=(u+4)^2/2$、$\theta=0$、$\alpha=0.75$。支持梯度為 4，適應後參數為 $\theta'=-3$。查詢梯度為 +1，內層雅可比因子為 $1-0.75(2)=-0.5$，因此完整元梯度為 -0.5，一階近似卻是 +1。若外層示意步長 $\beta=1$，兩者更新後的共享參數分別為 +0.5 與 -1。下方箭頭表示外層更新，而非內層軌跡。此處刻意選擇能造成符號反轉的曲率與步長，並不表示一階 MAML 通常會失敗。

*原創教學動畫，CC BY-SA 4.0。網站上可使用播放／暫停（聚焦按鈕後按 Enter 或空白鍵）。數值為人工算例，非模型實測梯度。[GitHub 可直接閱讀的靜態圖](../../../../assets/concept-animations/maml-chain-rule-sign-still.svg)。*

### 適應前後的最佳初始化可能不同

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學圖">
  <img data-source-asset-urls src="../../../../assets/concept-animations/maml-post-adaptation-objective-still.svg" data-motion-src="../../../../assets/concept-animations/maml-post-adaptation-objective-motion.svg" data-still-src="../../../../assets/concept-animations/maml-post-adaptation-objective-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="兩條二次損失曲線以相同初始參數為橫軸，適應前最低點為 +1，適應後最低點為 -1。橘色標記同步掃描相同初始化。">
</div>

考慮兩個等權任務，其示意支持集與查詢集損失函數具有相同二次形式：$L_A(\theta)=(\theta+2)^2/2$、$L_B(\theta)=3(\theta-2)^2/2$。這項理想化假設並不要求將支持樣本重複用作查詢樣本。適應前兩項損失總和在 $\theta=1$ 時最小。以步長 $\alpha=0.25$ 執行一次內層更新後，各任務相對於其最佳點的殘差乘上 $1-\alpha h_i$（曲率為 1 與 3 時分別為 0.75 與 0.25）。適應後的目標函數為

$
L_{\mathrm{meta}}(\theta)=\tfrac12[0.5625(\theta+2)^2+0.1875(\theta-2)^2].
$

其最低點在 $\theta=-1$。初始化為 +1 與 -1 時，適應後的損失總和分別為 2.625 與 1.125。橘色標記同步掃描相同初始化，而非模擬梯度下降軌跡；兩圖縱軸刻度不同，應依數值標籤比較。此算例解釋為何 MAML 最小化的是適應後的損失，因而可能選擇不同於最小化原任務損失的初始化（Finn 等人，2017）。

*原創教學動畫，CC BY-SA 4.0。網站上可使用播放／暫停（聚焦按鈕後按 Enter 或空白鍵）。此為人工設計的二次損失，非基準測試結果。[GitHub 可直接閱讀的靜態圖](../../../../assets/concept-animations/maml-post-adaptation-objective-still.svg)。*

### 多步內層更新：反向模式的雅可比矩陣順序

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學圖">
  <img data-source-asset-urls src="../../../../assets/concept-animations/maml-jacobian-order-still.svg" data-motion-src="../../../../assets/concept-animations/maml-jacobian-order-motion.svg" data-still-src="../../../../assets/concept-animations/maml-jacobian-order-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="查詢梯度 (2, 0) 先通過第二步內層雅可比矩陣的轉置，得到 (1, 1)，再通過第一步得到 (0.5, 1)；若顛倒順序則得到 (0.5, 0.5)。">
</div>


令 $\theta_0$ 為初始參數，$\theta_{k+1}=\theta_k-\alpha\nabla L_{S_k}(\theta_k)$，且 $J_k=I-\alpha H_{S_k}(\theta_k)$。經過兩步內層更新後，令查詢梯度為 $g_2=\nabla_{\theta_2}L_Q$，反向模式微分計算

$
g_0=J_0^\top J_1^\top g_2.
$

在二維人工算例中，令 $J_0=\begin{pmatrix}0.5&0\\0&1\end{pmatrix}$、$J_1=\begin{pmatrix}0.5&0.5\\0.5&0.5\end{pmatrix}$，以及 $g_2=(2,0)^\top$。各步支持集損失可以是不同小批次的二次函數：當 $\alpha=1$ 時，其 Hessian 分別為 $I-J_0$ 與 $I-J_1$，皆為半正定矩陣。沿著箭頭由右往左觀察：先得到 $J_1^\top g_2=(1,1)^\top$，接著得到 $J_0^\top(1,1)^\top=(0.5,1)^\top$。若顛倒矩陣乘法順序，則得到 $(0.5,0.5)^\top$。即使各因子都是對稱矩陣，一般仍不具交換性。此算例將 MAML 的鏈鎖律延伸至多步內層更新（Finn 等人，2017）；圖中的向量使用相同尺度，代表梯度而非參數軌跡。

*原創教學動畫，CC BY-SA 4.0。網站上可使用播放／暫停（聚焦按鈕後按 Enter 或空白鍵）。數值為人工算例，非模型實測結果。[GitHub 可直接閱讀的靜態圖](../../../../assets/concept-animations/maml-jacobian-order-still.svg)。*

### 增加內層更新步數不保證查詢損失改善

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學圖">
  <img data-source-asset-urls src="../../../../assets/concept-animations/maml-inner-step-overfit-still.svg" data-motion-src="../../../../assets/concept-animations/maml-inner-step-overfit-motion.svg" data-still-src="../../../../assets/concept-animations/maml-inner-step-overfit-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="兩張損失對內層步數的曲線：支持損失由 2 降至 0.03125；查詢損失由 0.5 降至第一步的零，接著於第三步升至 0.28125。兩圖縱軸尺度不同。">
</div>


在純量算例中，從 $\theta_0=0$ 出發，令支持集損失為 $L_S(\theta)=(\theta-2)^2/2$、查詢集損失為 $L_Q(\theta)=(\theta-1)^2/2$，且 $\alpha=0.5$。支持集梯度更新得到 $\theta_{k+1}=(\theta_k+2)/2$。兩張圖逐步揭露**離散**的內層更新，且縱軸尺度不同：

| 內層步數 | 參數 | 支持集損失 | 查詢集損失 |
|---:|---:|---:|---:|
| 0 | 0 | 2 | 0.5 |
| 1 | 1 | 0.5 | 0 |
| 2 | 1.5 | 0.125 | 0.125 |
| 3 | 1.75 | 0.03125 | 0.28125 |

支持集損失持續單調下降，查詢集損失卻在第一步之後增加。此反例呈現支持集與查詢集目標不一致的可能性，不代表增加適應步數通常會降低表現。MAML 最佳化指定適應程序之後的查詢損失；改變步數也會改變該目標。應透過元驗證任務選擇適應超參數，而非使用保留的測試查詢標籤。

*原創教學動畫，CC BY-SA 4.0。網站上可使用播放／暫停（聚焦按鈕後按 Enter 或空白鍵）。數值為人工算例，非模型實測結果。[GitHub 可直接閱讀的靜態圖](../../../../assets/concept-animations/maml-inner-step-overfit-still.svg)。*

## 關鍵方法

### Model-Agnostic Meta-Learning for Fast Adaptation of Deep Networks（Finn、Abbeel 與 Levine，2017）

- **問題：** 深度網路需要大量範例才能學會新任務，而少樣本學習只提供少數範例。論文要求一個初始化，使新任務只需少數梯度步驟就能學會。
- **核心想法：** 在許多任務上訓練共享的初始化，並以它在每個任務上經過幾次梯度步驟後的損失來評分。學到的初始化對任務變化敏感，因此小幅梯度步驟就能帶來大幅改善。
- **公式或演算法：** 如上所述的內層更新、元目標與演算法 1。一階變體 FOMAML 則捨棄二階導數。
- **結果：**
  - Omniglot，卷積網路（表 1）：5-way 準確率在 1-shot 為 98.7 ± 0.4%，在 5-shot 為 99.9 ± 0.1%。20-way 準確率在 1-shot 為 95.8 ± 0.3%，在 5-shot 為 98.9 ± 0.2%。
  - miniImageNet，5-way（表 1）：1-shot 為 48.70 ± 1.84%，5-shot 為 63.11 ± 0.92%。微調基準分別為 28.86 ± 0.54% 與 49.79 ± 0.79%。FOMAML 為 48.07 ± 1.75% 與 63.15 ± 0.91%，與完整 MAML 幾乎相同。
  - 正弦回歸，5-shot（表 2）：一次梯度步驟後的均方誤差為 0.67，十步後為 0.35。該表中最佳的基準（在所有任務上預訓練）分別為 2.41 與 2.19。
  - 論文指出，由於早期研究的資料切分無法取得，Omniglot 的比較結果「可能無法嚴格比較」。
- **限制：** 論文沒有獨立的限制一節。作者在正文中寫道，「MAML 的一項重大計算成本來自二階導數」。在策略上的強化學習中，每個適應步驟都需要來自當前策略的新樣本。結果也取決於內層步長與內層步數，而這些設定在各實驗之間，以及訓練與測試之間都有所不同。

## 關聯

- 更廣泛的家族，包括 Reptile 與潛在嵌入最佳化，見[基於最佳化的元學習](index.md)頁。
- 度量式方法（例如匹配網路）在 Omniglot 上與 MAML 比較。它們列於[基於度量的元學習](../metric-based/index.md)頁。
- 內層迴圈與[微調](../../transfer/fine-tuning-and-adaptation/index.md)是同一種操作，但 MAML 學習的是這種操作的起點。miniImageNet 表中的微調基準，在 1-shot 時遠低於 MAML（28.86% 對 48.70%）。
- 基於記憶的元學習器見[記憶與模型式方法](../memory-and-model-based/index.md)頁。
- 持續學習使用相似的參數空間想法，但目標是避免遺忘。見[基於正則化的持續學習](../../continual/regularisation-based/index.md)與 [EWC](../../continual/regularisation-based/ewc.md)。

## 開放問題

- 二階梯度的成本很高。一階近似在 miniImageNet 上保留了大部分準確率，但它在什麼情況下會失效？
- 內層步長與步數很重要。能否在差異很大的任務間可靠地學習它們？
- 機率式與潛在空間的延伸方法，例如機率式 MAML 與潛在嵌入最佳化，處理了不確定性與規模問題。它們在相同基準上的表現如何比較？

## 參考文獻

### 開創性論文

- Finn, C., Abbeel, P. & Levine, S. (2017). Model-Agnostic Meta-Learning for Fast Adaptation of Deep Networks. ICML (PMLR 70). https://arxiv.org/abs/1703.03400 — 提出 MAML，並報告本頁使用的 Omniglot 與 miniImageNet 結果。
- Nichol, A., Achiam, J. & Schulman, J. (2018). On First-Order Meta-Learning Algorithms. arXiv:1803.02999. https://arxiv.org/abs/1803.02999 — 分析一階 MAML 並提出 Reptile。
- Rusu, A. A. et al. (2018). Meta-Learning with Latent Embedding Optimization. arXiv:1807.05960. https://arxiv.org/abs/1807.05960 — 在學到的低維潛在空間中進行基於梯度的適應，而非在原始參數空間。
- Finn, C., Xu, K. & Levine, S. (2018). Probabilistic Model-Agnostic Meta-Learning. arXiv:1806.02817. https://arxiv.org/abs/1806.02817 — 對初始化參數放置分布，使適應時能為模糊的任務抽樣合理的模型。
- Antoniou, A., Edwards, H. & Storkey, A. (2018). How to train your MAML. arXiv:1810.09502. https://arxiv.org/abs/1810.09502 — 列出使 MAML 訓練更穩定、成本更低的改進。

### 綜述與教科書

- Hospedales, T. et al. (2020). Meta-Learning in Neural Networks: A Survey. arXiv:2004.05439. https://arxiv.org/abs/2004.05439 — 綜述元學習，並把基於梯度的方法置於其他方法家族之中。
