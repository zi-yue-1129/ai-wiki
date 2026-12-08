---
translation_reviewed: 2026-10-28
related:
- theory/paradigms/reinforcement-learning
- brain-mind/neuroscience
tags:
- reinforcement learning
- decision making
aliases:
  - 有模型與無模型控制
  - 模型基礎與模型自由
  - Model-Based vs Model-Free
  - Model-Free Reinforcement Learning
---

# 有模型與無模型控制

有模型與無模型控制是代理人從經驗中選擇行動的兩種方式。無模型控制器直接從過去的獎勵中學習每個行動的好壞。有模型控制器則學習世界如何運作，並用這個模型進行規劃。這個區分來自強化學習，神經科學則借用它來探問大腦依賴哪一種、以及何時依賴哪一種。

本頁是[決策、多巴胺與獎勵](../index.md)的子頁。上層頁面提供概述，本頁說明這個區分，以及 Daw、Niv 與 Dayan（2005）的仲裁提案。

## 概述

以一個例子來說：道路封閉後選擇上班的路線。無模型的習慣說「上次走左邊沒問題，所以走左邊」。有模型的規劃說「左邊封閉，所以走右邊」，它用到了對路網的知識。習慣便宜又快；規劃能立即適應變化，但需要更多運算與時間。

## 獎勵重估：重新規劃與快取價值

<div class="concept-motion-scroll" style="max-width:100%;overflow-x:auto" role="region" tabindex="0" aria-label="可水平捲動的教學動畫">
<div style="width:640px;min-width:640px"><img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto;display:block" width="640" height="360" src="../../../assets/concept-animations/mbmf-revaluation-still.svg" data-motion-src="../../../assets/concept-animations/mbmf-revaluation-motion.svg" data-still-src="../../../assets/concept-animations/mbmf-revaluation-still.svg" alt="獎勵變動後，有模型控制器立即改選路線 B，無模型控制器仍沿用路線 A 的舊價值，直到收到回饋才更新。" loading="lazy">
</div></div>

*原創連續教學動畫（CC BY-SA 4.0）。* 在**人工設計的單步決策任務**中，路線 A、B 的初始獎勵分別為 +5、+2。當外部資訊通知 A 的獎勵**降為 0**，且有模型代理人**已取得更新後的獎勵模型**時，規劃價值由 $(5,2)$ 變為 $(0,2)$，因此無須再次走 A 就能改選 B。無模型代理人原先仍沿用快取價值 $(5,2)$，會先選擇 A；**收到獎勵為 0 的回饋後**，示意更新

$$
\begin{gathered}
Q_A\leftarrow(1-\alpha)Q_A+\alpha r,\\
(1-0.7)5+0.7(0)=1.5.
\end{gathered}
$$

