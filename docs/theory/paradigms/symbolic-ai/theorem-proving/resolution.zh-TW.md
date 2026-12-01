---
translation_reviewed: 2026-11-14
---

# 歸結

歸結是一種推理規則，從兩個含有互補文字的子句導出一個新子句。以歸結做反駁，是把陳述的否定加入公理後，推導出空子句，從而證明陳述。本頁是[自動定理證明](index.md)的一部分。

## 概述

邏輯陳述可以化為正規形式，也就是一組子句，每個子句是文字的析取。歸結就作用於這組子句。Robinson（1965）證明，單一規則加上變數的合一，對一階邏輯是反駁完備的：若一組子句不可滿足，反覆歸結最終會導出空子句。這讓自動證明器有了單一、機械化的推理規則。歸結仍是許多一階證明器的基礎，而子句形式至今仍是自動推理的標準輸入。

## 關鍵概念

- **文字與子句**：文字是原子或其否定，子句是文字的析取。一組子句理解為它們的合取。
- **互補文字**：一對互為否定的文字，例如 \(p\) 與 \(\neg p\)。
- **合一**：找出一組變數代換，使兩個原子相同。它使歸結能應用於一階子句。
- **空子句**：不含任何文字的子句，為假。導出它即證明該組子句不可滿足。
- **子句正規形式**：歸結之前，公式先化為合取範式，量詞以 skolem 化去除，再拆分為子句。這個轉換是證明器中標準的前處理步驟。

## 運作方式

從子句 \(C_1 = A\lor L\) 與 \(C_2 = B\lor\neg L'\)，若 \(\sigma\) 是 \(L\) 與 \(L'\) 的最一般合一子，則歸結式為

\[
(A\lor B)\sigma.
\]

從公理的子句與否定的目標子句出發，證明器反覆加入歸結式。當導出空子句時證明成功。策略控制要歸結哪些配對。支持集（set-of-support）策略要求至少一個父子句屬於支持集（通常以否定目標起始，再納入其衍生子句）；一般的完備性結論假設支持集之外的子句可滿足。線性歸結以先前的歸結式為其中一個父子句。一階反駁完備性需要適當的搜尋條件與因子化（或包含因子化的 Robinson 規則），而非任意反覆進行二元歸結。

**示例。**取子句 \(\neg p\lor q\) 與 \(p\)，以及否定的目標 \(\neg q\)。前兩個子句在 \(p\) 上歸結得到 \(q\)，再由 \(q\) 與 \(\neg q\) 歸結得到空子句，因此目標 \(q\) 得證。這是示意性的例子，並非來自特定系統。


### 動畫解說：三次歸結導出空子句

<div role="region" tabindex="0" aria-label="可水平捲動的概念動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/resolution-refutation-chain-still.svg" data-still-src="../../../../assets/concept-animations/resolution-refutation-chain-still.svg" data-motion-src="../../../../assets/concept-animations/resolution-refutation-chain-motion.svg" alt="命題歸結的三列推導：P 或 Q 與非 P 或 R 消去 P 得到 Q 或 R；搭配非 Q 消去 Q 得到 R；再搭配非 R 導出空子句。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>


#### 可操作實驗：逐次消去互補文字

<div data-aiwiki-lab="resolution" data-lang="zh-TW">
<p>完整互動推導請在 MkDocs 網站開啟；GitHub 上方保留完整靜態反駁圖。</p>
</div>

本實驗以原始子句 \((P\lor Q)\)、\((\neg P\lor R)\)、\((\neg Q)\)、\((\neg R)\) 做**命題歸結**。每一步由程式實際移除選定的互補文字並組合剩餘文字；空子句代表整個原始子句集合無法同時滿足，**不**是測量證明器的搜尋時間，也不展示一階合一。

控制：**播放／暫停、上一步、下一步、時間軸拖曳、0.5×／1×／2× 速度、重設**。原生控制可用鍵盤操作；偏好降低動態效果時預設靜止，可自行逐步檢視。

每一列左側是**兩個父子句**，右側是**歸結後的子句**。紫色游標依序示範消去互補文字：\((P\lor Q)\) 與 \((\neg P\lor R)\) 得到 \(Q\lor R\)；再和 \(\neg Q\) 歸結得到 \(R\)；最後和 \(\neg R\) 歸結得到**空子句** \(\square\)。因此四個起始子句的**合取不可滿足**。上一列推得的子句會在下一列重複用作父子句。

