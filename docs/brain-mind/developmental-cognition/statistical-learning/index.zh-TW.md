---
translation_reviewed: 2026-10-28
related:
- brain-mind/language-in-brain
- brain-mind/cognitive-science
tags:
- psychology
- development
- language
aliases:
  - Saffran 1996
  - 嬰兒的統計學習
  - 轉移機率
---

# 嬰兒的統計學習（Saffran、Aslin 與 Newport，1996）

Saffran、Aslin 與 Newport（1996）顯示，八個月大的嬰兒只聽幾分鐘，就能在連續語音中辨識出類似詞的單位。嬰兒聽到的是一串音節，中間沒有停頓，也沒有重音標示詞的邊界。接著，他們能分辨哪些音節序列的轉移機率高（也就是一個音節可靠地接在另一個音節之後），哪些則不然。結果顯示，嬰兒會從輸入的統計規律中抽取結構，這是語言習得統計學習觀點的基礎之一。

本頁是[發展認知與兒童如何學習](../index.md)的子頁。上層頁面提供概述，本頁說明方法與證據。

## 問題

語音是連續的聲音，嬰兒必須先找出詞從哪裡開始、到哪裡結束，才會知道這些詞的意思。早期的理論依賴重音、停頓或詞彙意義，而這些線索並不總是可得。問題在於，聲音流本身的統計規律是否就足以提供嬰兒所需的切分線索。

## 方法

研究者讓嬰兒先熟悉一串連續的音節，這串音節由幾個無意義的詞以隨機順序串接而成。在這串音節中，同一個詞內的音節彼此高機率相接，跨越詞界的音節則不然。短暫的接觸之後，嬰兒接受兩組音節序列的測試：一組是串流中曾是一個詞的序列，另一組則跨越了詞界。

步驟如下：

1. 給嬰兒聽一串連續的音節，沒有停頓，也沒有重音標示詞的邊界。
2. 調整轉移機率，讓同一個詞內的音節可靠地相接，而跨越詞界的音節則不然。
3. 測試嬰兒對串流中曾是一個詞的序列，以及跨越詞界的序列的反應。
4. 比較聽的時間，看嬰兒認出的是哪一組序列。

第 2 步使統計成為唯一的線索。設計去除了重音與停頓，因此任何偏好都必然來自轉移結構。

### 視覺直覺：從音節串流到轉移機率

<div class="concept-motion-scroll" role="region" tabindex="0" aria-label="水平捲動教學圖" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img data-source-asset-urls="true" src="../../../assets/concept-animations/stat-learning-transition-counts-still.svg" data-motion-src="../../../assets/concept-animations/stat-learning-transition-counts-motion.svg" data-still-src="../../../assets/concept-animations/stat-learning-transition-counts-still.svg" alt="雙音節視窗依序計數：ba 到 di 兩次、di 到 ku 一次、ku 到 ba 一次、di 到 pa 一次。依各自的後續觀察總數正規化，得到 1、0.5、1、0.5。" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。* 在六個音節的串流 `ba di ku ba di pa` 上滑動雙音節視窗。每一組相鄰音節貢獻一次計數，藍色長條隨觀察累積而增長。計數完成後，以各配對首音節的所有已觀察後續轉移次數為分母（最後一個音節沒有觀察到後續音節）。估計結果為 ba→di = 2/2、di→ku = 1/2、ku→ba = 1/1、di→pa = 1/2。此樣本刻意設得很小：較低的條件機率可作為候選詞界線索，但不能證明詞界；僅一次觀察得到的機率 1 也不代表高度確定。長條增長只是離散計數的視覺揭露，不表示分數次計數。這是合成串流，不是原論文的刺激或嬰兒實測資料。

在 MkDocs 網站使用播放／暫停（控制項可按 Enter 或空白鍵）；聚焦圖形區域後可用方向鍵水平捲動，窄螢幕也可左右滑動。[GitHub 靜態預覽](../../../assets/concept-animations/stat-learning-transition-counts-still.svg)呈現完成後的算例。

### 視覺直覺：相同次數，不同條件機率

