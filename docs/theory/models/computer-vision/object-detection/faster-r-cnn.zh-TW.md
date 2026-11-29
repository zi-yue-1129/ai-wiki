---
translation_reviewed: 2026-11-29
---

# Faster R-CNN

Faster R-CNN 是一個兩階段的物件偵測器，它用一個與偵測器一起訓練的小型網路自行產生區域提議。區域提議網路（RPN）與偵測器共用卷積特徵，訓練方式可以是交替訓練，也可以是近似的聯合訓練（Ren et al., 2015）。[^faster]

本頁是[物件偵測](index.md)的一部分。

## 概述

R-CNN 系列偵測器（R-CNN，以及隨後的 Fast R-CNN）先以人工設計的提議方法找出候選區域，再用網路對每個區域分類。Fast R-CNN（Girshick, 2015）對每張影像只計算一次卷積特徵，並為每個提議從特徵圖中池化出對應區域，因此訓練與測試都快得多。不過提議步驟仍在網路之外執行，無法與偵測器一起訓練，因此仍是瓶頸。

Faster R-CNN 以**區域提議網路（Region Proposal Network, RPN）**取代外部步驟。RPN 讀取與偵測器相同的卷積特徵圖。

## 關鍵概念

- **錨框（anchor）**：在特徵圖的每個位置放置、尺度與長寬比固定的參考框。網路預測如何平移與縮放每個錨框。
- **目標性（objectness）**：一個錨框含有物件而非背景的分數。
- **提議（proposal）**：RPN 建議、可能含有物件並交給偵測器的框。
- **共享特徵（shared features）**：RPN 與偵測器共用的卷積層，因此產生提議的額外成本很低，主要成本只是偵測器的主幹網路。

## 運作方式

RPN 以一個 3×3 的小視窗在共享特徵圖上滑動。在每個位置，兩個並列的 1×1 卷積分別預測 **k = 9** 個錨框的目標性分數與框的偏移量。這 9 個錨框結合三種尺度（框面積為 128²、256² 與 512² 像素）與三種長寬比（1:1、1:2 與 2:1）。經過非極大值抑制後，RPN 保留分數最高的提議，Fast R-CNN 的偵測頭再對每個提議分類並修正其框。[^faster]

訓練是困難的部分，因為兩個網路必須在共享層上達成一致。論文採用交替訓練：先訓練 RPN，接著用其提議訓練偵測器，然後在固定共享卷積層的情況下，分別再訓練各個網路。論文也描述了一種同時訓練兩者的近似聯合方案，並報告它相較交替訓練可減少約 25% 至 50% 的訓練時間；代價是忽略了對提議座標的梯度。[^faster]

## 關鍵方法

本頁是[物件偵測](index.md)概覽中一項關鍵方法的細節。與它最接近的方法有：

- **Fast R-CNN**：相同的偵測頭，但提議來自外部的提議方法。
- **YOLO**：單階段設計，完全不產生提議（[YOLO](yolo.md)）。
- **DETR**：以集合預測為基礎，沒有提議階段（[DETR](detr.md)）。

## 結果

論文報告 PASCAL VOC 的 mAP，骨幹網路為 VGG-16。在 VOC 2007 與 2012 的 trainval 上訓練後，Faster R-CNN 在 VOC 2007 測試集上達到 **73.2%** mAP。VOC 2012 測試集上的 **70.4%** 使用不同的訓練資料：VOC 2007 的 trainval **與 test**，加上 VOC 2012 的 trainval。若把 COCO 加入訓練資料，VOC 2007 測試集的 mAP 提升到 **78.8%**。論文的計時表顯示，每張影像約 **198 ms**（K40 GPU），其中 RPN 約佔 10 ms，因為它與偵測器共享卷積特徵。論文給出 VGG-16 系統的速率為 5 fps（包含所有步驟），較小的 ZF 骨幹網路則為 17 fps。這些都是論文在特定硬體上的計時，不能直接與其他 GPU 上的結果比較。[^faster]

## 限制

論文本身列出了幾項限制：[^faster]

- 透過提議座標的精確聯合訓練不在論文範圍內；論文指出，其他工作以 RoI warping 處理。它的近似方案忽略了這些梯度。
- 測試只使用單一影像尺度。作者指出，多尺度測試可能提升準確度，但速度代價較高。
- 16 像素的總步幅相當粗，作者認為較小的步幅會有幫助。
- 錨框設定並非針對特定資料集調校。

