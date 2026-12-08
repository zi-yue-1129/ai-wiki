---
status: complete
last_reviewed: 2026-11-04
translation_reviewed: 2026-11-04
tags:
- neuroscience
- memory
- sleep
aliases:
  - Hippocampal Replay
  - Reverse Replay
  - 海馬迴重播
  - 反向重播
  - 序列重播
---

# 海馬迴重播（Foster & Wilson, 2006）

海馬迴重播是指，經驗期間記錄到的神經元放電序列，在動物休息或睡眠時再次被重新活化。Foster 與 Wilson（2006）顯示，清醒的大鼠在跑動後的休息期間，會以反向順序重播這些序列。

本頁是[睡眠、重播與記憶鞏固](../index.zh-TW.md)的一部分。承載重播的網路事件，見[尖波漣波](../sharp-wave-ripples/index.zh-TW.md)。

## 概述

位置細胞是海馬迴中，在動物位於特定位置時放電的神經元。動物跑過一條路線時，位置細胞會依固定順序放電，因此其放電序列描繪出路徑。重播是指，同樣的順序在經驗之後的時間再次出現，通常速度更快。因此，重播以壓縮的形式承載過去的資訊。若大腦需要儲存或評估過去，又不必真的重跑一次，這就很有用。

## 問題

海馬迴是形成新情節記憶所必需的，病人 H.M. 即為例證（見[大腦中的記憶與學習](../../memory-learning/index.zh-TW.md)）。當時未解的問題是，資訊如何離開海馬迴。重播提供了一種解答：若海馬迴重複近期的序列，新皮質便能從中學習。這個答案取決於重播是否確實發生，以及它是否也發生在清醒時，而不只是睡眠時。

## 核心想法

Wilson 與 McNaughton（1994）在大鼠身上同時記錄多個位置細胞。他們發現，空間任務中一起放電的細胞，在之後的睡眠中會更常一起放電。Skaggs 與 McNaughton（1996）報告，空間經驗之後的睡眠期間，會重播位置細胞的放電序列。Foster 與 Wilson（2006）接著記錄清醒大鼠的活動。在跑完後的休息期間，位置細胞的序列以跑動時相反的順序播放。Diba 與 Buzsáki（2007）發現，在[尖波漣波](../sharp-wave-ripples/index.zh-TW.md)頁所述的漣波事件中，序列既會順向播放，也會反向播放。

反向順序之所以重要，是因為它把結果連回導致結果的各個狀態與行動。Mattar 與 Daw（2018）以此方式描述逆向重播，即把經歷過的結果連回導致它的先前行動。

## 方程式或演算法

重播沒有單一的方程式。量測它的方法是一套偵測程序：

1. 記錄跑動期間許多位置細胞的放電，並估計每個細胞最常放電的位置。
2. 在之後的休息或睡眠期間，找出群體活動的爆發。
3. 對每個爆發，解碼各個活躍細胞所代表的位置，並依其放電時間排序。
4. 將此順序與跑動的順序比較。順向或反向的高度吻合，是重播的證據；這須與打亂序列的對照組比較後才能判定。

### 序列方向與時間壓縮

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學動畫">
  <img data-source-asset-urls src="../../../assets/concept-animations/hippocampal-replay-direction-still.svg" data-motion-src="../../../assets/concept-animations/hippocampal-replay-direction-motion.svg" data-still-src="../../../assets/concept-animations/hippocampal-replay-direction-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="三條時間軸逐步顯示四個細胞的身分：跑動與順向重播為 A B C D，反向重播為 D C B A。示意時間分別為四秒與 0.2 秒。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站上可使用播放／暫停（Tab 聚焦，再按 Enter 或空白鍵）。數值與時間皆為示意，非實測資料。 [GitHub 可讀靜態預覽](../../../assets/concept-animations/hippocampal-replay-direction-still.svg).*

各列使用獨立縮放的時間軸：四秒的跑動與 0.2 秒的重播都是人工算例，而非由放電記錄估計的結果。字母代表細胞身分，列上的位置代表活化順序，而非動物的實際位置。同步播放的動畫進度用於比較正規化的事件順序，不表示生理時間同步。Diba 與 Buzsáki（2007）報告跑動前的順向序列及跑動後的反向序列；Foster 與 Wilson（2006）則觀察到清醒休息期間的反向序列。細胞活動順序反轉並不表示動物休息時向後移動，也不能據此認定所有重播事件都有特定行為功能。

