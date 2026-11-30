---
translation_reviewed: 2026-11-04
---

# 蒙地卡羅樹搜尋

蒙地卡羅樹搜尋（MCTS）透過重複四個步驟來建立搜尋樹：選擇、擴展、模擬與回傳。它以隨機模擬的結果估計著法價值，並由賭博機規則決定下一步要搜尋哪裡。本頁是[搜尋演算法](index.md)的一部分。

## 概述

α–β 需要好的靜態評估函數，而對圍棋等遊戲來說，這很難手工撰寫。MCTS 改由隨機對局的結果來估計價值，避開了這個難題。它在估計看好且不確定的地方擴展搜尋樹，因此搜尋會集中於有用的路線，而不必全寬度展開。

## 關鍵概念

- **模擬（playout，又稱 rollout）**：從某個局面快速進行的模擬，通常以隨機走法下到對局結束。
- **探索與利用**：在估計價值高的著法與造訪次數少的著法之間取捨。
- **UCB1 規則**：選擇子節點以最大化 \(\bar{x}_j+c\sqrt{\ln N/n_j}\)，其中 \(\bar{x}_j\) 是子節點的平均結果，\(n_j\) 是其造訪次數，\(N\) 是父節點的造訪次數。Auer 等人（2002）分析了賭博機問題的這個界限。
- **UCT**：在選擇階段走過的每個節點都套用 UCB1 的樹策略。Kocsis 與 Szepesvári（2006）為 MCTS 提出此方法。

## 運作方式

每次迭代從根節點開始，依序做四件事：

1. **選擇**：以 UCB1 規則選擇子節點往下走，直到遇到還有未探索著法的節點。
2. **擴展**：為一個未探索的著法加入一個子節點。
3. **模擬**：從新節點開始，通常以隨機著法模擬到終局，得到結果。
4. **回傳**：更新路徑上每個節點的造訪次數與平均結果。

完成預定次數的迭代後，選擇造訪次數最多（或平均結果最高）的著法。Coulom（2007）比較了不同的回傳運算子，也就是把子節點結果合併為父節點價值的規則，並應用於圍棋程式。

### UCT：模擬後重新計算分數

<div role="region" tabindex="0" aria-label="可水平捲動的概念圖" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/mcts-uct-reselection-still.svg" data-still-src="../../../../assets/concept-animations/mcts-uct-reselection-still.svg" data-motion-src="../../../../assets/concept-animations/mcts-uct-reselection-motion.svg" alt="比較 B 獲得零回饋前後 A 與 B 的 UCT 分數，優先選擇的子節點由 B 改為 A。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

[GitHub 靜態預覽](../../../../assets/concept-animations/mcts-uct-reselection-still.svg)

*原創教學動畫（CC BY-SA 4.0）。* 可使用網站的播放／暫停控制，或上方靜態預覽。藍色為經驗平均值，青綠色為探索加成。此單一代理人算例中，父節點造訪 10 次，A 的累積回饋為 6、造訪 8 次，B 的累積回饋為 1、造訪 2 次。探索係數設為 1。初始分數 A = 1.286、B = 1.573，因此即使 B 的經驗平均值較低，仍優先選擇 B。模擬回傳零回饋後，父節點造訪次數變為 11、B 變為 3，累積回饋不變。重新計算**兩個**子節點的分數：A = 1.297、B = 1.227，此時改選 A。長條增長代表重新計算後的各項分數逐步揭露，並非造訪次數存在小數。A 雖未被取樣，父節點造訪次數增加仍使 A 的探索加成略增。這些是示意分數，不是機率或模型實測值。尚未造訪的子節點需在套用有限造訪次數公式前另行處理（例如優先擴展）。參見參考文獻中的 Kocsis 與 Szepesvári（2006）及 Auer 等人（2002）。

### 回傳：應儲存誰的回報？

<div role="region" tabindex="0" aria-label="可水平捲動的概念圖" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/mcts-perspective-backup-still.svg" data-still-src="../../../../assets/concept-animations/mcts-perspective-backup-still.svg" data-motion-src="../../../../assets/concept-animations/mcts-perspective-backup-motion.svg" alt="玩家一獲勝後，回報由葉節點向根節點傳遞；玩家一收到正回報、玩家二收到負回報，三個節點的造訪次數皆增加。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

[GitHub 靜態預覽](../../../../assets/concept-animations/mcts-perspective-backup-still.svg)

