---
translation_reviewed: 2026-11-04
---

# α–β 剪枝

α–β 剪枝是一種計算雙人遊戲樹極小極大值的方法，它會跳過不影響結果的分支。它回傳的值與極小極大完全相同，但檢查的節點較少。本頁是[搜尋演算法](index.md)的一部分。

## 概述

在雙人零和遊戲中，一方要極大化評估值，另一方則要極小化。極小極大搜尋會評估到固定深度為止的整棵樹，並沿著極大層與極小層回推數值。α–β 在搜尋過程中維持兩個界限：\(\alpha\) 是極大方已能保證的最佳值，\(\beta\) 是極小方已能保證的最佳值。當某分支無法改善這些界限時，就被剪掉。

## 關鍵概念

- **極小極大值**：雙方在搜尋深度內都以最佳方式下棋時，該節點的值。
- **α 界限**：極大方在某節點的價值下界。
- **β 界限**：極小方在某節點的價值上界。
- **截斷**：當 \(\alpha \ge \beta\) 時停止展開該節點，因為其餘子節點不可能改變結果。

## 運作方式

搜尋採深度優先。在極大節點，每個子節點都以目前的 \(\alpha\) 與 \(\beta\) 搜尋，只要某子節點回傳較大的值，就提高 \(\alpha\)。在極小節點則以同樣方式降低 \(\beta\)。當 \(\alpha\ge\beta\) 時，剩餘子節點被剪掉。回傳的值與普通極小極大相同，因為被剪掉的分支不可能改變它。

檢查的葉節點數取決於走法排序。先搜尋最強的著法，可以剪掉更多分支。

### 動態範例：何時可以安全跳過分支

![α–β 剪枝動畫：左側 MIN 回傳三，使根節點的 alpha 成為三；右側 MIN 觀察到二後，安全略過尚未評估的另一個葉節點。](../../../../assets/concept-animations/alpha-beta-cutoff-motion.svg)

[GitHub 可直接閱讀的靜態四階段概覽](../../../../assets/concept-animations/alpha-beta-cutoff-still.svg)

依**由左至右的深度優先順序**閱讀搜尋樹。左側 MIN 節點檢查葉節點 **3** 與 **5**，回傳 **3**，因此根節點 MAX 的下界成為 \(\alpha=3\)。右側 MIN 節點先看到葉節點 **2**，使目前的上界成為 \(\beta=2\)。由於 \(\beta\le\alpha\)，即使繼續檢查右側**尚未造訪**的葉節點，該 MIN 子樹也不可能優於左側分支；根節點結果仍為 **3**。被劃掉的葉節點特意標成 **?**，表示演算法並不知道它的值。葉節點數值與搜尋順序均為**教學示意，非實際棋局的量測結果**。

在 MkDocs 可透過**播放／暫停**控制八秒動畫；GitHub 讀者可開啟靜態概覽。此原創圖以 **CC BY-SA 4.0** 授權，依據下方既有的 Knuth 與 Moore（1975）文獻說明標準 α–β 程序。

### 動態比較：排序改變運算量，不改變答案

<div role="region" tabindex="0" aria-label="可水平捲動的概念動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/alpha-beta-ordering-still.svg" data-still-src="../../../../assets/concept-animations/alpha-beta-ordering-still.svg" data-motion-src="../../../../assets/concept-animations/alpha-beta-ordering-motion.svg" alt="同一棵 MAX 樹有三組 MIN 子節點；強分支優先只評估五個葉節點，弱分支優先評估九個，兩者皆回傳七。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

[GitHub 靜態預覽](../../../../assets/concept-animations/alpha-beta-ordering-still.svg)

根節點為 MAX，三個 MIN 子節點的葉值分別為 A = (7, 8, 9)、B = (2, 4, 6)、C = (3, 5, 6)，各組內部的搜尋順序固定。上方先評估 A，使根節點的 \(\alpha\) 提高到 7。B 的第一個葉節點使 \(\beta=2\)，C 的第一個使 \(\beta=3\)，皆已不大於 7，因此略過其餘葉節點（橘色叉號，並非已評估的數值），只評估 **5/9** 個葉節點。

