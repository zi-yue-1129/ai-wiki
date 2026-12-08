---
translation_reviewed: 2026-10-28
related:
- brain-mind/neuroscience
- brain-mind/neuroai
tags:
- neuroscience
- attention
- computer-vision
aliases:
  - Itti 等人 1998
  - 顯著性圖
  - 基於顯著性的視覺注意力
---

# 基於顯著性的視覺注意力（Itti、Koch 與 Niebur，1998）

Itti、Koch 與 Niebur（1998）建立了一個由下而上注意力的模型，它只靠特徵對比就能從場景中選出位置。顏色、亮度與方向在數個尺度上被計算，中心-周邊差異會凸顯與周圍不同的區域，最後結合成單一的顯著性圖。勝者全取的階段挑出最顯著的位置，而返回抑制（inhibition of return）則防止模型一直停在同一處。這個模型成為電腦視覺中基於顯著性注意力的參考實作。

本頁是[大腦與機器中的注意力](../index.md)的子頁。上層頁面提供概述，本頁說明方法與證據。

## 問題

人類觀察者會把眼睛移到場景中的少數幾個位置，而這些位置往往並非隨機。有些區域即使觀察者並未在搜尋，也會因為與周圍不同而吸引注意力。問題在於：一個簡單、由下而上的計算，能否預測注意力在自然影像中會去哪裡。

## 方法

此模型是一條由下而上的影像運算管線，沒有從眼動資料中學習。它接收一張影像，計算特徵圖，並把它們結合成顯著性的圖。接著它依顯著性高低依序選取位置，並在每個位置被注意後加以抑制。

步驟如下：

1. 把影像分解為數個空間尺度上的顏色、亮度與方向通道。
2. 在每個通道內計算中心-周邊差異，使與周圍不同的區域產生強烈反應。
3. 把特徵圖正規化並結合為單一的顯著性圖。
4. 以勝者全取階段選出最顯著的位置，接著套用返回抑制，使注意力移到別處。

第 4 步是把靜態的圖轉變為一連串注視點的關鍵。如果沒有返回抑制，模型會不斷回到同一位置。

### 金字塔降採樣前的低通濾波

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學動畫">
  <img data-source-asset-urls src="../../../assets/concept-animations/saliency-pyramid-decimation-still.svg" data-motion-src="../../../assets/concept-animations/saliency-pyramid-decimation-motion.svg" data-still-src="../../../assets/concept-animations/saliency-pyramid-decimation-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="八個交替的 0、1 樣本經循環二項式核平滑後皆為 0.5；直接取偶數索引得到四個 0，對濾波後的樣本取相同索引則得到四個 0.5。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站上可播放／暫停（按 Tab 聚焦，再按 Enter 或空白鍵）。數值為教學示意，並非實測資料。[GitHub 靜態預覽](../../../assets/concept-animations/saliency-pyramid-decimation-still.svg).*

Itti 等人（1998）第 2 節以先平滑再降低空間解析度的方式建立二倍尺度高斯金字塔。本一維教學算例對八個交替樣本（0、1、0、1、0、1、0、1）使用循環三抽頭二項式核（1/4、1/2、1/4），作為簡單的類高斯低通近似。橘色外框示範一個內部位置的核運算：1/4 × 1 + 1/2 × 0 + 1/4 × 1 = 0.5。採週期邊界處理時，每個濾波後樣本皆為 0.5。若不濾波直接保留從零起算的偶數索引，得到（0、0、0、0）；先濾波再保留相同索引則得到（0.5、0.5、0.5、0.5）。輸出逐步出現時，藍色與綠色外框標示對應的取樣位置。直接降採樣使交替的高頻訊號混疊為常數零，而先平滑在此特殊算例中保留平均值並移除交替成分。此非原論文的精確二維濾波核或邊界規則；平滑也不保證任意輸入都完全沒有混疊。逐步揭露僅為教學順序，並非必須串行執行。

