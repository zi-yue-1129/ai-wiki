---
status: complete
last_reviewed: 2026-11-04
translation_reviewed: 2026-11-04
tags:
- neuroscience
- memory
- sleep
aliases:
  - Sharp-Wave Ripples
  - SWR
  - SWRs
  - Hippocampal Ripples
  - 尖波漣波
  - 海馬迴漣波
---

# 尖波漣波（Buzsáki 等人, 1992）

尖波漣波是海馬迴中短暫、高度同步的事件。尖波是局部場電位中一個大的負向偏轉，持續數十毫秒；漣波則是疊加在其上的快速振盪。在 CA1 區，漣波描述為接近 200 Hz（Buzsáki 等人, 1992）。這些事件把海馬迴重播傳送到分布的迴路。

本頁是[睡眠、重播與記憶鞏固](../index.zh-TW.md)的一部分。這些事件所承載的序列，見[海馬迴重播](../hippocampal-replay/index.zh-TW.md)。

## 概述

重播一條路線時，許多神經元必須在短時間內依序一起放電，形成一個爆發。電路中必須有某種機制，把這個爆發打包成一個事件，而且讓大腦其他部分能辨識它。尖波漣波是研究最深入的候選機制。它在局部場電位中是一種明顯的訊號，因此便於記錄與偵測，也能即時偵測。關於海馬迴與記憶的背景，見[大腦中的記憶與學習](../../memory-learning/index.zh-TW.md)。

## 問題

重播會以尖峰序列的形式被觀察到，但是哪種迴路事件組織了這些尖峰，以及該事件對記憶是否必要，都是未解的問題。休息時海馬迴的節律活動已有記錄，但它與記憶之間的連結，必須直接加以檢驗。

## 核心想法

漣波起源於 CA3 區。該區的興奮性遞迴連接產生一個活動爆發，即尖波。這個爆發驅動 CA1 中的快速振盪，即漣波。在每次漣波期間，CA1 神經元的尖峰會被協調，以壓縮的時間尺度重播清醒時序列的片段。漣波被認為會把這種表徵傳送到皮質與皮質下迴路，從而支持鞏固。Buzsáki（2015）還主張，漣波期間的重播能結合近期與既有的資訊，這或許有助於決策與規劃。

## 方程式或演算法

漣波偵測遵循常見的程序：

1. 對局部場電位在漣波頻帶中濾波，例如 100 至 250 Hz。
2. 計算濾波後訊號的包絡，並標出包絡超過門檻的時段，門檻常以高於背景功率的標準差來設定。
3. 保留持續達到最短時間的事件，並檢查它們是否與較寬頻訊號中的尖波同時出現。
4. 以偵測到的事件觸發尖峰分析（如重播解碼），或在閉環實驗中觸發刺激。

各實驗室的門檻與頻帶限制不同，因此不同研究的結果未必能直接比較。

### 緩慢尖波與快速漣波

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學動畫">
  <img data-source-asset-urls src="../../../assets/concept-animations/swr-signal-components-still.svg" data-motion-src="../../../assets/concept-animations/swr-signal-components-motion.svg" data-still-src="../../../assets/concept-animations/swr-signal-components-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="三條同步顯示的曲線在同一個 100 毫秒時間軸上呈現示意寬頻訊號、緩慢負向偏轉與具有振幅包絡的 200 Hz 漣波。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站提供播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。所有波形、振幅及時間均為示意，並非實測資料。 [GitHub 靜態預覽](../../../assets/concept-animations/swr-signal-components-still.svg).*

上方曲線是下方兩條曲線相對於各自基準線的分量相加而成。此圖向下偏轉代表負電位；實際尖波極性取決於記錄位置。200 Hz 正弦波的週期為 5 毫秒，示意振盪位於 25–75 毫秒之間，振幅逐漸增加後減小。Buzsáki 等人（1992）報告 CA1 中接近 200 Hz 的短暫振盪。下方曲線是用於建構訊號的已知分量，不是經實測驗證的帶通濾波器輸出；真實濾波可能扭曲暫態訊號，單憑振盪功率也不能確立重播（Liu 等人，2022）。

### 振幅門檻與最短持續時間

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學動畫">
  <img data-source-asset-urls src="../../../assets/concept-animations/swr-duration-gate-still.svg" data-motion-src="../../../assets/concept-animations/swr-duration-gate-motion.svg" data-still-src="../../../assets/concept-animations/swr-duration-gate-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="兩個相同峰值的包絡分別超過門檻 10 與 40 毫秒；以 25 毫秒為最短持續時間，第一個被排除、第二個被保留。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站提供播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。所有波形、振幅及時間均為示意，並非實測資料。 [GitHub 靜態預覽](../../../assets/concept-animations/swr-duration-gate-still.svg).*

偵測器由左至右追蹤包絡。第一段超過門檻的區間從 20 至 30 毫秒（10 毫秒），第二段從 60 至 100 毫秒（40 毫秒）。兩者峰值相同，但只有第二段滿足示意的 25 毫秒最短持續時間；各段的判定標籤在區間結束後顯示。這只是候選事件篩選的一個階段，而非確定的生理分類。此包絡為人工建構，與前一個訊號算例獨立。Liu 等人（2022）說明頻帶、振幅及持續時間的選擇會影響偵測率，雜訊也可能產生類似漣波的訊號。解讀保留的事件前，應記錄偵測參數並檢查寬頻訊號與記錄情境。

