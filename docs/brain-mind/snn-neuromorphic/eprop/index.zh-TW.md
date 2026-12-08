---
translation_reviewed: 2026-11-11
related:
- theory/models/rnn
tags:
- neuromorphic
- spiking neural networks
- learning rules
aliases:
  - e-prop
  - eligibility propagation
---

# 以局部更新進行線上學習：e-prop（Bellec et al., 2020）

學習使用局部的資格跡（eligibility trace）與學習訊號，而不是沿時間反向傳播（backpropagation through time）。這讓循環式脈衝神經網路可以線上訓練：權重隨著輸入到達而更新，只使用每個突觸在當下可得的資訊。

本頁屬於[脈衝神經網路與神經形態運算](../index.md)。它詳細說明一種學習規則。

## 概述

以沿時間反向傳播（BPTT）訓練循環網路，必須儲存整段活動歷史，再把誤差沿著歷史倒推。這在電腦上是可行的，但與突觸局部能知道的資訊不相符，也很難在節能的神經形態硬體上執行。e-prop 是一種學習規則：每個突觸只保留一段短的跡，每個神經元則接收一個學習訊號，並邊跑邊更新。

## 核心概念

- **資格跡（eligibility trace）**：每個突觸一個的量，以前向時間方式記錄該突觸近期的活動，對神經元輸出可能有多少貢獻。
- **學習訊號（learning signal）**：每個神經元一個的誤差訊號，從局部迴路之外傳入該神經元，例如目標或獎勵。
- **線上學習（online learning）**：在輸入仍在進行時就更新權重，而不是等整段序列結束後才更新。
- **脈衝神經元（spiking neuron）**：以離散脈衝溝通的神經元，其狀態通常是膜電位。

## 問題

沿時間反向傳播需要整段歷史，也很難與生物學相容。循環脈衝網路能否只用局部可得的資訊進行線上學習？這個問題既關乎神經形態硬體的實用性，也關乎大腦可能如何學習的模型。

## 核心想法

為每個突觸計算一段以前向時間方式更新的資格跡，用它來近似梯度。再把它與從局部迴路之外傳到每個神經元的學習訊號結合。如此一來，每個時間步都可以更新。作者展示，這樣的組合近似於 BPTT 會計算的梯度，只是省略了某些項。

## 方程式或演算法

採用梯度下降慣例：學習訊號帶有損失導數的符號，乘積之和是近似梯度，而非已乘上學習率的權重更新：

\[
\begin{aligned}
\widehat g_{ji} &= \sum_t L_j(t)\, e_{ji}(t), \\
\Delta W_{ji} &= -\eta\,\widehat g_{ji},\qquad \eta>0.
\end{aligned}
\]

其中 \(L_j(t)\) 為神經元 j 的學習訊號，\(e_{ji}(t)\) 為從神經元 i 到神經元 j 之突觸的資格跡。資格跡在每個時間步由局部量更新，因此此規則不需要儲存歷史。

## 動態解讀：局部資格跡與學習訊號相乘

<div class="snn-motion-scroll" tabindex="0" role="region" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto"><div style="width:640px;min-width:640px"><img src="../../../assets/concept-animations/eprop-local-credit-still.svg" data-motion-src="../../../assets/concept-animations/eprop-local-credit-motion.svg" data-still-src="../../../assets/concept-animations/eprop-local-credit-still.svg" data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="資格跡隨時間向前累積並衰減，遇到正負學習訊號後產生突觸的正負梯度貢獻" width="640" height="360"></div></div>

以 Tab 聚焦圖區，使用左右方向鍵捲動；播放按鈕可用 Enter 或空白鍵操作。

[GitHub 與減少動態效果模式使用的靜態資格跡預覽](../../../assets/concept-animations/eprop-local-credit-still.svg)。MkDocs 網站提供**播放動畫／暫停動畫**，可使用 Tab、Enter 或空白鍵操作。藍色線條表示沿時間向前計算的局部資格跡；橘色與紫色為神經元收到的正負學習訊號，其乘積產生綠色的正梯度貢獻與紫色的負梯度貢獻。為便於教學，使用**簡化漏洩跡示例** \(e_t=0.7e_{t-1}+x_t\)，令 \(e_0=0\)、\(x_1=x_4=1\)，其餘輸入為零，可得到 \(e_3=0.49\)、\(e_5=0.9401\)。若 \(L_3=+1.2\)、\(L_5=-0.4\)，兩次乘積分別為 \(+0.588\) 與 \(-0.37604\)，帶號總和約 \(+0.212\)。以上為**人工教學示意，並非模型實測，也不是完整的 e-prop 資格跡遞迴式**；真正的 e-prop 涉及循環神經元狀態及代理導數，本頁固定使用梯度下降，故正的總和對應負的權重更新。完整理想學習訊號可給出梯度的資格跡分解，但包含未來的間接影響，一般無法在線上取得；實用 e-prop 近似此訊號，並非精確 BPTT。原始研究見下方 Bellec 等人（2020）。

圖中的折線只連接離散時間樣本，不代表樣本之間有額外輸入；掃描到時間 3 或 5 才顯示當時的訊號與梯度乘積。每一列長條使用共同的正負比例尺。

*原創教學動畫與 GitHub 回退圖：CC BY-SA 4.0。*

## 動態解讀：同一學習訊號分配至兩個突觸

