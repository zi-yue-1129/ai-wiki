---
translation_reviewed: 2026-11-18
---

# STRIPS

STRIPS 是古典規劃的一種表示法，每個動作有前置條件列表、新增列表與刪除列表。狀態是事實的集合，動作在其前置條件都位於狀態中時才能套用。本頁是[自動規劃](index.md)的一部分。

## 概述

在 STRIPS 之前，規劃系統多依賴邏輯上的定理證明，既慢又難以控制。Fikes 與 Nilsson（1971）以受限的形式表示動作，使規劃成為對事實集合的搜尋。這種表示法夠小而有效率，也夠清楚而能被重複使用，之後成為包括 PDDL 在內的多種建模語言的基礎。

## 關鍵概念

- **前置條件**：動作套用前必須成立的事實。
- **新增列表**：動作之後會成立的事實。
- **刪除列表**：動作之後會不成立的事實。未被提及的事實假設不變，這就是封閉世界與框架假設。
- **動作模式**：帶有變數的動作，由問題中的物件實例化。

## 運作方式

設 \(s\) 為狀態（事實的集合），動作 \(a\) 有前置條件 \(\mathrm{pre}(a)\)、新增列表 \(\mathrm{add}(a)\) 與刪除列表 \(\mathrm{del}(a)\)。當 \(\mathrm{pre}(a)\subseteq s\) 時，動作在 \(s\) 中可以套用。其後繼狀態為

\[
\gamma(s,a) = \left(s\setminus \mathrm{del}(a)\right)\cup \mathrm{add}(a).
\]

計畫是一串可套用的動作，能從初始狀態導向包含目標事實的狀態。前向規劃器從初始狀態套用此規則，後向規劃器則透過動作對目標進行回推。兩者通常都由啟發式引導。例如，讓機器人從房間 1 移到房間 2 的動作，其前置條件可為 `At(robot, room1)`，新增 `At(robot, room2)`，刪除 `At(robot, room1)`。

### 教學動畫：檢查前置條件、套用效果與保持未變事實

<img data-source-asset-urls src="../../../../assets/concept-animations/strips-state-effects-still.svg" data-motion-src="../../../../assets/concept-animations/strips-state-effects-motion.svg" data-still-src="../../../../assets/concept-animations/strips-state-effects-still.svg" alt="STRIPS 狀態轉換：確認 At(A) 前置條件、移除 At(A)、加入 At(B)，而 Charged 事實維持不變。" style="width:640px;min-width:640px;max-width:none;height:auto" />

圖中 BEFORE／AFTER 是固定對照；移動標記與刪除／新增高亮僅表示教學步驟，STRIPS 動作仍為一次原子更新，重播不表示機器人倒退。

[GitHub 可直接閱讀的靜態預覽](../../../../assets/concept-animations/strips-state-effects-still.svg)

示意初始狀態為 \(s_0=\{\mathrm{At}(A),\mathrm{Charged}\}\)。**Move(A,B)** 要求 \(\mathrm{At}(A)\) 成立，並刪除 \(\mathrm{At}(A)\)、加入 \(\mathrm{At}(B)\)，得到 \(s_1=\{\mathrm{At}(B),\mathrm{Charged}\}\)。移動標記對應這次狀態更新；**Charged** 未列於新增或刪除效果，因此維持不變。圖中刻意區分「檢查前置條件」與「執行效果」；若前置條件不成立，就不能套用此動作。狀態與路徑都是**人工設計的教學示例，不是機器人真實軌跡或基準測試**。

MkDocs 網站可使用支援鍵盤的**播放／暫停**按鈕；暫停或偏好減少動態效果時可閱讀靜態畫面。本圖為原創 **CC BY-SA 4.0** 教學視覺，依據下方 Fikes 與 Nilsson（1971）的 STRIPS 狀態轉移語義製作。

### 互動計算：前置條件與原子式 STRIPS 效果

<div class="planning-lab" data-planning-lab="strips" data-lang="zh-TW">
  <p>停用 JavaScript 時，仍可閱讀上方已審查的靜態預覽。</p>
</div>

