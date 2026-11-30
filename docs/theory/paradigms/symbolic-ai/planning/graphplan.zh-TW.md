---
translation_reviewed: 2026-11-18
---

# GraphPlan

GraphPlan 是一種古典規劃器，它建立分層的規劃圖，記錄可能成立的事實與動作以及互斥資訊，然後從後向前在圖上搜尋有效的計畫。本頁是[自動規劃](index.md)的一部分。

## 概述

在 STRIPS 式規劃中，前向搜尋可能很慢，因為狀態數量迅速增加。GraphPlan 避免逐一列舉狀態。它建立一個緊湊的圖，過度近似每一步可能成立的事實，並利用這個圖來修剪計畫搜尋。Blum 與 Furst（1997）顯示，此方法在基準問題上明顯快於當時的規劃器。

## 關鍵概念

- **事實層**：第 \(i\) 步後可能成立的事實集合。
- **動作層**：第 \(i\) 步時所有前置條件都可能同時成立的動作集合。
- **互斥（mutex）**：不能同時成立、或不能同時執行的一對事實或動作。互斥關係會沿圖傳播，使後向搜尋更有效率。
- **趨於平穩**：圖在相鄰層之間不再改變的時候。此後事實與互斥關係均不再改變。若目標仍缺少或互斥，可以判定失敗；否則抽取終止測試還須追蹤失敗目標集合。

## 運作方式

演算法交替進行兩個步驟。

1. **擴展**：從初始事實出發，加入一個動作層，其中包含所有前置條件都在目前事實層中、且彼此不互斥的動作，再由其效果加入下一個事實層。每一層都會更新互斥關係。
2. **抽取**：當目標事實出現在某一層且彼此不互斥時，從後向前搜尋一組能達成這些目標的動作，並遞迴地在較早的層達成其前置條件。若抽取失敗，則繼續擴展並重試。當目標已出現且彼此不互斥時，圖趨於平穩本身不足以判定失敗；GraphPlan 還須檢查平穩層的失敗目標集合（no-goods）是否穩定。

第一次抽取發生於所有目標事實皆出現且彼此不互斥的最早層；抽取失敗時仍須繼續擴展。由於每一層可能包含多個平行執行的動作，計畫長度計的是層數，而非動作數。

*示意。*設有兩個動作 `move(A,B)` 與 `move(B,C)`，目標是從 `at(A)` 出發到達 `at(C)`。第一個事實層包含 `at(A)`，下一層加入 `at(B)`，第三層加入 `at(C)`。因此目標在兩個動作層之後出現，並抽取出一個兩步計畫。這個範例為示意，不是基準測試結果。

### 教學動畫：事實層擴展與反向計畫抽取

<img data-source-asset-urls src="../../../../assets/concept-animations/graphplan-layer-extraction-still.svg" data-motion-src="../../../../assets/concept-animations/graphplan-layer-extraction-motion.svg" data-still-src="../../../../assets/concept-animations/graphplan-layer-extraction-still.svg" alt="Graphplan 逐層擴展 F0、F1、F2，標示 F1 的互斥事實，最後向後追溯支持目標的兩個動作。" style="width:640px;min-width:640px;max-width:none;height:auto" />

動畫依序建立動作層與事實層；F₂ 完成後才從 At(C) 向前一層回溯支援，最後追蹤回 F₀。重播會清除示意層，並非撤銷已執行的計畫。

[GitHub 可直接閱讀的靜態規劃圖](../../../../assets/concept-animations/graphplan-layer-extraction-still.svg)

