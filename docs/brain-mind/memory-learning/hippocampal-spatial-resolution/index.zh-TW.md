---
translation_reviewed: 2026-10-28
tags:
  - neuroscience
  - hippocampus
  - place cells
  - cognitive map
aliases:
  - 海馬迴的空間解析度
  - 位置場大小
  - Hippocampal spatial resolution
---

# 海馬迴的空間解析度

海馬迴以多種尺度表徵空間，而一個位置細胞的位置場大小，取決於它位於何處、動物經歷過什麼，以及它正在執行的任務。問題在於，哪些因素會分配解析度，以及這些變異有多少是結構本身，多少只是取樣造成的。目前沒有定論。部分結果指向固定的解剖梯度，另一些指向學習與獎勵，還有少數顯示，表面上的分配可能只是計數方式造成的。

本頁是[記憶與學習的神經機制](../index.zh-TW.md)的子主題。它整理這一主題的證據，並連結到更廣的記憶與導航研究。

## 概述

位置細胞在動物位於環境中某個特定區域時放電，而該區域的大小就是它的位置場。向海馬迴提供輸入的內嗅皮質格細胞，則以間距也會變化的場來鋪滿空間。一個反覆出現的想法是：大腦會把解析度集中在重要之處，因此目標附近或動物學習過的區域，場會比較密。本頁檢視這個想法有多少證據支持，以及哪些地方並不支持。

## 問題

有三個問題組織了這個領域：

- 空間表徵的尺度是由解剖決定，還是會隨經驗改變？
- 目標與獎勵是否會吸引更多位置場集中到自己附近？
- 密度上的差異是真的，還是來自環境取樣不均？

## 研究發現

### 固定的多尺度骨架

在大鼠身上，位置場的尺度沿海馬迴的長軸增加：背側不到 1 公尺，腹側約 10 公尺（Kjelstrup 等人，2008）。內嗅皮質中的格狀間距也沿相同的背側到腹側方向增加（Brun 等人，2008），而格細胞分屬少數幾個離散的模組，相鄰模組的間距比接近 1.4（Stensola 等人，2012）。在一條 200 公尺長隧道中飛行的蝙蝠，單一細胞可以攜帶相差達二十倍的場，因此多解析度編碼可能存在於單一神經元之內（Eliav 等人，2021）。

部分結構仍有爭議。蝙蝠的格細胞沒有持續的θ節律，這與以振盪干涉解釋格狀尺度的模型難以調和（Yartsev 等人，2011）。格狀對稱性也取決於圍欄的形狀（Krupic 等人，2015），因此這套骨架並非完全獨立於環境。

### 經驗與新穎性會改變場的大小

反覆穿越會放大位置場，而且這種擴張是不對稱的，會向行進方向的反方向延伸（Mehta 等人，1997）。格狀尺度在新環境中會擴張，並在數十分鐘內收縮回去（Barry 等人，2012），而且會隨熟悉環境的大小與形狀重新調整（Barry 等人，2007）。經過七天，穩定帶有場的細胞數量與它們的穩定性都會增加（Vaidya 等人，2025）。一種基於樹突平台電位的一次性機制，可以在單次經過時建立一個場（Bittner 等人，2017）。

這些發現常被解讀為追蹤新穎性與熟悉度，而非重要性。格狀擴張在初次接觸時就會發生，這是新穎性的訊號，與目標的價值是不同的訊號。


#### 位置場為何能向後擴張

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學動畫">
  <img data-source-asset-urls src="../../../assets/concept-animations/hippocampal-field-expansion-still.svg" data-motion-src="../../../assets/concept-animations/hippocampal-field-expansion-motion.svg" data-still-src="../../../assets/concept-animations/hippocampal-field-expansion-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="比較初始與後續放電率輪廓，後續輪廓向行進方向的反方向延伸，虛線標示初始輪廓。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站可使用播放／暫停（Tab 聚焦，再按 Enter 或空白鍵）。圖中數值及時間皆為示意，非實測資料。 [GitHub 可閱讀的靜態圖](../../../assets/concept-animations/hippocampal-field-expansion-still.svg).*

由左向右讀取位置，輪廓高度代表相對放電率。重複穿越時，綠色輪廓向較早經過的位置延伸；為便於示意，固定峰值位置與右側邊界，新增面積也使質心向後移動。下列參考文獻中的 Mehta 等人（1997）觀察到不對稱擴張及向後位移，但不是圖中的多邊形或時間尺度。結果為不對稱序列學習的間接證據，並非直接量測突觸更新規則。循環重新開始僅代表重播算例，不代表生理上的逆轉。