<div class="concept-motion-scroll" role="region" tabindex="0" aria-label="水平捲動教學圖" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img data-source-asset-urls="true" src="../../../assets/concept-animations/stat-learning-matched-frequency-still.svg" data-motion-src="../../../assets/concept-animations/stat-learning-matched-frequency-motion.svg" data-still-src="../../../assets/concept-animations/stat-learning-matched-frequency-still.svg" alt="A 到 B 與 C 到 D 的目標觀察皆為兩次，但各自的後續觀察總數為二與四，因此條件機率分別為 1.00 與 0.50。" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。* 兩個情境具有相同的目標配對次數：A 後接 B 兩次，C 後接 D 兩次、E 兩次。藍色方塊代表目標後續音節，灰色方塊代表其他後續音節。全部觀察揭露後，除以各情境的總數：2/2 = 1.00 與 2/4 = 0.50。青綠色長條的增長是最終比例的視覺揭露，而非隨時間變動的機率估計。此例說明相同的原始出現次數不一定具有相同的條件機率。Aslin、Saffran 與 Newport（1998）以出現次數相同、轉移機率不同的詞與跨界部分詞檢驗此區別。圖中的符號與計數均為示意，不是該研究的語料或實驗結果，也不能據此確定嬰兒內部使用的演算法。

在 MkDocs 網站使用播放／暫停（控制項可按 Enter 或空白鍵）；聚焦圖形區域後可用方向鍵水平捲動，窄螢幕也可左右滑動。[GitHub 靜態預覽](../../../assets/concept-animations/stat-learning-matched-frequency-still.svg)呈現完成後的算例。

## 結果

論文指出，經過幾分鐘的接觸後，八個月大的嬰兒對熟悉的類詞序列，與對跨界序列的聆聽方式不同。本頁所用的摘要中，這些結果是定性的。引用具體數值前，請查閱全文。

## 限制

- 刺激是人工的，使用無意義的詞，因此推廣到自然語音需要另外的證據。
- 這項任務顯示的是偵測統計結構的能力，並非理解詞彙或文法。
- 效果大小以及它隨時間的持續性，取決於接觸與測試的細節。

## 與其他主題的關聯

- **大腦中的語言**：成人語言系統如何處理語音切分，見[大腦中的語言](../../language-in-brain/index.md)。
- **注視時間範式**：測試嬰兒物體知識所用的方法，見 [Baillargeon 等人（1985）](../violation-of-expectation/index.md)。
- **複雜度**：嬰兒偏好中等複雜度的發現，見 [Kidd 等人（2012）](../index.md)，摘要於上層頁面。
- **認知科學**：統計學習如何與成人認知相關，見[認知科學](../../cognitive-science/index.md)。

## 開放問題

- **統計學習能走多遠？** 它能很好地解釋語音切分，但它是否能延伸到文法、意義與抽象規則，仍有爭議。
- **統計學習是否與核心知識分離？** 兩者可能使用不同的機制，它們之間的互動仍在研究中。

## 參考文獻

### 開創性論文

- Saffran, J. R., Aslin, R. N. & Newport, E. L.（1996）。Statistical learning by 8-month-old infants. *Science*。https://doi.org/10.1126/science.274.5294.1926 — 顯示嬰兒能從連續音節流的轉移機率中辨識出類詞單位。
- Aslin, R. N.、Saffran, J. R. 與 Newport, E. L.（1998）。Computation of conditional probability statistics by 8-month-old infants. *Psychological Science*, 9(4), 321–324。https://doi.org/10.1111/1467-9280.00063 — 控制測試詞與跨界部分詞的出現次數，以區分轉移機率對語音切分的貢獻。
- Baillargeon, R., Spelke, E. S. & Wasserman, S.（1985）。Object permanence in five-month-old infants. *Cognition*。https://doi.org/10.1016/0010-0277(85)90008-3 — 另一項注視時間研究，探討嬰兒對物體的預期。

### 綜述與教科書

- Spelke, E. S. & Kinzler, K. D.（2007）。Core knowledge. *Developmental Science*。https://doi.org/10.1111/j.1467-7687.2007.00569.x — 統計學習所對照的核心知識觀點。
- Lake, B. M., Ullman, T. D., Tenenbaum, J. B. & Gershman, S. J.（2017）。Building machines that learn and think like people. *Behavioral and Brain Sciences*。https://doi.org/10.1017/S0140525X16001837 — 討論兒童如何從有限資料學習，以及這與機器學習的關係。
- Kidd, C., Piantadosi, S. T. & Aslin, R. N.（2012）。The Goldilocks effect: human infants allocate attention to visual sequences that are neither too simple nor too complex. *PLoS ONE*。https://doi.org/10.1371/journal.pone.0036399 — 顯示嬰兒會注意中等複雜度的序列，這與他們會抽取哪些統計規律有關。
