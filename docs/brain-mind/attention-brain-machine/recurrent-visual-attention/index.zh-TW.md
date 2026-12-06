---
translation_reviewed: 2026-10-28
related:
- theory/models/transformer
- brain-mind/attention-brain-machine
tags:
- attention
- vision
- reinforcement learning
aliases:
  - 循環視覺注意力
  - Recurrent Models of Visual Attention
  - RAM
---

# 循環視覺注意力模型（Mnih et al., 2014）

循環注意力模型（recurrent attention model，RAM）是一種一次只看影像一個注視點（glimpse）的網路。每一步它選擇下一個要看的位置、把所見累積在循環記憶中，並決定輸出什麼。位置的選擇不可微分，因此模型以強化學習訓練，這使它成為學習型、有目標導向的視覺注意力的早期例子。

本頁屬於[大腦與機器中的注意力](../index.md)。它詳細說明一個模型。

## 概述

生物視覺不會一次處理整個場景。眼睛會移動，注意力會挑選少數位置做細緻處理。Mnih 等人問的是：網路能否只靠分類訊號，自己學會這種選擇，而不必處理每一個像素。答案是一個能為任務學習該看哪裡的模型。

## 核心概念

- **注意力視窗（glimpse）**：影像中一小塊高解析度的區域，以選定位置為中心，離中心越遠解析度越低。
- **位置策略（location policy）**：網路中負責選擇下一個注視位置的部分。
- **循環核心（recurrent core）**：在多次注視之間累積資訊的隱藏狀態，使模型能整合所見。
- **位置的強化學習**：位置選擇從分布中取樣出一個隨機動作，因此需要以獎勵訊號訓練，不能只靠反向傳播。

## 問題

處理完整的高解析度影像成本高昂，而一次看全部的模型並不會挑選重要的部分。硬注意力（hard attention）選擇離散的位置，無法用一般梯度下降訓練，因為取樣位置會阻斷梯度。問題在於：如何訓練一個只注意少數位置、仍能學會任務的模型。

## 核心想法

網路在每一步於目前位置取一個注視點、更新循環狀態，並輸出下一個注視點的位置；最後再輸出分類。位置選擇從分布中取樣，模型以 REINFORCE 策略梯度方法訓練，並以最終分類是否正確作為獎勵。網路的其他部分則以一般反向傳播訓練。

## 方法

1. 在目前位置取一個低解析度、廣視野的注視點，並編碼。
2. 由注視點與前一狀態，更新循環狀態。
3. 依狀態由策略取樣下一個位置。
4. 重複固定次數的注視，然後輸出分類。
5. 分類器以反向傳播訓練，位置策略以 REINFORCE 訓練，獎勵來自最終判斷。

### 依序注視並累積證據

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學動畫">
  <img data-source-asset-urls src="../../../assets/concept-animations/ram-glimpse-memory-still.svg" data-motion-src="../../../assets/concept-animations/ram-glimpse-memory-motion.svg" data-still-src="../../../assets/concept-animations/ram-glimpse-memory-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="注意力視窗從藍色圓形移至橘色三角形；記憶保留第一項特徵，加入第二項特徵後才做出決策。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站上可播放／暫停（Tab 聚焦，再按 Enter 或空白鍵）。數值及場景為示意，非實測資料。 [GitHub 可讀靜態預覽](../../../assets/concept-animations/ram-glimpse-memory-still.svg).*

在此示意場景中，綠色視窗先選擇圓形，再選擇三角形。虛線連接兩個取樣位置；兩者之間的移動僅是視覺轉場，不代表額外觀察。第二項特徵出現時，第一項特徵仍保留於記憶中，第二次更新後才做出決策。Mnih 等人（2014）使用循環隱藏狀態及多解析度注意力視窗；圖中兩格代表累積的證據，而非實際的記憶儲存單元、模型學到的注視路徑或完整的多解析度感測器。