#### 熟悉環境時的格狀間距

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學動畫">
  <img data-source-asset-urls src="../../../assets/concept-animations/hippocampal-grid-novelty-still.svg" data-motion-src="../../../assets/concept-animations/hippocampal-grid-novelty-motion.svg" data-still-src="../../../assets/concept-animations/hippocampal-grid-novelty-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="固定的熟悉環境格狀排列與初始擴張的格狀排列並列；後者的間距逐漸收縮至虛線標示的熟悉尺度。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站可使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。數值與時間皆為示意，並非實測資料。[GitHub 靜態預覽](../../../assets/concept-animations/hippocampal-grid-novelty-still.svg)。*

綠點代表示意放電場中心，而非放電場邊界。綠色線段標示相鄰場的間距，起初為藍色參考間距的 1.5 倍，之後收縮至相同長度。標記大小的變化僅來自圖形縮放；算例固定格狀排列的方向、相位與規則性，以單獨呈現間距。下方參考文獻 Barry 等人（2012）報告新環境中的格狀尺度擴張及規則性下降，之後逐漸回到熟悉尺度。比例、平滑軌跡及十秒循環均為示意，並未擬合實際紀錄；重播不代表新的生理暴露。

#### 平台電位如何改變近期活化的突觸

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學動畫">
  <img data-source-asset-urls src="../../../assets/concept-animations/hippocampal-btsp-window-still.svg" data-motion-src="../../../assets/concept-animations/hippocampal-btsp-window-motion.svg" data-still-src="../../../assets/concept-animations/hippocampal-btsp-window-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="六個輸入事件分布於零秒的平台電位前後；時間游標掃過事件後，中央四個權重長條不等幅增長，遠端輸入保持基準值。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站可使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。數值與時間皆為示意，並非實測資料。[GitHub 靜態預覽](../../../assets/concept-animations/hippocampal-btsp-window-still.svg)。*

行為時間尺度突觸可塑性（behavioral time-scale synaptic plasticity, BTSP）可以增強在樹突平台電位前後數秒活化的輸入，不必要求突觸前、後神經元幾乎同時放電。下方參考文獻 Bittner 等人（2017）報告數秒尺度的不對稱可塑性規則，以及單次試驗形成位置場的現象。先閱讀上方時間軸，再將下方長條與虛線基準比較。各刻度代表不同的示意輸入，假設初始權重相同。本例中 −2、−1、+1、+2 秒的輸入增強，−4、+4 秒則保持基準值；前後不等幅的改變用於呈現不對稱性。陰影區間不是實測的硬性截止門檻，長條高度與動畫插值也不是擬合的突觸動力學。BTSP 亦可能依既有突觸強度與時序造成抑制性權重改變；本例僅示範增強，並非完整學習規則。

#### 從時間尺度轉換至空間範圍

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學動畫">
  <img data-source-asset-urls src="../../../assets/concept-animations/hippocampal-btsp-speed-still.svg" data-motion-src="../../../assets/concept-animations/hippocampal-btsp-speed-motion.svg" data-still-src="../../../assets/concept-animations/hippocampal-btsp-speed-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="兩條軌道呈現不同定速移動至共同平台電位位置；綠色已經過的線段同步增長至一公尺及兩公尺。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站可使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。數值與時間皆為示意，並非實測資料。[GitHub 靜態預覽](../../../assets/concept-animations/hippocampal-btsp-speed-still.svg)。*

假設平台電位前的時間區間固定為兩秒，以每秒 0.5 公尺移動會經過 1 公尺，以每秒 1 公尺移動則會經過 2 公尺。綠色線段代表該示意區間內經過的空間位置，而非真實放電率輪廓或實測位置場寬度。Bittner 等人（2017）發現，新形成位置場的空間範圍與誘發期間的移動速度有關。因此，即使數秒尺度的可塑性時間窗長度不變，也可能對應不同空間範圍。兩條軌道代表獨立的假設誘發過程，而非同一已習得位置場在後續一圈中的速度變化；本例省略平台電位後的區間，以單獨呈現幾何關係。

### 目標與獎勵使空間過度表徵

