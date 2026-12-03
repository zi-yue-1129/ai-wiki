---
related:
  - engineering/evaluation
  - reference/datasets
tags:
  - evaluation
  - benchmarks
  - math-and-code
---

# HumanEval

HumanEval 是一組 164 道人工撰寫的 Python 程式設計題，每題附有單元測試，用來衡量程式碼模型能否依照 docstring 寫出正確的函式（Chen et al., 2021）。它提出了 pass@k 指標，現在已是報告程式碼生成結果的標準方式。

## 任務與資料

每題給出函式簽章與 docstring，模型需要補完函式本體。題目涵蓋基本演算法、字串處理與簡單數學。每題都附有隱藏的單元測試，只有全部通過，程式才算正確（Chen et al., 2021）。

## 協定與指標

指標是 pass@k：k 個抽樣解答中，至少一個通過所有測試的機率。Chen et al.（2021）給出不偏估計式：每題抽取 n 個樣本（n 至少為 k），並計算正確的數量 c。分數取決於抽樣溫度、樣本數與執行沙箱，因此三者都必須報告。

### 動態示意：pass@k 的精確子集合

<div role="region" tabindex="0" aria-label="可用鍵盤聚焦並水平捲動的教學圖" style="max-width:100%;overflow-x:auto;">
  <img data-source-asset-urls src="../../../../assets/concept-animations/humaneval-passk-subsets-still.svg" data-motion-src="../../../../assets/concept-animations/humaneval-passk-subsets-motion.svg" data-still-src="../../../../assets/concept-animations/humaneval-passk-subsets-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="四個候選解答中兩個通過測試，六種無序配對中有五種包含至少一個通過的解答。">
</div>

針對單一題目，若抽取 $n$ 個解答、其中 $c$ 個正確且 $1\le k\le n$，Chen et al.（2021）的估計式為 $1-\binom{n-c}{k}/\binom{n}{k}$；當 $n-c<k$ 時，分子視為零。動畫以 $n=4,c=2,k=2$ 列舉六種無序配對：只有 CD 不含通過測試的解答，因此 pass@2 為 $5/6$。長條顯示成功子集合數除以固定總數六，而非已走訪子集合的即時成功比例。從已觀察的樣本池不放回抽取子集合是估計式的計數推導；若模型解答為獨立同分布抽樣，此式不偏估計 $k$ 次抽樣至少一次成功的機率。這並非選答演算法，也不保證部署時能辨識正確解答。最後對各題估計值取平均。數值為人工示意，非模型實測。 網站可用播放／暫停按鈕（Enter／Space）；窄螢幕可水平捲動。

[GitHub 靜態預覽](../../../../assets/concept-animations/humaneval-passk-subsets-still.svg) · [完整動態 SVG](../../../../assets/concept-animations/humaneval-passk-subsets-motion.svg). *原創教學圖, CC BY-SA 4.0.*

## 它能說明什麼

它顯示模型能否把精確的規格轉成行為正確的程式。由於測試檢查的是行為而非文字，解答是依其實際表現來判定，而非依外觀。

## 限制

- **題目數少。** 只有 164 題，少數題目就會明顯改變分數，因此需要區間。
- **污染。** 公開題目可能出現在訓練資料中，而論文中的題目也被大量轉載。
- **題目偏簡單。** 許多題目是短函式，因此這個基準對大型程式碼庫的說明有限；後者由 SWE-bench 涵蓋。

## 相關

- [數學與程式概述](index.md) 比較數學與程式基準。
- [SWE-bench](swe-bench.md) 測試儲存庫規模的軟體工程。

## 參考文獻

### 開創性論文

- Chen, M. et al. (2021). *Evaluating Large Language Models Trained on Code*. arXiv. https://arxiv.org/abs/2107.03374 — 介紹 HumanEval 與附不偏估計式的 pass@k 指標。

### 文章與文件

- Liang, P. & Bommasani, R. et al. (2022). *Holistic Evaluation of Language Models*. arXiv. https://arxiv.org/abs/2211.09110 — 跨情境與指標評估模型，揭露其取捨。
- Raji, I. D. & Bender, E. M. et al. (2021). *AI and the Everything in the Whole Wide World Benchmark*. arXiv. https://arxiv.org/abs/2111.15366 — 探討構念效度，以及由基準推出廣泛結論的限制。

### 補充來源

- Chollet, F. (2019). *On the Measure of Intelligence*. arXiv. https://arxiv.org/abs/1911.01547 — 主張在固定任務上的技能是衡量智能的弱指標。
- Recht, B. et al. (2019). *Do ImageNet Classifiers Generalize to ImageNet?* arXiv. https://arxiv.org/abs/1902.10811 — 顯示重新蒐集的測試集能揭露模型對原始蒐集方式的適配程度。
