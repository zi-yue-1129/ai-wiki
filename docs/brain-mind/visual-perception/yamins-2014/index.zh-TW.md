---
translation_reviewed: 2026-10-28
related:
- brain-mind/neuroai
- theory/models/cnn
tags:
- neuroscience
- perception
aliases:
  - Yamins 2014
  - 效能最佳化的階層模型
  - Performance-optimised hierarchical models
---

# 效能最佳化的網路預測 IT 皮質（Yamins 等人，2014）

Yamins 等人（2014）探問：在物體辨識上表現良好的神經網路，是否也能解釋高階視覺皮質神經元的反應？他們報告的答案是肯定的，而且這種吻合來自效能本身，而不是把網路擬合到神經資料上。這篇論文是 [NeuroAI](../../neuroai/index.md) 的里程碑，也確立了後來基準研究所遵循的模式。

本頁是[知覺與視覺系統](../index.md)的子頁。上層頁面提供概述，本頁說明方法與證據。

## 問題

靈長類的物體辨識依賴下顳葉（IT）皮質，那是腹側視覺路徑的最高區域。它的反應很難以簡單模型解釋。為分類而訓練的卷積網路是一個候選，但分類得好的網路，未必與大腦共享相同的運算。問題在於：單靠任務效能，是否就能挑出與 IT 吻合的網路。

## 方法

作者探索一族架構與參數各異的階層式線性—非線性模型。模型族分析包括隨機取樣、依分類效能最佳化，以及直接依 IT 神經反應預測能力最佳化三組。效能最佳化途徑依任務效能而非神經反應挑選候選模型（Yamins 等人，2014，圖 1）。

步驟如下：

1. 定義一族階層式網路，改變深度、濾波器大小與連接方式。
2. 以模型特徵上的分類器評估分類效能；效能最佳化途徑依該分數搜尋模型參數。
3. 挑出辨識效能高的網路；被選中的模型在數項辨識測試上達到人類水準。
4. 把模型各層對應到記錄下來的 IT 與 V4 對自然影像的反應，並測量模型對每個記錄位點的預測能力。摘要未說明對應的方法，因此本頁不予指定。

在任務最佳化途徑中，挑選模型參數時不使用神經資料，神經資料用於擬合及評估神經讀出模型。另設的神經預測能力最佳化組是明確的例外。

### 視覺直覺：先依任務效能挑選，再評估神經預測力

