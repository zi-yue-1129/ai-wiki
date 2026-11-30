---
translation_reviewed: 2026-11-04
---

# DPLL

DPLL 程序判定一個合取範式的命題公式是否可滿足。它以回溯方式搜尋真值指派，並以單位傳播與純文字消去來修剪搜尋。本頁是[自動定理證明](index.md)的一部分。

## 概述

可滿足性（SAT）是命題邏輯最基本的判定問題，許多驗證與規劃問題都能化為它。若對所有指派做單純搜尋，時間會隨變數數量呈指數成長。DPLL 透過傳播每次選擇的後果來縮小搜尋。此程序之名取自 Davis、Putnam、Logemann 與 Loveland，他們的論文分別在 1960 年與 1962 年提出其核心想法。

## 關鍵概念

- **合取範式（CNF）**：子句的合取，每個子句是文字的析取。每個子句都是一項約束。
- **單位子句**：恰有一個未指派文字且其餘文字皆為假的子句。它迫使該文字為真。
- **單位傳播**：反覆指派被迫的文字並化簡子句。出現衝突（空子句）即表示目前的指派失敗。
- **純文字**：在剩餘子句中只以單一符號出現的文字。把它設為真不會失去可滿足性。

## 運作方式

在搜尋的每個節點，程序做三件事。

1. 施行單位傳播，直到沒有單位子句為止，或發現衝突。
2. 若有使用，施行純文字規則。
3. 若所有子句都被滿足，回傳可滿足。若發現衝突，回溯。否則選一個未指派的變數，先設為真並遞迴；若失敗，再設為假並遞迴。

若沒有任何分支導向解，該公式就是不可滿足的。分支變數的選擇與回溯策略對效能影響很大。Davis、Logemann 與 Loveland（1962）提出分割規則，後續研究則加入了變數選擇的啟發式。

### 動態範例：單位傳播、衝突與回溯

![DPLL 動畫：先決定 A 為真，傳播 B 後產生衝突，再回溯令 A 為假並由 C 為真滿足子句。](../../../../assets/concept-animations/dpll-backtrack-motion.svg)

[GitHub 可閱讀的回溯結果靜態圖](../../../../assets/concept-animations/dpll-backtrack-still.svg)

考慮示意 CNF 公式 \((\neg A\lor B)\land(\neg A\lor\neg B)\land(A\lor C)\)。此追蹤**未套用選用的純文字規則**。先決定 \(A=\mathrm{true}\)，第一個子句迫使 \(B=\mathrm{true}\)，第二個子句卻要求 \(B=\mathrm{false}\)，因此該分支產生衝突。DPLL **回溯並撤銷 B 在該分支的指派**。改令 \(A=\mathrm{false}\) 後，前兩個子句已滿足，第三個子句化為單位子句 \(C\)，迫使 \(C=\mathrm{true}\)。因此結果為 **SAT（可滿足）**，B 可以保持未指派。這是刻意簡化的**邏輯教學示意，並非求解器實測軌跡**，也沒有描繪 CDCL 的子句學習或非循序回溯。

MkDocs 網站可使用**播放／暫停**或鍵盤控制；GitHub 讀者可開啟靜態結果圖。本圖為原創 **CC BY-SA 4.0** 教學視覺，依據下方 Davis、Logemann 與 Loveland（1962）的 DPLL 原始文獻。

## 變體

- **衝突驅動的子句學習（CDCL）**分析每個衝突，學得一個能防止同樣衝突的新子句，並直接跳回（Marques-Silva 與 Sakallah，1999；Moskewicz 等人，2001）。現代 SAT 求解器即建立在其上。
- **重新啟動**會捨棄搜尋樹，帶著學得的資訊重新開始，有助於應付重尾的搜尋時間。
- **監視文字**是一種資料結構，監視每個非單位子句的兩個文字，以加速單位傳播（Moskewicz 等人，2001）。

### 動態解說：雙監視文字的移動

<div class="dpll-source-scroll" role="region" tabindex="0" aria-label="可水平捲動的 SAT 教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/dpll-watch-relocation-still.svg" data-still-src="../../../../assets/concept-animations/dpll-watch-relocation-still.svg" data-motion-src="../../../../assets/concept-animations/dpll-watch-relocation-motion.svg" alt="起初監視 A 與 B；A 為假後將其監視移至 C。B 隨後為假，使 C 被迫為真。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