從 \(F_0=\{\mathrm{At}(A)\}\) 開始，**Move(A,B)** 讓 \(F_1\) 可能出現 \(\mathrm{At}(B)\)，而保持事實的 no-op 動作使 \(\mathrm{At}(A)\) 仍是**另一個可能成立的事實**。但 \(F_1\) 的這兩個事實互斥（mutex）：移動動作會刪除 \(\mathrm{At}(A)\)，所以兩種支持動作不能同時選取。下一次擴展透過 **Move(B,C)** 使 \(\mathrm{At}(C)\) 出現在 \(F_2\)。橘色反向軌跡先從目標 **At(C)** 選取支持動作 **Move(B,C)**，它要求 F1 的 **At(B)**；再從 **At(B)** 選取 **Move(A,B)**，它要求 F0 的 **At(A)**。因此，抽取出的**正向執行順序**是 **Move(A,B)**，接著 **Move(B,C)**。把反向支持關係拆成可換行的兩個因果步驟，可避免狹窄螢幕上的長式子溢位，也更清楚區分「反向抽取」與「正向執行」。虛線示意保持事實的支持關係；**為維持可讀性，圖中省略部分 no-op 動作與互斥邊**。規劃圖的事實層代表「可能成立的事實」聯集，**並非一個可同時成立的世界狀態**。

圖中事實、連線與時間都是**人工教學示意，並非規劃器效能實測**。MkDocs 網站提供支援鍵盤的**播放／暫停**按鈕；偏好減少動態效果者預設看到靜態圖。本圖為原創 **CC BY-SA 4.0** 教學視覺，依據下方 Blum 與 Furst（1997）的原始論文製作。

### 互動計算：事實層聯集與互斥目標

<div class="planning-lab" data-planning-lab="graphplan" data-lang="zh-TW">
  <p>停用 JavaScript 時，上方仍提供可在 GitHub 直接閱讀的原創靜態規劃圖。</p>
</div>

逐步檢視 **F0**（At(A)）、**F1**（At(A) 或 At(B)）及 **F2**（At(A)、At(B) 或 At(C)）。這些是不同可能狀態的事實聯集，並不表示位置可以同時成立。本實驗從兩個基底動作 **Move(A,B)**、**Move(B,C)** 及保持不變的 no-op 支持，重新推導每一事實層。選取目標 **At(C)**，可向後抽取 Move(A,B) → Move(B,C)；選取共同目標 **At(A) + At(B)**，則會發現兩個事實雖各自出現在事實層中，卻**不可能同時成立**。此人工世界只有**一台機器人且同時只能位於一個位置**，因此互斥可直接由位置不變量確定；紅色標記並不是一般化的 Graphplan 互斥傳播演算法。事實層是多個可能狀態的事實聯集，**不是可同時成立的單一世界狀態**。所有運算及計畫都是示意，不是規劃器效能實測；支援鍵盤、減少動態效果與手機水平捲動。

### 教學動畫：競爭需求

<div class="reviewed-motion-scroll graphplan-mutex-scroll" role="region" tabindex="0" aria-label="事實 p 與 q 的互斥傳播至分別需要這兩個事實的動作 A 與 B。" style="max-width:100%;overflow-x:auto;overscroll-behavior-inline:contain">
  <img data-source-asset-urls src="../../../../assets/concept-animations/graphplan-competing-needs-still.svg" data-motion-src="../../../../assets/concept-animations/graphplan-competing-needs-motion.svg" data-still-src="../../../../assets/concept-animations/graphplan-competing-needs-still.svg" alt="事實 p 與 q 的互斥傳播至分別需要這兩個事實的動作 A 與 B。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 靜態預覽：競爭需求](../../../../assets/concept-animations/graphplan-competing-needs-still.svg)

若 A 需要 p、B 需要 q，且 p 與 q 在此事實層互斥，則 A 與 B 在下一個動作層互斥，即使兩個動作各自都出現在該層。橘色標記追蹤限制的傳播，而非世界狀態轉移。動作互斥的另外兩種原因是不一致效果（一個動作刪除另一個動作的新增效果）與干擾（一個動作刪除另一個動作的前置條件）。

### 教學動畫：不一致支持