令 $\alpha=0.7$，便得到 $Q_A=1.5<Q_B=2$。全部數值與時間順序均為教學示意，**不是行為實測值，也不能證明特定腦區實作了兩套獨立控制器**。MkDocs 網站可用**播放／暫停動畫**（Tab 聚焦後按 Enter 或空白鍵）；GitHub 與減少動態效果的讀者會看到重估後、收到回饋前的靜態對照。[Daw、Niv 與 Dayan（2005）](https://doi.org/10.1038/nn1560)提出了兩類控制系統及仲裁的理論。

Revalue 與 Feedback 是離散事件：獎勵、規劃價值與規劃選擇在 Revalue 同時改變；快取價值與選擇只在 Feedback 改變。長條共用每單位獎勵 36 像素的尺度。循環結束會重設整個示例，移動時間軸不是實測反應時間。 [GitHub static preview](../../../assets/concept-animations/mbmf-revaluation-still.svg).

### 固定獎勵下的轉移重估

<div class="concept-motion-scroll" tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的轉移重估教學動畫">
  <img data-source-asset-urls src="../../../assets/concept-animations/mbmf-transition-revaluation-still.svg" data-motion-src="../../../assets/concept-animations/mbmf-transition-revaluation-motion.svg" data-still-src="../../../assets/concept-animations/mbmf-transition-revaluation-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="行動 A 通往獎勵 8 的機率由 0.75 降至 0.25；規劃價值由 6 降至 2，快取價值維持 6，行動 B 維持 4。">
</div>

*原創教學動畫，CC BY-SA 4.0。MkDocs 可使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）；GitHub 與減少動態效果設定使用[GitHub 靜態預覽](../../../assets/concept-animations/mbmf-transition-revaluation-still.svg)。*

與獎勵重估不同，這裡的獎勵本身維持不變。在此人工設計的單步任務中，行動 A 以機率 p 得到終止獎勵 8，否則得到 0；B 的終止獎勵固定為 4。有模型控制器取得更新後的轉移模型：p 由 0.75 降至 0.25，因此 A 的期望報酬 8p 由 6 降為 2。B 維持 4。貪婪規劃選擇由 A 改為 B，p = 0.5 時兩者並列。無模型控制器在學習更新之前仍保留快取報酬 (6, 4)，本圖未呈現後續更新。箭頭粗細代表轉移機率（為易讀性保留非零的基本線寬），規劃長條與其同步變化。並列時的暫停及模型間的插值只是視覺解說，不是實際學習動力學。此例隔離取得轉移模型的效果，並非主張真實代理人會自動得知轉移變化。所有數值都是教學示意，並非行為實測資料。

## 核心概念

- **無模型價值（model-free value）**：從行動之後得到的獎勵學來的行動好壞估計。更新時使用獎勵預測誤差，即實際獲得的獎勵與預期獎勵之差。
- **有模型價值（model-based value）**：在學得的轉移模型（什麼導致什麼）與獎勵模型（每個結果值多少）上進行規劃所得的估計。
- **彈性**：有模型控制在環境改變時能立即更新，因為模型改變後，規劃隨之改變。無模型控制則必須透過經驗重新學習價值。
- **成本**：無模型控制在做決定時成本低；有模型控制則在每次選擇時都要花運算。
- **仲裁（arbitration）**：當兩個控制器意見不合時，決定採用哪一個控制器選擇的規則。

## 以不確定性仲裁

Daw、Niv 與 Dayan（2005）的出發點是：大腦似乎有不止一個選擇行為的控制器，包括一個與前額葉皮質相關、另一個與背外側紋狀體相關。他們的問題是，當兩者意見不合時，應該聽誰的。

他們的答案以強化學習理論為基礎。這兩個系統在計算上的簡單性，與彈性及統計效率之間做取捨。他們的提案是一個以不確定性為基礎的貝氏仲裁規則：在每一刻，估計較可靠的控制器接管。作者主張，這個規則能解釋一系列關於哪個系統在何種情境中佔主導的實驗發現。

仲裁的大致運作如下：

1. 維持一個從獎勵預測誤差學得的無模型行動價值估計。
2. 維持一個在學得模型上規劃所得的有模型估計。
3. 估計每個控制器的價值估計有多不確定。
4. 由不確定性較低的控制器來控制選擇。

論文中的精確形式，對不確定性與仲裁的描述比這裡的大綱更為詳細；本頁所用的摘要沒有寫出其方程式。

### 隨證據累積比較不確定性

<div class="concept-motion-scroll" tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的不確定性仲裁教學動畫">
  <img data-source-asset-urls src="../../../assets/concept-animations/mbmf-uncertainty-arbitration-still.svg" data-motion-src="../../../assets/concept-animations/mbmf-uncertainty-arbitration-motion.svg" data-still-src="../../../assets/concept-animations/mbmf-uncertainty-arbitration-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="有模型控制器的觀測數由 0、1、3 增至 7，後驗變異數由 1 降至 0.5、0.25、0.125；無模型的變異數固定為 0.25，因此經過並列後改由有模型控制器優先。">
</div>

*原創教學動畫，CC BY-SA 4.0。MkDocs 可使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）；GitHub 與減少動態效果設定使用[GitHub 靜態預覽](../../../assets/concept-animations/mbmf-uncertainty-arbitration-still.svg)。*

這是獨立的**純量高斯教學算例**，不是 Daw、Niv 與 Dayan（2005）的仲裁方程式。假設兩種控制器對與選擇相關的純量具有同等校準的估計，且意見不同時以後驗變異數較小者為優先。常態先驗的變異數為 1，各次獨立常態觀測的已知雜訊變異數亦為 1，則 n 次觀測後的後驗精度為 1 + n，後驗變異數為 1/(1+n)。無模型控制器的變異數固定為 0.25（在同一簡化假設下已觀測三次）；僅讓有模型控制器取得新觀測。當 n = 0、1、3、7 時，其變異數分別為 1、0.5、0.25、0.125。藍色長條依序揭露這四個狀態，橘色虛線固定在 0.25。規則一開始偏好無模型控制器，n = 3 時無法僅以變異數決定，之後偏好有模型控制器。控制器優先權並非行動選擇。這些數值由假設的高斯模型推導，並非實測資料；動畫也未模擬完整轉移樹的不確定性、環境變動、運算成本或神經活動。

## 結果

摘要指出，這個以不確定性為基礎的規則能解釋一系列關於兩個系統優勢地位的實驗發現，且是以定性方式報告。摘要沒有數值擬合，因此本頁不引用任何數字。

## 限制

- 這項提案是關於仲裁的理論，它所解釋的證據來自有限的實驗範式。
- 兩種控制器如何對應到特定腦區，仍是開放的問題；摘要並未解決。
- 兩個系統可能以簡單切換無法捕捉的方式互動，例如一方訓練另一方；仲裁觀點並不排除這種可能。

## 與其他主題的關聯

- **獎勵預測誤差**：無模型控制器由多巴胺神經元所發出的同一種預測誤差更新。見[多巴胺的獎勵預測誤差](../../neuroscience/dopamine-reward-prediction-error/index.zh-TW.md)。
- **擴散決策模型**：這是另一個問題，關於證據如何累積成選擇。見[擴散決策模型](../diffusion-model/index.md)。
- **強化學習**：同一個區分也是 AI 代理人的核心，它們結合學得的價值與規劃。見[強化學習](../../../theory/paradigms/reinforcement-learning/index.md)。

## 應用

- **計算精神醫學**：把對有模型與無模型控制的權重擬合到行為上，用以研究成癮與強迫等狀況。這些是研究工具，並非臨床診斷。
- **AI 代理人**：許多系統結合學得的價值函數（無模型部分）與在學得模型上的搜尋或規劃（有模型部分），而如何結合兩者是實務上的設計問題。

## 開放問題

- **兩個系統是相互競爭還是相互合作？** 仲裁把它們視為競爭者，而一方訓練另一方的現象則暗示合作。
- **哪個訊號驅動仲裁？** 不確定性是一個候選；大腦也可能使用成本或時間壓力等其他訊號。
- **兩個系統如何對應到大腦？** 前額葉與紋狀體的對應是有用的起點，但仍需直接檢驗。

## 參考文獻

### 開創性論文

- Daw, N. D., Niv, Y. & Dayan, P.（2005）。Uncertainty-based competition between prefrontal and dorsolateral striatal systems for behavioral control. *Nature Neuroscience*。https://doi.org/10.1038/NN1560 — 提出有模型與無模型控制器之間以不確定性為基礎的仲裁。
- Schultz, W., Dayan, P. & Montague, P. R.（1997）。A Neural Substrate of Prediction and Reward. *Science*。https://doi.org/10.1126/science.275.5306.1593 — 顯示多巴胺神經元發出獎勵預測誤差，這正是無模型控制所用的學習訊號。

### 綜述與回顧

- Gold, J. I. & Shadlen, M. N.（2007）。The neural basis of decision making. *Annual Review of Neuroscience*。https://doi.org/10.1146/annurev.neuro.29.051605.113038 — 回顧神經元如何把證據累積至決策，此處引用以說明選擇的神經框架。
- Dayan, P. & Daw, N. D.（2008）。Decision theory, reinforcement learning, and the brain. *Cognitive, Affective, & Behavioral Neuroscience*。https://doi.org/10.3758/CABN.8.4.429 — 回顧決策理論與強化學習模型如何與大腦中的選擇相關，包括兩種控制器。
- Sutton, R. S. & Barto, A. G.（2018）。*Reinforcement Learning: An Introduction*，第二版。MIT Press。http://incompleteideas.net/book/the-book-2nd.html — 關於無模型價值學習與以模型規劃的標準教科書。