### 序列順序的精確排列對照

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學動畫">
  <img data-source-asset-urls src="../../../assets/concept-animations/hippocampal-replay-shuffle-still.svg" data-motion-src="../../../assets/concept-animations/hippocampal-replay-shuffle-motion.svg" data-still-src="../../../assets/concept-animations/hippocampal-replay-shuffle-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="四個細胞的順序依序切換，列舉全部 24 種排列。每個排列依其等級相關係數增加一個圓點；只有兩種極端順序的相關係數絕對值為一。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站上可使用播放／暫停（Tab 聚焦，再按 Enter 或空白鍵）。數值與時間皆為示意，非實測資料。 [GitHub 可讀靜態預覽](../../../assets/concept-animations/hippocampal-replay-shuffle-still.svg).*

假設參考順序為 A–B–C–D，四個細胞各放電一次，且沒有相同的放電時間。Spearman 等級相關係數比較事件順序與參考順序：順向為 +1、反向為 −1，B–D–A–C 則為 0。在假設 24 種排列等機率的簡化虛無模型下，動畫列舉全部排列，並依各自的相關係數加入一個圓點。若事先指定雙尾統計量，只有兩種排列至少與觀察到的相關係數絕對值 1 一樣極端，因此精確 p 值為 2/24（約 0.0833）。在這個小樣本算例中，即使完全吻合也未達 0.05 顯著水準。Diba 與 Buzsáki（2007）將等級相關係數與打亂的替代事件比較；此四細胞窮舉例子僅為教學計算，並非重現原始統計程序或資料。實際分析須選擇符合記錄結構的替代資料、處理重複放電及同名次，並在適用時處理多重比較。

### 增益與需求可以選擇不同的重播記憶

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學動畫">
  <img data-source-asset-urls src="../../../assets/concept-animations/replay-gain-need-still.svg" data-motion-src="../../../assets/concept-animations/replay-gain-need-motion.svg" data-still-src="../../../assets/concept-animations/replay-gain-need-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="三個候選備份具有固定增益及變動需求。增益與需求的最大乘積由候選 C 切換至 B，A 的增益始終為零。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站上可使用播放／暫停（Tab 聚焦，再按 Enter 或空白鍵）。所有數值均為人工算例，非實測資料。 [GitHub 可讀靜態預覽](../../../assets/concept-animations/replay-gain-need-still.svg).*

Mattar 與 Daw（2018，方程式 4–6）以備份的期望價值對個別候選備份排序，此價值是增益與需求的乘積。增益衡量造訪目標狀態時策略改變帶來的期望報酬改善，而非單純的預測誤差大小。需求是該狀態未來的期望折扣造訪次數，不是候選項目間正規化的機率。示意增益 A、B、C 分別為 0、0.8、0.4，初始需求為 1、0.2、0.8，故優先值為 0、0.16、0.32。當需求改變為 1、0.8、0.2，乘積變為 0、0.64、0.08。外框標記最大乘積；中間長條連續呈現需求及乘積的插值，數字則顯示兩端點。A 的增益為零，因此單憑高需求仍不足以獲得正的優先值。本例固定增益以隔離需求的作用，不從實際策略估計兩者、不模擬聯合多步備份，也不宣稱生物重播必然遵循此規則。

## 結果

- 清醒時位置細胞的活動模式，已在睡眠中觀察到重播（Wilson & McNaughton, 1994；Skaggs & McNaughton, 1996）。
- 已觀察到跑動後的清醒重播，在 Foster 與 Wilson（2006）的研究中，序列以反向順序播放。
- 在尖波漣波期間，序列會順向與反向播放（Diba & Buzsáki, 2007）。
- Mattar 與 Daw（2018）建立了一個規範性模型，依效用為每個候選記憶排序，效用即存取該記憶所帶來的未來獎勵增加量。效用是增益項與需求項的乘積：增益項偏好在出現非預期結果後位於代理人後方的狀態，需求項偏好代理人即將造訪的狀態。此模型可重現有助於規劃的順向重播，以及把結果連回先前行動的逆向重播。

## 限制

