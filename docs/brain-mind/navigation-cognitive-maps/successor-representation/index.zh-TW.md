---
translation_reviewed: 2026-11-18
status: complete
last_reviewed: 2026-10-28
tags:
- reinforcement learning
- neuroscience
- representation learning
- navigation
aliases:
  - 後繼表徵
  - Successor representation
  - SR
---

# 後繼表徵（Dayan，1993）

後繼表徵（SR）用智慧體從某狀態出發、預期會到達的未來狀態來描述該狀態。價值再由這張預測地圖與各狀態的獎勵結合而得。由於這張地圖不依賴獎勵，獎勵改變時仍能使用同一張地圖。Gershman（2018）回顧其計算邏輯與神經證據。

本頁屬於[空間導航與認知地圖](../index.md)。它詳細說明一種方法。此想法在海馬迴的部分見[位置細胞頁面](../place-cells/index.md)。

## 概述

設想一隻老鼠走過迷宮去找食物。它對每個位置的價值估計取決於兩件事：從該處出發，它多常能到達食物；以及食物有多少。SR 把第一部分保存為儲存的預測。食物的數量改變時，只需更新第二部分。

## 關鍵概念

- **佔據**：未來某狀態被造訪的頻率，並按造訪的遠近加權。越遠的造訪權重越低，由折扣因子決定。
- **後繼表徵**：對每個狀態，從該起點出發，所有狀態期望折扣佔據值組成的向量。
- **獎勵向量**：每個狀態所附的獎勵。改變它不會改變 SR。
- **時序差分（TD）學習**：從經驗中一步一步學習 SR 的方法。

## 問題

時序差分學習從經驗估計價值。Dayan（1993）主張，用來做這些估計的表徵很重要。摘要中說，狀態之間適當的泛化取決於它們後繼狀態的相似程度，因此表徵應該反映這種相似性。一般的狀態價值估計並不記錄這種結構，而獎勵改變時就必須重新建立。

## 核心想法

Dayan（1993）示範了如何用 TD 機制學習一種表徵，其中每個狀態由其後續狀態來描述。SR 的學習方式與價值估計相同。學成之後，某狀態的價值就是其 SR 以獎勵加權後的總和。因此 SR 把任務的兩個部分分開：哪些狀態通往哪些狀態的時間結構，以及各狀態所附的獎勵。

## 方程式或演算法