<div class="reviewed-motion-scroll graphplan-mutex-scroll" role="region" tabindex="0" aria-label="較早層的四組支持動作皆互斥；較晚層的 A2 與 B2 相容，使事實互斥解除。" style="max-width:100%;overflow-x:auto;overscroll-behavior-inline:contain">
  <img data-source-asset-urls src="../../../../assets/concept-animations/graphplan-inconsistent-support-still.svg" data-motion-src="../../../../assets/concept-animations/graphplan-inconsistent-support-motion.svg" data-still-src="../../../../assets/concept-animations/graphplan-inconsistent-support-still.svg" alt="較早層的四組支持動作皆互斥；較晚層的 A2 與 B2 相容，使事實互斥解除。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 靜態預覽：不一致支持](../../../../assets/concept-animations/graphplan-inconsistent-support-still.svg)

A1、A2 支持 p，B1、B2 支持 q。矩陣儲存格表示動作配對的互斥關係。較早層的所有配對皆互斥，因此 p 與 q 因不一致支持而互斥。較晚的示意層中，只要一組相容的配對（A2、B2），就足以解除此互斥，前提是兩個事實並非彼此的直接否定。同一個動作若同時新增兩個事實，也是相容的支持。沒有成對互斥並不代表任意較大的目標集合必然可達；計畫抽取仍須找出一致的計畫。矩陣僅示意規則，並非完整的基底規劃領域。

兩圖皆為原創 CC BY-SA 4.0 教學視覺，依據下方 Blum 與 Furst（1997）的論文製作。算例與時間均為示意，並非規劃器效能實測。MkDocs 提供支援鍵盤的播放／暫停控制；偏好減少動態效果的讀者預設看到靜態預覽。窄螢幕可聚焦圖形區域或觸控水平捲動。

### 教學動畫：成對相容不等於共同可達

<div class="reviewed-motion-scroll graphplan-mutex-scroll" role="region" tabindex="0" aria-label="三組成對目標各自通過檢查，但 A 與 B 用完兩項資源，使同一動作層的 C 無法取得資源。" style="max-width:100%;overflow-x:auto;overscroll-behavior-inline:contain">
  <img data-source-asset-urls src="../../../../assets/concept-animations/graphplan-joint-goals-still.svg" data-motion-src="../../../../assets/concept-animations/graphplan-joint-goals-motion.svg" data-still-src="../../../../assets/concept-animations/graphplan-joint-goals-still.svg" alt="三組成對目標各自通過檢查，但 A 與 B 用完兩項資源，使同一動作層的 C 無法取得資源。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 靜態預覽：成對與共同目標](../../../../assets/concept-animations/graphplan-joint-goals-still.svg)

假設 A、B、C 起初皆不成立，且能新增各目標的動作只能消耗初始可用的兩項資源事實 R1 或 R2 之一（每個動作要求並刪除選定的資源，且只新增一個目標），共六個基底支持動作。每一對目標皆有兩組不互斥的支持配置，因為兩個動作可消耗不同資源。然而，在第一個後繼事實層同時支持三個目標需要三個動作，其中至少兩個會消耗相同資源，因干擾而互斥。橘色游標先掃描成對檢查，再掃描兩個可用資源位置。僅憑此層抽取失敗，不能一般化地證明整個問題無解。只有在所有支持替代方案皆失敗後，才能將該目標集合記為此層的 no-good，而非第一次選擇失敗便記錄。

### 教學動畫：支持動作選擇與回溯

<div class="reviewed-motion-scroll graphplan-mutex-scroll" role="region" tabindex="0" aria-label="反向選擇先嘗試以 A1 支持 p、B1 支持 q，拒絕互斥組合，再將 A1 改為相容的 A2。" style="max-width:100%;overflow-x:auto;overscroll-behavior-inline:contain">
  <img data-source-asset-urls src="../../../../assets/concept-animations/graphplan-support-backtrack-still.svg" data-motion-src="../../../../assets/concept-animations/graphplan-support-backtrack-motion.svg" data-still-src="../../../../assets/concept-animations/graphplan-support-backtrack-still.svg" alt="反向選擇先嘗試以 A1 支持 p、B1 支持 q，拒絕互斥組合，再將 A1 改為相容的 A2。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 靜態預覽：支持動作回溯](../../../../assets/concept-animations/graphplan-support-backtrack-still.svg)