切換**起始包含 At(A)**，比較 Move(A,B) 可套用與前置條件失敗兩種情境；切換 **Charged**，驗證沒有被效果列出的事實是否保持不變。使用**上一步／下一步、播放／暫停、步驟滑桿、速度及重設**查看檢查前置條件、刪除與新增效果的示意順序。只有前置條件 At(A) 成立時，最終後繼狀態才依 $s'=(s\setminus\{\mathrm{At}(A)\})\cup\{\mathrm{At}(B)\}$ 計算。**STRIPS 動作的效果在語義上是原子性的**，畫面中逐步高亮刪除／新增只是教學拆解，並非真實世界的兩個中間狀態。前置條件失敗時不套用動作，初始狀態不變。資料是人工示例，非機器人執行或效能實測。操作支援鍵盤、減少動態效果設定及可聚焦的手機水平捲動。

### 教學動畫：刪除鬆弛

<div class="reviewed-motion-scroll strips-search-scroll" role="region" tabindex="0" aria-label="原始問題需要 Deliver 與 Return 才能同時達成 At A 與 Delivered；忽略刪除效果後，Deliver 保留 At A，只需一個動作即可達標。" style="max-width:100%;overflow-x:auto;overscroll-behavior-inline:contain">
  <img data-source-asset-urls src="../../../../assets/concept-animations/strips-delete-relaxation-still.svg" data-motion-src="../../../../assets/concept-animations/strips-delete-relaxation-motion.svg" data-still-src="../../../../assets/concept-animations/strips-delete-relaxation-still.svg" alt="原始問題需要 Deliver 與 Return 才能同時達成 At A 與 Delivered；忽略刪除效果後，Deliver 保留 At A，只需一個動作即可達標。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 靜態預覽：刪除鬆弛](../../../../assets/concept-animations/strips-delete-relaxation-still.svg)

考慮單位動作成本的規劃問題，初始狀態為 $\{\mathrm{At}(A)\}$，目標為 $\{\mathrm{At}(A),\mathrm{Delivered}\}$。Deliver 要求 At(A)，新增 At(B) 與 Delivered，並刪除 At(A)；Return 要求 At(B)，新增 At(A)，並刪除 At(B)。原始問題須依序執行 Deliver 與 Return（成本 2）。在**刪除鬆弛（delete relaxation）**中，兩個動作的刪除列表皆設為空集，但前置條件與新增列表不變。此時 Deliver 保留 At(A)，一步即可達標（成本 1）。鬆弛狀態可同時包含兩個位置，並非這部機器人可能具有的真實物理狀態。

對具有正向前置條件、非負且保持不變的動作成本之 STRIPS 問題，原始問題的任何計畫在鬆弛問題中仍可套用並達標，因此鬆弛問題的最優成本 $h^+$ 是原始最優成本的下界。但精確計算 $h^+$ 仍可能困難；任意非最優鬆弛計畫的成本不一定是可容許啟發值（參見下方 Bonet 與 Geffner，2001，第 3–4 節）。

### 教學動畫：目標回推與動作篩選

<div class="reviewed-motion-scroll strips-search-scroll" role="region" tabindex="0" aria-label="Move 新增 At B 且保留 Power，FastMove 刪除 Power，Wait 未新增目標；保留 Move 並回推得到 At A 與 Power。" style="max-width:100%;overflow-x:auto;overscroll-behavior-inline:contain">
  <img data-source-asset-urls src="../../../../assets/concept-animations/strips-regression-filter-still.svg" data-motion-src="../../../../assets/concept-animations/strips-regression-filter-motion.svg" data-still-src="../../../../assets/concept-animations/strips-regression-filter-still.svg" alt="Move 新增 At B 且保留 Power，FastMove 刪除 Power，Wait 未新增目標；保留 Move 並回推得到 At A 與 Power。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 靜態預覽：回推篩選](../../../../assets/concept-animations/strips-regression-filter-still.svg)

對正向目標 $G$ 與互不重疊的新增／刪除列表，有用的回推候選動作必須新增至少一個目標，即 $\mathrm{add}(a)\cap G\ne\varnothing$，且不刪除任何目標，即 $\mathrm{del}(a)\cap G=\varnothing$。回推後的目標為

$
G'=(G\setminus\mathrm{add}(a))\cup\mathrm{pre}(a).
$