<div class="snn-motion-scroll" tabindex="0" role="region" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto"><div style="width:640px;min-width:640px"><img src="../../../assets/concept-animations/eprop-shared-learning-signal-still.svg" data-motion-src="../../../assets/concept-animations/eprop-shared-learning-signal-motion.svg" data-still-src="../../../assets/concept-animations/eprop-shared-learning-signal-still.svg" data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="兩個局部資格跡在同一時間具有不同數值，共用的神經元學習訊號分流至兩個突觸，產生不同的正向權重更新" width="640" height="360"></div></div>

[GitHub 與減少動態效果模式使用的靜態預覽](../../../assets/concept-animations/eprop-shared-learning-signal-still.svg). MkDocs 網站提供**播放動畫／暫停動畫**。以 Tab 聚焦圖區，再用左右方向鍵捲動；播放按鈕可用 Enter 或空白鍵操作。

學習訊號由突觸後神經元 j 索引，資格跡則同時由 j 與突觸前輸入 i 索引。為隔離此差異，考慮兩個輸入突觸 A、B，以及示意純量遞迴 e(t) = 0.5 e(t−1) + x(t)，初始 e(−1) = 0。A 只在時間步 0 收到單位輸入；B 只在時間步 2 收到單位輸入。時間步 2 時，兩者資格跡分別為 0.25 與 1。若共用的損失導數型學習訊號 L = −0.8，梯度貢獻分別為 −0.20 與 −0.80；學習率取 0.1 時，權重更新量為 +0.02 與 +0.08。移動標記沿離散時間樣本前進（連線僅為視覺指引）；橘色標記將相同訊號傳至兩個突觸，抵達時才揭露更新量。學習訊號本身並不等於每個突觸的梯度。這是教學算例，並非實測資料或完整 e-prop 遞迴；實際資格跡與神經元動力學、替代導數有關，實用 e-prop 會近似理想學習訊號。參見下方 Bellec 等人（2020）的式 1 與突觸可塑性規則。

*原創教學動畫與 GitHub 回退圖：CC BY-SA 4.0。*

## 結果

作者報告，在他們測試的任務上，線上規則的表現接近沿時間反向傳播，這些任務包括論文中描述的脈衝網路任務。比較的對象是同一網路上的 BPTT，因此衡量的是近似所付出的準確度代價。

## 限制

- **只是近似。**此規則省略了某些梯度項，因此不是精確的梯度；在被省略的項很重要的任務上，表現可能低於 BPTT。
- **所選的任務。**所報告的結果只涵蓋作者選定的任務，推廣到其他任務與架構需要另外測試。
- **學習訊號的來源。**此規則假設每個神經元都能收到學習訊號；在生物或硬體系統中如何提供這種訊號，則是另一個問題。

## 與其他主題的關聯

- **代理梯度（surrogate gradients）**：訓練脈衝網路的另一條路，用平滑的替代函數取代脈衝函數，再以反向傳播訓練。見[代理梯度](../surrogate-gradients/index.md)。
- **循環網路**：此規則是 BPTT 在循環模型上的線上替代方案。標準的循環架構見[循環神經網路](../../../theory/models/rnn/index.md)。
- **母主題**：[脈衝神經網路與神經形態運算](../index.md)。

## 應用

- **神經形態硬體**：局部更新適合把權重與跡存放在神經元旁邊的晶片，不需要儲存完整歷史。
- **大腦學習的模型**：局部規則是皮質迴路如何學習的候選機制，有待與資料比對檢驗。

## 開放問題

- **在較難的任務上，近似有多精確？**與 BPTT 的差距只在所報告的任務上呈現，較大的問題可能會擴大這個差距。
- **學習訊號從哪裡來？**此規則需要每個神經元的訊號，而這種訊號在生物或硬體中的來源，仍是開放的設計問題。
- **生物突觸是否遵循此規則？**以突觸記錄來檢驗資格跡學習，是尚待解決的實驗問題。

## 參考文獻

### 開創性論文

- Bellec, G., et al.（2020）。A solution to the learning dilemma for recurrent networks of spiking neurons. *Nature Communications*。https://doi.org/10.1038/s41467-020-17236-y — e-prop 學習規則，是脈衝網路上沿時間反向傳播的線上近似。
- Neftci, E. O., Mostafa, H. & Zenke, F.（2019）。Surrogate Gradient Learning in Spiking Neural Networks. *IEEE Signal Processing Magazine*。https://doi.org/10.1109/MSP.2019.2931595 — 提出代理梯度，使脈衝網路能以沿時間反向傳播訓練。

### 綜述與教科書

- Eshraghian, J. K., et al.（2023）。Training Spiking Neural Networks Using Lessons From Deep Learning. *Proceedings of the IEEE*。https://doi.org/10.1109/JPROC.2023.3308088 — 以深度學習工具訓練脈衝網路的教學，附 snnTorch 範例。
- Roy, K., Jaiswal, A. & Panda, P.（2019）。Towards spike-based machine intelligence with neuromorphic computing. *Nature*。https://doi.org/10.1038/s41586-019-1677-2 — 關於脈衝式計算與神經形態硬體的綜述。
- Gerstner, W., Kistler, W. M., Naud, R. & Paninski, L.（2014）。*Neuronal Dynamics*。Cambridge University Press。https://neuronaldynamics.epfl.ch/ — 關於脈衝神經元模型與網路的免費線上教科書。