後續工作處理了其中一部分問題。特徵金字塔在此設計之上建立多尺度特徵（Lin et al., 2016）；集合預測偵測器則完全移除提議與後處理步驟（[DETR](detr.md)）。

## 連結

Faster R-CNN 是[物件偵測](index.md)概覽中標準的兩階段基準。它的共享卷積特徵來自[卷積網路](../../cnn/index.md)頁面所述的網路。它所提出的區域以[交集聯集比](../../../evaluation/metrics/segmentation/iou.md)所述的重疊量度評分。

## 應用

- **實例分割。** Mask R-CNN（He et al., 2017）在 Faster R-CNN 的框分支旁加入一個遮罩預測分支，並保持相同的兩階段設計。它的摘要將此方法描述為對 Faster R-CNN 的延伸，且只增加少量負擔。
- **固定幀率預算下的偵測。** Faster R-CNN 論文報告，其 VGG-16 系統在 GPU 上包含所有步驟的速率為 5 fps，ZF 骨幹網路為 17 fps。這些是論文自己的硬體數字。

## 開放問題

- **人工設計的組件。** 錨框形狀與非極大值抑制仍然編碼了關於任務的先驗知識。[DETR](detr.md) 等集合預測偵測器同時移除了兩者；DETR 論文將其描述為簡化了偵測流程（Carion et al., 2020）。
- **聯合訓練。** 近似的聯合方案忽略了對提議座標的梯度，論文也將透過提議座標的精確訓練排除在範圍之外（Ren et al., 2015）。
- **步幅與尺度。** 論文指出其 16 像素的總步幅相當粗，並認為較小的步幅會有幫助。特徵金字塔以在此設計之上建立多尺度特徵來處理尺度問題（Lin et al., 2016）。

## 參考文獻

### 開創性論文

[^faster]: Ren, S., He, K., Girshick, R. & Sun, J. (2015). *Faster R-CNN: Towards Real-Time Object Detection with Region Proposal Networks*. arXiv. https://arxiv.org/abs/1506.01497 — 提出區域提議網路、其錨框設計，以及上文所述的共享特徵訓練方案。

- Girshick, R. (2015). *Fast R-CNN*. arXiv. https://arxiv.org/abs/1504.08083 — Faster R-CNN 沿用的偵測頭。摘要報告，相對於 R-CNN，以 VGG16 訓練快 9 倍、測試快 213 倍。
- Girshick, R., Donahue, J., Darrell, T. & Malik, J. (2013). *Rich feature hierarchies for accurate object detection and semantic segmentation*. arXiv. https://arxiv.org/abs/1311.2524 — R-CNN 管線，兩階段路線由此出發，使用外部的提議方法。
- Lin, T.-Y., Dollár, P., Girshick, R., He, K., Hariharan, B. & Belongie, S. (2016). *Feature Pyramid Networks for Object Detection*. arXiv. https://arxiv.org/abs/1612.03144 — 在 Faster R-CNN 系統上建立多尺度特徵圖，並報告當時單一模型在 COCO 上的最佳結果。
- He, K., Gkioxari, G., Dollár, P. & Girshick, R. (2017). *Mask R-CNN*. arXiv. https://arxiv.org/abs/1703.06870 — 以平行的遮罩分支延伸 Faster R-CNN，用於實例分割，並保持相同的兩階段設計。
- Carion, N., Massa, F., Synnaeve, G., Usunier, N., Kirillov, A. & Zagoruyko, S. (2020). *End-to-End Object Detection with Transformers*. arXiv. https://arxiv.org/abs/2005.12872 — DETR 集合預測偵測器，移除了錨框與非極大值抑制。

### 調查與基準資料集

- Lin, T.-Y., Maire, M., Belongie, S., Bourdev, L., Girshick, R., Hays, J., Perona, P., Ramanan, D., Zitnick, C. L. & Dollár, P. (2014). *Microsoft COCO: Common Objects in Context*. arXiv. https://arxiv.org/abs/1405.0312 — COCO 資料集，論文中用於 VOC 遷移結果的額外訓練資料。
