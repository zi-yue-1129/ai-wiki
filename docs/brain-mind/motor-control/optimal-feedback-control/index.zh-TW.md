---
translation_reviewed: 2026-11-18
tags:
- motor control
- optimal control
- neuroscience
aliases:
  - 最優回饋控制
  - Optimal feedback control
  - OFC
  - Todorov and Jordan 2002
---

# 最優回饋控制（Todorov & Jordan，2002）

最優回饋控制主張，動作是由一個在雜訊下最小化成本的控制器所產生，而且控制器只修正對任務有影響的誤差。它提供了對人類動作數項特徵的解釋，也把動作行為連結到工程中使用的最優控制方法。

本頁屬於[運動控制與小腦](../index.md)。它詳細說明一種方法。這類控制器所需的預測機制，見[內部前向模型](../internal-forward-models/index.md)。

## 概述

伸手拿一個杯子時，手並不沿著一條固定的路徑移動。每次嘗試的軌跡都不同，而其中一部分變異落在不會改變手最終位置的方向上。最優回饋控制要問的是：為什麼神經系統會容許這樣的變異，以及為什麼它只修正某些偏差而不修正其他偏差。

它提出的答案是：大腦瞄準的是目標，而不是一條軌跡。它要以最低成本達成目標，成本同時計入任務誤差與努力，而運動指令與感覺中都存在雜訊。在這些條件下，最佳策略是讓動作在無害的方向上變動，只在會威脅目標的方向上加以回推。

## 問題

動作協調涉及的自由度遠多於任務所需。人類手臂的關節與肌肉數量，超過把手放到某一點所需的數量，因此同一結果有許多種達成方式。有些理論假設大腦會選擇單一偏好的軌跡，或以固定規則解決這種冗餘。最優回饋控制則問：動作變異為何具有現在的結構。

## 核心想法

Todorov 與 Jordan（2002）把運動協調視為隨機最優回饋控制。控制器在每一刻選擇指令，以最小化期望成本，並利用感覺回饋決定下一個指令。它不必把動作固定在預先定義的路徑上，因此允許在與任務無關的方向上偏離，並修正會影響結果的偏差。

作者主張，動作變異的模式來自這一個原理，而不是每個特徵各有一套獨立的機制。

## 方程式與演算法

一般問題是，在狀態 \(x_t\) 帶有雜訊地演化的條件下，選出控制量 \(u_t\)，使期望成本最小：

$$
\min_{u} \ \mathbb{E}\left[\sum_{t=0}^{T} c(x_t, u_t)\right] \quad \text{subject to} \quad x_{t+1} = f(x_t, u_t) + \xi_t
$$

這裡 \(c\) 是成本，結合任務誤差與努力；\(f\) 是身體的動力學；\(\xi_t\) 是雜訊。控制器只能觀察到狀態的雜訊版本，因此必須從觀察中估計狀態，線性情況下即如卡爾曼濾波器（Kalman filter）所做的。

在線性二次高斯（linear-quadratic-Gaussian）情況下，最優控制律是線性回饋規則 \(u_t = -L_t \hat{x}_t\)，其中 \(\hat{x}_t\) 是估計的狀態，增益 \(L_t\) 由成本與動力學決定。在誤差會影響成本的方向上，增益較大；在誤差不影響成本的方向上，增益較小。這正是上述選擇性修正的機制。

### 動態示例：與任務相關和無關的擾動

<img data-source-asset-urls src="../../../assets/concept-animations/ofc-selective-feedback-still.svg" data-motion-src="../../../assets/concept-animations/ofc-selective-feedback-motion.svg" data-still-src="../../../assets/concept-animations/ofc-selective-feedback-still.svg" alt="最優回饋控制對照：橘色點遭到垂直擾動後返回目標線，藍色點的水平方向偏移則被容許">

*原創教學示意（CC BY-SA 4.0）。* GitHub 顯示可獨立閱讀的最終比較；MkDocs 網站則提供 **12 秒連續動畫**，逐步呈現擾動與後續反應，可播放／暫停、以鍵盤操作，並支援減少動態效果。橘色點偏離綠色**目標流形** \(y=0\) 後被推回；藍色點只在 \(x\) 方向偏移，因此沒有額外矯正。[直接開啟動畫 SVG](../../../assets/concept-animations/ofc-selective-feedback-motion.svg)。

若採用**人工示例**的任務成本 \(c(x,y,u)=q y^2+r\lVert u\rVert^2\)，且不懲罰 \(x\) 位置本身，回饋可以修正 \(y\) 誤差，同時容許只有 \(x\) 的偏移。路徑僅為了展示因果順序，**不是特定 LQG 控制器的數值積分結果，也不是人類實測軌跡**。實際增益取決於身體動力學、成本與不確定性；此圖呈現下方 Todorov 與 Jordan（2002）的最小介入原則。

