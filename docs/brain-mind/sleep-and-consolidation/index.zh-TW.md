---
status: draft
last_reviewed: 2026-10-28
translation_reviewed: 2026-10-28
related:
- theory/paradigms/reinforcement-learning
tags:
- neuroscience
- memory
- sleep
- reinforcement learning
aliases:
  - 睡眠、重播與記憶鞏固
  - Sleep and Memory
  - Memory Consolidation
  - Hippocampal Replay
  - 記憶鞏固
  - 海馬迴重播
  - SWR
---

# 睡眠、重播與記憶鞏固

新的記憶並不會在經驗結束的那一刻就定型。在休息與睡眠時，大腦會重播最近的活動，而這種重播被認為有助於把脆弱的記憶轉為穩定的記憶。同樣的原理，也就是從重播的經驗中學習，在人工智慧中是標準工具，這使得本主題成為神經科學與深度強化學習之間最清楚的橋樑之一。

## 概述

學會一條路線、一項任務或一串項目，會在數分鐘內改變大腦，但改變並不會在那一刻就完成。齧齒類動物的記錄顯示，經驗期間活躍的神經元，在動物休息或睡眠時會以壓縮的形式再次放電。這些重新活化很短暫，與特定的網路節律同步，而且可以順向或逆向地進行。綜合來看，這些證據顯示海馬迴會重播最近的經驗，而重播可能有助於記憶逐步轉移到新皮質。
## 核心概念

**海馬迴重播。** 大鼠海馬迴中的位置細胞（在特定位置放電的神經元）會依序放電，描繪動物穿越空間的路徑。動物跑完後休息時，同一序列會再度出現，有時是反向的。睡眠中的重播已有報告（Wilson 與 McNaughton, 1994；Skaggs 與 McNaughton, 1996），清醒休息時跑動後的重播也有報告（Foster 與 Wilson, 2006）。[方法頁](hippocampal-replay/index.zh-TW.md)說明相關證據。

**尖波漣波。** 重播由特定的網路事件承載。在 CA1 區，局部場電位出現一個大的負向偏轉，持續數十毫秒，稱為尖波，伴隨一個快速振盪，稱為漣波，在 CA1 中描述為接近 200 Hz（Buzsáki 等人, 1992）。這些事件發生在靜止不動、進食與飲水等消費性行為（consummatory behaviour）以及慢波睡眠期間。抑制它們會損害齧齒類動物的空間記憶（Girardeau 等人, 2009），這把此事件與記憶功能連結起來，而不只是時間上的巧合。[方法頁](sharp-wave-ripples/index.zh-TW.md)提供細節。

**系統鞏固。** 學習初期，許多記憶依賴海馬迴。隨著時間推移，新皮質會逐漸能夠在沒有海馬迴的情況下支持回憶。反覆的重新活化是提出的途徑之一。Frankland 與 Bontempi（2005）回顧近期與遠期記憶如何在各腦區系統之間隨時間組織。這種安排為何有用，見[互補學習系統](../memory-learning/complementary-learning-systems/index.zh-TW.md)，此處不重複。

**睡眠階段與學習。** 睡眠並非單一狀態。早期關於睡眠與記憶的研究以快速眼動睡眠為主，較新的綜述則更重視慢波睡眠（非快速眼動睡眠中最深的階段）對記憶鞏固的作用（Rasch 與 Born, 2013）。Diekelmann 與 Born（2010）則更廣泛地回顧睡眠的記憶功能。尖波漣波與非快速眼動睡眠的慢振盪和睡眠紡錘波同時出現（Buzsáki, 2015），這種耦合是海馬迴與皮質在睡眠中協調的一種提出途徑。

**經驗回放作為 AI 的類比。** 深度強化學習直接採用了重播。Lin（1992）把經驗回放提出為加速強化學習的數種方式之一；Mnih 等人（2015）則在深度 Q 網路中保留最近經驗的記憶，並隨機抽樣用於更新。隨機抽樣能打破連續步驟之間的相關性。大腦與演算法共享同一原理，但兩者的對應只是啟發式的，尚未獲得證實。Mattar 與 Daw（2018）提出一個規範性模型，依效用排序重播，效用指更新所帶來的、因後續選擇更好而增加的獎勵，這讓兩者之間有了可檢驗的連結。[方法頁](experience-replay/index.zh-TW.md)說明演算法，[經驗回放的理論頁](../../theory/paradigms/reinforcement-learning/experience-replay/index.zh-TW.md)則涵蓋其各種變體。

