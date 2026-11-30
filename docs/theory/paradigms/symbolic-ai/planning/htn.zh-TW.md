---
translation_reviewed: 2026-11-04
---

# 階層任務網路規劃

階層任務網路（HTN）規劃透過領域專屬的方法，反覆把高層任務分解為子任務，直到只剩下基本動作，從而找出計畫。本頁是[自動規劃](index.md)的一部分。

## 概述

像 [STRIPS](strips.md) 中的古典規劃器，只用基本動作在狀態上搜尋。HTN 規劃器則加入如何完成任務的知識。領域專家撰寫方法，也就是完成任務的食譜，規劃器再把它們展開。由於這些食譜使搜尋範圍大幅縮小，這種做法在實用系統中很常見。Georgievski 與 Aiello（2015）比較了 HTN 的各種形式化與規劃器。Ghallab 等人（2004）給出標準的表述。

## 關鍵概念

- **基本任務**：可直接執行的動作，其前置條件與效果與 STRIPS 相同。
- **複合任務**：不能直接執行，必須由方法分解的任務。
- **方法**：在特定條件下，把複合任務替換為子任務的規則。
- **任務網路**：一組帶有順序限制的任務，每個計畫都必須遵守這些限制。

## 運作方式

在採用前向狀態搜尋的全序 HTN 規劃器中，由待處理清單的第一個任務決定下一步操作。若為複合任務，選擇在目前假設狀態中適用的方法，並以其有序子任務替換該任務。若為基本任務，檢查前置條件、將效果套用至假設狀態、將動作加入試探性計畫，並移除該任務。持續處理直到清單為空。若分支失敗，還原選擇點並嘗試其他適用的替代方案。因此，方法選擇與基本動作的狀態轉移是交錯進行的，而非兩個分離的階段。

作為示意例子，「把包裹從 A 運到 C」這個任務可以有一個直接開車的方法，其子任務為裝貨、從 A 開到 C、卸貨。第二個方法在直達路線封閉時使用，可把任務拆成從 A 到 B 的運送，與從 B 到 C 的運送。規劃器會選擇適用的方法。

SHOP2 依動作日後的執行順序進行規劃，但其任務網路可以是偏序的（Nau 等人，2003，第 3.1.3、3.2 節）。在偏序中，選擇一個沒有尚未完成之前驅任務的任務。例如，若 Pack 與 Label 都必須先於 Dispatch，則 Pack → Label → Dispatch 與 Label → Pack → Dispatch 皆滿足順序限制。仍須檢查各動作的狀態前置條件；順序限制本身不保證可執行性，也不代表動作並行執行。

### 教學動畫：有序任務分解

<div class="reviewed-motion-scroll htn-motion-scroll" role="region" tabindex="0" aria-label="有序任務分解：可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/htn-ordered-decomposition-still.svg" data-motion-src="../../../../assets/concept-animations/htn-ordered-decomposition-motion.svg" data-still-src="../../../../assets/concept-animations/htn-ordered-decomposition-still.svg" alt="Deliver 分解為 Load、Travel、Unload，Travel 再分解為 Drive AB 與 Drive BC，保留基本任務及其順序。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可直接閱讀的靜態預覽](../../../../assets/concept-animations/htn-ordered-decomposition-still.svg)

藍色軌跡依序呈現兩次複合任務替換：**Deliver** 先分解為有序清單 Load、Travel、Unload，再將 **Travel** 分解為 Drive AB、Drive BC。綠色方框代表基本任務，虛線表示兩種任務表示中保留的基本任務。最終序列為 Load → Drive AB → Drive BC → Unload。在 SHOP2 式的全序特例中，規劃器依計畫順序處理基本動作、更新假設狀態，再檢查後續方法或動作的條件。本圖呈現分解結構，並不表示所有方法條件都在執行任何基本動作之前檢查。方法指定允許的任務細化方式，本身不是可執行的動作。作為本圖的狀態相依變體，假設 Travel 方法要求包裹已裝載，其適用條件在 A 地的初始狀態不成立，模擬 Load 後才成立，並在 Travel 抵達待處理清單最前端時檢查。若在模擬 Load 之前就拒絕 Travel，會錯誤剪除可行的細化方式。

### 教學動畫：狀態相依的方法適用條件

<div class="reviewed-motion-scroll htn-motion-scroll" role="region" tabindex="0" aria-label="狀態相依的方法適用條件：可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/htn-state-dependent-guard-still.svg" data-motion-src="../../../../assets/concept-animations/htn-state-dependent-guard-motion.svg" data-still-src="../../../../assets/concept-animations/htn-state-dependent-guard-still.svg" alt="包裹初始位於卡車外，Travel 的已裝載條件不成立。Load 更新假設狀態後條件成立，Travel 細化為先 Drive AB 再 Drive BC。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可直接閱讀的靜態預覽](../../../../assets/concept-animations/htn-state-dependent-guard-still.svg)

沿著動畫軌跡，從假設過早檢查的結果，觀察 Load 的狀態更新，再到適用的方法。Travel 是複合任務，不是回傳計畫中的額外基本動作。圖中的條件不成立僅供對照：有序規劃器不會在處理前面的 Load 之前嘗試 Travel。

### 教學動畫：偏序任務的線性化