### 獎勵改變已取樣位置的機率

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學動畫">
  <img data-source-asset-urls src="../../../assets/concept-animations/ram-policy-credit-still.svg" data-motion-src="../../../assets/concept-animations/ram-policy-credit-motion.svg" data-still-src="../../../assets/concept-animations/ram-policy-credit-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="兩次獨立的二元策略更新皆從機率 0.5 開始；獎勵為 1 時提高已取樣位置的機率至 0.62，獎勵為 0 時降低至 0.38。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站上可播放／暫停（Tab 聚焦，再按 Enter 或空白鍵）。數值及場景為示意，非實測資料。 [GitHub 可讀靜態預覽](../../../assets/concept-animations/ram-policy-credit-still.svg).*

位置策略使用分數函數梯度（score-function gradient），而非直接對取樣出的影像座標微分。為隔離更新方向，考慮一個選擇位置 A 的機率為 p = sigmoid(z) 的二元策略。若取樣到 A，log p 對 z 的導數為 1 − p。設定基準值 b = 0.5、初始 z = 0，梯度上升的步長為 2，則 logit 的更新量為 2(R − b)(1 − p)：獎勵為 1 時得到 z = 0.5，獎勵為 0 時得到 z = −0.5，更新後機率約為 0.6225 與 0.3775。兩列各自從相同的初始策略開始；長條的移動只是初值與終值間的插值，而非連續訓練步驟。實際 RAM 的位置策略從連續分布取樣並學習基準值；此處的二元機率及固定基準值皆為教學示意。負的優勢值不一定能辨識是哪一次注視造成錯誤決策。

### 多解析度注視：相同輸出大小，不同視野

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學動畫">
  <img data-source-asset-urls src="../../../assets/concept-animations/ram-retina-scales-still.svg" data-motion-src="../../../assets/concept-animations/ram-retina-scales-motion.svg" data-still-src="../../../assets/concept-animations/ram-retina-scales-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="中央 2 × 2 裁切保留原始像素；較大的 4 × 4 裁切依序平均四個區塊，形成四個粗解析度像素。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站上可播放／暫停（Tab 聚焦，再按 Enter 或空白鍵）；數值皆為人工示意，非實測資料。 [GitHub 可讀靜態預覽](../../../assets/concept-animations/ram-retina-scales-still.svg).*

兩個裁切區域共用同一中心。藍框選取中央 2 × 2 像素，青綠框涵蓋 4 × 4 場景；橘色虛線框依序掃過較大裁切中的四個不重疊 2 × 2 區塊，將各區塊的平均值寫入對應的粗解析度輸出格。將深色像素編碼為 1、白色像素編碼為 0，細解析度輸出的兩列為 (1, 0) 與 (0, 1)，粗解析度輸出的兩列則為 (0.25, 0.75) 與 (0.75, 0.25)。兩個輸出各有四個值，因此以較低的空間解析度編碼較廣的情境資訊；串接後共有八個值。這是以區塊平均建構的人工灰階算例，並非原論文的確切縮放實作或實驗資料。Mnih 等人（2014）第 4 節描述將逐漸擴大的同心正方形影像區塊縮放至相同大小後串接。逐格揭露是為了解釋運算，不代表實際推論時間。

### 與動作無關的基準值改變變異數，而非期望值

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學動畫">
  <img data-source-asset-urls src="../../../assets/concept-animations/ram-baseline-variance-still.svg" data-motion-src="../../../assets/concept-animations/ram-baseline-variance-motion.svg" data-still-src="../../../assets/concept-animations/ram-baseline-variance-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="兩個等機率的梯度樣本從 0.5 與 0 移至相同的 0.25；基準值由 0 增至 0.5 時，變異數長條縮至零，而平均值不變。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站上可播放／暫停（Tab 聚焦，再按 Enter 或空白鍵）；數值皆為人工示意，非實測資料。 [GitHub 可讀靜態預覽](../../../assets/concept-animations/ram-baseline-variance-still.svg).*

考慮獨立的單步二元動作算例，A、B 機率各為 0.5，確定性獎勵分別為 1 與 0。策略由單一 logit z 參數化，選擇 A 的機率為 sigmoid(z)。在 z = 0 時，A、B 的分數函數導數分別為 +0.5 與 −0.5。若使用共用且與動作無關的基準值 b，梯度樣本分別是 0.5(1 − b) 與 0.5b。無論 b 為何，其期望值皆為 0.25；母體變異數為 (0.25 − 0.5b) 的平方。因此 b = 0 時，樣本為 0.5 與 0，變異數為 0.0625；b = 0.5 時兩者皆為 0.25，變異數為零。空心圓標記初始樣本，實心圓隨 b 增加而移動，垂直虛線標記不變的期望值。循環重設是重新比較，不是訓練步驟。