- **觀察不等於因果。** 重播顯示序列被重新活化，但不表示這種重新活化就是記憶得以持久的原因。因果性的檢驗包括干擾承載重播的漣波（見[尖波漣波](../sharp-wave-ripples/index.zh-TW.md)）。
- **解碼依賴各種選擇。** 重建細胞順序取決於位置場的估計方式與所用的統計對照。結論受這些選擇影響。
- **證據主要來自齧齒類動物的空間任務。** 其他物種與任務中的重播，特徵較不清楚。
- **重播的功能仍有爭議。** 常見觀點把規劃歸於順向重播、學習歸於逆向重播；Mattar 與 Daw 則主張同一個依優先順序進行的過程能產生兩者。哪種解釋正確，仍有待釐清。

## 關聯

- **大腦。** 重播由[尖波漣波](../sharp-wave-ripples/index.zh-TW.md)承載。重播能訓練新皮質的想法，是[互補學習系統](../../memory-learning/complementary-learning-systems/index.zh-TW.md)的核心；更廣的記憶圖景見[大腦中的記憶與學習](../../memory-learning/index.zh-TW.md)。
- **獎勵與價值。** 評估的想法，將重播與[多巴胺的獎勵預測誤差](../../neuroscience/dopamine-reward-prediction-error/index.zh-TW.md)中的預測誤差訊號連結起來。
- **規劃。** 若重播是在模擬未來的路線或結果，它便與[有模型與無模型控制](../../decision-reward/model-based-vs-model-free/index.zh-TW.md)中所述的以模型為基礎的控制相關。
- **AI。** 機器上的對應是[經驗回放](../experience-replay/index.zh-TW.md)。兩者都以不同於經驗發生時的順序，重複利用儲存的經驗。

## 應用

- **神經科學研究。** 在休息與睡眠期間，從位置細胞的記錄中讀出重播，並作為改變睡眠或休息的實驗中記憶處理的量測。這些是研究工具。

## 未解問題

- **哪些事件會被重播，原因為何？** Mattar 與 Daw 的效用解釋是其中一個候選。
- **睡眠中的重播與清醒時的重播功能相同嗎？** 兩者在鞏固與規劃中的角色可能不同。
- **重播如何改變皮質？** 從海馬迴重播到皮質持久改變的路徑，仍在研究中。
- **人類的重播與齧齒類動物的重播是否相似？** 證據正在增加，但較難取得。

## 參考文獻

### 奠基性論文

- Foster, D. J. & Wilson, M. A. (2006). Reverse replay of behavioural sequences in hippocampal place cells during the awake state. *Nature* 440, 680–683. https://doi.org/10.1038/nature04587 — 顯示清醒大鼠跑動後的休息期間，位置細胞序列會以反向順序重播。
- Wilson, M. A. & McNaughton, B. L. (1994). Reactivation of hippocampal ensemble memories during sleep. *Science* 265, 676–679. https://doi.org/10.1126/science.8036517 — 報告清醒時海馬迴位置細胞的活動模式，在睡眠中重新活化。
- Skaggs, W. E. & McNaughton, B. L. (1996). Replay of neuronal firing sequences in rat hippocampus during sleep following spatial experience. *Science* 271, 1870–1873. https://doi.org/10.1126/science.271.5257.1870 — 報告空間經驗之後，睡眠期間位置細胞放電序列的重播。
- Diba, K. & Buzsáki, G. (2007). Forward and reverse hippocampal place-cell sequences during ripples. *Nature Neuroscience* 10, 1241–1242. https://doi.org/10.1038/nn1961 — 報告在尖波漣波期間，位置細胞序列同時順向與反向播放。
- Mattar, M. G. & Daw, N. D. (2018). Prioritized memory access explains planning and hippocampal replay. *Nature Neuroscience* 21, 1609–1617. https://doi.org/10.1038/s41593-018-0232-z — 提出依效用排序重播的假說，在模擬導航中同時解釋向前規劃與逆向重播。

### 綜述與教科書

- Davidson, T. J., Kloosterman, F. & Wilson, M. A. (2009). Hippocampal replay of extended experience. *Neuron* 63, 497–507. https://doi.org/10.1016/j.neuron.2009.07.027 — 報告長距離穿越大型環境的跑動，其序列能以高保真度被解碼，順向與反向皆然。
- Wittkuhn, L. 等人（2021）。Replay in minds and machines. *Neuroscience & Biobehavioral Reviews* 129, 367–388. https://doi.org/10.1016/j.neubiorev.2021.08.002 — 回顧大腦與機器學習中的重播，並比較兩個領域。