以 $G=\{\mathrm{At}(B),\mathrm{Power}\}$ 為例，Move 要求 At(A)，新增 At(B)，刪除 At(A)，並保留 Power，因此回推得到 $G'=\{\mathrm{At}(A),\mathrm{Power}\}$。FastMove 也新增 At(B)，但會刪除 Power（及 At(A)），所以不能作為達成此目標的最後一步。Wait 未新增任何目標，並非相關的回推候選。這是局部動作篩選，並未證明回推目標可從初始狀態達成，仍須繼續搜尋。

兩圖均為原創 **CC BY-SA 4.0** 教學視覺。任務、成本與動畫時間均為人工示例，非規劃器或機器人效能實測。MkDocs 網站可使用支援鍵盤的**播放／暫停**控制；偏好減少動態效果時會先顯示靜態預覽。窄螢幕可聚焦圖形區域或水平滑動，以原始寬度閱讀標籤。

### 教學動畫：鬆弛事實成本傳播

<div class="reviewed-motion-scroll strips-search-scroll" role="region" tabindex="0" aria-label="直接動作成本為 5；Prep 與 Finish 分別為 1 與 2，因此 G 的最小候選成本為 3。" style="max-width:100%;overflow-x:auto;overscroll-behavior-inline:contain">
  <img data-source-asset-urls src="../../../../assets/concept-animations/strips-relaxed-cost-propagation-still.svg" data-motion-src="../../../../assets/concept-animations/strips-relaxed-cost-propagation-motion.svg" data-still-src="../../../../assets/concept-animations/strips-relaxed-cost-propagation-still.svg" alt="直接動作成本為 5；Prep 與 Finish 分別為 1 與 2，因此 G 的最小候選成本為 3。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 靜態預覽](../../../../assets/concept-animations/strips-relaxed-cost-propagation-still.svg)

對非負動作成本的無刪除效果規劃問題，將目前狀態中的事實成本初始化為零，其他事實為無限大。對每個能達成事實 \(p\) 的動作 \(a\)，傳播候選成本 \(c(a)+H(\mathrm{pre}(a))\)，並保留最小值，重複改善成本直至穩定。圖中 S 初始成立；Direct 由 S 達成 G，成本 5；Prep 由 S 達成 P，成本 1；Finish 由 P 達成 G，成本 2。移動標記呈現候選成本的評估（節點標籤為固定參考值）：直接路徑為 5，替代路徑將成本降低至 3。這是人工設計的教學示例，而非規劃器執行紀錄。

### 教學動畫：最大值與加總啟發式

<div class="reviewed-motion-scroll strips-search-scroll" role="region" tabindex="0" aria-label="共用準備動作以成本 1 達成 P，Q 與 R 的個別成本均為 2；最大值為 2、總和為 4，最優鬆弛計畫成本為 3。" style="max-width:100%;overflow-x:auto;overscroll-behavior-inline:contain">
  <img data-source-asset-urls src="../../../../assets/concept-animations/strips-heuristic-shared-cost-still.svg" data-motion-src="../../../../assets/concept-animations/strips-heuristic-shared-cost-motion.svg" data-still-src="../../../../assets/concept-animations/strips-heuristic-shared-cost-still.svg" alt="共用準備動作以成本 1 達成 P，Q 與 R 的個別成本均為 2；最大值為 2、總和為 4，最優鬆弛計畫成本為 3。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 靜態預覽](../../../../assets/concept-animations/strips-heuristic-shared-cost-still.svg)

Bonet 與 Geffner（2001，第 4 節，見下方參考文獻）描述最大值與加總兩種彙整方式。對事實集合 \(C\)，分別使用 \(H_{\max}(C)=\max_{p\in C}d_{\max}(p)\) 或 \(H_{\mathrm{add}}(C)=\sum_{p\in C}d_{\mathrm{add}}(p)\)，空集合成本定為零。個別事實估計 \(d\) 使用對應的彙整方式處理動作前置條件，再依上述方法對達成該事實的動作取最小成本。