這是**人工設計的命題邏輯證明**，不是實際證明器執行軌跡、效能數據，也沒有展示一階邏輯的合一程序。手機閱讀時可聚焦圖像區塊並水平捲動，避免把圖內標籤縮到難以辨識。

MkDocs 版支援滑鼠或鍵盤操作**播放／暫停**；降低動態效果與 GitHub Markdown 會顯示完整的靜態反駁過程。本原創圖以 **CC BY-SA 4.0** 授權，對應下方 Robinson（1965）的歸結規則文獻。

### 動畫解說：一階合一與歸結

<div class="resolution-source-scroll" role="region" tabindex="0" aria-label="可水平捲動的一階歸結動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/resolution-unification-still.svg" data-still-src="../../../../assets/concept-animations/resolution-unification-still.svg" data-motion-src="../../../../assets/concept-animations/resolution-unification-motion.svg" alt="比對 P(x,f(y)) 與 P(a,f(b)) 的引數，將 x 代換為 a、y 代換為 b，再套用代換得到 Q(a) 或 R(b)。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

[完整靜態預覽](../../../../assets/concept-animations/resolution-unification-still.svg)

考慮 $P(x,f(y))\lor Q(x)$ 與 $\neg P(a,f(b))\lor R(b)$，其中 $a,b$ 是常數、$f$ 是一元函數符號，$x,y$ 是變數。一般情況下，應先將不同父子句的變數重新命名，使其互不共用。互補原子產生同時成立的方程式 $x=a$ 與 $f(y)=f(b)$；分解第二式得到 $y=b$。最一般合一子（MGU）為 $\sigma=\{x\mapsto a,y\mapsto b\}$。

將 $\sigma$ 套用至**整個**父子句，而不只是選定文字。移除合一後互補的 $P$ 文字，保留 $Q(a)\lor R(b)$。此歸結式是父子句的邏輯後果，不表示其中任一析取項單獨為真。

### 動畫解說：出現檢查（Occurs Check）

<div class="resolution-source-scroll" role="region" tabindex="0" aria-label="可水平捲動的一階歸結動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/resolution-occurs-check-still.svg" data-still-src="../../../../assets/concept-animations/resolution-occurs-check-still.svg" data-motion-src="../../../../assets/concept-animations/resolution-occurs-check-motion.svg" alt="比對 P(x,x) 與 P(y,f(y)) 得到 x 等於 y 及 x 等於 f(y)；代換後出現 y 等於 f(y)，因出現檢查而拒絕。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

[完整靜態預覽](../../../../assets/concept-animations/resolution-occurs-check-still.svg)

對互補的單位子句 $P(x,x)$ 與 $\neg P(y,f(y))$，引數方程式為 $x=y$ 與 $x=f(y)$。將 $x\mapsto y$ 套用至第二式得到 $y=f(y)$。出現檢查拒絕此代換：有限的語法項不可能等於包含自身的更大項。這是一階語法合一失敗，並非不可滿足性證明，也不是對任意模型中等式詮釋的主張。相對地，若將第二個原子換成 $P(y,y)$，則 $\{x\mapsto y\}$ 是可行的合一子。

這兩個人工算例對應 Robinson（1965，下方參考文獻）的合一與歸結規則，並非定理證明器的效能數據或實際執行軌跡。MkDocs 版可用滑鼠或鍵盤播放／暫停；窄螢幕可聚焦圖像區域並水平捲動。降低動態效果與 GitHub 皆提供完整靜態回退。本原創圖以 **CC BY-SA 4.0** 授權。

### 動畫解說：子句內因子化（Factoring）

<div class="resolution-source-scroll" role="region" tabindex="0" aria-label="可水平捲動的一階歸結動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/resolution-factoring-still.svg" data-still-src="../../../../assets/concept-animations/resolution-factoring-still.svg" data-motion-src="../../../../assets/concept-animations/resolution-factoring-motion.svg" alt="在同一子句內合一 P(x) 與 P(a)，將整個子句的 x 代換為 a（包含 Q(x)），最後合併重複的 P(a)。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

[完整靜態預覽](../../../../assets/concept-animations/resolution-factoring-still.svg)

對隱含全稱量化的子句 $P(x)\lor P(a)\lor Q(x)$，同極性的文字 $P(x)$ 與 $P(a)$ 的最一般合一子為 $\{x\mapsto a\}$。將代換套用至**全部**文字，得到 $P(a)\lor P(a)\lor Q(a)$，再移除重複文字，得到因子 $P(a)\lor Q(a)$。因子化是可靠的推理規則（因子為父子句的邏輯後果），但因子不一定與原本全稱量化的父子句等價，不應任意取代父子句。