*原創教學動畫（CC BY-SA 4.0）。* 可使用播放／暫停控制或靜態預覽。此算例為輪流行動的雙人零和遊戲，各節點從該節點當前行動玩家的視角儲存累積回報 W，以及造訪次數 N。葉節點評估或模擬結果對玩家一為 +1。標記由葉節點移至根節點，依序更新葉節點（0/0 變為 1/1）、對手節點（−1/2 變為 −2/3）與根節點（2/4 變為 3/5）。圖中的 W/N 是兩項統計量的配對，而非在 N 為零時執行除法；對已造訪節點，平均回報為 W 除以 N。採用此慣例時，父節點評估對手子節點，利用項應取子節點平均值的負值，而不是直接使用該平均值。另一種慣例是固定從某位玩家的視角儲存回報，再依行動者取最大值或最小值；兩種慣例不可混用。此示意算例不含中途回饋或折扣，並非效能測量。參見參考文獻中的 Browne 等人（2012）對回傳運算的討論。

完整選擇、擴展、評估與回傳週期，以及學得的評估器，請見[蒙地卡羅樹搜尋與自我對弈](../../reinforcement-learning/mcts-and-self-play/index.md)。

### 最終動作：造訪次數最多或平均回報最高

<div role="region" tabindex="0" aria-label="可水平捲動的概念圖" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/mcts-final-child-still.svg" data-still-src="../../../../assets/concept-animations/mcts-final-child-still.svg" data-motion-src="../../../../assets/concept-animations/mcts-final-child-motion.svg" alt="A 造訪八次且平均回報為 0.625。B 初始平均回報為 1，兩次零回報後降至 0.5；造訪次數規則始終選 A，平均回報規則由 B 改選 A。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

[GitHub 靜態預覽](../../../../assets/concept-animations/mcts-final-child-still.svg)

*原創教學動畫（CC BY-SA 4.0）。* 可使用播放／暫停或靜態預覽。Robust-child 規則選擇根節點造訪次數最多的動作，max-child 規則選擇經驗平均回報最高的動作（Browne 等人，2012，第 3.1 節）。兩者都是最終決策準則，而非樹內的探索規則。此單一代理人示意算例中，A 的 W = 5、N = 8，B 初始 W = 2、N = 2。B 的兩次額外零回報取樣（橘色標記），使其平均回報由 1 降至 2/3，再降至 1/2；A 維持 5/8。造訪次數最多的動作始終為 A，平均回報最高的動作則在第二次零回報後由 B 改為 A。此為假設的取樣序列，並非實際 UCT 選擇軌跡，也不保證任一最終準則必然最佳。靜態預覽呈現初始分歧。

### 隨機結果：取樣環境，而非挑選最佳結果

<div role="region" tabindex="0" aria-label="可水平捲動的概念圖" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/mcts-chance-sampling-still.svg" data-still-src="../../../../assets/concept-animations/mcts-chance-sampling-still.svg" data-motion-src="../../../../assets/concept-animations/mcts-chance-sampling-motion.svg" alt="固定動作以 0.75 機率得到回饋 0、以 0.25 機率得到回饋 4，四次取樣後的平均依序為 0、0、1.33、1。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

[GitHub 靜態預覽](../../../../assets/concept-animations/mcts-chance-sampling-still.svg)

*原創教學動畫（CC BY-SA 4.0）。* 可使用播放／暫停或靜態預覽。數值為人工示意，並非模型實測值。 在隨機單一代理人 MDP 中，UCT 選擇的是**動作**，接著由環境模型取樣後繼狀態與回饋，而非對隨機結果取最大值。假設固定動作以 0.75 機率得到終止回饋 0、以 0.25 機率得到 4，期望回報為 1 而非 4。橘色標記依序呈現一組人工獨立取樣：0、0、4、0。平均值依序為 0、0、4/3、1。最後的估計恰好等於期望值，有限取樣並不保證如此。長條尺度為 0–4。若已知機率，此單步算例也可直接計算加權期望。參見參考文獻 Kocsis 與 Szepesvári（2006）。

### 折扣回傳：不同深度的回報不同

<div role="region" tabindex="0" aria-label="可水平捲動的概念圖" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/mcts-discounted-backup-still.svg" data-still-src="../../../../assets/concept-animations/mcts-discounted-backup-still.svg" data-motion-src="../../../../assets/concept-animations/mcts-discounted-backup-motion.svg" alt="回饋 1、2、6 與折扣 0.5，從右向左累積得到回報 6、5、3.5。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

[GitHub 靜態預覽](../../../../assets/concept-animations/mcts-discounted-backup-still.svg)