[監視文字移動靜態預覽](../../../../assets/concept-animations/dpll-watch-relocation-still.svg)

以示意子句 $A\lor B\lor C$ 為例，起初監視 A 與 B。當決策或蘊涵使 A 為假，求解器檢查此子句；由於 C 不為假，因此將 A 的監視移至 C，保留對 B 的監視。當 B 隨後為假，已沒有其他不為假的替代文字，而另一個監視文字 C 尚未指派：此子句成為單位子句，迫使 C 為真。若另一個監視文字已為真，為假的監視文字可以保留。箭頭先表示監視位置移動，再表示單位傳播，並非改變子句本身。

一般而言，當監視文字變為假時，若另一個監視文字已為真即可略過此子句；否則搜尋不為假的替代文字。找不到時，由另一個監視文字判斷是單位傳播還是衝突。此機制避免重新檢查無關子句，並不代表完全無須檢查子句中的其他文字。此技術見下方 Moskewicz 等人（2001）的文獻。

### 動態解說：衝突學習與非時序回溯

<div class="dpll-source-scroll" role="region" tabindex="0" aria-label="可水平捲動的 SAT 教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/dpll-cdcl-backjump-still.svg" data-still-src="../../../../assets/concept-animations/dpll-cdcl-backjump-still.svg" data-motion-src="../../../../assets/concept-animations/dpll-cdcl-backjump-motion.svg" alt="層級 1 的 A 與層級 3 的 B 蘊涵 D；B 蘊涵 C，C 與 D 造成衝突。歸結原因子句學得非 A 或非 B，跳回層級 1 並迫使 B 為假。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

[衝突分析靜態預覽](../../../../assets/concept-animations/dpll-cdcl-backjump-still.svg)

考慮子句 $(\neg B\lor C)$、$(\neg A\lor\neg B\lor D)$ 與 $(\neg C\lor\neg D)$。在決策層級 1 指派 A 為真，在層級 2 指派無關的 X 為真（圖中省略），在層級 3 指派 B 為真。一種可能的傳播順序會先將 C 與 D 的真值加入待處理佇列，再處理其後果；最後一個子句因而產生衝突。移動標記先沿蘊涵邊傳播，再反向追溯原因。

將衝突子句與 C 的原因子句歸結，得到 $\neg B\lor\neg D$；再與 D 的原因子句歸結，得到 $\neg A\lor\neg B$。B 是此例的第一個唯一蘊涵點（first UIP），學得的子句恰有一個文字位於層級 3。求解器直接跳回層級 1（撤銷 X、B、C、D 的較高層級指派）；A 仍為真，因此學得的子句成為單位子句，立即迫使 B 在層級 1 為假。學得子句是原公式的邏輯後果，而非任意禁止決策。衝突分析與非時序回溯見下方 Marques-Silva 與 Sakallah（1999）的文獻。

兩項動畫為原創 **CC BY-SA 4.0** 人工邏輯算例，非實際求解器軌跡或效能量測。MkDocs 支援播放／暫停（含鍵盤操作）；降低動態效果模式與 GitHub 顯示完整靜態圖。窄螢幕可聚焦圖像區域後水平捲動。

### 動態解說：傳播佇列與指派軌跡

<div class="dpll-source-scroll" role="region" tabindex="0" aria-label="可水平捲動的 SAT 教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/dpll-propagation-queue-still.svg" data-still-src="../../../../assets/concept-animations/dpll-propagation-queue-still.svg" data-motion-src="../../../../assets/concept-animations/dpll-propagation-queue-motion.svg" alt="A 為真後迫使 B 為真，B 再迫使 C 為真；佇列頭指標沿指派軌跡前進至末端。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

[傳播佇列靜態預覽](../../../../assets/concept-animations/dpll-propagation-queue-still.svg)

考慮子句 $(\neg A\lor B)$ 與 $(\neg B\lor C)$，在層級 1 決定 A 為真。指派軌跡（trail）依序儲存已指派的文字，佇列頭指標則分隔已處理與待處理的指派。處理 A 時檢查包含已為假的文字 $\neg A$ 的子句，迫使 B 為真並將 B 附加至指派軌跡。處理 B 迫使 C 為真；處理 C 不會新增指派。指標抵達軌跡末端，表示單位傳播達到無衝突的固定點。三個指派均保留於層級 1，指標前進不代表撤銷指派。在監視文字實作中，只須處理相關的監視清單；若發現衝突，則提前終止本次傳播。