### 睡眠節律的巢狀耦合

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學動畫">
  <img data-source-asset-urls src="../../assets/concept-animations/sleep-rhythm-nesting-still.svg" data-motion-src="../../assets/concept-animations/sleep-rhythm-nesting-motion.svg" data-still-src="../../assets/concept-animations/sleep-rhythm-nesting-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="紡錘波出現在慢振盪的示意上狀態，漣波事件與選定的紡錘波谷值對齊。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站上可使用播放／暫停（Tab 聚焦，再按 Enter 或空白鍵）。圖中皆為示意，非實測資料。 [GitHub 可讀靜態預覽](../../assets/concept-animations/sleep-rhythm-nesting-still.svg).*

由左至右閱讀三條訊號。陰影代表慢振盪的上狀態（up-state），紡錘波出現在其中，虛線則將選定的紡錘波谷值與漣波事件對齊。Staresina 等人（2015）在癲癇患者自然睡眠期間的顱內記錄中發現階層式相位—振幅耦合。圖中的理想化訊號未重現實測頻率、持續時間或電極極性慣例。巢狀耦合是統計上的偏好，不表示每個上狀態必有紡錘波，或每個谷值必有漣波；單憑耦合也無法證明記憶轉移。

### 事件數量不等於相位集中程度

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學動畫">
  <img data-source-asset-urls src="../../assets/concept-animations/sleep-phase-concentration-still.svg" data-motion-src="../../assets/concept-animations/sleep-phase-concentration-motion.svg" data-still-src="../../assets/concept-animations/sleep-phase-concentration-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="兩組各八個事件依序累積至四個相位類別。分散組計數為 2、2、2、2；谷值集中組為 0、1、6、1。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站上可使用播放／暫停（Tab 聚焦，再按 Enter 或空白鍵）。圖中皆為示意，非實測資料。 [GitHub 可讀靜態預覽](../../assets/concept-animations/sleep-phase-concentration-still.svg).*

在獨立的人工算例中，為每個漣波起始時間指定紡錘波相位，設定峰值為 0 度、谷值為 180 度。每加入一個事件，上方序列與下方對應相位的計數各增加一點。兩組皆有八個事件，分散組在四個示意相位各有兩個；集中組則在 180 度有六個，90 與 270 度各一個。相同事件總數可能掩蓋不同相位偏好。真實分析需要一致的相位慣例、適切的替代資料或圓形統計檢定，以及控制相位取樣不均、波形形狀與事件相依性。本算例並非重現 Staresina 等人（2015）的相位—振幅耦合量測。

## 主要方法

兩個方法頁描述生物機制，一個方法頁描述演算法。以下簡要比較各頁。

- [海馬迴重播（Foster & Wilson, 2006）](hippocampal-replay/index.zh-TW.md)：它描述重播的序列本身，並顯示在清醒休息時，序列可以反向播放。
- [尖波漣波（Buzsáki 等人, 1992）](sharp-wave-ripples/index.zh-TW.md)：它描述承載重播的網路事件，之後的實驗則關閉該事件，以檢驗其對記憶是否重要。
- [經驗回放（Lin, 1992；Mnih 等人, 2015）](experience-replay/index.zh-TW.md)：它是一種工程方法，即重複使用儲存轉移的緩衝區，也是可以用程式碼比較大腦類比的地方。

## 關聯

系統鞏固的說明依賴[互補學習系統](../memory-learning/complementary-learning-systems/index.zh-TW.md)中描述的快速與慢速學習系統，記憶系統的整體圖景則見[大腦中的記憶與學習](../memory-learning/index.zh-TW.md)。

重播也與規劃有關。Mattar 與 Daw 的模型提出，重播透過在需要之前更新價值，幫助選擇行動，這與[有模型與無模型控制](../decision-reward/model-based-vs-model-free/index.zh-TW.md)中討論的以模型為基礎的控制相關。逆向重播會把結果連回導致結果的各個狀態，與時序差分學習中價值的逆向傳遞相似，這個訊號見[多巴胺的獎勵預測誤差](../neuroscience/dopamine-reward-prediction-error/index.zh-TW.md)。

在 AI 方面，重播是[強化學習](../../theory/paradigms/reinforcement-learning/index.zh-TW.md)的標準工具之一；而重新排練舊資料，則是[持續學習](../../theory/paradigms/continual/replay-and-memory/index.md)中防止遺忘的標準做法。

## 應用

- **強化學習。** 深度 Q 網路等基於價值的代理人，以及許多離策略方法，都會使用重播緩衝區，以提高資料效率。
- **持續學習。** 訓練時交錯舊資料與新資料，受互補學習系統理論啟發，是對抗災難性遺忘的常用基準。
- **神經科學方法。** 能即時偵測漣波並加以關閉的閉環系統，用於檢驗重播是否具有因果作用。這些是研究工具，並非任何疾病已確立的治療。

