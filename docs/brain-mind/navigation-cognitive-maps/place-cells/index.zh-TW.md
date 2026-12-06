---
translation_reviewed: 2026-11-18
status: complete
last_reviewed: 2026-10-28
tags:
- neuroscience
- navigation
- memory
aliases:
  - 位置細胞
  - Place cells
  - Place cell
  - 認知地圖假說
---

# 位置細胞與認知地圖假說（O'Keefe 與 Dostrovsky，1971）

位置細胞是海馬迴中的神經元，當動物位於環境中某個特定部分時會強烈放電。O'Keefe 與 Dostrovsky（1971）在自由移動的大鼠身上做了單一單元記錄，並提出海馬迴保有一張空間地圖。這為 Tolman 的認知地圖概念提供了神經層面的一種對應。

本頁屬於[空間導航與認知地圖](../index.md)。它詳細說明一種方法。更廣的圖像，包括頭部方向細胞與格狀單元，見該頁。

## 概述

想像你走過一個房間。有些海馬迴神經元只有在你站在某個位置時才活躍，而每個神經元的位置都不同。這些神經元合起來，就能告訴大腦動物在哪裡，而這些資訊可用來規劃路線。1971 年的論文報告了一隻自由移動的大鼠在環境中的單元活動，其標題提出海馬迴是一張空間地圖。

## 關鍵概念

- **位置場**：位置細胞放電的環境區域。
- **空間地圖**：群體活動追蹤動物所在位置的表徵。
- **認知地圖**：Tolman（1948）用來描述環境類地圖表徵的詞，用於彈性行為，例如找到新路線。
- **重映射**：環境改變時，哪些位置細胞放電、以及在何處放電的改變。

## 問題

到 1970 年代初，海馬迴已與記憶和行為相連，但問題在於它的活動是否攜帶空間資訊。若是，海馬迴就可能是認知地圖的神經基礎。1971 年的論文以自由移動大鼠的單一單元記錄來探討此問題。

## 核心想法

1971 年論文的標題點出了這個主張：海馬迴是一張空間地圖，並以自由移動大鼠的初步單元活動為依據。這個主張與 Tolman（1948）的認知地圖概念相連。若許多單元各自對不同位置有調諧，它們合起來就能編碼動物的位置並支持導航。這個想法談的是群體編碼：一整組神經元，各自與自己的位置相連，共同承載空間資訊。

## 方程式或演算法

一個常見的簡化模型，把位置細胞的放電率描述為以偏好位置 \(c\) 為中心的高斯峰：

$$
f(x) = r_{\max} \exp\left(-\frac{\lVert x - c \rVert^{2}}{2\sigma^{2}}\right)
$$

其中 \(x\) 為動物的位置，\(r_{\max}\) 為峰值放電率，\(\sigma\) 決定位置場的寬度。這是建模中使用的簡化描述。真實的位置場形狀與大小各不相同，而原始觀察應以論文本身為準。


### 位置場動態示範

<img data-source-asset-urls src="../../../assets/concept-animations/place-cell-firing-still.svg" data-motion-src="../../../assets/concept-animations/place-cell-firing-motion.svg" data-still-src="../../../assets/concept-animations/place-cell-firing-still.svg" alt="橘色位置標記沿環形路徑移動，三個高斯位置場對應的正規化放電率長條隨距離連續改變">

*原創教學動畫（CC BY-SA 4.0）。* 橘色標記沿連續路徑移動；藍色、青綠色與紫色長條呈現三個模型位置細胞在當下位置的**正規化高斯調諧值**，使用 $r_i(x)/r_{\max}=\exp(-\lVert x-c_i\rVert^2/(2\sigma^2))$，其中 $\sigma=49$ 為圖上的任意距離單位。這是位置調諧的解析示意，**不是觀測到的動作電位、放電率紀錄、重映射或導航實驗結果**。在 MkDocs 網站可使用播放／暫停；關閉動態效果時可查看 [GitHub 靜態預覽](../../../assets/concept-animations/place-cell-firing-still.svg)。

### 放電率重映射與全域重映射