令 \(M(s, s')\) 為從狀態 \(s\) 出發，對狀態 \(s'\) 的期望折扣造訪次數，令 \(R(s')\) 為 \(s'\) 的獎勵。則

$$
M(s, s') = \mathbb{E}\left[\sum_{t \ge 0} \gamma^{t}\, \mathbf{1}[s_t = s'] \,\middle|\, s_0 = s\right]
$$

且

$$
V(s) = \sum_{s'} M(s, s')\, R(s')
$$

其中 \(\gamma\) 為折扣因子。觀察到從 \(s\) 轉移到 \(s'\) 之後，列 \(M(s, \cdot)\) 以一步 TD 更新：

$$
M(s,\cdot) \leftarrow M(s,\cdot) + \alpha\,[\mathbf{1}_{s} + \gamma\, M(s',\cdot) - M(s,\cdot)]
$$

其中 \(\alpha\) 為學習率。獎勵權重 \(R\) 則另外從各狀態觀察到的獎勵中估計。由於 \(M\) 由智慧體的策略定義，改變策略就會改變 \(M\)。


### 折扣佔據與獎勵重估的動態示範

<img data-source-asset-urls src="../../../assets/concept-animations/successor-occupancy-still.svg" data-motion-src="../../../assets/concept-animations/successor-occupancy-motion.svg" data-still-src="../../../assets/concept-animations/successor-occupancy-still.svg" alt="橘色標記依序走過五個狀態，折扣造訪長條累積；紫色獎勵標記改變位置後，狀態價值改變但佔據權重不變">

*原創教學動畫（CC BY-SA 4.0）。* 在**確定性、單回合且固定策略**的鏈狀環境中，代理人依序造訪 $S_0\rightarrow S_1\rightarrow S_2\rightarrow S_3\rightarrow S_4$，並在 $S_4$ 終止。令 $\gamma=0.7$，因此 $M(S_0,S_j)=\gamma^j$（$j=0,\ldots,4$）；終止後不再計算吸收狀態的重複造訪。橘色標記沿狀態前進，青綠色長條依序累積折扣造訪量。紫色標記起初位於 $S_4$ 且 $R(S_4)=1$，因此 $V(S_0)=0.7^4=0.2401$；改將獎勵設於 $S_2$ 後，$V(S_0)=0.7^2=0.49$，而 **$M$ 保持不變**。此結果以轉移機率與策略不變為前提。全部數值皆為人工解析示意，並非動物行為或神經活動的實測值。在 MkDocs 可播放／暫停；亦有 [GitHub 靜態預覽](../../../assets/concept-animations/successor-occupancy-still.svg)。

以 Tab 聚焦圖表區，再按左右方向鍵捲動；播放控制會留在可見範圍內。每次抵達狀態時才加入一次折扣造訪；標記在兩個狀態間移動只是轉移示意，不代表部分造訪。完整列 M 保持不變直到整段示範重播；底部數字是各狀態完整造訪的權重。


### 向量 TD 更新的動態示範

<img data-source-asset-urls src="../../../assets/concept-animations/successor-td-row-backup-still.svg" data-motion-src="../../../assets/concept-animations/successor-td-row-backup-motion.svg" data-still-src="../../../assets/concept-animations/successor-td-row-backup-still.svg" alt="三列對齊的佔據向量呈現從 A 轉移到 B 時的原始估計、Bootstrap 目標與半步更新。">

*原創教學動畫（CC BY-SA 4.0）。* 在確定性單回合鏈 A → B → C 中，終止狀態 C 只計一次。將 A 的估計列設為 (1, 0, 0)，B 已學得的列設為 (0, 1, 0.5)，折扣因子與學習率均為 0.5。觀察到 A → B 後，當前狀態的 one-hot 向量加上折扣後的 B 列，得到目標 (1, 0.5, 0.25)。向量 TD 誤差為 (0, 0.5, 0.25)，更新後 A 列為 (1, 0.25, 0.125)。橘色列是目標；青綠色列向目標移動一半。插值僅用於呈現一次離散更新，不代表額外的學習步驟；此次更新固定 B 列。所有數值為教學示意，並非神經活動實測值。 在 MkDocs 使用播放／暫停；亦可查看 [GitHub 靜態預覽](../../../assets/concept-animations/successor-td-row-backup-still.svg)。

以 Tab 聚焦圖表區，再按左右方向鍵捲動；播放控制會留在可見範圍內。

### 循環中的重複折扣佔據

<img data-source-asset-urls src="../../../assets/concept-animations/successor-cycle-occupancy-still.svg" data-motion-src="../../../assets/concept-animations/successor-cycle-occupancy-motion.svg" data-still-src="../../../assets/concept-animations/successor-cycle-occupancy-still.svg" alt="標記在 A 與 B 之間交替移動，逐一揭露六次折扣造訪，並分別累積兩個狀態的佔據量。">

*原創教學動畫（CC BY-SA 4.0）。* 在持續性的確定性循環 A → B → A 中，從 A 出發，折扣因子為 0.5。每次抵達才加入對應權重，包含時間零的初始造訪。至時間五為止，A 的總和為 1 + 1/4 + 1/16 = 1.3125；B 的總和為 1/2 + 1/8 + 1/32 = 0.65625。這些是截斷的累積佔據量而非機率；無限時域的等比級數分別為 4/3 與 2/3。橘色標記在抵達前後的移動只是視覺示意，不會加入部分造訪。動畫重播只是重設圖表，而非持續性過程終止。所有數值為解析教學算例，並非實測結果。 在 MkDocs 使用播放／暫停；亦可查看 [GitHub 靜態預覽](../../../assets/concept-animations/successor-cycle-occupancy-still.svg)。

以 Tab 聚焦圖表區，再按左右方向鍵捲動；播放控制會留在可見範圍內。

## 結果

Dayan（1993）以一個導航任務說明此方法，摘要把結果描述為在各狀態之間適當地分布。摘要把這視為方法的示範，而非關於大腦的證據。

後來的研究把此想法應用於人類選擇（Momennejad 等人，2017），並把它與海馬迴位置細胞相連（Stachenfeld 等人，2017）。這些在相關頁面中討論。

## 限制

- **轉移改變時必須重新學習。** SR 概括了狀態之間的轉移，因此狀態之間的路徑改變時，受影響的預測必須更新。當只有獎勵改變時，SR 不必重新學習。
- **儲存。** SR 是以狀態為索引的矩陣。狀態空間很大時，儲存與學習都很昂貴。
- **依賴策略。** SR 是在特定策略下定義的，不同的行動方式會產生不同的 SR。
- **依賴表徵。** 它的效用取決於狀態如何定義，而這個方法本身不解決此問題。

## 關聯

- **多巴胺與 TD 學習**：SR 以與多巴胺被認為傳遞的訊號同類的時序差分更新來學習。見[多巴胺的獎勵預測誤差](../../neuroscience/dopamine-reward-prediction-error/index.md)。
- **有模型與無模型控制**：SR 儲存關於未來的預測，但不需要完整的獎勵模型，因此常被視為兩者之間的折衷（Momennejad 等人，2017；Russek 等人，2017）。見[有模型與無模型控制](../../decision-reward/model-based-vs-model-free/index.md)。
- **位置細胞**：海馬迴中的預測地圖可以被讀為空間上的 SR。見[位置細胞與認知地圖假說](../place-cells/index.md)。
- **AI 中的強化學習**：SR 是[強化學習](../../../theory/paradigms/reinforcement-learning/index.md)中研究的表徵之一，與[有模型的強化學習](../../../theory/paradigms/reinforcement-learning/model-based-rl/index.md)密切相關。

## 應用

- **模擬人類學習**：Momennejad 等人（2017）把 SR 應用於人類強化學習，檢驗人類的學習是否符合這種預測式解釋。
- **解讀海馬迴**：Stachenfeld 等人（2017）提出海馬迴是一張預測地圖，這張地圖借鏡強化學習的想法，把此方法與空間記憶連在一起。
- **任務之間的轉移**：由於 SR 不依賴獎勵，獎勵改變時仍可重用，這正是 SR 定義所帶來的特性。

## 未解問題

- **SR 在哪裡計算？** 大腦是在海馬迴、皮質或其他地方計算 SR，仍在研究中。
- **在豐富的狀態空間中如何學習 SR？** 原論文的表格式情形不能直接套用到學習得來或高維的表徵。
- **它能解釋多少行為？** SR 可能解釋某些選擇而非其他，它與有模型控制如何互動，仍有爭議。

## 參考文獻

### 開創性論文

- Dayan, P.（1993）。Improving generalization for temporal difference learning: the successor representation。*Neural Computation*。https://doi.org/10.1162/neco.1993.5.4.613 — 示範時序差分學習如何學到一種表徵，其中每個狀態由其後繼狀態描述，並以一個導航任務說明。
- Stachenfeld, K. L.、Botvinick, M. M. 與 Gershman, S. J.（2017）。The hippocampus as a predictive map。*Nature Neuroscience*。https://doi.org/10.1038/nn.4650 — 借鏡強化學習，提出海馬迴位置細胞攜帶的是預測地圖，而非純粹的空間地圖。

### 綜述與教科書

- Gershman, S. J.（2018）。The Successor Representation: Its Computational Logic and Neural Substrates。*Journal of Neuroscience*。https://doi.org/10.1523/JNEUROSCI.0151-18.2018 — 回顧後繼表徵的計算邏輯與大腦中的證據。

### 文章與文件

- Momennejad, I. 等人（2017）。The successor representation in human reinforcement learning。*Nature Human Behaviour*。https://doi.org/10.1038/s41562-017-0180-8 — 把後繼表徵應用於人類強化學習，並以兩項人類行為研究加以檢驗。
- Russek, E. M. 等人（2017）。Predictive representations can link model-based reinforcement learning to model-free mechanisms。*PLoS Computational Biology*。https://doi.org/10.1371/journal.pcbi.1005768 — 主張預測表徵可以連結有模型與無模型的強化學習。
