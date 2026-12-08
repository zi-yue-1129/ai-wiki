---
translation_reviewed: 2026-10-28
related:
- brain-mind/neuroai
- brain-mind/neuroscience
tags:
- neuroscience
- neuromorphic
- learning
aliases:
  - 替代梯度學習
  - Neftci 2019
  - 替代梯度
---

# 替代梯度（Neftci、Mostafa 與 Zenke，2019）

脈衝神經網路以離散的脈衝溝通，而產生脈衝的閾值，其導數幾乎處處為零。替代梯度在前向傳播中保留硬閾值，在反向傳播中則以平滑函數取代其導數。這使脈衝神經網路可以用時間反向傳播來訓練，與一般遞迴網路所用的方法屬於同一類。

本頁是[脈衝神經網路與神經形態運算](../index.md)的子頁。上層頁面提供概述，本頁說明方法與證據。

## 問題

脈衝神經元在膜電位越過閾值時發出脈衝。若寫成函數，脈衝是一個階躍：輸出在閾值處從零跳到一，其餘之處皆為平的。以梯度為基礎的學習需要導數，而階躍的導數幾乎處處為零，因此誤差訊號無法傳到權重。

## 方法

這個方法把前向與反向傳播分開。前向傳播使用真正的脈衝非線性，因此網路以脈衝進行計算。反向傳播則使用替代導數，也就是以閾值為中心的平滑函數，使誤差訊號能沿著時間往回傳。

步驟如下：