*原創教學動畫（CC BY-SA 4.0）。* 可使用播放／暫停或靜態預覽。數值為人工示意，並非模型實測值。 對具有中間回饋的單一代理人軌跡，第 t 層的回報以 $G_t=r_{t+1}+\gamma G_{t+1}$ 反向計算。假設三次轉移的回饋為 1、2、6，折扣為 0.5，終止狀態的後續價值為 0。從最後一次轉移開始，回報依序為 6、2 + 0.5 × 6 = 5、1 + 0.5 × 5 = 3.5。橘色標記反向移動；各造訪的狀態動作對可將自身的回報加入累積統計量，並將計數增加一次。此情境不能將相同的未折扣終止回饋加到每個節點。本算例假設軌跡終止且沒有對手；截斷搜尋則可從葉節點估計值進行 bootstrap。參見參考文獻 Kocsis 與 Szepesvári（2006）。

## 變體

- **UCT** 是標準的選擇規則，大多數 MCTS 實作都採用。
- **RAVE**（快速動作價值估計）在樹上不同位置出現的相同著法之間共享統計量。它曾被用來加速圍棋程式早期的學習（Gelly 與 Silver，2011）。
- **學得的策略與價值**：AlphaGo 以神經網路引導選擇，並與模擬一同估計價值（Silver 等人，2016）。AlphaGo Zero 之後僅從自我對弈學習，未使用人類棋譜（Silver 等人，2017）。

### RAVE：更新 AMAF（將所有著法視為第一步）統計量

<div role="region" tabindex="0" aria-label="可水平捲動的概念圖" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/mcts-amaf-update-still.svg" data-still-src="../../../../assets/concept-animations/mcts-amaf-update-still.svg" data-motion-src="../../../../assets/concept-animations/mcts-amaf-update-motion.svg" alt="玩家一走 A、玩家二走 B，玩家一再走 C；直接 MC 只更新 A，AMAF 更新 A 和 C。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

[GitHub 靜態預覽](../../../../assets/concept-animations/mcts-amaf-update-still.svg)

*原創教學動畫（CC BY-SA 4.0）。* 可使用網站播放／暫停控制或靜態預覽。在此輪流行動的示意遊戲中，A、B、C 均是根節點玩家一的合法候選動作。模擬依序執行 A（玩家一）、B（玩家二）、C（玩家一），玩家一獲勝（回饋 1）。根節點的直接蒙地卡羅（MC）更新僅計入第一步 A；AMAF 估計也計入 C，即使 C 並非第一步。B 是對手的著法，不能計入玩家一的動作統計。每個 +1 代表對應計數與累積獲勝回饋均增加 1；0 代表沒有增量，而非落敗。此算例假設各著法不重複且均為根節點合法動作，示範特定節點後的模擬序列如何共享資訊，而非跨任意無關狀態共享。動作順序重要時，AMAF 估計可能有偏差。參見 Gelly 與 Silver（2011）第 4.1–4.2 節。

### MC–RAVE：混合直接估計與 AMAF 估計

<div role="region" tabindex="0" aria-label="可水平捲動的概念圖" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/mcts-rave-mixture-still.svg" data-still-src="../../../../assets/concept-animations/mcts-rave-mixture-still.svg" data-motion-src="../../../../assets/concept-animations/mcts-rave-mixture-motion.svg" alt="兩個價值估計隨 AMAF 權重線性變化，A 與 B 在權重 4/7 時相等。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

[GitHub 靜態預覽](../../../../assets/concept-animations/mcts-rave-mixture-still.svg)

*原創教學動畫（CC BY-SA 4.0）。* 可使用播放／暫停控制或靜態預覽。MC–RAVE 以介於零與一之間的 beta 權重混合直接平均值 Q 與 AMAF 平均值，參見 Gelly 與 Silver（2011）公式 12。此處 A 的直接／AMAF 平均值為 0.25／0.75，B 為 0.65／0.45。beta = 0 時偏好 B，beta = 1 時偏好 A，beta = 4/7 時兩個混合估計相等。橘色游標掃過權重，而非實際訓練時間：實務的權重排程可為各動作指定不同權重，通常會隨直接證據增加而降低 AMAF 的影響。此處只比較價值估計，不包含探索加成，也不保證對弈表現改善。數值均為人工示意，並非模型實測值。

### 漸進式擴寬：逐步增加候選動作

<div role="region" tabindex="0" aria-label="可水平捲動的概念圖" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/mcts-progressive-widening-still.svg" data-still-src="../../../../assets/concept-animations/mcts-progressive-widening-still.svg" data-motion-src="../../../../assets/concept-animations/mcts-progressive-widening-motion.svg" alt="動作數量上限在造訪次數 1、4、9、16 時呈階梯狀增加，四個候選動作依序開放。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

