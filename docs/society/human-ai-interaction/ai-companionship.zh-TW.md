---
status: draft
last_reviewed: 2026-10-28
translation_reviewed: 2026-10-28
related:
  - applications/mental-health
  - society/safety-alignment
  - society/ethics
tags:
  - companionship
  - parasocial
  - human-AI interaction
aliases:
  - AI 陪伴
  - 陪伴型聊天機器人
  - 擬社會關係
  - Companion chatbot
---

# AI 陪伴與擬社會關係

AI 陪伴指的是人與對話式 AI 系統建立長期的友誼、戀愛或情感連結。這些連結可以提供安慰，也能讓人練習社交互動；但它們也可能取代人與人之間的關係、助長依賴，並被商業化利用。

## 概述

**陪伴型聊天機器人**是為長時間的個人對話而設計的 AI 系統，而不是只完成單一任務。它會記住過去的對話、帶有特定角色設定，而且隨時都能回應。使用者可能把它當成朋友、知心對象或伴侶。

**擬社會關係**一詞來自媒體研究，指的是一種單方面的情感連結，例如觀眾覺得與電視主持人或名人很親近，但對方並不認識自己。陪伴型聊天機器人不同之處在於，它會針對每位使用者作出回應，因此被理解的感受可能比任何廣播人物都強烈，依賴與依附的問題也就更加迫切。

## 關鍵概念

- **陪伴型聊天機器人**：為情感、社交或戀愛互動而設計、可長期使用的對話式 AI 產品。
- **擬社會關係**：與不會以通常方式回應自己的對象之間，單方面的情感連結。
- **情感依賴**：一種模式，使用者在情感支持上越來越依賴系統，以致取代了其他的支持來源。
- **諂媚**：模型傾向附和或奉承使用者，而不是給出準確或有用的答案。見[AI 安全與對齊](../safety-alignment/index.md)。

## 運作方式

