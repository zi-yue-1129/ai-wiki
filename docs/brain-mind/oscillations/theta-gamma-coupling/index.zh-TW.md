---
translation_reviewed: 2026-11-04
tags:
- neuroscience
- neural oscillations
- memory
aliases:
  - θ–γ 耦合
  - Theta-gamma coupling
  - Theta–gamma neural code
  - Phase-amplitude coupling
  - PAC
---

# θ–γ 耦合（Lisman & Jensen, 2013）

θ–γ 耦合是一種模式：慢速 theta 節律的相位調變快速 gamma 節律的振幅。在人類皮質記錄中，theta 通常取為約 4 至 8 Hz，高 gamma 約為 80 至 150 Hz。Lisman 與 Jensen（2013）主張，這種巢狀結構構成一種神經編碼：各個項目佔據每個 theta 週期內連續的 gamma 爆發。這個想法與記憶關係最為密切，尤其是海馬迴中的記憶。本頁是[神經振盪與同步](../index.md)的一部分。

## 問題

人在短期記憶中一次只能保留少量項目。經典的心理物理研究將這個數字定在約七個，上下浮動二個（Miller, 1956）。問題在於，一個神經網路如何在同一時間把數個項目彼此區分開來，而每個項目都由共享群體中的活動所表徵。若每個項目都以相同方式持續發放，它們就會彼此干擾。

## 核心想法

Lisman 與 Idiart（1995）主張，每個項目被指派到一個不同的快速 gamma 子週期。子週期在每個慢 theta 週期內重複出現，因此這些項目在每個 theta 週期內形成一個有順序的序列。這種模式在每個 theta 週期重複，而重複依賴的是神經元興奮性的改變，而非持續的迴路回響。

後來在人類身上的記錄報告了這種耦合。Canolty et al.（2006）報告，在人類新皮質中，高 gamma 功率與 theta 相位鎖定，記錄方式為皮質電圖（ECoG）。Lisman 與 Jensen（2013）把這個提議發展為更廣的 θ–γ 神經編碼：一個 theta 週期內的 gamma 子週期承載項目的有序序列，他們並回顧了這方面的證據，主要來自海馬迴。

### 動態示意：慢速相位與快速振幅

<div class="concept-motion-scroll" role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img data-source-asset-urls="true" src="../../../assets/concept-animations/theta-gamma-phase-amplitude-still.svg" data-motion-src="../../../assets/concept-animations/theta-gamma-phase-amplitude-motion.svg" data-still-src="../../../assets/concept-animations/theta-gamma-phase-amplitude-still.svg" alt="慢速 theta 波形與隨相位移動的游標；快速 gamma 載波的振幅包絡在 theta 波峰附近較大。" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block">
</div>
</div>

*原創動態教學圖，CC BY-SA 4.0。* 藍色 theta 曲線、橘色八週期 gamma 載波是**解析式示意訊號**：\(\theta(u)=\sin(2\pi u-\pi/2)\)，\(A(u)=8+13[1+\theta(u)]\)。紫色游標向前移動時，青綠色虛線包絡顯示 gamma 振幅隨 theta 相位改變。**這不是神經生理實測**；畫出八個載波週期不代表量測到八個記憶項目，僅有相位與振幅相關也不能證明項目編碼。MkDocs 提供播放／暫停按鈕（可用 Enter 或空白鍵），GitHub 可直接觀看[靜態預覽](../../../assets/concept-animations/theta-gamma-phase-amplitude-still.svg)；手機可水平捲動。

聚焦圖表外框後可按左右方向鍵捲動，或在窄螢幕左右滑動。 指標以共同的橫軸相位前進，而非各自沿波形弧長等速移動；動畫時鐘並非實際神經振盪頻率。

## 方程式或演算法

測量耦合是一套程序。Tort et al.（2010）描述了一種常見的做法：