[GitHub 靜態預覽](../../../../assets/concept-animations/mcts-progressive-widening-still.svg)

*原創教學動畫（CC BY-SA 4.0）。* 可使用播放／暫停或靜態預覽。對大型或連續動作空間，常見的擴寬規則以造訪次數的次線性冪次限制儲存的動作數量（Moerland 等人，2018，第 3.1 節）。此處整數上限為 floor(sqrt(N))，且 N 至少為 1。完成造訪 1、4、9、16 次時，上限分別為 1、2、3、4。橘色游標掃過上限曲線；卡片表示新開放的動作名額，假設名額立即填滿。兩個門檻之間，搜尋可以重訪既有動作，而不必每次新增動作。實作在取整與零次造訪的初始化方式可能不同。此處僅示範動作擴寬；雙重漸進式擴寬也會限制隨機環境的取樣後繼狀態數量。數值是人工示意，並非模型實測值。

## 結果與限制

- MCTS 不需要人工撰寫的評估函數，增加迭代次數有助於改善估計，但有限預算下的表現不保證單調改善。
- 在單一著法就能決定勝負的遊戲中，隨機模擬可能誤導判斷，因此模擬策略很重要。
- 要得到準確估計需要許多次迭代，在時間有限的情況下成本很高。
- Browne 等人（2012）綜述了各種變體及其在不同遊戲中的表現。

## 應用

- **圍棋**：結合神經網路的 MCTS 在圍棋中達到強勁水準（Silver 等人，2016）。
- **一般遊戲對弈**：MCTS 能處理許多只需少量遊戲專屬知識的遊戲。
- **規劃**：針對分支因子很大的決策問題，採用取樣式搜尋。

## 開放問題

- 為新遊戲選擇探索常數與模擬策略，目前仍依賴調校。
- 把 MCTS 與學得的模型結合，並理解學得的價值何時有幫助、何時有害，是活躍的研究方向。
- 把 MCTS 延伸到不完全資訊與連續動作空間，比完全資訊的情形困難得多。

## 參考文獻

### 奠基性論文

- Kocsis, L. & Szepesvári, C. (2006). Bandit based Monte-Carlo planning. In *Machine Learning: ECML 2006*, Lecture Notes in Computer Science, 282–293. https://doi.org/10.1007/11871842_29 — 提出 UCT，即在搜尋樹的每個節點套用 UCB1 規則，並分析其在有限期問題上的收斂性。
- Coulom, R. (2007). Efficient selectivity and backup operators in Monte-Carlo tree search. In *Computers and Games*, Lecture Notes in Computer Science, 72–83. https://doi.org/10.1007/978-3-540-75538-8_7 — 比較圍棋程式中的回傳運算子，即合併子節點結果的規則。
- Auer, P., Cesa-Bianchi, N. & Fischer, P. (2002). Finite-time analysis of the multiarmed bandit problem. *Machine Learning* 47(2–3), 235–256. https://doi.org/10.1023/A:1013689704352 — 給出選擇規則所依據的 UCB1 界限。
- Gelly, S. & Silver, D. (2011). Monte-Carlo tree search and rapid action value estimation in computer Go. *Artificial Intelligence* 175, 1856–1875. https://doi.org/10.1016/j.artint.2011.03.007 — 提出 RAVE，在樹上的不同位置之間共享著法統計量，並報告其在圍棋中的使用。
- Silver, D. et al. (2017). Mastering the game of Go without human knowledge. *Nature* 550, 354–359. https://doi.org/10.1038/nature24270 — 僅透過自我對弈訓練圍棋程式，結合神經網路與樹搜尋。

- Moerland, T. M., Broekens, J., Plaat, A. & Jonker, C. M. (2018). A0C: Alpha Zero in Continuous Action Space. arXiv. https://arxiv.org/abs/1805.09613 — 第 3.1 節說明連續動作空間的漸進式擴寬。

### 綜述與教科書

- Browne, C. B. et al. (2012). A survey of Monte Carlo tree search methods. *IEEE Transactions on Computational Intelligence and AI in Games* 4(1), 1–43. https://doi.org/10.1109/TCIAIG.2012.2186810 — MCTS 變體與應用的綜述。
- Silver, D. et al. (2016). Mastering the game of Go with deep neural networks and tree search. *Nature* 529(7587), 484–489. https://doi.org/10.1038/nature16961 — 把 MCTS 與深度網路結合，在圍棋中達到專家水準。
- Russell, S. & Norvig, P. *Artificial Intelligence: A Modern Approach*, 4th ed. Pearson. http://aima.cs.berkeley.edu/ — 對抗式與取樣式搜尋的教科書背景。