以 Tab 聚焦圖表區，再按左右方向鍵捲動；播放控制保持可見。結果保留到整段示範重新開始，不將返回起點畫成另一個回饋修正。

### 動態示例: 精確度與控制努力的權衡

<img data-source-asset-urls src="../../../assets/concept-animations/ofc-effort-tradeoff-still.svg" data-motion-src="../../../assets/concept-animations/ofc-effort-tradeoff-motion.svg" data-still-src="../../../assets/concept-animations/ofc-effort-tradeoff-still.svg" alt="兩條長條將同樣的單位初始誤差分為修正量與殘餘誤差；控制努力的懲罰較高時，殘餘誤差也較大。">

*原創教學示意（CC BY-SA 4.0）。* GitHub 顯示最終靜態圖；MkDocs 提供 10 秒連續動畫，可播放／暫停並支援鍵盤及減少動態效果偏好。以 Tab 聚焦圖表區，再按左右方向鍵捲動。[直接開啟動畫 SVG](../../../assets/concept-animations/ofc-effort-tradeoff-motion.svg)。

考慮人工設定的確定性單步系統，初始狀態為 `x = 1`，下一狀態為 `x_next = x + u`，成本為 `J(u) = (x + u)^2 + r u^2`，其中 `r > 0`。令一階導數為零可得 `u* = −x / (1 + r)`；二階導數為正，因此這是唯一最小值。當 r = 0.25 時，最優控制量為 −0.8，殘餘狀態為 0.2；當 r = 4 時，最優控制量為 −0.2，殘餘狀態為 0.8。藍色比例表示修正量的大小，淺色表示剩餘誤差。數字標籤是最終最優解，長條增長只是逐步揭露其大小，並非連續的控制指令或最佳化軌跡。此例隔離最優控制中的努力成本，與下方 Todorov 和 Jordan（2002）所討論的框架相關。數值是人工解析算例，而非隨機 LQG 模擬或實測動作軌跡。

### 動態示例：反向求增益、正向傳播狀態

<img data-source-asset-urls src="../../../assets/concept-animations/ofc-finite-horizon-gain-still.svg" data-motion-src="../../../assets/concept-animations/ofc-finite-horizon-gain-motion.svg" data-still-src="../../../assets/concept-animations/ofc-finite-horizon-gain-still.svg" alt="由終端條件先求得時間一步的回饋增益二分之一，再求時間零的三分之一；正向傳播使狀態由三變成二再變成一。">

*原創教學示意（CC BY-SA 4.0）。* GitHub 顯示最終靜態圖；MkDocs 提供 10 秒動畫，沿用播放／暫停、鍵盤操作與減少動態效果支援。以 Tab 聚焦圖表區，再按左右方向鍵捲動。[直接開啟動畫 SVG](../../../assets/concept-animations/ofc-finite-horizon-gain-motion.svg)。

以確定性兩步算例隔離有限時域線性二次控制的時間相依增益。令 `x_next = x + u`，並最小化 `J = u0^2 + u1^2 + x2^2`。終端價值函數為 `V2(x) = x^2`。將價值函數寫成 `Vt(x) = Pt x^2`，最小化 `u^2 + P_next (x + u)^2` 可得 `Kt = P_next / (1 + P_next)` 與 `Pt = Kt`。因此反向計算先得到 `K1 = 1/2`，再得到 `K0 = 1/3`。橘色底線表示各次計算完成的進度，並非增益大小。正向傳播從 x0 = 3 開始，以 `ut = −Kt xt` 得到 u0 = −1、u1 = −1，狀態依序為 3、2、1。綠色線段逐步揭露離散狀態轉移，不代表連續時間受控系統。兩步的控制指令相同，不代表回饋增益相同。這是下方 Todorov 與 Jordan（2002）最優控制框架的人工解析算例，不是實測動作或隨機 LQG 模擬。

### 動態示例：訊號相依雜訊與終點變異數

<img data-source-asset-urls src="../../../assets/concept-animations/ofc-signal-noise-variance-still.svg" data-motion-src="../../../assets/concept-animations/ofc-signal-noise-variance-motion.svg" data-still-src="../../../assets/concept-animations/ofc-signal-noise-variance-still.svg" alt="總控制量同為二的兩組指令具有不同累積變異數：單次脈衝為四，兩次單位脈衝為二。">

*原創教學示意（CC BY-SA 4.0）。* GitHub 顯示最終靜態圖；MkDocs 提供 10 秒動畫，沿用播放／暫停、鍵盤操作與減少動態效果支援。以 Tab 聚焦圖表區，再按左右方向鍵捲動。[直接開啟動畫 SVG](../../../assets/concept-animations/ofc-signal-noise-variance-motion.svg)。