在水迷宮中，位置場會在隱藏平台附近累積（Hollup 等人，2001）。內嗅地圖會向已學會的目標偏移（Boccara 等人，2019）；記住的獎勵位置會重組內嗅地圖，使獎勵附近的位置解碼更準確（Butler 等人，2019）。CA1 中獎勵區的過度表徵依賴內嗅皮質的輸入，抑制內嗅皮質第 3 層時，這種過度表徵大部分會消失（Grienberger 與 Magee，2022）。朝向新目標的重組出現在 CA1，而非 CA3（Dupret 等人，2010）。

目標編碼也有向量形式。蝙蝠海馬迴中的細胞會調諧於目標的方向與距離（Sarel 等人，2017）；位置細胞的向量場會收斂到目標上（Ormond 與 O'Keefe，2022）。後者發現，覓食時只有一小部分位置細胞具有朝向目標的場，這表示目標訊號取決於任務。

#### 固定目標與變動的位移向量

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學動畫">
  <img data-source-asset-urls src="../../../assets/concept-animations/hippocampal-goal-vector-still.svg" data-motion-src="../../../assets/concept-animations/hippocampal-goal-vector-motion.svg" data-still-src="../../../assets/concept-animations/hippocampal-goal-vector-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="藍色觀察者沿折線虛線移動，綠色箭頭持續指向固定的橘色目標，其長度與角度隨位置改變。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站可使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。數值與時間皆為示意，並非實測資料。[GitHub 靜態預覽](../../../assets/concept-animations/hippocampal-goal-vector-still.svg)。*

綠色箭頭是從觀察者到固定目標的直線位移，而非剩餘路徑長度。觀察者先向右再向上移動時，位移大小與方向皆會改變。灰色斜虛線代表初始位移，折線虛線則為行進路徑。下方參考文獻 Sarel 等人（2017）在蝙蝠海馬迴神經元發現目標方向及距離的調諧。此平面世界座標算例用於區分距離與方向，不代表實際神經編碼的參考座標系、調諧曲線、飛行軌跡，亦不主張細胞直接執行向量相減。

### 相反的證據

當獎勵的給予與目標位置脫鉤時，場中心不會在目標附近累積，目標區的放電率也與對照區相當（Duvelle 等人，2019）。這是對簡單獎勵解釋最強的反例，同時也排除了某種特定的取樣假象，因為動物在兩種條件下的行為相同。

地形形狀是另一個不依賴動物去過哪裡的驅動因素。場會沿地形等高線延伸，而邊界向量細胞模型可以重現這一點（Grieves 等人，2026）。這表示場的位置可以跟隨環境中的結構，而不只是動物的行為。

### 測量

估計場的密度本身就是偏差的來源。樣本數有限時，粗略的空間資訊估計會被高估，而取樣最少的地方偏差最大（Sheintuch 等人，2022）。一項報告偏好位置上場累積的研究，其作者也承認，過度取樣可能解釋部分效應（Mamad 等人，2017）。因此，比較不同區域或條件下的密度時，需要佔用量匹配或代理資料正規化的對照。


#### 放電計數與佔用時間正規化放電率

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學動畫">
  <img data-source-asset-urls src="../../../assets/concept-animations/hippocampal-occupancy-rate-still.svg" data-motion-src="../../../assets/concept-animations/hippocampal-occupancy-rate-motion.svg" data-still-src="../../../assets/concept-animations/hippocampal-occupancy-rate-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="區域 A 在兩秒內放電四次，區域 B 在六秒內累積十二次放電，但兩者的放電率皆為 2 Hz。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站可使用播放／暫停（Tab 聚焦，再按 Enter 或空白鍵）。圖中數值及時間皆為示意，非實測資料。 [GitHub 可閱讀的靜態圖](../../../assets/concept-animations/hippocampal-occupancy-rate-still.svg).*

對停留時間非零的空間區間，以放電次數除以佔用時間估計放電率。區域 A 在 2 秒內放電 4 次；區域 B 在 6 秒內累積 12 次。原始計數相差三倍，但兩者的估計放電率皆為 2 Hz。各欄長條以各自的最大值（6 秒、12 次放電、2 Hz）縮放；動畫依整數秒算例推進，不是真實放電序列。從未造訪的區間沒有定義良好的放電率，而非實測為零。佔用時間正規化本身並不能消除有限樣本的不確定性，也不能證明位置場密度沒有偏差，因此仍需前述取樣對照。

## 證據摘要

