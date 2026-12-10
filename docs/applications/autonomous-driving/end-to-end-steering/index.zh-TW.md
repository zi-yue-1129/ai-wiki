---
translation_reviewed: 2026-10-28
aliases:
  - 端到端駕駛
  - End-to-end driving
---

# 從像素到方向盤的端到端學習（Bojarski 等人，2016）

Bojarski 等人（NVIDIA）訓練了一個卷積網路，把一支前方相機的原始像素直接映射為方向盤指令。網路從人類駕駛的錄影學習，不需要手工設計的感知或規劃模組。本頁說明一篇論文；上層主題是[自動駕駛與運輸](../index.md)。

## 問題

自動駕駛系統通常由感知、規劃與控制等模組分別手工設計。問題在於：能否只用人類駕駛作為監督，讓單一網路學會從原始相機像素到轉向的整個映射？

## 核心想法

卷積網路接收一支前方相機的影像，輸出方向盤指令。因為它以人類駕駛的錄影訓練，場景與轉向之間的對應是學出來的，而不是寫死的。作者主張，把所有處理步驟一起最佳化，應該優於分別處理車道偵測、路徑規劃與控制的管線。

## 程序

1. 記錄三支前方相機的影像，以及人類駕駛對應的轉向指令。
2. 以偏移及旋轉影像與修正後的回復標籤進行資料增強，訓練卷積網路從每張影像預測轉向指令。
3. 在車上執行訓練好的網路，依即時相機畫面決定轉向。

## 動畫解讀: 偏移影像與修正後的轉向標籤

<div tabindex="0" role="region" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto">
<img data-source-asset-urls src="../../../assets/concept-animations/steering-recovery-label-still.svg" data-motion-src="../../../assets/concept-animations/steering-recovery-label-motion.svg" data-still-src="../../../assets/concept-animations/steering-recovery-label-still.svg" alt="置中的原始道路影像對應直行標籤；右偏視角中車道相對相機中心往左偏移，修正後的標籤改為向左轉向。" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 靜態預覽](../../../assets/concept-animations/steering-recovery-label-still.svg) · 在 MkDocs 網站使用可透過鍵盤操作的播放／暫停控制；手機可在圖內水平捲動。原創教學動畫（CC BY-SA 4.0）。

Bojarski 等人在資料蒐集時使用三支相機，並以近似的視點轉換產生偏離中心與旋轉後的影像進行資料增強。關鍵在於轉向標籤也必須調整，以引導車輛回到目標位置與方向（[原始論文](https://arxiv.org/abs/1604.07316)第 2 與 5.2 節）。動畫固定橘色相機中心標記，示意相機右偏時車道相對往左移，再揭露向左修正的目標，而非沿用原本的直行標籤。道路移動代表視角變化，不是車輛行駛軌跡或論文的投影轉換實作。原系統以轉彎半徑的倒數表示轉向，圖中的箭頭不代表實際曲率、控制器增益或模型實測輸出。部署時，訓練好的網路使用單一中央相機。回復資料增強不保證行車安全。

## 結果

論文報告，系統能在有或沒有車道線的一般道路、高速公路、停車場與未鋪裝道路上行駛，並以每秒 30 幀在車上的電腦運作。我們查核的論文摘要沒有給出安全性或錯誤率，這些需要查閱全文。

## 限制

- 網路只被訓練去模仿人類駕駛的轉向，因此也可能複製他們的錯誤。
- 論文沒有說明網路為何選擇某個轉向指令，因此難以檢驗。
- 網路只接收單一相機視角。路線指令、試錯學習與模擬測試，由參考文獻中的後續研究處理。

## 連結

- 同樣的端到端思路也應用於機器人操作，見[用於抓取的手眼協調學習](../../robotics/hand-eye-grasping/index.md)。
- 從人類示範模仿，見[模仿學習](../../../theory/paradigms/imitation/index.md)。

## 參考文獻

### 開創性論文

- Bojarski, M. et al. (2016). End to End Learning for Self-Driving Cars. arXiv. https://arxiv.org/abs/1604.07316 — 卷積網路把一支前方相機的像素映射為轉向指令，以人類駕駛資料訓練。
- Codevilla, F. et al. (2018). End-to-end Driving via Conditional Imitation Learning. arXiv. https://arxiv.org/abs/1710.02410 — 以高層指令（例如路口要轉向哪一邊）條件化模仿學習的駕駛策略。
- Kendall, A. et al. (2018). Learning to Drive in a Day. arXiv. https://arxiv.org/abs/1807.00412 — 以深度強化學習做車道跟隨，在真實車輛上從單一相機、數個訓練回合內學會。
- Bansal, M., Krizhevsky, A. & Ogale, A. (2018). ChauffeurNet: Learning to Drive by Imitating the Best and Synthesizing the Worst. arXiv. https://arxiv.org/abs/1812.03079 — 以合成的擾動與對不良事件的懲罰強化模仿學習，使駕駛更穩健。

### 文章與文件

- Dosovitskiy, A. et al. (2017). CARLA: An Open Urban Driving Simulator. arXiv. https://arxiv.org/abs/1711.03938 — 開源的城市模擬器，提供城市佈局、車輛與可設定的感測器，用於訓練與測試駕駛系統。