在此單位成本算例中，S 初始成立，Prep 新增 P，另外兩個動作各自要求 P 並分別新增 Q 與 R，所有刪除列表皆為空。兩個目標的個別成本均為 2，但共同的最優鬆弛計畫只須執行一次 Prep 及兩個目標動作，成本為 3。因此 \(h_{\max}=2\)、\(h_{\mathrm{add}}=4\)、\(h^+=3\)。加總估計重複計算共用的準備動作，故一般不具可容許性；在正向前置條件與非負成本假設下，最大值估計具有可容許性，但可能忽略其他目標的額外成本。

兩圖皆為原創 CC BY-SA 4.0 教學視覺；成本及動畫時間均為人工示例，非效能實測。MkDocs 可使用支援鍵盤的播放／暫停控制；偏好減少動態效果時先顯示靜態摘要。窄螢幕可聚焦圖形區域或水平滑動。

### 教學動畫：FF 鬆弛計畫抽取

<div class="reviewed-motion-scroll strips-search-scroll" role="region" tabindex="0" aria-label="反向抽取為兩個目標選取 Make Q 與 Make R，合併共用前置條件 P，再選取一次 Prep，共三個動作。" style="max-width:100%;overflow-x:auto;overscroll-behavior-inline:contain">
  <img data-source-asset-urls src="../../../../assets/concept-animations/strips-ff-relaxed-extraction-still.svg" data-motion-src="../../../../assets/concept-animations/strips-ff-relaxed-extraction-motion.svg" data-still-src="../../../../assets/concept-animations/strips-ff-relaxed-extraction-still.svg" alt="反向抽取為兩個目標選取 Make Q 與 Make R，合併共用前置條件 P，再選取一次 Prep，共三個動作。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 靜態預覽：鬆弛計畫抽取](../../../../assets/concept-animations/strips-ff-relaxed-extraction-still.svg)

沿用前述單位成本算例，鬆弛規劃圖在事實層 F1 首次達成 P，在 F2 達成 Q 與 R。反向抽取計畫：於 A1 選取 Make Q 與 Make R，將共用前置條件合併為 F1 的單一子目標 P，於 A0 選取 Prep（其前置條件 S 已於 F0 成立，圖中省略）。箭頭表示抽取方向而非執行方向。先執行 Prep，再執行兩個目標動作，即可達成鬆弛目標。FF 啟發值計算所抽取的非持續動作出現次數，因此本例 $h_{FF}=3$；一般不必等於最優鬆弛成本，且不保證可容許性。[^ff-planning]

### 教學動畫：有助益動作篩選

<div class="reviewed-motion-scroll strips-search-scroll" role="region" tabindex="0" aria-label="Prep A 與 Prep B 可套用且新增 P；Inspect 可套用但新增 X；Finish 不可套用。三個可套用動作中有兩個符合有助益條件。" style="max-width:100%;overflow-x:auto;overscroll-behavior-inline:contain">
  <img data-source-asset-urls src="../../../../assets/concept-animations/strips-ff-helpful-actions-still.svg" data-motion-src="../../../../assets/concept-animations/strips-ff-helpful-actions-motion.svg" data-still-src="../../../../assets/concept-animations/strips-ff-helpful-actions-still.svg" alt="Prep A 與 Prep B 可套用且新增 P；Inspect 可套用但新增 X；Finish 不可套用。三個可套用動作中有兩個符合有助益條件。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 靜態預覽：有助益動作篩選](../../../../assets/concept-animations/strips-ff-helpful-actions-still.svg)

另一算例的初始事實為 S、目標為 G；Prep A 與 Prep B 均要求 S 並新增 P，Inspect 要求 S 並新增 X，Finish 要求 P 並新增 G。假設抽取選取 Prep A 與 Finish，第一層子目標集合為 $G_1=\{P\}$。FF 將新增列表與 $G_1$ 有交集的所有可套用動作標示為有助益動作，而不只限於抽取時選中的動作。兩個準備動作均符合；Inspect 不符合，而 Finish 尚不可套用。此剪枝可能在其他任務中排除真實問題所需的替代動作；FF 在回退至最佳優先搜尋時停用此剪枝。[^ff-planning]

兩圖皆為原創 CC BY-SA 4.0 教學視覺，事實與時間均為人工示例，並非規劃器基準測試。MkDocs 可使用支援鍵盤的播放／暫停控制；偏好減少動態效果時先顯示靜態摘要。窄螢幕可聚焦圖形區域或水平滑動。