1. 沿時間向前模擬脈衝網路，每個神經元在膜電位越過閾值時發出脈衝。
2. 在反向傳播時，以替代導數 \(\sigma'\) 取代脈衝的導數；這是一個在閾值附近較大、遠離閾值時較小的平滑函數。
3. 應用時間反向傳播，用替代導數計算權重更新。

以方程式表示，設膜電位為 \(v_t\)、閾值為 \(\vartheta\)、脈衝輸出為 \(s_t\)，前向傳播為 \(s_t = H(v_t - \vartheta)\)，其中 \(H\) 為階躍函數。反向傳播則以 \(\partial s_t / \partial v_t \approx \sigma'(v_t - \vartheta)\) 取代階躍的導數。論文把 \(\sigma'\) 的選擇視為一項設計決定，實務上會使用多種形狀。

第 2 步是替代導數發揮作用的地方。只有反向傳播改變，因此網路仍以它被訓練產生的同一種離散脈衝進行計算。

## 動態解讀：硬脈衝與替代導數

<div class="snn-motion-scroll" tabindex="0" role="region" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto"><div style="width:640px;min-width:640px"><img src="../../../assets/concept-animations/snn-surrogate-window-still.svg" data-motion-src="../../../assets/concept-animations/snn-surrogate-window-motion.svg" data-still-src="../../../assets/concept-animations/snn-surrogate-window-still.svg" data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="共同膜電位游標掃過前向硬脈衝與反向三角形替代導數，後者在閾值附近最大" width="640" height="360"></div></div>

[GitHub 與減少動態效果模式的靜態預覽](../../../assets/concept-animations/snn-surrogate-window-still.svg). 在 MkDocs 網站使用**播放動畫／暫停動畫**；以 Tab 聚焦圖區，使用左右方向鍵水平捲動，按 Enter 或空白鍵操作播放按鈕。

令 z 為相對於閾值的膜電位，H(z) 在 z ≥ 0 時為 1，其餘為 0。藍色標記從 0 離散跳至 1，青綠色標記則沿著示意三角形替代導數 g(z) = max(0, 1 − |z|) 移動。此函數連續但為分段線性，在 [−1, 1] 之外為零。z = 0.5 時，前向脈衝為 1，替代導數為 0.5；z = 1.5 時，脈衝仍為 1，導數卻為零。移動游標改變的是輸入，而不是權重或訓練迭代。這是具有有限支撐範圍的其中一種替代導數，其他形狀不一定如此。前向與反向分離的研究依據見下方 Neftci 等人（2019）。

*原創教學動畫與 GitHub 回退圖：CC BY-SA 4.0。*

## 動態解讀：經由漏電狀態傳遞時間信用

<div class="snn-motion-scroll" tabindex="0" role="region" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto"><div style="width:640px;min-width:640px"><img src="../../../assets/concept-animations/snn-surrogate-temporal-credit-still.svg" data-motion-src="../../../assets/concept-animations/snn-surrogate-temporal-credit-motion.svg" data-still-src="../../../assets/concept-animations/snn-surrogate-temporal-credit-still.svg" data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="兩個前向膜電位狀態產生最終脈衝，反向損失導數再經過替代導數與漏電係數傳至兩個權重" width="640" height="360"></div></div>

[GitHub 與減少動態效果模式的靜態預覽](../../../assets/concept-animations/snn-surrogate-temporal-credit-still.svg). 在 MkDocs 網站使用**播放動畫／暫停動畫**；以 Tab 聚焦圖區，使用左右方向鍵水平捲動，按 Enter 或空白鍵操作播放按鈕。

在兩個時間步的純量示意模型中，兩次輸入皆為 1，使用獨立純量權重 w1 = 0.4、w2 = 0.9。狀態為 u1 = w1、u2 = 0.5 u1 + w2 = 1.1，閾值為 1。第一個狀態未達閾值，中間沒有重設，這個簡化遞迴的計算圖也不含重設項。最終脈衝 s2 = H(u2 − 1) = 1。目標為 0，損失 L = 0.5(s2 − 0)²，上游導數為 1。沿用三角形替代導數 g(0.1) = 0.9，因此 u2 與 u1 的反向膜電位導數分別約為 0.9 與 0.45（0.5 為漏電狀態轉移的導數）。由於兩次輸入皆為 1，w2 與 w1 的近似權重導數分別為 0.90 與 0.45。梯度下降會減去乘上學習率的數值。前向脈衝不會被替換成分數活化值。這是人工計算示意，不是訓練完成的 SNN、包含重設導數的完整 BPTT 遞迴或模型實測資料；刻意使用兩個獨立權重以隔離時間信用傳遞。

*原創教學動畫與 GitHub 回退圖：CC BY-SA 4.0。*

## 結果

論文把替代梯度呈現為訓練脈衝網路的一種靈活且有效的途徑，證據是它能應用於多種架構與任務，而非單一基準結果。本頁所用的摘要中，這些結果是定性的。引用具體準確率前，請查閱論文與後續的基準測試。

## 限制

- 替代函數的選擇是一種經驗法則。不同的形狀可能導致不同的訓練行為，沒有單一有原則的選擇。
- 時間反向傳播會儲存網路的歷史，因此記憶體成本隨序列長度增加。
- 替代導數只是真實梯度的近似，因此這個方法並未最佳化脈衝網路的精確目標。

## 與其他主題的關聯

- **線上學習**：不需要儲存完整歷史的局部、線上替代方案，見[以局部更新進行線上學習（e-prop）](../eprop/index.md)。
- **上層頁面**：包括硬體在內的更廣泛脈衝與神經形態運算領域，見[脈衝神經網路與神經形態運算](../index.md)。
- **NeuroAI**：脈衝網路的梯度式訓練如何與受大腦啟發的學習相關，見 [NeuroAI](../../neuroai/index.md)。

## 開放問題

- **哪一種替代函數最好，原因為何？** 領域使用多種形狀，但何時各自有效，仍缺乏有原則的說明。
- **替代梯度訓練能否擴展到大腦的學習規則？** 時間反向傳播並非明顯具有生物合理性，局部近似能否彌補這個差距仍是開放問題。

## 參考文獻

### 開創性論文

- Neftci, E. O., Mostafa, H. & Zenke, F.（2019）。Surrogate gradient learning in spiking neural networks. *arXiv*。https://arxiv.org/abs/1901.09948 — 提出替代梯度，使脈衝神經網路能以時間反向傳播來訓練。
- Bellec, G., et al.（2020）。A solution to the learning dilemma for recurrent networks of spiking neurons. *Nature Communications*。https://doi.org/10.1038/s41467-020-17236-y — e-prop 學習規則，是脈衝網路上時間反向傳播的線上近似。

### 綜述與教科書

- Eshraghian, J. K., et al.（2023）。Training spiking neural networks using lessons from deep learning. *Proceedings of the IEEE*。https://arxiv.org/abs/2109.12894 — 以深度學習工具訓練脈衝網路的教學，附 snnTorch 範例。
- Roy, K., Jaiswal, A. & Panda, P.（2019）。Towards spike-based machine intelligence with neuromorphic computing. *Nature*。https://doi.org/10.1038/s41586-019-1677-2 — 關於脈衝式計算與神經形態硬體的綜述。
- Gerstner, W., Kistler, W. M., Naud, R. & Paninski, L.（2014）。*Neuronal Dynamics: From Single Neurons to Networks and Models of Cognition*。Cambridge University Press。https://neuronaldynamics.epfl.ch/book.html — 關於脈衝神經元模型與網路的免費線上教科書。
