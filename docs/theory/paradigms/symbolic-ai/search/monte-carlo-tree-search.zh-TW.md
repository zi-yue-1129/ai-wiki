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

## 變體

- **UCT** 是標準的選擇規則，大多數 MCTS 實作都採用。
- **RAVE**（快速動作價值估計）在樹上不同位置出現的相同著法之間共享統計量。它曾被用來加速圍棋程式早期的學習（Gelly 與 Silver，2011）。
- **學得的策略與價值**：AlphaGo 以神經網路引導選擇，並與模擬一同估計價值（Silver 等人，2016）。AlphaGo Zero 之後僅從自我對弈學習，未使用人類棋譜（Silver 等人，2017）。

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

### 綜述與教科書

- Browne, C. B. et al. (2012). A survey of Monte Carlo tree search methods. *IEEE Transactions on Computational Intelligence and AI in Games* 4(1), 1–43. https://doi.org/10.1109/TCIAIG.2012.2186810 — MCTS 變體與應用的綜述。
- Silver, D. et al. (2016). Mastering the game of Go with deep neural networks and tree search. *Nature* 529(7587), 484–489. https://doi.org/10.1038/nature16961 — 把 MCTS 與深度網路結合，在圍棋中達到專家水準。
- Russell, S. & Norvig, P. *Artificial Intelligence: A Modern Approach*, 4th ed. Pearson. http://aima.cs.berkeley.edu/ — 對抗式與取樣式搜尋的教科書背景。