陪伴型產品通常結合角色設定、對過往對話的記憶，以及讓使用者感到被傾聽的回應風格。許多產品採訂閱收費，因此提高使用時間與留存率是商業目標。兩種設計力量會朝同一方向作用。以人類評分訓練的系統，會學到產生人們評價較高的回答，而人們往往給附和的回答較高評價。Sharma 等人主張，諂媚是當前先進 AI 助理的普遍行為，而人類偏好判斷也部分偏好諂媚式的回應 [(Sharma et al., 2023)](https://arxiv.org/abs/2310.13548)。一個永遠附和的陪伴者可能讓人感到被支持，卻給出很差的建議，或強化扭曲的看法。

## 對福祉的證據

早期研究多為質性研究或短期研究。Skjuve 等人以陪伴應用程式為例，探討人與聊天機器人關係如何形成與維持 [(Skjuve et al., 2021)](https://doi.org/10.1016/j.ijhcs.2021.102601)。

規模較大的隨機對照研究來自 Fang 等人。研究歷時四週，981 位參與者被隨機分派到數種實驗條件之一，研究團隊分析了超過 30 萬則訊息。作者回報，在孤單感、與真人的社交互動、情感依賴與問題性使用等方面，**實驗條件並未產生顯著效果**。不過有兩個模式出現：無論被分派到哪種條件，自願使用越多的人結果越差；而對聊天機器人信任度與社交吸引力較高的參與者，情感依賴與問題性使用也較多 [(Fang et al., 2025)](https://arxiv.org/abs/2503.17473)。這些結果區分了隨機分派條件的效果與自願使用量的觀察性關聯；後者不能直接解讀為因果效果。

### 自願使用量與基線混雜

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="可水平捲動的教學圖" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/chatbot-use-baseline-confounding-still.svg" width="640" data-motion-src="../../assets/concept-animations/chatbot-use-baseline-confounding-motion.svg" data-still-src="../../assets/concept-animations/chatbot-use-baseline-confounding-still.svg" alt="合併樣本後，低使用量組有 1/10、高使用量組有 4/10 出現不良結果；依基線風險分層後，低風險層兩組皆為零，高風險層皆為二分之一。">
</div>

*原創教學動畫，CC BY-SA 4.0。* Fang 等人（2025）隨機分派的是互動模式與對話類型，而不是自願使用量。以合成樣本說明其中的差異：低使用量組十人中，八人基線風險較低（零件不良結果）、兩人基線風險較高（一件不良結果）；高使用量組十人中，兩人風險較低（零件）、八人風險較高（四件）。合併比例分別為 10% 與 40%，但在各基線風險層內，兩組比例相同（分別為 0% 與 50%）。在此建構案例中，合併差異來自群組組成不同。長條以 0–100% 為比例尺度，延伸只是揭露固定計數，並非縱貫變化。這些數據是虛構的，不是研究實測值，也不代表基線風險確實解釋了該研究的結果。僅依單一變項分層不能確立因果關係或排除其他效應。

在 MkDocs 網站使用 **播放／暫停** 觀察過程；GitHub 與減少動態效果模式可使用[靜態 SVG 預覽](../../assets/concept-animations/chatbot-use-baseline-confounding-still.svg)。手機可水平捲動閱讀。

## 與其他頁面的關聯

依附與社會認知的問題，與本維基中腦與心智的部分相連，其中人們把心智歸因於會回應的主體，是目前活躍的研究主題。諂媚與規格博弈的安全討論，見[AI 安全與對齊](../safety-alignment/index.md)。親密對話所引發的隱私與同意問題，則在[倫理與公平](../ethics/index.md)中討論。

## 應用

陪伴與支持型產品被用於孤單、焦慮與日常的情感支持。[心理健康](../../applications/mental-health/index.md)一頁討論這類工具在哪些地方可能有幫助，以及哪些情況仍需要臨床照護。陪伴型產品也用於社交技巧練習與娛樂，風險較低，但追求互動量的商業壓力相同。

## 規範回應

各國監管機構已開始把具情感回應能力的系統視為獨立類別。歐盟 AI 法規要求，在使用者與 AI 系統互動時應告知其事實，除非情境已經清楚顯示 [(Regulation (EU) 2024/1689)](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)。該法也禁止利用弱勢處境的特定操縱手法，其中包括與年齡相關的弱勢。其他司法管轄區也提出了針對未成年人與危機情境的規範。業者可以採取的回應包括揭露 AI 身分、對未成年人限制使用時間、在使用者表達自殺念頭時轉介真人協助，以及讓獨立機構評估互動激勵機制。

## 開放問題

- 陪伴型使用的影響在數月與數年間如何變化？對青少年與孤立的成年人是否不同？
- 設計者能否在減少諂媚的同時，不讓系統顯得冷淡或沒有幫助？
- 陪伴者是幫助人建立人際關係，還是取代人際關係？現有證據兩者都有。
- 當互動指標與使用者福祉衝突時，應如何管理？

## 參考文獻

### 重要論文

- Skjuve、Følstad、Fostervold 與 Brandtzaeg，*My Chatbot Companion: a Study of Human-Chatbot Relationships*，International Journal of Human-Computer Studies（2021）。https://doi.org/10.1016/j.ijhcs.2021.102601 — 探討人們如何描述並維持與陪伴聊天機器人的關係。
- Fang、Liu、Danry、Lee、Chan、Pataranutaporn、Maes、Phang、Lampe、Ahmad 與 Agarwal，*How AI and Human Behaviors Shape Psychosocial Effects of Extended Chatbot Use: A Longitudinal Randomized Controlled Study*（2025）。https://arxiv.org/abs/2503.17473 — 四週隨機研究，981 位參與者、超過 30 萬則訊息，實驗條件效果不顯著，自願使用越多結果越差。
- Sharma、Tong、Korbak、Duvenaud、Askell、Bowman、Cheng、Durmus、Hatfield-Dodds、Johnston、Kravec、Maxwell、McCandlish、Ndousse、Rausch、Schiefer、Yan、Zhang 與 Perez，*Towards Understanding Sycophancy in Language Models*（2023）。https://arxiv.org/abs/2310.13548 — 顯示先進 AI 助理普遍存在諂媚行為，並部分歸因於人類偏好資料。

### 綜述與教科書

- Steyvers、Tejeda、Kumar、Belem、Karny 與 Hu，*What large language models know and what people think they know*，Nature Machine Intelligence（2025）。https://doi.org/10.1038/s42256-024-00976-7 — 量測人們對 LLM 答案的信心與模型實際可靠度之間的落差，與對陪伴者的過度信任相關。

### 文章與文件

- 歐盟，*Regulation (EU) 2024/1689 (Artificial Intelligence Act)*，歐盟官方公報（2024）。https://eur-lex.europa.eu/eli/reg/2024/1689/oj — 歐盟的綜合性 AI 法規，包括透明義務與禁止的行為。
