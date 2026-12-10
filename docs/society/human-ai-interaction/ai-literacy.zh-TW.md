---
status: draft
last_reviewed: 2026-10-28
translation_reviewed: 2026-10-28
related:
  - society/governance
  - society/ethics
tags:
  - AI literacy
  - education
  - public understanding
aliases:
  - AI 素養
  - 人工智慧素養
  - AI literacy
---

# AI 素養與大眾理解

AI 素養是一組能力，讓人理解 AI 系統能做什麼、不能做什麼，能判斷其輸出的品質，並負責任地使用它。大眾如何理解 AI，會影響人們對這些系統的信任程度，也會影響他們在 AI 治理中有多少發言權。

## 概述

多數人接觸 AI 是透過產品，而不是透過它的技術細節。搜尋排序、語音助理與聊天機器人都可能依賴機器學習，但使用者很少知道哪些部分來自資料學習、哪些部分是規則，以及系統應該有多大把握。素養指的是能夠提出這些問題。它不要求會寫程式，但需要對 AI 在何處出錯有一套可用的理解。

## 關鍵概念

- **AI 素養**：理解、評估與使用 AI 的能力，包括知道其限制。
- **心智模型**：人對系統運作方式的內在想像。模型可能準確、片面或有誤導性。
- **校準落差**：人們的信心評分與模型自身信心在反映答案正確率時的校準誤差差距（Steyvers 等人所使用的定義）。
- **演算法意識**：知道某項服務使用自動化決策，以及這些決策影響什麼。

## 運作方式

AI 素養透過教育、產品設計與公眾溝通建立，三者相互強化。教育讓學習者掌握概念，並養成質疑輸出的習慣。設計可以讓系統的不確定性與資料來源清楚可見。公眾溝通則在人們使用產品之前，就塑造他們的期待。

關於人們如何建立對語言模型心智模型的研究，指出一個核心問題。Steyvers 等人比較人們對 LLM 答案的信心，與這些答案的實際可靠度。他們描述了**校準落差**，以及比較人與模型區分正確與錯誤答案能力的**區辨落差** [(Steyvers et al., 2025)](https://doi.org/10.1038/s42256-024-00976-7)。具備素養的使用者，其信任會隨可靠度而變化，而不是隨回答的流暢程度而變化。

### 平均信心與區辨能力

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="可水平捲動的教學概念圖" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/human-confidence-discrimination-still.svg" width="640" data-motion-src="../../assets/concept-animations/human-confidence-discrimination-motion.svg" data-still-src="../../assets/concept-animations/human-confidence-discrimination-still.svg" alt="四個正確及四個錯誤答案起初都得到 50% 信心評分。正確組移至 100%，錯誤組移至 0%，平均信心仍為 50%，AUC 由 0.5 變為 1。">
</div>

*原創教學動畫，CC BY-SA 4.0。* 在此刻意理想化的案例中，八個 LLM 答案有四個正確。每個標記代表該組四個答案共同的人類信心評分。起初所有答案都得到 50% 信心，因此平均信心與正確率（50%）相同，但無法將正確答案排在錯誤答案之前（ROC AUC 為 0.5，同分以半分計）。最終正確答案的信心為 100%，錯誤答案為 0%；平均信心仍為 50%，但 AUC 為 1。移動過程展示假設的評分，不是學習軌跡或實驗效果。平均信心與整體正確率相符，不足以證明各信心水準均校準良好。Steyvers et al.（2025）使用校準誤差及區辨能力（AUC）比較人與模型的信心；此處的合成數值並非該研究的實測資料。

MkDocs 網站可使用**播放／暫停**檢視過程；GitHub 或偏好減少動態效果的讀者可查看[靜態 SVG 預覽](../../assets/concept-animations/human-confidence-discrimination-still.svg)。

## 架構與課程

Long 與 Magerko 提出一組 AI 素養能力，並為學習系統提出設計考量，把這個概念建立在人與 AI 互動時所需知道的內容之上 [(Long and Magerko, 2020)](https://doi.org/10.1145/3313831.3376727)。Ng 等人對這個概念如何被定義與理解，進行了探索性回顧 [(Ng et al., 2021)](https://doi.org/10.1016/j.caeai.2021.100041)。Laupichler 等人的範圍性回顧，整理了高等教育與成人教育中 AI 素養教學的文獻 [(Laupichler et al., 2022)](https://doi.org/10.1016/j.caeai.2022.100101)。

法規也開始把素養列為義務。歐盟 AI 法規第 4 條要求 AI 系統的提供者與部署者，採取措施確保其員工及代為操作系統的人員具備足夠的 AI 素養 [(Regulation (EU) 2024/1689)](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)。

## 與其他頁面的關聯

AI 的心智模型與本維基中認知科學的部分相連。人們如何形成對系統的期待，可以視為人們如何對主體形成信念的一個特例。治理層面的影響見[法律、政策與治理](../governance/index.md)。依賴與陪伴的問題取決於人們如何理解聊天機器人是什麼，相關討論見 [AI 陪伴](ai-companionship.zh-TW.md)。

## 應用

素養課程在中小學、大學與成人教育中授課。公共機關與企業發布說明文件與產品通知。新聞編輯室與事實查核者在評估 AI 生成內容時，也運用類似的技能，相關內容見[錯誤資訊與深偽](../misinformation/index.md)。

## 開放問題

- 對一般使用者而言，哪些能力最重要？如何在不考驗冷僻知識的前提下衡量？
- 解釋 AI 如何運作，會降低過度信任，還是有時反而提高？
- 應如何教導沒有學過數學基礎的成人？
- 素養的責任，在提供者、學校與使用者之間應如何分配？

## 參考文獻

### 重要論文

- Long 與 Magerko，*What is AI Literacy? Competencies and Design Considerations*，CHI Conference on Human Factors in Computing Systems（2020）。https://doi.org/10.1145/3313831.3376727 — 以能力定義 AI 素養，並提出教學的設計考量。
- Ng、Leung、Chu 與 Qiao，*Conceptualizing AI literacy: An exploratory review*，Computers and Education: Artificial Intelligence（2021）。https://doi.org/10.1016/j.caeai.2021.100041 — 回顧文獻中 AI 素養的定義與架構方式。
- Steyvers、Tejeda、Kumar、Belem、Karny 與 Hu，*What large language models know and what people think they know*，Nature Machine Intelligence（2025）。https://doi.org/10.1038/s42256-024-00976-7 — 量測人與 LLM 之間的校準與區辨落差。

### 綜述與教科書

- Laupichler、Aster、Schirch 與 Raupach，*Artificial intelligence literacy in higher and adult education: A scoping literature review*，Computers and Education: Artificial Intelligence（2022）。https://doi.org/10.1016/j.caeai.2022.100101 — 整理高等教育與成人教育中 AI 素養教學的文獻。

### 文章與文件

- 歐盟，*Regulation (EU) 2024/1689 (Artificial Intelligence Act)*，歐盟官方公報（2024）。https://eur-lex.europa.eu/eli/reg/2024/1689/oj — 對提供者與部署者設定 AI 素養義務。