| 主張 | 主要支持 | 主要限制 |
|---|---|---|
| 沿長軸的尺度梯度 | 大鼠線性軌道與格細胞的記錄 | 蝙蝠隧道中的記錄顯示不同的尺度範圍 |
| 經驗會放大場 | 反覆穿越與新穎性研究 | 擴張在初次接觸時就已出現，可能反映新穎性而非使用 |
| 目標會吸引場 | 水迷宮、與獎勵鎖定的記錄、因果性抑制 | 獎勵給予與目標脫鉤時，累積現象不再出現 |
| 地形會塑造場 | 近期在不平地形上的場記錄 | 目前主要依賴一項研究 |

## 開放問題

- 分配究竟是單一細胞的性質、族群的性質，還是兩者皆是。Eliav 等人（2021）顯示單一細胞內有多個尺度，但族群如何結合這些尺度尚無定論。
- 目標效應有多少來自獎勵、注意力或規劃。Duvelle 等人（2019）指出，單靠獎勵的給予並不會驅動累積，因此目標位置與任務需求的角色仍待釐清。
- 在實務上，如何把真正的分配與取樣假象分開。測量研究提供了工具，但許多論文仍使用未經校正的計數。

## 相關主題

- [記憶與學習的神經機制](../index.zh-TW.md)涵蓋記憶的系統與可塑性層面。
- [神經 AI 中的格狀單元](../../neuroai/grid-like-units/index.zh-TW.md)說明相同類型的空間編碼如何出現在人工網路中。

## 參考文獻