另一個示意抽取步驟中，p 有 A1、A2 兩個候選支持動作，q 僅有 B1。A1 與 B1 互斥，A2 與 B1 則不互斥。第一次選取 A1 並遇到 B1 的衝突後，抽取程序回溯至 A2，與 B1 形成相容的候選集合。箭頭由目標指向候選支持動作（反向搜尋，而非正向效果）。此步驟只解決動作層的選擇，仍須遞迴確認這些動作的前置條件聯集能在前一事實層達成。綠色外框代表候選集合，不是完整有效的計畫。

兩圖皆為原創 CC BY-SA 4.0 教學視覺，使用人工算例示意下方 Blum 與 Furst（1997）描述的反向搜尋，並非規劃器效能實測。可使用既有的鍵盤可操作播放／暫停控制；偏好減少動態效果的讀者可閱讀靜態預覽；窄螢幕可聚焦或觸控水平捲動圖形區域。

### 教學動畫：依事實層索引的失敗目標集合快取

<div class="reviewed-motion-scroll graphplan-mutex-scroll" role="region" tabindex="0" aria-label="F1 的目標集合 A、B、C 經完整搜尋失敗後存入快取；重複的 F1 查詢可剪枝，F3 則是不同索引，若通過其他檢查仍須搜尋。" style="max-width:100%;overflow-x:auto;overscroll-behavior-inline:contain">
  <img data-source-asset-urls src="../../../../assets/concept-animations/graphplan-nogood-cache-still.svg" data-motion-src="../../../../assets/concept-animations/graphplan-nogood-cache-motion.svg" data-still-src="../../../../assets/concept-animations/graphplan-nogood-cache-still.svg" alt="F1 的目標集合 A、B、C 經完整搜尋失敗後存入快取；重複的 F1 查詢可剪枝，F3 則是不同索引，若通過其他檢查仍須搜尋。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 靜態預覽：失敗目標集合快取](../../../../assets/concept-animations/graphplan-nogood-cache-still.svg)

在 F1 的某個目標集合經窮盡搜尋確認不可達後，GraphPlan 記錄（F1、{A, B, C}）這個配對。另一分支若再次要求 F1 的同一集合，即可直接回溯。若在 F3 要求相同目標集合，則不符合此索引；若通過通常的事實存在與互斥檢查，仍須搜尋。快取未命中並不是可達性證明。本例獨立示意精確索引查詢規則，並未主張前述資源算例到了 F3 即有解。Blum 與 Furst（1997）第 3.2.1 節描述了這種依層記憶化。

### 教學動畫：共享前置條件的目標回歸

<div class="reviewed-motion-scroll graphplan-mutex-scroll" role="region" tabindex="0" aria-label="反向箭頭為 p、q 選取 A、B，再追蹤至前一事實層的共享前置條件 v 與不同前置條件 u、w。" style="max-width:100%;overflow-x:auto;overscroll-behavior-inline:contain">
  <img data-source-asset-urls src="../../../../assets/concept-animations/graphplan-goal-regression-still.svg" data-motion-src="../../../../assets/concept-animations/graphplan-goal-regression-motion.svg" data-still-src="../../../../assets/concept-animations/graphplan-goal-regression-still.svg" alt="反向箭頭為 p、q 選取 A、B，再追蹤至前一事實層的共享前置條件 v 與不同前置條件 u、w。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 靜態預覽：共享前置條件的回歸](../../../../assets/concept-animations/graphplan-goal-regression-still.svg)