## 結果

- Buzsáki 等人（1992）報告，靜止不動、進食與慢波睡眠期間，CA1 出現約 200 Hz 的短暫網路振盪。
- Girardeau 等人（2009）報告，選擇性抑制海馬迴漣波會損害空間記憶。
- Ego-Stengel 與 Wilson（2009）報告，休息期間干擾與漣波相關的海馬迴活動，會損害大鼠的空間學習。
- Buzsáki（2015）是一篇綜述，總結漣波發生於與進食行為和非快速眼動睡眠相關的離線狀態，且干擾漣波會妨礙記憶。

## 限制

- **抑制並非完全特異。** 偵測並干擾漣波的方法，也可能影響其他活動。結論取決於用來排除此可能性的對照。
- **並非每個漣波都是重播事件。** 通常是透過解碼每個漣波中的放電來辨識重播，因此該主張取決於此分析。
- **功能仍有爭議。** 鞏固、規劃與創造性思考都被提出作為漣波相關重播的角色，而各自的證據強度不一。
- **資料主要來自齧齒類動物。** 最詳細的記錄多來自大鼠與小鼠，在空間任務與睡眠中取得。

## 關聯

- **重播。** 漣波承載[海馬迴重播](../hippocampal-replay/index.zh-TW.md)中描述的序列，兩頁應一併閱讀。
- **互補學習系統。** 漣波向皮質的傳遞，是[互補學習系統](../../memory-learning/complementary-learning-systems/index.zh-TW.md)所描述的交錯重播的一種候選機制。
- **睡眠。** 漣波發生於非快速眼動睡眠（Buzsáki, 2015）。睡眠階段層級的證據見[章節總覽](../index.zh-TW.md)。
- **神經調節。** Buzsáki（2015）指出，神經傳導物質與神經調節物質會影響漣波的發生，這使漣波與[決策、多巴胺與獎勵](../../decision-reward/index.zh-TW.md)所述的調節系統相連。

## 應用

- **閉環神經科學。** 能即時偵測漣波並加以關閉或改變的系統，用於檢驗漣波對記憶是否必要。這些是研究工具，並非臨床治療。
- **生物標記。** Buzsáki（2015）提出將漣波活動作為情節記憶與規劃的認知生物標記。這是研究假說，而非臨床檢驗。

## 未解問題

- **漣波對鞏固、規劃，或兩者皆重要？** 抑制實驗支持其在記憶中的作用，而其在規劃與決策中的角色較少被直接檢驗。
- **哪些因素決定漣波中重播的內容？** 優先排序模型是候選，但規則尚未確立。
- **漣波與其他睡眠節律的關係為何？** 漣波相對於睡眠紡錘波與慢振盪的時序，仍在繪製中。
- **相同的漣波機制是否存在於各種哺乳動物，包括人類？** 比較性證據仍不完整。

## 參考文獻

### 奠基性論文

- Buzsáki, G. 等人（1992）。High-frequency network oscillation in the hippocampus. *Science* 256, 1025–1027. https://doi.org/10.1126/science.1589772 — 描述靜止不動、進食與慢波睡眠期間 CA1 約 200 Hz 的振盪，這些事件後來被辨識為尖波漣波。
- Girardeau, G., Benchenane, K., Wiener, S. I., Buzsáki, G. & Zugaro, M. B. (2009). Selective suppression of hippocampal ripples impairs spatial memory. *Nature Neuroscience* 12, 1222–1223. https://doi.org/10.1038/nn.2384 — 報告選擇性抑制漣波會損害空間記憶，這是檢驗其功能的關鍵實驗。
- Ego-Stengel, V. & Wilson, M. A. (2009). Disruption of ripple-associated hippocampal activity during rest impairs spatial learning in the rat. *Hippocampus* 20, 1–10. https://doi.org/10.1002/hipo.20707 — 報告休息期間干擾與漣波相關的活動，會損害大鼠的空間學習。
- Diba, K. & Buzsáki, G. (2007). Forward and reverse hippocampal place-cell sequences during ripples. *Nature Neuroscience* 10, 1241–1242. https://doi.org/10.1038/nn1961 — 報告在尖波漣波期間，位置細胞序列同時順向與反向播放。

### 綜述與教科書

- Buzsáki, G. (2015). Hippocampal sharp wave-ripple: A cognitive biomarker for episodic memory and planning. *Hippocampus* 25, 1073–1188. https://doi.org/10.1002/hipo.22488 — 關於尖波漣波、其迴路起源，以及其在重播、記憶鞏固與規劃中角色的長篇綜述。
- Liu, A. A., Henin, S., Abbaspoor, S. et al. (2022). A consensus statement on detection of hippocampal sharp wave ripples and differentiation from other fast oscillations. *Nature Communications* 13, 6000. https://doi.org/10.1038/s41467-022-33536-x — 討論記錄與偵測標準、偽陽性，以及參數選擇如何影響報告的漣波發生率。