### 動態解說：重新啟動與保留學得子句

<div class="dpll-source-scroll" role="region" tabindex="0" aria-label="可水平捲動的 SAT 教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/dpll-restart-memory-still.svg" data-still-src="../../../../assets/concept-animations/dpll-restart-memory-still.svg" data-motion-src="../../../../assets/concept-animations/dpll-restart-memory-motion.svg" alt="重新啟動撤銷原本正層級的 A、B、X 指派，保留學得子句非 A 或非 B；再次決定 A 為真即迫使 B 為假。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

[重新啟動靜態預覽](../../../../assets/concept-animations/dpll-restart-memory-still.svg)

沿用前述衝突分析學得的子句 $\neg A\lor\neg B$。假設目前軌跡包含層級 1 的 A 為真、B 為假，以及層級 2 的無關變數 X 為真。完整重新啟動會回溯至決策層級 0，撤銷所有正層級指派。本例沒有根層級蘊涵，因此根軌跡為空。保留的學得子句不會隨指派軌跡被撤銷：再次選擇 A 為真時，立即迫使 B 為假。實務上根層級指派仍保留，學得子句可能因獨立的子句資料庫縮減策略而移除，新的決策亦不必重複先前順序。因此重新啟動不等於遺忘全部搜尋資訊（見下方 Moskewicz 等人，2001）。

兩項原創 **CC BY-SA 4.0** 動畫使用人工邏輯算例，並非求解器實測軌跡。MkDocs 支援播放／暫停及鍵盤操作；降低動態效果模式與 GitHub 顯示完整靜態圖。窄螢幕可聚焦圖像區域後水平捲動。

### 動態解說：由蘊涵產生的第一個 UIP

<div class="dpll-source-scroll" role="region" tabindex="0" aria-label="可水平捲動的 SAT 教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/dpll-first-uip-still.svg" data-still-src="../../../../assets/concept-animations/dpll-first-uip-still.svg" data-motion-src="../../../../assets/concept-animations/dpll-first-uip-motion.svg" alt="層級 3 的 B 蘊涵 U，U 再導向 C 與 D；A 亦支持 C。在 U 後切割衝突圖，學得非 A 或非 U，再跳回層級 1。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

[第一個 UIP 切割靜態預覽](../../../../assets/concept-animations/dpll-first-uip-still.svg)

考慮 $(\neg B\lor U)$、$(\neg A\lor\neg U\lor C)$、$(\neg U\lor D)$ 與 $(\neg C\lor\neg D)$。在層級 1 決定 A 為真，層級 2 指派無關的 X（圖中省略），層級 3 決定 B 為真。B 迫使 U 為真；U 與 A 共同迫使 C 為真，U 也迫使 D 為真。若先將 C、D 加入佇列再處理其後果，最後一個子句即產生衝突。與前例不同，第一個唯一蘊涵點（first UIP）是**由蘊涵產生的文字 U**，並非決策 B：從 B 到衝突的所有路徑都經過 U，但 C 或 D 各自都不具備此性質。

將衝突子句與 D 的原因子句歸結得到 $\neg C\lor\neg U$，再與 C 的原因子句歸結得到 $\neg A\lor\neg U$。虛線切割將 A 與 U 留在原因側；學得子句恰有一個目前層級的文字，因此 first-UIP 分析停止，不必再歸結 U 的原因。跳回層級 1 後 A 仍為真，學得子句迫使 U 為假（後續也迫使 B 為假）。此為人工衝突分析算例，依循下方 Marques-Silva 與 Sakallah（1999）及 Chaff（2001）的衝突學習架構。

### 動態解說：根層級矛盾

<div class="dpll-source-scroll" role="region" tabindex="0" aria-label="可水平捲動的 SAT 教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/dpll-root-conflict-still.svg" data-still-src="../../../../assets/concept-animations/dpll-root-conflict-still.svg" data-motion-src="../../../../assets/concept-animations/dpll-root-conflict-motion.svg" alt="根層級單位子句 A 與非 B 使非 A 或 B 為假；兩次歸結推得非 A 與空子句，證明不可滿足。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

