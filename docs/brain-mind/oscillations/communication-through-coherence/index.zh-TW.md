---
translation_reviewed: 2026-11-04
tags:
- neuroscience
- neural oscillations
- synchrony
aliases:
  - 透過相干性的通訊
  - Communication through Coherence
  - CTC
  - Neuronal coherence
---

# 透過相干性的通訊（Fries, 2005）

透過相干性的通訊是 Pascal Fries 於 2005 年提出的假說。它主張，從一群神經元送往另一群神經元的訊號是否有效，取決於兩者的節律活動是否相干，也就是兩個節律之間的相位關係是否隨時間保持穩定。這是把神經振盪與認知連結起來的主要提議之一。本頁是[神經振盪與同步](../index.md)的一部分。

## 問題

兩個腦區之間可以有高度密集的連結，但接收端的腦區同時受到許多輸入的驅動。哪些訊號能通過、哪些被忽略，是由什麼決定的？解剖上的連接在學習的時間尺度上是固定的，但選擇必須能隨時間變化。問題在於，什麼樣的動態機制能讓既有連結的效果開啟或關閉。

## 核心想法

Fries（2005）主張神經元之間的溝通是經由神經元的相干性進行的，因此相干性的彈性模式定義了彈性的溝通結構。同一作者後來的綜述（Fries, 2015）更具體地描述 gamma 頻段的同步如何塑造一個群體到下一個群體的訊號傳遞，以及注意力如何作用於它。由於相位關係會改變，同一條解剖連結在不同時間可以攜帶不同的訊號。

### 動態示意：相位對齊與假設性通訊閘門

<div class="concept-motion-scroll" role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img data-source-asset-urls="true" src="../../../assets/concept-animations/coherence-phase-gating-still.svg" data-motion-src="../../../assets/concept-animations/coherence-phase-gating-motion.svg" data-still-src="../../../assets/concept-animations/coherence-phase-gating-still.svg" alt="發送端與接收端的節律從同相逐漸移到反相再返回；右側示意性的通訊增益長條隨之下降與恢復。" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block">
</div>
</div>

*原創動態教學圖，CC BY-SA 4.0。* 固定的發送端節律與移動中的接收端節律，展示相位差 \(\Delta\phi\) 從 0 變至 \(\pi\) 再返回。青綠色長條採用**教學用代理函數** \(g_{demo}=[1+\cos(\Delta\phi)]/2\)：同相時較高，反相時較低。這個公式**不是神經生理傳輸函數，也不是實測相干性或實驗效果量**。真正的相干性要求相對相位在一段時間或多次試驗中維持一致；要推論因果通訊，不能只看兩條波形的相位差。MkDocs 提供播放／暫停與 Enter／空白鍵操作，GitHub 可觀看[靜態預覽](../../../assets/concept-animations/coherence-phase-gating-still.svg)；手機可水平捲動。

聚焦圖表外框後可按左右方向鍵捲動，或在窄螢幕左右滑動。 穩定的反相關係也可以有很高的相干性幅值；此玩具增益為零不表示相干性為零，更不代表已證明神經通訊被抑制。相位掃動時，接收訊號振幅保持不變。

## 方程式或演算法

這個方法是一套測量程序，而不是單一的方程式：

1. 記錄兩個訊號，例如兩個位點或兩個電極上的局部場電位。
2. 把兩個訊號濾波到感興趣的頻段，並在每個時間點取出各自的相位。
3. 估計目標頻段的頻譜相干性：以兩訊號的交叉頻譜大小平方除以各自功率頻譜的乘積。若要單獨衡量相位差的集中程度，可另外計算相位鎖定值（PLV）；兩種指標不應混為一談。
4. 比較不同條件下的相干性，例如受注意與未受注意的刺激，以檢驗耦合是否隨任務改變。

### 動態示意：相位差的集中程度與相位鎖定值

<div class="concept-motion-scroll" role="region" tabindex="0" aria-label="水平捲動教學圖" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img data-source-asset-urls="true" src="../../../assets/concept-animations/coherence-phase-locking-vectors-still.svg" data-motion-src="../../../assets/concept-animations/coherence-phase-locking-vectors-motion.svg" data-still-src="../../../assets/concept-animations/coherence-phase-locking-vectors-still.svg" alt="四次固定 180 度相位差的單位向量首尾相接後長度為四，四個均勻分布的相位差則形成閉合方形，合向量為零。" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block">
</div>
</div>

在 MkDocs 網站使用播放／暫停（聚焦控制項後按 Enter 或空白鍵）；聚焦圖形區域後可用方向鍵水平捲動，窄螢幕亦可左右滑動。減少動態效果設定下保留靜態預覽。[GitHub 靜態預覽](../../../assets/concept-animations/coherence-phase-locking-vectors-still.svg)。原創教學動畫，CC BY-SA 4.0。