### 動畫解說：變數標準化分離（Standardizing Apart）

<div class="resolution-source-scroll" role="region" tabindex="0" aria-label="可水平捲動的一階歸結動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/resolution-standardize-apart-still.svg" data-still-src="../../../../assets/concept-animations/resolution-standardize-apart-still.svg" data-motion-src="../../../../assets/concept-animations/resolution-standardize-apart-motion.svg" alt="將右側父子句的 x 重新命名為 y，合一 x 與 f(y)，最後歸結得到 Q(f(y)) 或 R(y)。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

[完整靜態預覽](../../../../assets/concept-animations/resolution-standardize-apart-still.svg)

每個父子句都有獨立的隱含全稱量詞作用域。對 $P(x)\lor Q(x)$ 與 $\neg P(f(x))\lor R(x)$，先將第二個子句的變數重新命名為新的 $y$，再進行比對。此時方程式 $x=f(y)$ 的最一般合一子為 $\{x\mapsto f(y)\}$，歸結得到 $Q(f(y))\lor R(y)$。若誤將兩個父子句中同名的 $x$ 視為同一變數，反而會產生不正確的出現檢查失敗 $x=f(x)$。

兩者均為一階歸結及因子化的人工算例（Robinson，1965，見下方參考文獻），並非證明器執行軌跡或實測數值。MkDocs 版可播放／暫停；窄螢幕可聚焦圖像區域並水平捲動。降低動態效果及 GitHub 提供完整靜態預覽。原創圖以 **CC BY-SA 4.0** 授權。

## 變體

- **因子化**：把同一子句中經合一後相同的文字合併。
- **有序歸結**：限制可歸結的文字，以縮小搜尋空間。
- **等式推理的擴充**：解調（paramodulation）與疊加（superposition）加入等式的規則，這對許多數學問題是必要的。

## 結果與限制

- 含合一的歸結對一階邏輯是反駁完備的，這是 Robinson（1965）的核心結果。
- 搜尋可能迅速變大，因為會導出許多無關的子句。策略能控制這點，但無法消除。
- 一階有效性一般來說是不可判定的，因此證明器對可滿足的輸入可能永遠執行下去，而得不到可滿足性的證明。
- 對命題問題，歸結只是選項之一，實務上 DPLL 搜尋通常更有效率（Davis、Logemann 與 Loveland，1962）。

## 應用

- **邏輯程式設計**：Prolog 的求值基於一種受限形式的歸結。
- **自動證明搜尋**：許多一階證明器以搜尋策略實作歸結。
- **知識庫查詢**：以反駁回答關於邏輯事實的問題。

## 開放問題

- 能可靠地為大型問題找出短證明的策略，大多仍然依賴啟發式。
- 把歸結與學得的引導以及等式推理結合，是活躍的研究方向。

## 參考文獻

### 奠基性論文

- Robinson, J. A. (1965). A machine-oriented logic based on the resolution principle. *Journal of the ACM* 12(1), 23–41. https://doi.org/10.1145/321250.321253 — 提出含合一的歸結，並證明其反駁完備性。
- Davis, M. & Putnam, H. (1960). A computing procedure for quantification theory. *Journal of the ACM* 7(3), 201–215. https://doi.org/10.1145/321033.321034 — 早期的量化邏輯程序，其命題核心與歸結相關。
- Davis, M., Logemann, G. & Loveland, D. (1962). A machine program for theorem-proving. *Communications of the ACM* 5(7), 394–397. https://doi.org/10.1145/368273.368557 — 給出帶回溯的程序，是命題問題上歸結的另一種替代方法。

### 綜述與教科書

- de Moura, L. et al. (2015). The Lean theorem prover (system description). In *Automated Deduction — CADE-25*, Lecture Notes in Computer Science, 378–388. https://doi.org/10.1007/978-3-319-21401-6_26 — 描述結合互動式證明與自動化的現代證明器。
- Russell, S. & Norvig, P. *Artificial Intelligence: A Modern Approach*, 4th ed. Pearson. http://aima.cs.berkeley.edu/ — 歸結與一階推論的教科書說明。
- Kovács, L. & Voronkov, A. (2013). First-order theorem proving and Vampire. In *Computer Aided Verification*, Lecture Notes in Computer Science, 1–35. https://doi.org/10.1007/978-3-642-39799-8_1 — 介紹基於歸結的一階證明器，以及使其有效率的搜尋策略。