### 跨尺度亮度對比

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學動畫">
  <img data-source-asset-urls src="../../../assets/concept-animations/saliency-cross-scale-contrast-still.svg" data-motion-src="../../../assets/concept-animations/saliency-cross-scale-contrast-motion.svg" data-still-src="../../../assets/concept-animations/saliency-cross-scale-contrast-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="依序比較六個已對齊的細尺度與粗尺度亮度樣本；只有位置 3、4 的絕對差為非零的 0.3。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站上可播放／暫停（按 Tab 聚焦，再按 Enter 或空白鍵）。數值為教學示意，並非實測資料。[GitHub 靜態預覽](../../../assets/concept-animations/saliency-cross-scale-contrast-still.svg)。*

Itti 等人（1998）第 2.1 節公式（1）的亮度特徵，是細尺度亮度圖與插值至細尺度網格的粗尺度圖之間的絕對差。此人工一維算例的細尺度樣本為（0.8、0.8、0.2、0.8、0.2、0.2），已對齊的粗尺度樣本為（0.8、0.8、0.5、0.5、0.2、0.2）。橘色外框逐一比較對應樣本，並揭露絕對差。即使亮度高，相同樣本仍會相消。位置 3、4 分別為偏暗及偏亮的變化，帶正負號的差值相反，但取絕對值後皆為 0.3。粗尺度樣本為預先給定，非動畫計算所得；這不是原論文高斯金字塔的實作，也不是依序推論的模擬。

### 依競爭峰值正規化特徵圖

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學動畫">
  <img data-source-asset-urls src="../../../assets/concept-animations/saliency-peak-normalization-still.svg" data-motion-src="../../../assets/concept-animations/saliency-peak-normalization-motion.svg" data-still-src="../../../assets/concept-animations/saliency-peak-normalization-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="兩張圖的最大值均為 1，其餘局部最大值分別為 0.2、0.2 或 0.8、0.8。各圖的所有峰值以共同倍率 0.64 或 0.04 縮減，虛線輪廓保留原高度。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站上可播放／暫停（按 Tab 聚焦，再按 Enter 或空白鍵）。數值為教學示意，並非實測資料。[GitHub 靜態預覽](../../../assets/concept-animations/saliency-peak-normalization-still.svg)。*

Itti 等人（1998）第 2.2 節的正規化運算先將各特徵圖調整至共同範圍，再計算全域最大值 M 與其餘局部最大值的平均 m 之間的差距，並將圖中所有值乘以（M − m）的平方。此處兩張人工特徵圖已正規化至 [0, 1]，只繪出各自三個彼此分離的峰值。其餘峰值為 0.2、0.2 時，倍率為 0.64；為 0.8、0.8 時，倍率為 0.04。因此即使原最大值相同，最強峰值分別變成 0.64、0.04，相差 16 倍；較小峰值分別變成 0.128、0.032。虛線保留原值，實心長條在同一張圖中同步縮放，最終標籤於視覺轉場結束後出現。各圖內部的相對排序不因共同正倍率而改變。輸入到輸出的插值僅為教學轉場，而非原模型的時間動力學；此處不實作局部最大值偵測、尺度對齊或後續的多特徵圖融合。

### 顯著性通道圖的融合

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學動畫">
  <img data-source-asset-urls src="../../../assets/concept-animations/saliency-conspicuity-fusion-still.svg" data-motion-src="../../../assets/concept-animations/saliency-conspicuity-fusion-motion.svg" data-still-src="../../../assets/concept-animations/saliency-conspicuity-fusion-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="已對齊的亮度、顏色及方向通道圖各以三分之一權重貢獻至 A、B、C 的堆疊長條。最終分數為 0.6、0.7、0.4；B 雖非任一單獨通道的最大值，仍取得勝選。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站上可播放／暫停（按 Tab 聚焦，再按 Enter 或空白鍵）。數值為教學示意，並非實測資料。[GitHub 靜態預覽](../../../assets/concept-animations/saliency-conspicuity-fusion-still.svg).*

Itti 等人（1998）的公式（8）將分別正規化且對齊至共同空間尺度的亮度、顏色與方向顯著性通道圖取等權平均，作為最終顯著性圖的輸入。此處預先給定 A、B、C 三個位置正規化後的亮度、顏色與方向樣本分別為（0.9、0.7、0.1）、（0.1、0.7、0.9）及（0.8、0.7、0.2）。各色長條加入其通道數值的三分之一，最終分數為（0.6、0.7、0.4）。B 雖不是任何單一通道的最大值，卻因跨通道一致性而勝選。數值為人工指定的正規化後樣本，不是前一段正規化動畫實際算出的輸出；依序堆疊僅用於呈現算術。原模型的神經勝者選擇動力學與返回抑制發生在融合之後，此長條圖並未模擬該動力學。