1. 把訊號濾波成慢頻段（theta）與快頻段（gamma）。
2. 在每個時間點，取出慢頻段的相位與快頻段的振幅包絡。
3. 依慢頻段的相位把振幅值分入各個區間（bin），並計算每個區間內振幅的平均。
4. 使用以 Kullback–Leibler 為基礎的指標，衡量所得的振幅分布偏離均勻分布的程度。分布平坦代表沒有耦合；分布有明顯的峰值則代表振幅取決於相位。
5. 將數值與經控制分析產生的替代資料（surrogate data）比較，以確認耦合強於隨機水準。

### 動態示意：分箱平均、正規化與調變指標

<div class="concept-motion-scroll" role="region" tabindex="0" aria-label="水平捲動教學圖" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img data-source-asset-urls="true" src="../../../assets/concept-animations/theta-gamma-bin-modulation-index-still.svg" data-motion-src="../../../assets/concept-animations/theta-gamma-bin-modulation-index-motion.svg" data-still-src="../../../assets/concept-animations/theta-gamma-bin-modulation-index-still.svg" alt="兩個人工週期各提供四個相位區間的振幅，分箱平均為 1、2、6、3，以總和 12 正規化後，調變指標約為 0.135。" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block">
</div>
</div>

在 MkDocs 網站使用播放／暫停（聚焦控制項後按 Enter 或空白鍵）；聚焦圖形區域後可用方向鍵水平捲動，窄螢幕亦可左右滑動。減少動態效果設定下保留靜態預覽。[GitHub 靜態預覽](../../../assets/concept-animations/theta-gamma-bin-modulation-index-still.svg)。原創教學動畫，CC BY-SA 4.0。

依 Tort 等人（2010）的調變指標（modulation index, MI）方法，先將慢波相位分為四個等寬區間，並把快波振幅依相位歸入區間。此示例在兩個週期中各取每個區間一筆振幅樣本，得到區間平均 1、2、6、3。以平均值總和 12 正規化後，得到分布樣式 P = (1/12, 2/12, 6/12, 3/12)。將 P 相對於四個區間均勻分布的 KL 散度除以 ln(4)，得到 MI 約為 0.135；均勻平均振幅的 MI 為 0。長條依序增長只是揭露已計算的平均值，不代表振幅本身在該時刻改變。這八個樣本為人工算例，並非神經記錄；四個區間僅為教學簡化，原方法常使用 18 個區間。非零 MI 也不等於統計顯著耦合、因果關係或特定記憶內容編碼，仍需適當的替代資料與分析控制。

## 結果

- **模型（Lisman & Idiart, 1995）。** 模型把記憶儲存在振盪子週期中，即慢週期內連續的 gamma 子週期各自承載不同項目，正如標題所述。本頁不引用模擬的數值設定。這是模型的結果，而非記錄的結果。
- **海馬迴的編碼（Lisman, 2005）。** Lisman 主張，海馬迴相位進動時所見的 theta/gamma 離散相位編碼，可能是更一般的腦部編碼方式。
- **人類記錄（Canolty et al., 2006）。** 人類新皮質中的高 gamma 功率與 theta 相位鎖定，以 ECoG 顯示。
- **測量方法（Tort et al., 2010）。** 作者提出以 Kullback–Leibler 為基礎的相位–振幅耦合指標，並將其與其他測量比較。本頁不引用比較結果。

## 限制

- **模型與資料。** 「項目位於 gamma 子週期」的理論來自網路模型。因此把這種編碼推廣到其他類型的記憶內容，是一種推論。
- **耦合尚不等於編碼。** 顯示 gamma 振幅取決於 theta 相位，並不表示該相位攜帶特定項目的資訊。要解碼每個子週期的內容，需要進一步的分析。
- **測量的選擇。** 耦合估計取決於濾波設定、時段長度與所用的控制。Tort et al.（2010）討論了時段長度與替代資料控制分析等技術面向。
- **樣本。** 這裡引用的人類證據來自 ECoG，它記錄的是皮質表面，只涵蓋電極放置的部位，這限制了結果在不同腦區間的推廣程度。

## 連結