比較兩組人工設計的四次試驗，皆在同一頻率與同一試驗時間點取樣。將每次相位差表示為單位複數向量，再將向量首尾相接。左側四次相位差皆為 180 度，合向量長度為四；右側依序為 0、90、180、270 度，合向量長度為零。相位鎖定值（phase-locking value, PLV）為合向量長度除以試驗數，因此分別為 1 與 0（Lachaux 等人，1999）。固定反相仍可具有最大 PLV；PLV 不衡量相位差的平均方向、振幅、頻譜相干性或因果影響。圖中的路徑是向量加總而非神經訊號的空間軌跡，連續線段只是逐步揭露運算；相位差為示意值而非實測資料。小樣本中的 PLV 可能偏高，實際分析需適當的統計控制。

## 結果

Womelsdorf et al.（2007）提供神經記錄，直接檢驗這套說法，考察神經元群之間的互動是否取決於其節律活動的同步。標題陳述了此主張：神經元互動是透過神經元同步來調變的。完整結果見原文，本頁不引用其圖表數字。

Bosman et al.（2012）在猴子的視覺皮質上檢驗了注意的面向，測試視覺區域之間的選擇性同步。標題陳述了此主張：猴子視覺區域之間的選擇性同步實現注意的刺激選擇。本頁不引用論文的數值結果。

這些證據大多屬於相關性的，因此支持了這個假說，但尚未完全確立它。

## 限制

- **相關不等於因果。** 兩個群體可能因為共享同一輸入而變得相干，而兩者之間並無直接影響。要證明相干性會改變溝通，必須操控節律本身。
- **分析的選擇很重要。** 相干性取決於頻段、視窗長度與參考訊號的選擇。報告的效果可能因這些決定而不同，因此比較不同研究時需要謹慎。
- **哪個頻段？** 這個假說是一個框架，而不是針對某個固定頻率的主張。gamma 是否為腦區之間溝通的正確頻段，以及它在不同腦區與任務中是否不同，仍有爭議。

## 連結

- **θ–γ 耦合。** [θ–γ 耦合](../theta-gamma-coupling/index.md)是本章另一個以節律為基礎的方法。兩者的範圍不同：相干性關注群體之間的溝通，θ–γ 耦合關注單一迴路如何組織自己的項目。
- **注意力。** 相干性被提出作為選擇性注意的機制（Fries, 2015）。這個主題也是 wiki 中[注意力：腦與機器](../../attention-brain-machine/index.md)頁的主要內容之一。
- **記錄。** 相干性由局部場電位、ECoG 與 EEG 訊號計算，這些訊號的說明見[神經影像與記錄方法](../../neuroimaging-methods/index.md)。
- **人工網路。** 標準人工網路沒有相位，因此這個想法沒有直接的對應物。最接近的類比是注意力機制中的閘控，它依學得的權重而非時間來選擇資訊。這只是概念上的粗略連結，並不表示兩者的運作方式相同。

## 應用

- **研究神經溝通。** 這個框架提出可檢驗的預測：改變兩個腦區之間的相位關係，應當會改變它們的互動。因此它是研究注意力與知覺的研究工具，使用上述的訊號。

## 開放問題

- 相位對齊是溝通的機制，還是與溝通一同出現的讀數？
- 哪些頻段在哪些腦區之間承載溝通，並且如何隨任務改變？
- 相干性能否從有雜訊的人類記錄中可靠地估計，而估計值對分析選擇的依賴程度又有多大？

## 參考文獻

### 開創性論文

- Fries, P.（2005）。A mechanism for cognitive dynamics: neuronal communication through neuronal coherence. *Trends in Cognitive Sciences*, 9(10), 474–480。https://doi.org/10.1016/j.tics.2005.08.011 — 最初的提議，把神經元群之間的相干性命名為溝通的機制。
- Womelsdorf, T., Schoffelen, J.-M., Oostenveld, R., Singer, W., et al.（2007）。Modulation of neuronal interactions through neuronal synchronization. *Science*, 316(5831), 1609–1612。https://doi.org/10.1126/science.1139597 — 神經記錄，檢驗神經元群之間的互動是否取決於其節律的同步。
- Bosman, C., Schoffelen, J.-M., Brunet, N., Oostenveld, R., et al.（2012）。Attentional stimulus selection through selective synchronization between monkey visual areas. *Neuron*, 75(5), 875–888。https://doi.org/10.1016/j.neuron.2012.06.037 — 猴子的記錄，檢驗視覺區域之間的選擇性同步作為注意刺激選擇的機制。

- Lachaux, J.-P.、Rodriguez, E.、Martinerie, J. 與 Varela, F. J.（1999）。Measuring phase synchrony in brain signals. *Human Brain Mapping*, 8(4), 194–208。https://pmc.ncbi.nlm.nih.gov/articles/PMC6873296/ — 定義跨試驗的相位鎖定值，區分相位同步與傳統頻譜相干性，並討論替代資料檢定。

### 綜述與教科書

- Fries, P.（2015）。Rhythms for cognition: communication through coherence. *Neuron*。https://doi.org/10.1016/j.neuron.2015.09.034 — 由該假說的提出者撰寫的回顧，論述 gamma 頻段的同步如何塑造群體之間的溝通，以及注意力如何作用於其上。
- Fries, P.（2009）。Neuronal gamma-band synchronization as a fundamental process in cortical computation. *Annual Review of Neuroscience*, 32, 209–224。https://doi.org/10.1146/annurev.neuro.051508.135603 — 主張 gamma 頻段的同步是皮質運算的基本過程。