## 未解問題

- **重播是因果作用，還是只是讀數？** 抑制漣波會損害記憶，但哪些內容與時機對鞏固是必要的，仍不清楚。
- **哪些記憶會被重播？** Mattar 與 Daw 的效用模型提出一條選擇規則。大腦在多種情境下是否遵循此規則，尚待確認。
- **睡眠中的重播與清醒時的重播功能相同嗎？** 兩者可能支持不同功能，例如鞏固與規劃。
- **哪些記憶會從睡眠中獲益？** 睡眠對不同類型記憶的助益仍有爭議，其界線尚未確定。
- **哪些能轉移到機器上？** 哪些重播規則能改善大型學習系統，哪些只是類比，仍是開放問題。

## 參考文獻

### 奠基性論文

- Wilson, M. A. & McNaughton, B. L. (1994). Reactivation of hippocampal ensemble memories during sleep. *Science* 265, 676–679. https://doi.org/10.1126/science.8036517 — 報告清醒時海馬迴位置細胞的活動模式，在睡眠中重新活化。
- Skaggs, W. E. & McNaughton, B. L. (1996). Replay of neuronal firing sequences in rat hippocampus during sleep following spatial experience. *Science* 271, 1870–1873. https://doi.org/10.1126/science.271.5257.1870 — 報告空間經驗之後，睡眠期間位置細胞放電序列的重播。
- Foster, D. J. & Wilson, M. A. (2006). Reverse replay of behavioural sequences in hippocampal place cells during the awake state. *Nature* 440, 680–683. https://doi.org/10.1038/nature04587 — 顯示清醒大鼠在跑動後的休息期間，位置細胞序列會以反向順序重播。
- Buzsáki, G. 等人（1992）。High-frequency network oscillation in the hippocampus. *Science* 256, 1025–1027. https://doi.org/10.1126/science.1589772 — 描述靜止不動、進食與慢波睡眠期間 CA1 約 200 Hz 的振盪，這些事件後來與重播相連。
- Mattar, M. G. & Daw, N. D. (2018). Prioritized memory access explains planning and hippocampal replay. *Nature Neuroscience* 21, 1609–1617. https://doi.org/10.1038/s41593-018-0232-z — 提出重播依效用排序的假說（效用指更新所帶來的額外獎勵），並重現向前與逆向重播。
- Lin, L.-J. (1992). Self-improving reactive agents based on reinforcement learning, planning and teaching. *Machine Learning* 8, 293–321. https://doi.org/10.1007/BF00992699 — 把經驗回放列為加速強化學習的三種延伸之一，並在模擬測試平台中評估。
- Mnih, V. 等人（2015）。Human-level control through deep reinforcement learning. *Nature* 518, 529–533. https://doi.org/10.1038/nature14236 — 深度 Q 網路，從重播記憶中隨機抽樣近期經驗進行學習。

- Staresina, B. P. et al. (2015). Hierarchical nesting of slow oscillations, spindles and ripples in the human hippocampus during sleep. *Nature Neuroscience* 18, 1679–1686. https://doi.org/10.1038/nn.4119 — 以人類顱內記錄分析慢振盪、紡錘波與漣波的相位—振幅耦合。

### 綜述與教科書

- Buzsáki, G. (2015). Hippocampal sharp wave-ripple: A cognitive biomarker for episodic memory and planning. *Hippocampus* 25, 1073–1188. https://doi.org/10.1002/hipo.22488 — 關於尖波漣波、其迴路起源，以及其在重播、記憶鞏固與規劃中角色的長篇綜述。
- Wittkuhn, L. 等人（2021）。Replay in minds and machines. *Neuroscience & Biobehavioral Reviews* 129, 367–388. https://doi.org/10.1016/j.neubiorev.2021.08.002 — 回顧大腦與機器學習中的重播，並比較兩個領域。
- Frankland, P. W. & Bontempi, B. (2005). The organization of recent and remote memories. *Nature Reviews Neuroscience* 6, 119–130. https://doi.org/10.1038/nrn1607 — 回顧近期與遠期記憶如何隨時間在各腦區系統之間組織。
- Diekelmann, S. & Born, J. (2010). The memory function of sleep. *Nature Reviews Neuroscience* 11, 114–126. https://doi.org/10.1038/nrn2762 — 回顧睡眠的記憶功能，以及睡眠如何支持記憶鞏固。
- Rasch, B. & Born, J. (2013). About sleep's role in memory. *Physiological Reviews* 93, 681–766. https://doi.org/10.1152/physrev.00032.2012 — 關於睡眠在記憶中角色的長篇綜述，涵蓋從快速眼動睡眠轉向慢波睡眠的觀點，以及鞏固機制。
