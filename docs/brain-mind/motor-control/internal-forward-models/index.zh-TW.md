---
translation_reviewed: 2026-11-18
tags:
- motor control
- internal models
- prediction
- neuroscience
aliases:
  - 內部前向模型
  - 前向模型
  - Internal forward model
  - Forward model
  - Efference copy
---

# 內部前向模型（Kawato 1987；Wolpert、Ghahramani 與 Jordan 1995）

內部前向模型是神經系統內部習得的映射，從運動指令與身體當前的狀態，映射到預測的下一個狀態。大腦可以利用這樣的預測，在延遲的感覺回饋抵達之前就採取行動，也能分辨自身感覺與外在世界的變化。這是運動控制中長久存在的想法，也是基於模型的強化學習的基本組成部分。

本頁屬於[運動控制與小腦](../index.md)。它詳細說明一種方法。它與另外兩種方法的關係，見章節概述。

## 概述

假設你移動手，而世界碰撞了它。感覺訊號會在事件發生後的一小段時間才抵達，而到那時下一個指令已經必須發出。只對回饋作出反應的控制器總會慢半拍。前向模型的想法是：大腦持續保有一個對自身動作會產生什麼結果的預測，並在真實回饋抵達時修正這個預測。

## 問題

運動控制面臨延遲、雜訊與動力學的變化。來自眼睛與皮膚的回饋需要時間才能抵達大腦，因此只依賴回饋的控制器無法進行快速修正。在感測器有雜訊時，大腦還必須推斷手臂的當前狀態，例如位置與速度。問題在於，神經系統如何在這些限制下規劃並修正動作，以及它是否在內部表示自身指令的結果。

## 核心想法

核心主張是，神經系統包含兩種互補的習得映射。前向模型根據當前狀態與送出的指令，預測下一個感覺狀態。反向模型，也就是控制器，則產生一個能帶來期望狀態的指令。前向模型的預測能立即取得，因此可以與延遲的回饋結合，得到對當前狀態更好的估計。

Kawato、Furukawa 與 Suzuki（1987）提出一個用於隨意動作控制與學習的階層式網路，其中動力學與反向動力學模型經由練習習得；他們以機器人操作器作為受控系統的電腦模擬加以檢驗。Wolpert、Ghahramani 與 Jordan（1995）提出一個感覺運動整合的內部模型，其中預測與感測到的資訊會被結合，以估計身體的狀態。

## 方程式與演算法

前向模型根據當前狀態與指令預測下一個狀態：

$$
\hat{x}_{t+1} = f(x_t, u_t)
$$

預測的狀態在回饋抵達時會被修正。在線性情況下，這就是卡爾曼濾波器所用的更新式：

$$
\hat{x}_{t+1} \leftarrow \hat{x}_{t+1} + K\,(y_{t+1} - \hat{y}_{t+1})
$$

其中 \(y_{t+1}\) 是觀察到的感覺回饋，\(\hat{y}_{t+1}\) 是預測的回饋，\(K\) 是增益，決定誤差在多大程度上改變估計。前向模型提供預測；增益則決定控制器相對於預測，對回饋的信任程度。

學習通常以誤差驅動的方式描述。預測的感覺回饋與實際回饋之間的不一致，被用來調整前向模型。

### 動態示例：先行預測、延遲回饋與狀態修正

<img data-source-asset-urls src="../../../assets/concept-animations/forward-prediction-correction-still.svg" data-motion-src="../../../assets/concept-animations/forward-prediction-correction-motion.svg" data-still-src="../../../assets/concept-animations/forward-prediction-correction-still.svg" alt="內部前向模型先產生藍色預測位置，橘色感覺回饋延遲出現，再以青綠色標示修正後的估計">

*原創教學示意（CC BY-SA 4.0）。* GitHub 預設呈現可直接閱讀的靜態圖；MkDocs 網站則增強為 **12 秒連續動畫**，可使用播放／暫停與鍵盤操作，並遵循減少動態效果偏好。藍色預測位置先推進，橘色觀測值隨後出現，青綠色修正估計再向觀測值移動一部分。[直接開啟動畫 SVG](../../../assets/concept-animations/forward-prediction-correction-motion.svg)。

此處為刻意簡化的**一維人工數值**：預測值 0.60、觀測值 0.90，因此感覺預測誤差為 +0.30。採用純示意增益 \(K=0.50\) 時，修正值為 \(0.60+0.50(0.90-0.60)=0.75\)。**不是人類神經資料或生理增益量測。** 動畫只呈現狀態估計中的觀測修正，不代表完整的運動控制迴路；其概念與下方引用的 Wolpert、Ghahramani 與 Jordan（1995）狀態估計框架相符。

以 Tab 聚焦圖表區，再按左右方向鍵捲動；播放控制保持可見。結果保留到整段示範重新開始，不將返回起點畫成另一個回饋修正。頂部數值卡與虛線是固定摘要，不表示觀測值已到達。點的移動逐步揭示一次代數更新，並不是延遲補償器或多步濾波器的模擬。