## 變體

- **命題式 STRIPS** 只使用基底事實，是最簡單的形式。
- **ADL**（動作描述語言）允許條件效果與量化的前置條件，表達力比 STRIPS 強。
- **PDDL** 在 STRIPS 的想法上擴充了有型別的物件、數值流（fluent）與持續性動作，並用於規劃競賽。後來的規劃語言保留相同的動作模型，並加入更豐富的特徵。

## 結果與限制

- 此表示法易於閱讀與實作，並支援由問題的鬆弛版本導出的通用啟發式（Bonet 與 Geffner，2001）。
- 封閉世界假設意味著狀態中沒有的事實都為假，這適用於某些領域，但不適用於知識不完整的領域。
- 基本 STRIPS 不包含否定的前置條件與條件效果，因此某些領域需要擴充。
- 命題式 STRIPS 規劃是 PSPACE 完全的（Bylander，1994），搜尋成本取決於所用的啟發式。

## 應用

- **機器人任務規劃**：STRIPS 為 Shakey 機器人而發展，用來規劃它在房間之間移動與推動物體的動作順序。
- **規劃基準**：多數規劃競賽使用 PDDL，它源自 STRIPS；Fast Downward 等規劃器以啟發式搜尋解這些基準（Helmert，2006）。
- **教學**：AI 課程中規劃的標準入門表示法。

## 開放問題

- 把 STRIPS 擴展到不確定性、數值與時間，只在某些情況下能保持可處理性。
- 從觀察中自動學得動作模型，使表示法不必手工撰寫，目前仍難以可靠地做到。

[^ff-planning]: Hoffmann & Nebel (2001), §§4, 6.1. https://arxiv.org/abs/1106.0675 — 第 4 節說明鬆弛計畫抽取；第 6.1 節定義有助益動作。

## 參考文獻

### 奠基性論文

- Hoffmann, J. & Nebel, B. (2001). The FF planning system: Fast plan generation through heuristic search. *Journal of Artificial Intelligence Research* 14, 253–302. https://arxiv.org/abs/1106.0675 — 說明鬆弛計畫抽取與有助益動作剪枝（第 4 與 6.1 節）。

- Fikes, R. E. & Nilsson, N. J. (1971). STRIPS: A new approach to the application of theorem proving to problem solving. *Artificial Intelligence* 2(3–4), 189–208. https://doi.org/10.1016/0004-3702(71)90010-5 — 提出 STRIPS 表示法及其規劃器。
- Bonet, B. & Geffner, H. (2001). Planning as heuristic search. *Artificial Intelligence* 129(1–2), 5–33. https://doi.org/10.1016/S0004-3702(01)00108-4 — 說明如何由鬆弛問題計算 STRIPS 式問題的啟發式。
- Blum, A. L. & Furst, M. L. (1997). Fast planning through planning graph analysis. *Artificial Intelligence* 90(1–2), 281–300. https://doi.org/10.1016/S0004-3702(96)00047-1 — 以規劃圖為 STRIPS 式問題規劃，作為前向搜尋的替代方案。
- Bylander, T. (1994). The computational complexity of propositional STRIPS planning. *Artificial Intelligence* 69, 165–204. https://doi.org/10.1016/0004-3702(94)90081-7 — 證明命題式 STRIPS 規劃是 PSPACE 完全的，因此計畫的存在性一般而言很難判定。

### 綜述與教科書

- Helmert, M. (2006). The Fast Downward planning system. *Journal of Artificial Intelligence Research* 26, 191–246. https://doi.org/10.1613/jair.1705 — 處理 STRIPS 式與 PDDL 問題的規劃器，建立於啟發式搜尋之上。
- Russell, S. & Norvig, P. *Artificial Intelligence: A Modern Approach*, 4th ed. Pearson. http://aima.cs.berkeley.edu/ — 教科書對 STRIPS 動作與規劃問題的說明。
- Kaelbling, L. P., Littman, M. L. & Cassandra, A. R. (1998). Planning and acting in partially observable stochastic domains. *Artificial Intelligence* 101(1–2), 99–134. https://doi.org/10.1016/S0004-3702(98)00023-X — 說明 STRIPS 式動作在部分可觀測下規劃時會有哪些改變。