[根層級衝突證明靜態預覽](../../../../assets/concept-animations/dpll-root-conflict-still.svg)

對 $A\land(\neg A\lor B)\land\neg B$ 而言，原始單位子句在決策層級 0 迫使 A 為真且 B 為假。不需任何決策，中間子句就已為假。不同於正層級的衝突，沒有其他決策可解除此矛盾，完整 SAT 求解器可以在此回傳 UNSAT。

若要給出明確的歸結證明，先將 $(\neg A\lor B)$ 與 $\neg B$ 對 B 歸結得到 $\neg A$，再與 A 歸結得到空子句 $\square$。動畫呈現這個小型證明，不表示每個求解器都會建立或輸出相同的證明軌跡（見下方 Robinson，1965）。

兩項動畫為原創 **CC BY-SA 4.0** 人工邏輯算例，並非求解器實測軌跡。MkDocs 支援播放／暫停與鍵盤操作；降低動態效果模式與 GitHub 顯示完整靜態圖。窄螢幕可聚焦圖像區域後水平捲動。

## 結果與限制

- 由於搜尋樹是有限的，此程序是完備的，並且一定會終止。
- 最壞情況下時間隨變數數量呈指數成長，這符合 NP 完全問題的預期。
- 最壞情況的理論與實務之間差距很大：現代求解器能處理包含數百萬子句的工業實例，但隨機的困難實例仍然很難。
- DPLL 以窮盡搜尋來證明不可滿足，因此證明可能很長；能產生證明的變體會記錄歸結步驟。

## 應用

- **硬體與軟體驗證**：把電路與程式編碼為 SAT，以檢查其性質。
- **規劃**：把有界的規劃問題編碼為 SAT 實例，使求解器找出指定長度的計畫。
- **排程與組態**：以 SAT 編碼的組合約束。

## 開放問題

- 為什麼 CDCL 求解器在結構化實例上表現如此好，而在隨機實例上失敗，目前只得到部分理解。
- 更好的變數選擇與學習啟發式，能使效能相差數個數量級，而其設計大多仍依經驗。

## 參考文獻

### 奠基性論文

- Davis, M. & Putnam, H. (1960). A computing procedure for quantification theory. *Journal of the ACM* 7(3), 201–215. https://doi.org/10.1145/321033.321034 — 提出 DPLL 所源自的基於歸結的程序。
- Davis, M., Logemann, G. & Loveland, D. (1962). A machine program for theorem-proving. *Communications of the ACM* 5(7), 394–397. https://doi.org/10.1145/368273.368557 — 給出含單位傳播的回溯程序，即 DPLL 演算法。
- Marques-Silva, J. P. & Sakallah, K. A. (1999). GRASP: a search algorithm for propositional satisfiability. *IEEE Transactions on Computers* 48(5), 506–521. https://doi.org/10.1109/12.769433 — 提出衝突驅動的子句學習與非時序回溯。
- Moskewicz, M. W., Madigan, C. F., Zhao, Y., Zhang, L. & Malik, S. (2001). Chaff: engineering an efficient SAT solver. In *Proceedings of the 38th Design Automation Conference*, 530–535. https://doi.org/10.1145/378239.379017 — 介紹 Chaff 求解器，使雙監視文字與子句學習在實務上變得高效。
- Robinson, J. A. (1965). A machine-oriented logic based on the resolution principle. *Journal of the ACM* 12(1), 23–41. https://doi.org/10.1145/321250.321253 — 提出歸結，產生證明的 SAT 求解器所依循的推理規則即以它為基礎。

### 綜述與教科書

- Russell, S. & Norvig, P. *Artificial Intelligence: A Modern Approach*, 4th ed. Pearson. http://aima.cs.berkeley.edu/ — 教科書對 SAT 與 DPLL 演算法的說明。
- de Moura, L. et al. (2015). The Lean theorem prover (system description). In *Automated Deduction — CADE-25*, Lecture Notes in Computer Science, 378–388. https://doi.org/10.1007/978-3-319-21401-6_26 — 描述結合互動式證明與自動化的證明器。
- Hales, T. et al. (2017). A formal proof of the Kepler conjecture. *Forum of Mathematics, Pi* 5. https://doi.org/10.1017/fmp.2017.1 — 依賴機械化證明檢查的大型形式化工作。
