---
translation_reviewed: 2026-11-12
related:
  - engineering/evaluation
  - theory/evaluation/protocols/index.md
tags:
  - evaluation
  - protocols
  - statistics
---

# 交叉驗證

交叉驗證的做法是：在同一份資料的數種不同切分上訓練與測試模型，再把結果取平均，以估計模型的泛化能力。相較於單一的訓練與測試切分，它能更有效地運用小型資料集。它最初是為了在不把全部資料用於單一測試集的情況下，選擇並評估預測模型而提出的（Stone, 1974）。

## 程序

在 k 摺交叉驗證中，資料被分成 k 摺。每一摺輪流作為測試集，模型在其餘各摺上訓練，最後把 k 個分數取平均。分層摺會讓每一摺的類別比例相同，這在類別不平衡時很重要。分群摺則讓同一單位（例如同一位病人）的所有範例都留在同一摺。

## 五摺交叉驗證動畫

<div role="region" tabindex="0" aria-label="Scrollable teaching figure" style="width:100%;overflow-x:auto">
  <img data-source-asset-urls src="../../../../assets/concept-animations/cv-fold-rotation-still.svg" data-motion-src="../../../../assets/concept-animations/cv-fold-rotation-motion.svg" data-still-src="../../../../assets/concept-animations/cv-fold-rotation-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="五摺交叉驗證矩陣：每輪一個青綠色驗證摺、其餘藍色訓練摺，旁邊依序顯示示意分數。">
</div>

[查看原創連續 SVG 動畫](../../../../assets/concept-animations/cv-fold-rotation-motion.svg)

F1–F5 是互不重疊的資料分割，**每列代表重新訓練的一個模型**：青綠色格子是本輪保留的驗證摺，另外四個藍色格子是訓練資料。掃描指示器依序移動代表五次獨立的訓練／評估，**不是**同一個模型跨列累積訓練。示意分數 $0.82、0.85、0.79、0.88、0.84$ 的平均為 $0.836$，**不是模型實測成績**。若透過交叉驗證選擇超參數，應另外使用外層評估迴圈（巢狀交叉驗證），不能把選參的最佳分數當作無偏測試表現。MkDocs 支援鍵盤 Play/Pause；小螢幕可水平捲動。

[查看 GitHub 可顯示的靜態預覽](../../../../assets/concept-animations/cv-fold-rotation-still.svg). *原創教學視覺，CC BY-SA 4.0。*

## 選擇超參數

交叉驗證也用於選擇設定。這麼做時，外層迴圈必須與選擇設定的內層迴圈分開，否則報告的分數會過於樂觀。巢狀設計以內層迴圈做選擇，外層迴圈做最終估計。

### 巢狀交叉驗證：選參與外層評估

<div role="region" tabindex="0" aria-label="可用鍵盤聚焦並水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;">
  <img data-source-asset-urls src="../../../../assets/concept-animations/cv-nested-selection-still.svg" data-motion-src="../../../../assets/concept-animations/cv-nested-selection-motion.svg" data-still-src="../../../../assets/concept-animations/cv-nested-selection-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="外層 C 摺保留不動，內層 A、B 摺交替驗證，選出 h2 後重新訓練才測試 C。">
</div>

此圖只展示一次外層切分：C 摺在選參期間完全保留。候選設定 h1、h2 各自在 A、B 的兩個內層切分重新訓練，驗證分數分別為（0.60、0.80）及（0.90、0.70），平均為 0.70 與 0.80。選出 h2 後，以 A+B 重新訓練，再對 C 評估得到 0.65；內層最佳分數不是外層測試分數。完整巢狀交叉驗證須輪流保留每個外層摺，獨立執行選參及重新訓練，最後彙整外層分數。所有預處理也必須在各自的訓練資料上擬合。**數值純屬示意，不是模型實測。** 網站支援鍵盤播放／暫停（Enter／Space）；窄螢幕可水平捲動。

[GitHub 靜態預覽](../../../../assets/concept-animations/cv-nested-selection-still.svg) · [完整動態 SVG](../../../../assets/concept-animations/cv-nested-selection-motion.svg). *原創教學視覺, CC BY-SA 4.0.*

### 分群切分：避免身分重疊造成的資料洩漏

<div role="region" tabindex="0" aria-label="可用鍵盤聚焦並水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;">
  <img data-source-asset-urls src="../../../../assets/concept-animations/cv-group-leakage-still.svg" data-motion-src="../../../../assets/concept-animations/cv-group-leakage-motion.svg" data-still-src="../../../../assets/concept-animations/cv-group-leakage-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="逐筆切分使兩位病人身分重疊，分群重新指派後消除重疊。">
</div>

病人 A、B 各有兩筆觀測。左側逐筆切分讓兩位病人都同時出現在訓練集和測試集；橘色外框標記重疊身分。右側先將 A 的資料全部分配至訓練集，再將 B 的資料全部分配至測試集，重疊身分數依序由 2 降至 1、0。中間狀態僅示意切分建構過程，不是有效的評估切分。應依需求重複分群切分；病人身分互斥也不代表其他資料洩漏風險已全部消除。數值純屬示意，並非模型實測。 網站支援鍵盤播放／暫停（Enter／Space）；窄螢幕可水平捲動。

[GitHub 靜態預覽](../../../../assets/concept-animations/cv-group-leakage-still.svg) · [完整動態 SVG](../../../../assets/concept-animations/cv-group-leakage-motion.svg). *原創教學視覺, CC BY-SA 4.0.*

## 報告

說明摺數、摺是分層或分群、是否打亂，並同時報告摺分數的離散程度與平均值。每一摺都有自己的變異，單看平均值無法顯示結果是否穩定。

## 限制

- **摺之間的相依性。** 分散在不同摺中的重複或相關範例會使估計膨脹。
- **時間順序。** 在預測任務中，打亂的摺無效，因為只能用較早的資料來訓練預測較晚資料的模型。
- **與訓練重疊。** 在多次比較中重複使用的摺，可能有利於曾在其上調校的方法。

## 相關

- [評估協定概述](../index.md) 更詳細地說明各種切分方式。
- [配對自助法](paired-bootstrap.md) 估計兩個方法之間差異的不確定性。

## 參考文獻

### 開創性論文

- Stone, M. (1974). *Cross-Validatory Choice and Assessment of Statistical Predictions*. Journal of the Royal Statistical Society: Series B. https://doi.org/10.1111/j.2517-6161.1974.tb00994.x — 將交叉驗證介紹為選擇與評估預測模型的方法。

### 文章與文件

- scikit-learn contributors. *Cross-validation: evaluating estimator performance*. https://scikit-learn.org/stable/modules/cross_validation.html — 說明 k 摺、分層、分群與時間感知的切分方式。
- Liang, P. et al. (2022). *Holistic Evaluation of Language Models*. arXiv. https://arxiv.org/abs/2211.09110 — 跨情境與指標評估模型，因此單一切分可能掩蓋取捨。

### 補充來源

- Recht, B. et al. (2019). *Do ImageNet Classifiers Generalize to ImageNet?* arXiv. https://arxiv.org/abs/1902.10811 — 顯示重新蒐集的測試集能揭露模型對原始蒐集方式的適配程度。
- Raji, I. D. & Bender, E. M. et al. (2021). *AI and the Everything in the Whole Wide World Benchmark*. arXiv. https://arxiv.org/abs/2111.15366 — 探討構念效度，以及由基準推出廣泛結論的限制。
- Chollet, F. (2019). *On the Measure of Intelligence*. arXiv. https://arxiv.org/abs/1911.01547 — 主張在固定任務上的技能是衡量智能的弱指標。
