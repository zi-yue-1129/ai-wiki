---
translation_reviewed: 2026-10-28
aliases:
  - 手眼協調
  - Hand-eye coordination
---

# 用於抓取的手眼協調學習（Levine 等人，2016）

Levine 等人問：機器人能否只靠原始單眼影像，在不做相機校正、也不知道機器人姿態的情況下，學會抓取的手眼協調？網路從大量真實抓取嘗試中學習。本頁說明一篇論文；上層主題是[機器人](../index.md)。

## 問題

機器人抓取通常依賴已校正的相機與已知的機器人姿態。問題在於：相機看到的東西與夾爪應該移動的方向之間的關係，能否直接從資料學出來？

## 核心想法

大型卷積網路估計某個候選夾爪動作能成功抓取的機率。評分以單眼相機影像與候選任務空間動作為條件，不需要相機校正或明確的目前機器人姿態。訓練好的網路接著即時引導夾爪，依相機畫面修正動作。

## 程序

1. 收集數台機械手臂同時執行的抓取嘗試，記錄每張影像、候選動作以及該次抓取是否成功。
2. 訓練卷積網路，依影像與候選動作預測抓取成功的機率。
3. 執行時，利用網路伺服控制夾爪，挑選網路評分最可能成功的動作。

## 動畫解讀: 視覺回饋與動作重新評分

<div tabindex="0" role="region" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto">
<img data-source-asset-urls src="../../../assets/concept-animations/grasp-visual-feedback-still.svg" data-motion-src="../../../assets/concept-animations/grasp-visual-feedback-motion.svg" data-still-src="../../../assets/concept-animations/grasp-visual-feedback-still.svg" alt="兩次相機觀測中物體改變相對位置，候選動作分數反轉，夾爪先向右再向左移動。" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 靜態預覽](../../../assets/concept-animations/grasp-visual-feedback-still.svg) · 在 MkDocs 網站使用可透過鍵盤操作的播放／暫停控制；手機可在圖內水平捲動。原創教學動畫（CC BY-SA 4.0）。

網路根據當前單眼影像對候選任務空間位移評分，而不是預測經校正的物體姿態。此簡化例子中，第一次觀測偏好向右的候選動作（0.8 對 0.2）。夾爪移動後，下一次觀測中的物體已移至另一側，重新評分後改為偏好向左的候選動作。虛線圓圈表示各面板的夾爪起點，外框高亮表示目前的觀測。這說明閉迴路控制器如何修正先前選定的動作，而非盲目執行舊計畫。兩個候選動作、位移、時間與分數皆為人工建構的教學數值，並非實測機率或論文完整的動作搜尋演算法；面板是影像平面示意，不是經校正的機器人座標系。見 [Levine 等人（2016）](https://arxiv.org/abs/1603.02199)。

## 結果

訓練資料來自兩個月內超過 80 萬次抓取嘗試，由 6 至 14 台機械手臂收集，這些手臂的相機位置與硬體各不相同。我們查核的論文摘要提到即時控制、能抓取訓練時未見過的物體，以及能透過持續調整修正錯誤。摘要沒有給出抓取成功率，這個數字需要查閱全文。

## 限制

- 方法依賴規模極大、成本高的資料集，少有實驗室能負擔。
- 結果針對作者自己的機械手臂與相機。摘要沒有顯示能否遷移到不同的機器人。
- 不必收集真實資料、改以模擬訓練的方法，由參考文獻中的領域隨機化研究處理。

## 連結

- 從原始影像學習控制的同樣想法也出現在自動駕駛中，見[從像素到方向盤的端到端學習](../../autonomous-driving/end-to-end-steering/index.md)。
- 強化學習用於抓取，見[強化學習](../../../theory/paradigms/reinforcement-learning/index.md)。

## 參考文獻

### 開創性論文

- Levine, S. et al. (2016). Learning Hand-Eye Coordination for Robotic Grasping with Deep Learning and Large-Scale Data Collection. arXiv. https://arxiv.org/abs/1603.02199 — 從單眼影像預測抓取成功率並伺服夾爪，訓練資料超過 80 萬次抓取嘗試。
- Levine, S., Finn, C., Darrell, T. & Abbeel, P. (2015). End-to-End Training of Deep Visuomotor Policies. arXiv. https://arxiv.org/abs/1504.00702 — 訓練把原始相機影像映射為馬達力矩的卷積策略，感知與控制一起學習。
- Pinto, L. & Gupta, A. (2015). Supersizing Self-supervision: Learning to Grasp from 50K Tries and 700 Robot Hours. arXiv. https://arxiv.org/abs/1509.06825 — 以約 5 萬次試驗進行自監督的抓取學習，從影像區塊預測抓取位置。
- Tobin, J. et al. (2017). Domain Randomization for Transferring Deep Neural Networks from Simulation to the Real World. arXiv. https://arxiv.org/abs/1703.06907 — 以隨機化模擬影像訓練的物體偵測器，可遷移到真實物體，並能在雜亂環境中實現抓取。
- Kalashnikov, D. et al. (2018). QT-Opt: Scalable Deep Reinforcement Learning for Vision-Based Robotic Manipulation. arXiv. https://arxiv.org/abs/1806.10293 — 以影像為基礎的自監督強化學習抓取，使用超過 58 萬次真實抓取嘗試訓練。