<div class="reviewed-motion-scroll htn-motion-scroll" role="region" tabindex="0" aria-label="偏序任務線性化：可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/htn-partial-order-still.svg" data-motion-src="../../../../assets/concept-animations/htn-partial-order-motion.svg" data-still-src="../../../../assets/concept-animations/htn-partial-order-still.svg" alt="Pack 與 Label 均須先於 Dispatch，兩者之間沒有順序限制；動畫依序呈現兩種線性化順序。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可直接閱讀的靜態預覽](../../../../assets/concept-animations/htn-partial-order-still.svg)

兩條指向 Dispatch 的箭頭是各自成立的順序限制，而非擇一分支。初始的兩個任務都符合順序要求，Dispatch 則必須等兩者完成後才符合要求。觀察圖下方的兩種線性化。這些是候選循序安排，並不保證各動作的狀態前置條件均成立。

### 教學動畫：方法回溯與狀態還原

<div class="reviewed-motion-scroll htn-motion-scroll" role="region" tabindex="0" aria-label="方法回溯：可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/htn-method-backtrack-still.svg" data-motion-src="../../../../assets/concept-animations/htn-method-backtrack-motion.svg" data-still-src="../../../../assets/concept-animations/htn-method-backtrack-still.svg" alt="試探性裝貨後發現直達路線阻斷，回溯還原 A 地的空車狀態，再以替代繞行方法將包裹送至 C。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可直接閱讀的靜態預覽](../../../../assets/concept-animations/htn-method-backtrack-still.svg)

假設卡車與包裹都在 A，AB、BC 道路開放，AC 封閉。第一個方法 M1 的適用條件未檢查 AC，提出 Load、Drive AC、Unload。Load 在假設狀態中成功，但 Drive AC 的前置條件不成立。橘色軌跡表示還原搜尋檢查點（卡車和包裹在 A、卡車為空）並捨棄試探性的計畫前綴。接著方法 M2 以 Load、Drive AB、Drive BC、Unload 成功送達。中間綠色方框為易讀性合併卸貨前的三個動作。若不還原假設狀態，第二次 Load 可能因包裹已標記為裝載而錯誤失敗。這是**搜尋回溯**，不是實際卸貨或逆轉已執行的機器人動作。

四圖皆為原創 **CC BY-SA 4.0** 教學視覺，依據下方既有 Nau 等人（2003）的有序 HTN 規劃文獻。狀態與路線皆為人工示意，非規劃器效能實測。MkDocs 網站可用支援鍵盤的**播放／暫停**控制切換動態與完整靜態解說；偏好減少動態效果的讀者會先看到靜態版本。 在窄螢幕上，可在各圖內水平滑動，或將焦點移至圖的區域後使用左右方向鍵；平移時仍可操作播放按鈕。

## 主要方法

- [STRIPS](strips.md)：HTN 規劃器所依賴的基本動作模型。HTN 並不取代它。
- [GraphPlan](graphplan.md)：不做分解的古典規劃，可用來對照方法提供了多少知識。

## 結果與限制

- 方法編碼了領域知識，因此在符合分解方式的問題上，規劃可以很快。代價是這些知識必須撰寫與維護（Nau 等人，2003）。
- 不完整或錯誤的方法可能使規劃器漏掉解。完備性取決於方法函式庫。
- 各種 HTN 形式化在表達力與計算複雜度上有所不同。Georgievski 與 Aiello（2015）比較了這些取捨，而它們取決於所選的形式化。

## 應用

- **物流與運輸**：搬運貨物的標準程序可寫成方法。
- **遊戲 AI 與機器人**：「清空房間」這類任務食譜很自然。
- **商業與工業流程**：規劃依循既有的文件化程序。

## 與其他頁面的連結

- [自動規劃](index.md)提供較廣的脈絡，包括古典與不確定規劃。
- [搜尋演算法](../search/index.md)：HTN 規劃器會搜尋任務分解的各種方式。
- [強化學習](../../reinforcement-learning/index.md)與 HTN 共享把長任務分解為子任務的想法，透過階層式方法實現。

## 開放問題

- 撰寫好的方法很費工。從計畫軌跡中學習方法是活躍但困難的問題。
- 把 HTN 分解與學得的模型、以及在真實環境中的行動結合，仍是研究問題（Ghallab 等人，2016）。

## 參考文獻

### 奠基性論文

- Nau, D. S., Au, T.-C., Ilghami, O., Kuter, U., Murdock, J. W., Wu, D. & Yaman, F. (2003). SHOP2: an HTN planning system. *Journal of Artificial Intelligence Research* 20, 379–404. https://doi.org/10.1613/jair.1141 — 介紹 SHOP2，一種依計畫順序分解任務的有序 HTN 規劃器。
- Ghallab, M., Nau, D. & Traverso, P. (2004). Hierarchical task network planning. In *Automated Planning: Theory and Practice*, 229–261. https://doi.org/10.1016/b978-155860856-6/50017-x — HTN 規劃形式定義的標準章節。

### 綜述與教科書

- Georgievski, I. & Aiello, M. (2015). HTN planning: overview, comparison, and beyond. *Artificial Intelligence* 222, 124–156. https://doi.org/10.1016/j.artint.2015.02.002 — HTN 形式化與規劃器的綜述與比較。
- Ghallab, M., Nau, D. & Traverso, P. (2016). *Automated Planning and Acting*. Cambridge University Press. https://doi.org/10.1017/CBO9781139583923 — 教科書，涵蓋 HTN 規劃與行動執行。
- Russell, S. & Norvig, P. *Artificial Intelligence: A Modern Approach*, 4th ed. Pearson. http://aima.cs.berkeley.edu/ — 關於規劃與任務分解的教科書背景。