在相同策略下，與動作無關的基準值對分數函數梯度的期望貢獻為零（計算策略梯度時固定基準值）。並非任意基準值都能降低變異數；此處零變異數是對稱且獎勵確定的特殊算例結果。這不是 RAM 的訓練軌跡，也不表示學得的基準值可消除實際軌跡的變異。參見 Mnih 等人（2014）第 3.2 節對變異數降低的討論。

## 結果

論文報告，此模型學會注意影像中的相關部分，並在其測試的任務上分類準確，包括平移過的 MNIST 任務與動態控制任務。它的效率來自只處理少數注視點，而非整張影像。論文中的數字應以原論文為準；本頁不引用這些數字。

## 限制

- **訓練的變異大。**位置策略的強化學習梯度有雜訊，因此訓練比標準監督式學習慢且較不穩定。
- **任務簡單。**主要實驗使用小型、受控的資料集，因此推廣到自然影像的能力有限。
- **注視次數固定。**模型取固定次數的注視，與人類以停止為基礎、彈性的注意力不同。

## 與其他主題的關聯

- **偏向競爭與顯著性**：選擇的生物與自下而上的解釋，見[偏向競爭](../biased-competition/index.md)與[顯著性圖](../saliency-map/index.md)。
- **Transformer 注意力**：軟注意力會加權所有輸入，而不是選擇一個位置，這是 [Transformer](../../../theory/models/transformer/index.md) 的機制。
- **強化學習**：位置策略以本頁所屬之策略梯度家族訓練，見[強化學習](../../../theory/paradigms/reinforcement-learning/index.md)。
- **母主題**：[大腦與機器中的注意力](../index.md)。

## 應用

- **高效率視覺**：學習該看哪裡，可以減少處理大型影像所需的計算。
- **機器人與主動視覺**：選擇看哪裡，是移動感測器以收集資訊的機器人的核心。

## 開放問題

- **硬注意力能否擴展？**訓練穩定性是在大型模型中使用位置選擇的主要障礙。
- **學到的注視與人類眼動如何比較？**與人類掃視路徑的吻合，是研究問題，而非原論文的結果。

## 參考文獻

### 開創性論文

- Mnih, V., Heess, N., Graves, A. & Kavukcuoglu, K.（2014）。Recurrent Models of Visual Attention. *Advances in Neural Information Processing Systems 27*。https://arxiv.org/abs/1406.6247 — 提出循環注意力模型，以強化學習訓練的學習型策略選擇注視位置。
- Ba, J., Mnih, V. & Kavukcuoglu, K.（2015）。Multiple Object Recognition with Visual Attention. *International Conference on Learning Representations*。https://arxiv.org/abs/1412.7755 — 把注視式注意力延伸到辨識一張影像中的多個物件。
- Vaswani, A., 等人（2017）。Attention Is All You Need. *Advances in Neural Information Processing Systems 30*。https://arxiv.org/abs/1706.03762 — 提出 Transformer 的軟注意力，是選擇位置的可微分替代方案。

### 綜述與回顧

- Desimone, R. & Duncan, J.（1995）。Neural mechanisms of selective visual attention. *Annual Review of Neuroscience*。https://doi.org/10.1146/annurev.ne.18.030195.001205 — 回顧視覺系統中注意力如何在競爭的刺激之間做選擇，這是本模型所處理問題的生物面向。
- Hassabis, D., Kumaran, D., Summerfield, C. & Botvinick, M.（2017）。Neuroscience-Inspired Artificial Intelligence. *Neuron*。https://doi.org/10.1016/j.neuron.2017.06.011 — 回顧神經科學如何啟發 AI，包括注意力與選擇性處理。
- Itti, L., Koch, C. & Niebur, E.（1998）。A model of saliency-based visual attention for rapid scene analysis. *IEEE Transactions on Pattern Analysis and Machine Intelligence*。https://doi.org/10.1109/34.730558 — 自下而上的顯著性模型，依特徵對比而非學到的策略來選擇位置。