### 動態示例: 跨試驗的預測誤差學習

<img data-source-asset-urls src="../../../assets/concept-animations/forward-error-learning-still.svg" data-motion-src="../../../assets/concept-animations/forward-error-learning-motion.svg" data-still-src="../../../assets/concept-animations/forward-error-learning-still.svg" alt="藍色預測從零依序升至 0.5、0.75、0.875，與目標值 1 的橘色虛線誤差逐步縮短。">

*原創教學示意（CC BY-SA 4.0）。* GitHub 顯示最終靜態圖；MkDocs 提供 10 秒連續動畫，可播放／暫停並支援鍵盤及減少動態效果偏好。以 Tab 聚焦圖表區，再按左右方向鍵捲動。[直接開啟動畫 SVG](../../../assets/concept-animations/forward-error-learning-motion.svg)。

不同於前一張圖的觀測修正，此例是在各次試驗間更新模型參數。假設純量前向模型的預測為 `y_hat = w u`，重複的指令為 `u = 1`，觀測結果為 `y = 1`，初始參數 `w = 0`，平方損失為 `L = (y_hat − y)^2 / 2`。以學習率 0.5 執行梯度下降，得到 `w_next = w + 0.5 (1 − w)`。三次更新後的預測分別是 0.5、0.75、0.875，剩餘誤差為 0.5、0.25、0.125。藍色點代表離散更新，連線只是逐步揭露結果，並非額外觀測；橘色虛線標示剩餘預測誤差。下方引用的 Shadmehr、Smith 與 Krakauer（2010）回顧感覺預測誤差驅動的運動適應。此為監督式學習的人工算例，並非該研究的適應模型、生理實測數據，亦不表示大腦執行梯度下降。

### 動態示例：延遲觀測與指令重播

<img data-source-asset-urls src="../../../assets/concept-animations/forward-delayed-replay-still.svg" data-motion-src="../../../assets/concept-animations/forward-delayed-replay-motion.svg" data-still-src="../../../assets/concept-animations/forward-delayed-replay-still.svg" alt="時間零的觀測值 0.5 在時間二抵達；重播兩個已儲存的單位指令後，最新估計由 2 修正為 2.5。">

*原創教學示意（CC BY-SA 4.0）。* GitHub 顯示最終靜態預覽；MkDocs 提供 10 秒連續動畫，可播放／暫停並支援鍵盤與減少動態效果偏好。以 Tab 聚焦圖表區，再按左右方向鍵捲動。 [直接開啟動畫 SVG](../../../assets/concept-animations/forward-delayed-replay-motion.svg).

前一個量測更新示例使用時間相符的預測與觀測。真正延遲的觀測則必須對應其原始時間戳記。考慮人工設定的確定性系統 `x_next = x + u`，初始估計為零，保留兩個已執行的指令（+1、+1）；時間 0、1、2 的預測狀態依序為 (0, 1, 2)。在時間 2 收到對時間 0 狀態的精確觀測值 0.5。將歷史估計替換為 0.5（此純量算例相當於單位增益），再使用儲存的指令重新計算預測，得到 (0.5, 1.5, 2.5)。橘色虛線箭頭指出觀測的時間戳記，青綠色線段逐步揭露重新計算的結果；指令是在模型中重播，而非再次實際執行。若誤將 0.5 當作當前觀測值，便會錯誤地將估計往回拉。有量測雜訊或動力學不確定性時，增益、共變異數與中間觀測也會影響更新。此為延遲量測的人工計算示例，非實測結果或生物演算法的重現。

### 動態示例：逆向指令的非唯一性

<img data-source-asset-urls src="../../../assets/concept-animations/inverse-command-redundancy-still.svg" data-motion-src="../../../assets/concept-animations/inverse-command-redundancy-motion.svg" data-still-src="../../../assets/concept-animations/inverse-command-redundancy-still.svg" alt="標記沿兩個指令總和為一的直線移動，指令長條此消彼長，而平方努力成本在兩者均分時達到最小值。">

*原創教學示意（CC BY-SA 4.0）。* GitHub 顯示最終靜態預覽；MkDocs 提供 10 秒連續動畫，可播放／暫停並支援鍵盤與減少動態效果偏好。以 Tab 聚焦圖表區，再按左右方向鍵捲動。 [直接開啟動畫 SVG](../../../assets/concept-animations/inverse-command-redundancy-motion.svg).