<img data-source-asset-urls src="../../../assets/concept-animations/place-cell-remapping-still.svg" data-motion-src="../../../assets/concept-animations/place-cell-remapping-motion.svg" data-still-src="../../../assets/concept-animations/place-cell-remapping-still.svg" alt="三個面板在相同的移動位置取樣兩條位置場曲線，依序對照原始位置場、中心不變但峰值改變的位置場，以及中心與峰值都改變的位置場">

*原創教學動畫（CC BY-SA 4.0）。* 橘色游標在三種情境中同步取樣相同位置；藍色實心點及青綠色空心環代表兩個細胞的正規化活動值。基準位置場的中心為 1 與 3，峰值放電率皆為 1。放電率重映射的算例保持中心不變，但峰值變為 0.5 與 0.75。全域重映射的算例則交換中心位置，A、B 的峰值分別變為 0.75、0.5。在位置 1 時，三種情境的活動向量依序為 (1, 0)、(0.5, 0) 與 (0, 0.5)。Leutgeb 等人（2005）區分了保留位置場但改變放電率，以及位置場與放電率皆重新組織的現象。此處使用半寬為 2（任意位置單位）的三角形調諧曲線，並非神經實測資料。交換兩個位置場只是空間重新組織的簡化例子，不代表全域重映射僅是交換位置，也不代表此雙細胞算例能證明統計獨立性。游標在固定曲線上移動，並非模擬情境切換時的神經時間動力學。可在 MkDocs 網站播放／暫停，或查看[GitHub 靜態預覽](../../../assets/concept-animations/place-cell-remapping-still.svg)。

### 從群體活動解碼位置

<img data-source-asset-urls src="../../../assets/concept-animations/place-cell-population-decoding-still.svg" data-motion-src="../../../assets/concept-animations/place-cell-population-decoding-motion.svg" data-still-src="../../../assets/concept-animations/place-cell-population-decoding-still.svg" alt="橘色位置游標同步取樣兩條互補的線性調諧曲線，更新兩個放電率長條，並在下方座標軸移動活動加權的位置估計">

*原創教學動畫（CC BY-SA 4.0）。* 編碼將位置映射至活動值，解碼則根據活動值估計位置。考慮一條從 0 到 4 的一維路徑，兩個位置場中心為 0 與 4，互補放電率為 $r_A=1-x/4$ 與 $r_B=x/4$。正規化群體向量解碼器以活動值對中心加權平均：$\hat{x}=(0r_A+4r_B)/(r_A+r_B)$。在位置 1 時，放電率分別為 0.75 與 0.25，解碼位置為 1；位置 3 時則分別為 0.25 與 0.75，解碼結果為 3。Zhang 等人（1998）探討從位置細胞群體活動重建位置的方法，包含正規化的位置向量。橘色輸出標記代表算例中的加權平均，而不是另一條實測軌跡。此處能精確重建，源自特意選定的互補曲線及無雜訊活動值；真實解碼未必精確，若總活動為零，該公式也無定義。所有數值僅為示意，並非放電紀錄或實驗誤差。可在 MkDocs 網站播放／暫停，或查看[GitHub 靜態預覽](../../../assets/concept-animations/place-cell-population-decoding-still.svg)。

以 Tab 聚焦各圖表區，再按左右方向鍵捲動；播放控制會留在可見範圍內。

## 結果

O'Keefe 與 Dostrovsky（1971）在自由移動的大鼠身上提出初步證據，來自單一單元的活動，以支持海馬迴是空間地圖的主張。此報告屬初步性質，其主張僅限於作者所研究的細胞與環境。

後來的研究為地圖概念加入兩點。位置細胞是一個更廣迴路的一部分，此迴路還包括內嗅皮質中的第二群體，即格狀單元（Moser 等人，2008）。格狀單元見[格狀單元頁面](../../neuroai/grid-like-units/index.md)。此外，海馬迴可能把空間表徵為預測地圖，而非單純的位置編碼（Stachenfeld 等人，2017）。

## 限制

- **初步報告。** 1971 年的論文是早期的初步報告，其主張僅限於它所描述的動物與環境。後來的研究更廣泛地檢驗這些主張。
- **位置不是全部。** 位置細胞可能攜帶位置以外的資訊，後來的模型也納入了類地標與其他非空間訊號。[Tolman–Eichenbaum 機器](../tolman-eichenbaum-machine/index.md)提出了這樣的模型（Whittington 等人，2020）。
- **穩定性與重映射。** 位置場為何穩定或改變，是模型比較的一部分。TEM 模型預測重映射是有結構的，而非隨機。