下方 Harris 與 Wolpert（1998）以控制訊號相依雜訊解釋動作規劃。為隔離此概念，考慮兩個開迴路純量指令，令 `x_next = x + u + u ε`，初始狀態為零，兩步雜訊彼此獨立、均值為零且變異數為一。最終位移的期望值等於指令總和，變異數則等於指令平方和。(2, 0) 與 (1, 1) 兩組指令的期望終點皆為 2，但變異數分別為 4 與 2。藍色與青綠色區段依序揭露第一步與第二步的變異數貢獻，插值僅用來呈現計算，不代表真實雜訊軌跡。分散指令能降低此固定時域、加法狀態及獨立乘性雜訊算例的變異數；雜訊相關性、狀態動力學、回饋及其他成本皆可能改變結果。這些數值是人工示意，並非實測數據或生物實驗重現。

## 結果

預測的模式是：在冗餘、與任務無關的方向上允許變異，而會影響任務結果的偏差則被修正。本頁不引用 2002 年論文實驗中的數字。此理論的主要證據，是此預測模式與觀察到的動作變異之間的吻合；然而這種吻合本身，並不能證明大腦確實執行這個精確演算法。

## 限制

- **成本函數由建模者選定。** 預測取決於所假設的成本。不同的成本可能產生不同的模式，因此擬合良好本身並不能辨識大腦的目標。
- **動力學必須已知或習得。** 控制器需要一個身體模型，以預測指令的效果並估計狀態。若該模型不準確，預測的行為可能與觀察到的行為不同。預測機制見[內部前向模型](../internal-forward-models/index.md)。
- **最優性是一種框架。** 最優性解釋描述的是動作系統似乎達成了什麼，本身並不規定實現此計算的神經迴路。Todorov（2004）討論了感覺運動控制中的最優性原理。
- **簡單形式假設線性。** 閉式解適用於線性動力學與二次成本。真實的肢體與肌肉是非線性的，因此需要近似方法。

## 連結

- **內部模型。** 短延遲下的回饋控制需要對身體狀態的預測，這正是前向模型的角色。見[內部前向模型](../internal-forward-models/index.md)。
- **小腦。** 小腦被認為透過習得的修正來調整動作；小腦觀點見[小腦監督式學習（Marr、Albus 與 Ito）](../marr-albus-ito/index.md)。
- **強化學習與基於模型的控制。** 利用動力學模型進行規劃的最優控制器，是一種基於模型的方法。與價值導向學習的對比，見[有模型與無模型控制](../../decision-reward/model-based-vs-model-free/index.md)；框架見[強化學習](../../../theory/paradigms/reinforcement-learning/index.md)。

## 應用

- **機器人。** 最優控制與狀態估計是機器人控制中的標準工具，而回饋增益的概念可直接沿用。見[機器人](../../../applications/robotics/index.md)。

## 開放問題

- **大腦的成本是什麼？** 努力、精確度與其他項目都可能重要，要辨識真正的目標並不容易。
- **模型如何學習？** 控制器需要身體的內部模型。這個模型如何習得，並如何隨時間保持準確，是尚未解答的問題，而小腦是候選者之一。
- **線性理論能走多遠？** 把框架擴展到非線性動力學，仍是活躍的研究領域。

## 參考文獻

### 開創性論文

- Todorov, E. & Jordan, M. I. (2002). Optimal feedback control as a theory of motor coordination. *Nature Neuroscience*, 5(11), 1226–1235。https://doi.org/10.1038/nn963 — 提出隨機最優回饋控制作為運動協調的理論，其中只修正與任務相關的誤差。
- Harris, C. M. & Wolpert, D. M. (1998). Signal-dependent noise determines motor planning. *Nature*, 394(6695), 780–784. https://doi.org/10.1038/29528 — 提出最小變異理論：因為雜訊隨指令大小增加，軌跡被選為使終點位置的變異最小。

### 綜述與教科書

- Todorov, E. (2004). Optimality principles in sensorimotor control. *Nature Neuroscience*, 7(9), 907–915。https://doi.org/10.1038/nn1309 — 討論感覺運動控制中的最優性原理，這是最優回饋控制所依據的框架。
- Scott, S. H. (2004). Optimal feedback control and the neural basis of volitional motor control. *Nature Reviews Neuroscience* 5, 532–545. https://doi.org/10.1038/nrn1427 — 討論最優回饋控制及其在自主運動中的神經基礎。
- Shadmehr, R., Smith, M. A. & Krakauer, J. W. (2010). Error correction, sensory prediction, and adaptation in motor control. *Annual Review of Neuroscience* 33, 89–108. https://doi.org/10.1146/annurev-neuro-060909-153135 — 回顧感覺預測誤差如何驅動運動適應，並使前向模型保持校準。