前向映射不一定具有唯一的反函數。假設兩個非負純量致動器具有相同的單位效應，因此輸出位移為 `y = u1 + u2`，期望位移為 1。藍色直線上從 (0, 1) 到 (1, 0) 的所有指令組合均能達成目標；這些指令的差異位於前向映射的零空間。若努力成本為 `J = u1^2 + u2^2`，代入 `u2 = 1 − u1` 可得 `J = 2(u1 − 0.5)^2 + 0.5`。均分指令 (0.5, 0.5) 是此成本下的唯一最小值，兩個端點的成本皆為 1。移動標記與同步長條是在比較可行指令，而非連續學習更新或最佳化軌跡。努力長條以平方函數的取樣值進行插值。真實逆向動力學可能涉及非線性、不對稱致動器成本與限制條件；這些是人工示意數值，而非肌肉活動實測值。此例將上文前向模型與逆向模型的區別連結至[最優回饋控制](../optimal-feedback-control/index.md)討論的冗餘問題。

## 結果

前向模型的實驗證據是間接的。前向模型不能直接觀察，它的存在是從行為推斷出來的。Wolpert、Ghahramani 與 Jordan（1995）主張感覺運動整合需要內部模型。Wolpert、Miall 與 Kawato（1998）則回顧小腦中的內部模型。

## 限制

- **證據是間接的。** 前向模型是從行為與誤差擴散的方式推斷出來的，而不是從單一神經元讀取的。對同樣的資料，也可能有其他解釋。
- **模型的形式不明確。** 大腦學習的是身體的精確模型，還是只在所訓練情境下有效的近似模型，目前尚未定論。
- **模型儲存的位置不確定。** 小腦是主要候選者。[小腦監督式學習](../marr-albus-ito/index.md)一頁說明了 Ito（2008）的假說，即小腦編碼此類模型。其他區域也可能分擔此角色。
- **預測與適應相互關聯。** Shadmehr、Smith 與 Krakauer（2010）回顧證據，顯示前向模型是經由由感覺預測誤差驅動的運動適應而保持校準的。

## 連結

- **最優控制。** 最優回饋控制需要對身體狀態的估計，而前向模型提供此估計。見[最優回饋控制](../optimal-feedback-control/index.md)。
- **小腦。** 小腦被認為學習內部模型，這把本頁連結到[小腦監督式學習](../marr-albus-ito/index.md)。
- **世界模型與基於模型的強化學習。** 預測行動結果的環境學習模型，是前向模型在 AI 中的對應物。見[世界模型與具身智慧](../../../theory/models/world-models/index.md)與[有模型與無模型控制](../../decision-reward/model-based-vs-model-free/index.md)。

## 應用

- **機器人。** 把動力學預測與延遲感測器結合的狀態估計，是機器人控制中的標準做法。見[機器人](../../../applications/robotics/index.md)。
- **基於模型的強化學習。** 學習環境前向模型並以之規劃的代理人，應用的是同一個概念；見[強化學習](../../../theory/paradigms/reinforcement-learning/index.md)。

## 開放問題

- **前向模型在哪裡學習並儲存？** 小腦是候選者，但完整的網路尚未描繪清楚。
- **前向模型是精確的還是近似的？** 大腦的模型是通用的，還是綁定於特定任務，仍有爭議。
- **知覺與動作是否由同一模型服務？** 同一個預測可能同時支持兩者，但共享模型的證據仍在研究中。

## 參考文獻

### 開創性論文

- Kawato, M., Furukawa, K. & Suzuki, R. (1987). A hierarchical neural-network model for control and learning of voluntary movement. *Biological Cybernetics*, 57(3), 169–185. https://doi.org/10.1007/BF00364149 — 提出一個階層式網路，其中動力學與反向動力學模型經由練習習得，並以模擬加以檢驗。
- Wolpert, D. M., Ghahramani, Z. & Jordan, M. I. (1995). An internal model for sensorimotor integration. *Science*, 269(5232), 1880–1882. https://doi.org/10.1126/science.7569931 — 提出感覺運動整合的內部模型，結合預測與感測到的資訊。

### 綜述與教科書

- Wolpert, D. M., Miall, R. C. & Kawato, M. (1998). Internal models in the cerebellum. *Trends in Cognitive Sciences*, 2(9), 338–347. https://doi.org/10.1016/S1364-6613(98)01221-2 — 回顧小腦中前向及反向內部模型的功能、實驗證據與配對模型的學習機制。
- Ito, M.（2008）。Control of mental activities by internal models in the cerebellum。*Nature Reviews Neuroscience*, 9(4), 304–313。https://doi.org/10.1038/nrn2332 — 回顧小腦中內部模型的提議，即 Ito 假說的基礎。 — 回顧小腦中的內部模型。
- Kawato, M. (1999). Internal models for motor control and trajectory planning. *Current Opinion in Neurobiology*, 9(6), 718–727. https://doi.org/10.1016/S0959-4388(99)00028-8 — 討論運動控制與軌跡規劃中的內部模型。
- Shadmehr, R., Smith, M. A. & Krakauer, J. W. (2010). Error correction, sensory prediction, and adaptation in motor control. *Annual Review of Neuroscience*, 33, 89–108. https://doi.org/10.1146/annurev-neuro-060909-153135 — 回顧前向模型如何經由感覺預測誤差驅動的運動適應而保持校準。