### 勝者選擇與返回抑制

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學動畫">
  <img data-source-asset-urls src="../../../assets/concept-animations/saliency-inhibition-return-still.svg" data-motion-src="../../../assets/concept-animations/saliency-inhibition-return-motion.svg" data-still-src="../../../assets/concept-animations/saliency-inhibition-return-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="三個位置的初始顯著性為 10、7、4，箭頭依序選擇 A、B、C，各選中長條逐漸縮短，虛線輪廓保留原始分數。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站上可播放／暫停（按 Tab 聚焦，再按 Enter 或空白鍵）。數值為教學示意，並非實測資料。[GitHub 靜態預覽](../../../assets/concept-animations/saliency-inhibition-return-still.svg)。*

三個位置的初始顯著性分數為人工設定的 10、7、4。橘色箭頭標示每一步起始時選中的位置，接著其藍色長條逐漸縮至零。每次示意抑制結束後才進行下一次選擇，因此順序為 A、B、C。虛線輪廓保留原始分數。若不施加抑制且分數固定，每次取最大值都會再次選到 A。最後全部受抑制的狀態會在下一輪重設。此為 Itti、Koch 與 Niebur（1998）模型的離散選擇算例，並非原始動態神經網路或實測注視序列；實際模型的抑制具有局部且暫時的特性，而非永久遮罩。

## 結果

論文指出，模型在合成影像與自然影像上的選取，在定性上會跟隨那些突出的區域，而選取的順序與人們觀看此類場景的順序相似。在本頁所用的摘要中，這些結果是定性的。引用具體數字前，請查閱全文。

## 限制

- 此模型只有由下而上的部分，沒有任務目標，因此無法解釋對特定目標的搜尋。
- 顯著性不等於相關性。突出的區域可能與觀察者正在做的事無關。
- 特徵是人工設計的，模型並未從資料中學習這些特徵。

## 與其他主題的關聯

- **由上而下的解釋**：目標驅動的對應面，即選擇受任務需求偏向，見[偏向競爭](../biased-competition/index.md)。
- **視覺特徵**：顏色與方向通道與[知覺與視覺系統](../../visual-perception/index.md)中的感受野研究相關。
- **神經科學背景**：計算對比的皮質區域摘要於[神經科學基礎](../../neuroscience/index.md)。

## 開放問題

- **顯著性在複雜場景中是否能捕捉人類注意力？** 簡單的特徵模型能預測部分注視點，但不是全部，這個落差正以更細緻的場景模型加以研究。
- **由下而上與由上而下的訊號應如何結合？** 此模型把兩者分開處理，合併的解釋仍是開放問題。

## 參考文獻

### 開創性論文

- Itti, L., Koch, C. & Niebur, E.（1998）。A model of saliency-based visual attention for rapid scene analysis. *IEEE Transactions on Pattern Analysis and Machine Intelligence*。https://doi.org/10.1109/34.730558 — 以中心-周邊特徵對比建立的由下而上注意力顯著性圖模型。
- Desimone, R. & Duncan, J.（1995）。Neural mechanisms of selective visual attention. *Annual Review of Neuroscience*。https://doi.org/10.1146/annurev.ne.18.030195.001205 — 本顯著性模型所補足的由上而下偏向競爭解釋。
- Mnih, V., Heess, N., 等人（2014）。Recurrent Models of Visual Attention. *NeurIPS*。https://arxiv.org/abs/1406.6247 — 學習而得的注視點選取模型，是目標導向選擇的機器版本。
- Bahdanau, D., Cho, K. & Bengio, Y.（2014）。Neural Machine Translation by Jointly Learning to Align and Translate. arXiv 預印本。https://arxiv.org/abs/1409.0473 — 提出學習式對齊，是神經網路中注意力的早期形式。

### 綜述與回顧

- Corbetta, M. & Shulman, G. L.（2002）。Control of goal-directed and stimulus-driven attention in the brain. *Nature Reviews Neuroscience*。https://doi.org/10.1038/nrn755 — 負責由下而上的刺激驅動注意力的腹側網路，正是顯著性解釋所建模的對象。