## 關聯

- **認知地圖**：位置細胞是認知地圖最知名的神經候選。見[空間導航與認知地圖](../index.md)。
- **後繼表徵**：海馬迴中的預測地圖可被讀為空間上的 SR。見[後繼表徵](../successor-representation/index.md)。
- **記憶**：位置細胞在休息與睡眠時重播近期經驗，把空間編碼與記憶連在一起。見[記憶與學習的神經機制](../../memory-learning/index.md)。
- **AI**：位置細胞式的地圖啟發了關於智慧體學習得來的世界模型的討論。見[世界模型與具身智慧](../../../theory/models/world-models/index.md)。

## 應用

- **導航的神經科學**：位置細胞是研究海馬迴如何表徵空間的參考點。
- **預測地圖**：Stachenfeld 等人（2017）以預測地圖的觀點，把位置細胞與強化學習連在一起。與規劃以及[有模型與無模型控制](../../decision-reward/model-based-vs-model-free/index.md)的連結，也在該處討論。

## 未解問題

- **什麼驅動位置場？** 位置場有多少來自地標、自身移動或內部狀態，仍有爭議。
- **地圖還是預測地圖？** 位置細胞編碼的是位置本身，還是由此預期的未來狀態，仍是開放問題（Stachenfeld 等人，2017）。
- **地圖如何被使用？** 位置細胞提供空間編碼，但這個編碼如何支持規劃與新路線，仍在研究中（Behrens 等人，2018）。

## 參考文獻

### 開創性論文

- O'Keefe, J. 與 Dostrovsky, J.（1971）。The hippocampus as a spatial map. Preliminary evidence from unit activity in the freely-moving rat。*Brain Research*。https://doi.org/10.1016/0006-8993(71)90358-1 — 以自由移動大鼠的單元活動提供初步證據，其標題提出海馬迴是一張空間地圖。
- Tolman, E. C.（1948）。Cognitive maps in rats and men。*Psychological Review*。https://doi.org/10.1037/h0061626 — 在一篇關於大鼠與人的論文中提出「認知地圖」一詞，是後來位置細胞研究所承接的想法。
- Stachenfeld, K. L.、Botvinick, M. M. 與 Gershman, S. J.（2017）。The hippocampus as a predictive map。*Nature Neuroscience*。https://doi.org/10.1038/nn.4650 — 借鏡強化學習，提出海馬迴位置細胞攜帶的是預測地圖，而非純粹的空間地圖。

- Leutgeb, S. 等人（2005）。Independent codes for spatial and episodic memory in hippocampal neuronal ensembles。*Science*, 309(5734), 619–623。https://doi.org/10.1126/science.1114037 — 比較位置場不變時的放電率變化，以及空間放電位置與放電率皆重新組織的現象。
- Zhang, K.、Ginzburg, I.、McNaughton, B. L. 與 Sejnowski, T. J.（1998）。Interpreting neuronal population activity by reconstruction: unified framework with application to hippocampal place cells。*Journal of Neurophysiology*, 79(2), 1017–1044。https://doi.org/10.1152/jn.1998.79.2.1017 — 比較群體向量及其他重建方法，並應用於海馬迴位置細胞紀錄。

### 綜述與教科書

- Behrens, T. E. J. 等人（2018）。What Is a Cognitive Map? Organizing Knowledge for Flexible Behavior。*Neuron*。https://doi.org/10.1016/j.neuron.2018.10.002 — 回顧認知地圖的證據，認為空間中看到的類地圖表徵，可能是組織各種知識的一般機制的一例。
- Moser, E. I.、Kropff, E. 與 Moser, M.-B.（2008）。Place Cells, Grid Cells, and the Brain's Spatial Representation System。*Annual Review of Neuroscience*。https://doi.org/10.1146/annurev.neuro.31.061307.090723 — 回顧位置細胞與格狀細胞作為同一迴路的一部分，如何在行為與記憶中表徵地點與路線。