假設已選取的不互斥動作 A、B 分別新增 p、q，並要求集合 {u, v}、{v, w}，且兩者皆不刪除對方的前置條件或新增效果。前一層的目標集合是聯集 {u, v, w}，並非四個元素的多重集合：兩個動作要求的是同一個事實 v。動畫反向追蹤依賴並標示共享事實，但不代表三個事實已可共同達成；仍須遞迴抽取以確認其合取可達，失敗時重新考慮所選動作集合。參見 Blum 與 Furst（1997）第 3.2 節。

兩圖皆為原創 CC BY-SA 4.0 示意，並非規劃器效能實測。MkDocs 提供鍵盤可操作的播放／暫停控制；偏好減少動態效果的讀者預設看到靜態預覽。窄螢幕可聚焦或觸控水平捲動圖形區域。

## 變體

- **平行計畫**：標準 GraphPlan 找的是平行步數最少的計畫，而非動作數最少的計畫。
- **以圖為基礎的啟發式**：同一個規劃圖可以為啟發式搜尋提供到目標距離的估計，例如鬆弛計畫啟發式（Bonet 與 Geffner，2001；Hoffmann 與 Nebel，2001）。
- **後續的規劃圖規劃器**沿用同樣的想法，並改進互斥推理與抽取方式。

## 結果與限制

- 對固定的層數而言，規劃圖的大小是多項式的，因此避免了列舉完整的狀態空間。
- Blum 與 Furst（1997）報告 GraphPlan 解決基準問題的速度，明顯快於它所比較的規劃器。
- 在物件很多的領域，規劃圖仍可能變得很大，而計算互斥關係的成本也高。
- 以動作總數衡量的計畫最佳性無法保證，因為抽取是最小化平行步數。

## 應用

- **基準規劃**：GraphPlan 是最早能快速解決許多標準基準問題的規劃器之一，並為後來的規劃器設定了方向。
- **搜尋的啟發式**：規劃圖為基於搜尋的規劃器提供距離估計（Blum 與 Furst，1997）。
- **教學**：清楚說明如何以鬆弛的問題視角驅動實用演算法。

## 開放問題

- 互斥資訊只是近似的，更好的互斥推理能提升效能，但也增加成本。
- 以動作總成本而非平行步數來找出好的計畫，需要不同的抽取方法。

## 參考文獻

### 奠基性論文

- Blum, A. L. & Furst, M. L. (1997). Fast planning through planning graph analysis. *Artificial Intelligence* 90(1–2), 281–300. https://doi.org/10.1016/S0004-3702(96)00047-1 — 提出 GraphPlan，並報告其在基準問題上的效能。
- Fikes, R. E. & Nilsson, N. J. (1971). STRIPS: A new approach to the application of theorem proving to problem solving. *Artificial Intelligence* 2(3–4), 189–208. https://doi.org/10.1016/0004-3702(71)90010-5 — GraphPlan 所解決的 STRIPS 問題。
- Bonet, B. & Geffner, H. (2001). Planning as heuristic search. *Artificial Intelligence* 129(1–2), 5–33. https://doi.org/10.1016/S0004-3702(01)00108-4 — 把以圖為基礎的鬆弛與規劃啟發式連結起來。

### 綜述與教科書

- Helmert, M. (2006). The Fast Downward planning system. *Journal of Artificial Intelligence Research* 26, 191–246. https://doi.org/10.1613/jair.1705 — 說明由鬆弛問題導出的啟發式，與規劃圖所編碼的鬆弛密切相關。
- Hoffmann, J. & Nebel, B. (2001). The FF planning system: fast plan generation through heuristic search. *Journal of Artificial Intelligence Research* 14, 253–302. https://doi.org/10.1613/jair.855 — 以鬆弛計畫建立規劃圖來估計到目標的距離，與 GraphPlan 所建立的結構相同。
- Russell, S. & Norvig, P. *Artificial Intelligence: A Modern Approach*, 4th ed. Pearson. http://aima.cs.berkeley.edu/ — 教科書對規劃圖與 GraphPlan 的介紹。