- Kjelstrup, K. B., Solstad, T., Brun, V. H., Hafting, T., Leutgeb, S., Witter, M. P., Moser, E. I., & Moser, M.-B. (2008). Finite scale of spatial representation in the hippocampus. *Science*, 321(5885), 140–143. https://doi.org/10.1126/science.1157086 — 顯示位置場的尺度沿海馬迴長軸增加。
- Stensola, H., Stensola, T., Solstad, T., Frøland, K., Moser, M.-B., & Moser, E. I. (2012). The entorhinal grid map is discretized. *Nature*, 492(7427), 72–78. https://doi.org/10.1038/nature11649 — 報告格細胞分屬少數幾個離散的模組。
- Brun, V. H., Solstad, T., Kjelstrup, K. B., Fyhn, M., Witter, M. P., Moser, E. I., & Moser, M.-B. (2008). Progressive increase in grid scale from dorsal to ventral medial entorhinal cortex. *Hippocampus*, 18(12), 1200–1212. https://doi.org/10.1002/hipo.20504 — 記錄格狀間距隨離背側邊界的距離而增加。
- Yartsev, M. M., Witter, M. P., & Ulanovsky, N. (2011). Grid cells without theta oscillations in the entorhinal cortex of bats. *Nature*, 479(7371), 103–107. https://doi.org/10.1038/nature10583 — 顯示蝙蝠沒有持續θ節律時，格細胞仍然正常，這對振盪模型構成挑戰。
- Krupic, J., Bauza, M., Burton, S., Barry, C., & O'Keefe, J. (2015). Grid cell symmetry is shaped by environmental geometry. *Nature*, 518(7538), 232–235. https://doi.org/10.1038/nature14153 — 顯示格狀對稱性與尺度取決於圍欄的幾何形狀。
- Barry, C., Hayman, R., Burgess, N., & Jeffery, K. J. (2007). Experience-dependent rescaling of entorhinal grids. *Nature Neuroscience*, 10(6), 682–684. https://doi.org/10.1038/nn1905 — 顯示格狀尺度會隨熟悉環境的大小與形狀重新調整。
- Mehta, M. R., Barnes, C. A., & McNaughton, B. L. (1997). Experience-dependent, asymmetric expansion of hippocampal place fields. *PNAS*, 94(16), 8918–8921. https://doi.org/10.1073/pnas.94.16.8918 — 顯示反覆穿越會在數圈之內使場不對稱地擴大。
- Barry, C., Ginzberg, L. L., O'Keefe, J., & Burgess, N. (2012). Grid cell firing patterns signal environmental novelty by expansion. *PNAS*, 109(43), 17687–17692. https://doi.org/10.1073/pnas.1209918109 — 顯示格狀尺度在新環境中擴張，之後再收縮。
- Bittner, K. C., Milstein, A. D., Grienberger, C., Romani, S., & Magee, J. C. (2017). Behavioral time scale synaptic plasticity underlies CA1 place fields. *Science*, 357(6355), 1033–1036. https://doi.org/10.1126/science.aan3846 — 顯示單次平台電位即可在一次經過中建立位置場。
- Vaidya, S. P., Li, G., Chitwood, R. A., Li, Y., & Magee, J. C. (2025). Formation of an expanding memory representation in the hippocampus. *Nature Neuroscience*, 28(7), 1510–1518. https://doi.org/10.1038/s41593-025-01986-3 — 顯示穩定帶有場的細胞與其穩定性在七天內都會增加。
- Hollup, S. A., Molden, S., Donnett, J. G., Moser, M.-B., & Moser, E. I. (2001). Accumulation of hippocampal place fields at the goal location in an annular watermaze task. *Journal of Neuroscience*, 21(5), 1635–1644. https://doi.org/10.1523/JNEUROSCI.21-05-01635.2001 — 報告在隱藏平台附近的位置場峰值多於預期。
- Dupret, D., O'Neill, J., Pleydell-Bouverie, B., & Csicsvari, J. (2010). The reorganization and reactivation of hippocampal maps predict spatial memory performance. *Nature Neuroscience*, 13(8), 995–1002. https://doi.org/10.1038/nn.2599 — 顯示 CA1 會重組以朝向新目標，且此重組可預測記憶表現。
- Sarel, A., Finkelstein, A., Las, L., & Ulanovsky, N. (2017). Vectorial representation of spatial goals in the hippocampus of bats. *Science*, 355(6321), 176–180. https://doi.org/10.1126/science.aak9589 — 顯示海馬迴神經元會調諧於目標的方向與距離。
- Boccara, C. N., Nardin, M., Stella, F., O'Neill, J., & Csicsvari, J. (2019). The entorhinal cognitive map is attracted to goals. *Science*, 363(6434), 1443–1447. https://doi.org/10.1126/science.aav4837 — 顯示格狀場會向已學會的目標偏移。
- Butler, W. N., Hardcastle, K., & Giocomo, L. M. (2019). Remembered reward locations restructure entorhinal spatial maps. *Science*, 363(6434), 1447–1452. https://doi.org/10.1126/science.aav5297 — 將內嗅地圖的重組與獎勵附近更準確的解碼連結起來。
- Grienberger, C., & Magee, J. C. (2022). Entorhinal cortex directs learning-related changes in CA1 representations. *Nature*, 611(7936), 554–562. https://doi.org/10.1038/s41586-022-05378-6 — 顯示 CA1 中獎勵區的過度表徵依賴內嗅皮質的輸入。
- Ormond, J., & O'Keefe, J. (2022). Hippocampal place cells have goal-oriented vector fields during navigation. *Nature*, 607(7920), 741–746. https://doi.org/10.1038/s41586-022-04913-9 — 顯示導航時位置細胞的向量場會收斂到目標上。
- Duvelle, É., Grieves, R. M., Hok, V., Poucet, B., Arleo, A., Jeffery, K. J., & Save, E. (2019). Insensitivity of place cells to the value of spatial goals in a two-choice flexible navigation task. *Journal of Neuroscience*, 39(13), 2522–2541. https://doi.org/10.1523/JNEUROSCI.1578-18.2018 — 發現獎勵給予與目標脫鉤時，不會出現場的累積。
- Sheintuch, L., Rubin, A., & Ziv, Y. (2022). Bias-free estimation of information content in temporally sparse neuronal activity. *PLOS Computational Biology*, 18(2), e1009832. https://doi.org/10.1371/journal.pcbi.1009832 — 顯示樣本數少時，天真的資訊量估計會偏高。
- Mamad, O., Stumpp, L., McNamara, H. M., Ramakrishnan, C., Deisseroth, K., Reilly, R. B., & Tsanov, M. (2017). Place field assembly distribution encodes preferred locations. *PLOS Biology*, 15(9), e2002365. https://doi.org/10.1371/journal.pbio.2002365 — 報告偏好位置上的場累積，並討論過度取樣這一混淆因素。
- Grieves, R. M., Duvelle, É., & Taube, J. S. (2026). Hippocampal place cells map terrain geometry independently of behavior. *Science Advances*, 12(23), eadz9893. https://doi.org/10.1126/sciadv.adz9893 — 顯示場會沿地形等高線延伸，而非跟隨動物的移動偏好。