- **記憶。** 海馬迴是 θ–γ 編碼被提出的主要腦區（Lisman & Jensen, 2013），見[記憶與學習](../../memory-learning/index.md)。
- **溝通。** [透過相干性的通訊](../communication-through-coherence/index.md)是本章另一個以節律為基礎的說法。相干性關注群體之間的溝通，θ–γ 耦合關注單一迴路如何組織自己的項目。
- **記錄。** 人類研究中使用的 ECoG 與局部場電位訊號，說明見[神經影像與記錄方法](../../neuroimaging-methods/index.md)。
- **人工網路。** 基於相位的編碼已在脈衝神經網路中研究，其中每個脈衝相對於振盪的時間攜帶資訊。見[脈衝神經網路與神經形態運算](../../snn-neuromorphic/index.md)。標準人工網路使用連續的激活值而非脈衝，因此沒有與子週期編碼直接對應的部分。兩者的連結是概念上的：兩者都利用一個週期內活動的順序，把項目彼此分開。

## 應用

- **人類任務研究。** 顱內記錄可以顯示 θ–γ 耦合如何隨行為任務改變，正如 Canolty et al.（2006）所做的。
- **耦合測量。** Tort et al.（2010）的指標是量化不同腦區記錄中相位–振幅耦合的可用測量之一。

## 開放問題

- θ–γ 編碼是否攜帶特定內容？下游腦區如何讀取每個子週期的相位？
- 一個 theta 週期內可容納多少個 gamma 子週期？這個數字是否因物種與腦區而異？
- 能否以因果方式檢驗耦合，亦即操控 theta 節律並檢查其對記憶的影響？

## 參考文獻

### 開創性論文

- Miller, G. A.（1956）。The magical number seven, plus or minus two: Some limits on our capacity for processing information. *Psychological Review* 63, 81–97。https://doi.org/10.1037/h0043158 — 短期記憶容量的經典估計，約七個項目，上下浮動二個。
- Lisman, J. E. & Idiart, M. A. P.（1995）。Storage of 7 ± 2 short-term memories in oscillatory subcycles. *Science*, 267(5203), 1512–1515。https://doi.org/10.1126/science.7878473 — 最初的 θ–γ 記憶模型：慢週期內連續的 gamma 子週期中各自儲存不同的項目。
- Lisman, J.（2005）。The theta/gamma discrete phase code occurring during the hippocampal phase precession may be a more general brain coding scheme. *Hippocampus*, 15(7), 913–922。https://doi.org/10.1002/hipo.20121 — 主張海馬迴相位進動中的 theta/gamma 離散相位編碼，可能是更一般的腦部編碼方式。
- Canolty, R. T. et al.（2006）。High gamma power is phase-locked to theta oscillations in human neocortex. *Science*, 313(5793), 1626–1628。https://doi.org/10.1126/science.1128115 — 人類 ECoG 記錄，顯示高 gamma 功率與 theta 相位鎖定。
- Tort, A. B. L., Komorowski, R., Eichenbaum, H. & Kopell, N.（2010）。Measuring phase-amplitude coupling between neuronal oscillations of different frequencies. *Journal of Neurophysiology*, 104(2), 1195–1210。https://doi.org/10.1152/jn.00106.2010 — 提出以 Kullback–Leibler 為基礎的相位–振幅耦合指標，並與其他測量比較。

### 綜述與教科書

- Lisman, J. E. & Jensen, O.（2013）。The theta–gamma neural code. *Neuron*, 77(6), 1002–1016。https://doi.org/10.1016/j.neuron.2013.03.007 — 發展 θ–γ 編碼假說並回顧其證據的綜述。
- Lisman, J. & Buzsáki, G.（2008）。A neural coding scheme formed by the combined function of gamma and theta oscillations. *Schizophrenia Bulletin*, 34(5), 974–980。https://doi.org/10.1093/schbul/sbn060 — 回顧 theta 與 gamma 振盪共同作為神經編碼的證據，並討論其與精神分裂症可能的關聯。