<div class="concept-motion-scroll" role="region" tabindex="0" aria-label="水平捲動教學動畫" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img data-source-asset-urls="true" src="../../../assets/concept-animations/yamins-task-first-selection-still.svg" data-motion-src="../../../assets/concept-animations/yamins-task-first-selection-motion.svg" data-still-src="../../../assets/concept-animations/yamins-task-first-selection-still.svg" alt="四個模型的任務分數為 0.55、0.70、0.80、0.90。先選定 D，再揭露 IT 預測分數 0.20、0.62、0.40、0.72。B 的任務分數低於 C，但 IT 預測分數較高。" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。* 先比較四個任務分數，選定分數為 0.90 的 D，之後才在散佈圖揭露 IT 預測分數。每個點代表固定的候選模型，不是訓練軌跡。A 至 D 的任務分數依序為 0.55、0.70、0.80、0.90，IT 分數依序為 0.20、0.62、0.40、0.72。B 的任務效能較低，卻比 C 更能預測神經反應。模型族內的正向趨勢不代表排名必然一致，也不代表運算機制相同。這是僅依任務效能挑選途徑的人工算例，不是[原始論文](https://doi.org/10.1073/pnas.1403112111)圖 1 的重製或實測結果。

在 MkDocs 網站使用播放／暫停（聚焦按鈕後按 Enter 或 Space）；窄螢幕可滑動，或聚焦圖區後使用方向鍵水平捲動。尊重減少動態效果的偏好，初始使用靜態圖。[GitHub 靜態預覽](../../../assets/concept-animations/yamins-task-first-selection-still.svg)。

### 視覺直覺：各層分別對兩個皮質區域進行預測

<div class="concept-motion-scroll" role="region" tabindex="0" aria-label="水平捲動教學動畫" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img data-source-asset-urls="true" src="../../../assets/concept-animations/yamins-layer-area-readout-still.svg" data-motion-src="../../../assets/concept-animations/yamins-layer-area-readout-motion.svg" data-still-src="../../../assets/concept-animations/yamins-layer-area-readout-still.svg" alt="固定模型提供中間層與最終層特徵。中間層預測 V4、IT 的示意分數分別為 0.65、0.25，最終層則為 0.45、0.72。" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。* 固定模型後，分別以中間層及最終層特徵在訓練觀測上擬合神經讀出模型，再使用保留的觀測資料評估每一層與皮質區域的配對。移動標記表示讀出模型的輸入，每一列在評估後揭露。人工分數為：中間層預測 V4 與 IT 分別為 0.65、0.25，最終層則為 0.45、0.72。應在每個欄位內比較不同層，而非假定同一層對所有區域皆最佳。框線代表各欄的最大值，不是因果連線或解剖位置相同。Yamins 等人（2014）發現中間特徵能預測 V4、頂層特徵能預測 IT；此二乘二分數矩陣僅為示意，並非論文擬合的讀出模型、記錄資料或報告的可解釋變異數值，也省略讀出模型擬合及雜訊校正細節。

在 MkDocs 網站使用播放／暫停（聚焦按鈕後按 Enter 或 Space）；窄螢幕可滑動，或聚焦圖區後使用方向鍵水平捲動。尊重減少動態效果的偏好，初始使用靜態圖。[GitHub 靜態預覽](../../../assets/concept-animations/yamins-layer-area-readout-still.svg)。

## 結果

摘要報告三項發現：

- 在這一族網路中，分類效能與網路預測 IT 反應的能力高度相關。
- 被選中的網路在數項辨識任務上達到人類水準，它預測了 IT 對自然影像的脈衝反應，無論是單一位點還是群體層級。
- 它的中間層能預測 V4 的反應，V4 是 IT 之前的區域。

摘要沒有給出數值化的相關係數或可解釋變異，因此本頁不引用任何數字。

## 限制

- 摘要未說明使用了多少影像與記錄位點，因此無法僅由摘要判斷吻合的程度。預測擬合良好並不代表模型使用與大腦相同的運算。
- 在測試影像上的預測成功，並不能證明模型能推廣到其他刺激、物種或任務。
- 後續的基準研究比較了更多模型與神經資料。這種預測力能否跨刺激與物種轉移，仍是開放問題。

## 與其他主題的關聯

- **方法家族**：挑選模型依任務效能、再於神經資料上檢驗的邏輯，也是後來視覺基準研究的基礎。架構家族見 [CNN](../../../theory/models/cnn/index.md)。
- **形狀偏好**：關於這些網路實際學到什麼的相關問題，見 [CNN 的形狀偏好（Geirhos 等人，2019）](../geirhos-2019/index.md)。
- **神經科學背景**：論文所依賴的皮質階層與感受野，見[神經科學基礎](../../neuroscience/index.md)。

## 開放問題

- **吻合能延伸多遠？** 摘要報告的是視覺辨識以及 IT 與 V4 記錄的結果。這種吻合能否延伸到其他感覺系統與任務，仍待確認。
- **效能是正確的挑選依據嗎？** 以效能挑選在這裡有效，但其他挑選標準可能找出不同的模型。

## 參考文獻

### 開創性論文

- Yamins, D. L. K., Hong, H., Cadieu, C. F., Solomon, E. A., Seibert, D. & DiCarlo, J. J.（2014）。Performance-optimized hierarchical models predict neural responses in higher visual cortex. *PNAS*。https://doi.org/10.1073/pnas.1403112111 — 顯示物體辨識效能能預測網路對 IT 反應的解釋力。
- Krizhevsky, A., Sutskever, I. & Hinton, G. E.（2012）。ImageNet Classification with Deep Convolutional Neural Networks. *NeurIPS*。https://papers.nips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html — AlexNet 論文，也是 2014 年研究所檢驗的那類網路。
- Hubel, D. H. & Wiesel, T. N.（1962）。Receptive fields, binocular interaction and functional architecture in the cat's visual cortex. *The Journal of Physiology*。https://doi.org/10.1113/jphysiol.1962.sp006837 — 網路所模仿的階層背後的感受野研究。（此參考文獻沿用自神經科學基礎頁面，本頁未重新檢驗。）

### 綜述與回顧

- Lindsay, G. W.（2021）。Convolutional Neural Networks as a Model of the Visual System: Past, Present, and Future. *Journal of Cognitive Neuroscience*。https://doi.org/10.1162/jocn_a_01544 — 回顧 CNN 作為視覺系統模型的用法，以及它能解釋與無法解釋的部分。
- Kriegeskorte, N.（2015）。Deep neural networks: a new framework for modelling biological vision and brain information processing. bioRxiv 預印本。https://doi.org/10.1101/029876 — 主張以深度網路作為大腦資訊處理的候選模型，並討論此類模型應如何評估。
