---
related:
  - engineering/evaluation
  - reference/datasets
tags:
  - evaluation
  - benchmarks
  - reasoning-agents
---

# WebArena

WebArena 是一個可重現的環境，供以語言指令在網站上執行任務的代理使用。它提供四種常見領域的完整運作網站：電子商務、社群論壇討論、協作式軟體開發與內容管理。網站附有地圖等工具與外部知識來源（Zhou et al., 2023）。

## 任務與資料

代理收到一段自然語言指令，例如購買商品、發文或修改儲存庫，並必須透過瀏覽器在這些網站上操作。由於環境是自行架設的，每次執行都從相同的狀態開始，因此不同系統的結果可以比較（Zhou et al., 2023）。

## 協定與指標

成功與否依任務專屬的評估器判定；狀態型任務檢查網站是否達到目標，而非僅依代理聲稱完成。指標是**任務成功率**。結果取決於觀察的格式、動作空間與步數上限，因此這些設定都必須連同分數一起報告。

### 視覺解說：最終狀態評估

<div role="region" tabindex="0" aria-label="可使用鍵盤聚焦並水平捲動的教學圖" style="max-width:100%;overflow-x:auto;">
  <img data-source-asset-urls src="../../../../assets/concept-animations/webarena-state-checks-still.svg" data-motion-src="../../../../assets/concept-animations/webarena-state-checks-motion.svg" data-still-src="../../../../assets/concept-animations/webarena-state-checks-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="兩個代理皆回覆完成，但購物車分別有一個及兩個杯子，只有後者通過兩個狀態檢查。">
</div>

以人工設計的購物任務為例，兩次獨立執行皆從空購物車開始，並加入一個杯子。B 將數量改為兩個，A 則維持一個。雖然兩者都回覆 `Done`，以狀態為準的評估器仍會在終止後檢查品項與數量。只有 B 同時符合兩項條件，因此得到一分而非零分。官方評估器可將程式化 HTML／內容檢查與其他任務專屬評估器的分數相乘。[^webarena-evaluator] 另有任務評估最終回答字串或網址，狀態檢查並非 WebArena 唯一評估類型。這是教學算例，不是正式任務或代理實測結果；此處兩項條件示意邏輯合取，而非部分給分。 網站可用播放／暫停（Enter／Space），窄螢幕可水平捲動。

[GitHub 靜態預覽](../../../../assets/concept-animations/webarena-state-checks-still.svg) · [完整動態 SVG](../../../../assets/concept-animations/webarena-state-checks-motion.svg). *原創教學圖，CC BY-SA 4.0。*

## 它能說明什麼

實際的網頁任務對以現有模型建構的代理而言仍然困難，最佳代理與人類之間的差距很大。這個基準的建立，是因為在簡化的合成環境中測試的代理，無法轉移到真實網站上（Zhou et al., 2023）。

## 限制

- **模擬網站。** 這些網站是逼真的複製品，而非即時的網路，因此在開放網際網路上的表現可能不同。
- **只有四個領域。** 涵蓋範圍限於四種網站類型。
- **觀察設計。** 網頁如何呈現給模型（文字、截圖或無障礙樹）會大幅改變結果。
- **步數限制。** 長任務對預算敏感，因此不同預算下的分數不能比較。

## 相關

- [GAIA](gaia.md) 以開放網路上的問題測試助理。
- [SWE-bench](../math-and-code/swe-bench.md) 在軟體儲存庫中以測試判定代理的表現。
- [推理與代理家族概述](index.md) 比較此領域的基準。

## 參考文獻

### 開創性論文

- Zhou, S. et al. (2023). *WebArena: A Realistic Web Environment for Building Autonomous Agents*. arXiv. https://arxiv.org/abs/2307.13854 — 介紹自行架設的網站、任務與以成功為準的評估。
- Mialon, G. et al. (2023). *GAIA: a benchmark for General AI Assistants*. arXiv. https://arxiv.org/abs/2311.12983 — 針對會使用網頁瀏覽與其他工具的助理的基準。

### 文章與文件

- WebArena authors. *Evaluation harness: evaluators.py*. https://github.com/web-arena-x/webarena/blob/main/evaluation_harness/evaluators.py — Implements task-specific answer, URL and programmatic content checks with multiplicative aggregation. 實作任務專屬的回答、網址與程式化內容檢查。

- Yang, J. et al. (2024). *SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering*. arXiv. https://arxiv.org/abs/2405.15793 — 顯示代理所使用的介面如何改變它完成的任務數。
- Jimenez, C. E. et al. (2023). *SWE-bench: Can Language Models Resolve Real-World GitHub Issues?* arXiv. https://arxiv.org/abs/2310.06770 — 在軟體環境中行動的代理的平行基準。

### 補充來源

- Wei, J. et al. (2022). *Chain-of-Thought Prompting Elicits Reasoning in Large Language Models*. arXiv. https://arxiv.org/abs/2201.11903 — 代理在觀察與動作之間常使用的推理步驟。

[^webarena-evaluator]: WebArena authors. *Evaluation harness: evaluators.py*. https://github.com/web-arena-x/webarena/blob/main/evaluation_harness/evaluators.py — Implements task-specific answer, URL and programmatic content checks with multiplicative aggregation. 實作任務專屬的回答、網址與程式化內容檢查。