下方依 B → C → A 搜尋。根節點的下界依序由 2 增為 3、7；每組的最後一個葉節點之前皆未發生截斷，必須評估 **9/9** 個葉節點。兩次搜尋仍得到完全相同的極小極大值 7。動畫對齊各組欄位以利比較，不表示實際執行時間；叉號代表省略的運算。此算例依據下方既有 Knuth 與 Moore（1975）的標準 α–β 程序。

MkDocs 網站可透過**播放／暫停**（支援鍵盤 Enter／Space）控制 12 秒循環動畫；窄螢幕可聚焦圖形區域並水平捲動。減少動態效果偏好使用相同靜態回退圖。數值皆為教學算例，非模型或搜尋效能實測。原創 **CC BY-SA 4.0** 教學視覺。

## 變體

- **含迭代加深的 α–β** 逐步加深搜尋深度，並重用較淺搜尋得到的走法排序資訊。
- **主要變例搜尋**對第一個子節點使用完整視窗，其餘子節點使用空視窗，在排序良好時可節省工作。
- **靜態搜尋（quiescence search）**在局面不穩定時（例如西洋棋中的吃子）延伸搜尋，以減少地平線效應。

## 結果與限制

- α–β 回傳的是極小極大值，剪枝不改變答案。
- 其效益取決於走法排序。排序不佳時，省下的工作很少。
- 單純的深度限制會造成地平線效應，因此通常會加上靜態搜尋或額外搜尋。
- α–β 需要葉節點上的靜態評估函數，而設計好的評估函數是工程上的主要部分。Campbell 等人（2002）描述 Deep Blue 如何結合 α–β 搜尋（部分以硬體實作）與主要靠手工調校的評估函數。

## 應用

- **西洋棋程式**：以手工設計的評估搭配 α–β，驅動了 Deep Blue（Campbell 等人，2002）。
- **棋盤遊戲**：西洋棋盤、黑白棋等分支因子適中的遊戲。
- **教學與基準**：AI 課程中對抗式搜尋的標準範例。

## 開放問題

- 學得的評估函數可以改進 α–β，但學得的評估誤差可能隨搜尋深度累積。
- 對於分支因子極大的遊戲（例如圍棋），α–β 的效果不如取樣式搜尋（Silver 等人，2016）。

## 參考文獻

### 奠基性論文

- Shannon, C. E. (1950). XXII. Programming a computer for playing chess. *The London, Edinburgh, and Dublin Philosophical Magazine and Journal of Science* 41(314), 256–275. https://doi.org/10.1080/14786445008521796 — 早期提出以靜態評估函數搭配極小極大搜尋來下西洋棋。
- Knuth, D. E. & Moore, R. W. (1975). An analysis of alpha-beta pruning. *Artificial Intelligence* 6(4), 293–326. https://doi.org/10.1016/0004-3702(75)90019-3 — 分析 α–β 的剪枝表現。

### 綜述與教科書

- Russell, S. & Norvig, P. *Artificial Intelligence: A Modern Approach*, 4th ed. Pearson. http://aima.cs.berkeley.edu/ — 教科書中對極小極大與 α–β 的說明。
- Campbell, M., Hoane, A. J. & Hsu, F.-h. (2002). Deep Blue. *Artificial Intelligence* 134(1–2), 57–83. https://doi.org/10.1016/S0004-3702(01)00129-1 — 描述實際運作的 α–β 搜尋系統。
- Browne, C. B. et al. (2012). A survey of Monte Carlo tree search methods. *IEEE Transactions on Computational Intelligence and AI in Games* 4(1), 1–43. https://doi.org/10.1109/TCIAIG.2012.2186810 — 比較 α–β 與取樣式搜尋在遊戲中的表現。
- Silver, D. et al. (2016). Mastering the game of Go with deep neural networks and tree search. *Nature* 529(7587), 484–489. https://doi.org/10.1038/nature16961 — 比較圍棋中的樹搜尋與學得的評估。
