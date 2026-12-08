---
translation_reviewed: 2026-10-28
tags:
  - auditory cortex
  - spectrotemporal receptive field
  - computational neuroscience
aliases:
  - Multiresolution spectrotemporal model
  - 多解析度頻譜時間模型
---

# 多解析度頻譜時間模型（Chi 等人，2005）

一個關於中樞聽覺處理的計算模型，它以多種解析度同時表示聲音的頻譜與時間結構。

本頁是[聽覺系統](../index.md)中的一個方法。它是[任務最佳化網路（Kell 等人，2018）](../kell-2018/index.md)所訓練網路的人工設計對應版本。

## 概述

聲音會隨頻率與時間改變，聽覺系統兩者都需要。頻譜圖顯示頻率隨時間的變化，但它不能直接呈現皮質所關心的模式，例如聲音響度變化得多快，或其頻譜結構有多精細。Chi、Ru 與 Shamma（2005）提出一個模型，把這兩類結構放在同一個表示中。

## 問題

問題在於：一個單一、有原則的表示，能否同時捕捉複雜聲音（例如語音與音樂）的頻譜與時間面向，並同時貼近早期與中樞聽覺系統的已知特性。此模型的簡化版本先前已用來評估語音可懂度與單耳相位敏感度。2005 年的論文給出了更完整的數學表述，並說明訊號如何通過每個階段。

## 核心想法

此模型有兩個部分。類似耳蝸的前端產生聲音的頻譜圖。中樞階段再以兩種屬性調諧的濾波器來分析該頻譜圖：**頻譜尺度**，即模式在頻率上的精細程度（以每八度週期數計）；以及**時間速率**，即模式隨時間變化的快慢（以赫茲計）。兩者合起來，構成聲音頻譜與時間特徵的統一多解析度表示。作者也展示如何從此表示重建聲音，以測試特徵保留了多少訊號。

## 運作方式

1. **周邊分析。** 讓聲音通過 128 個重疊的恆定 Q 帶通濾波器，中心頻率以每八度 24 個、橫跨 5.3 個八度排列。再經過側向抑制的微分、半波整流，以及時間常數為 8 毫秒的積分，得到聽覺頻譜圖。
2. **中樞分析。** 把頻譜圖與一組頻譜時間濾波器做卷積。論文給出的範例中，速率範圍為 1 到 300 赫茲，尺度範圍為每八度 0.25 到 8 個週期。重建實驗使用的速率上限為 32 赫茲，尺度上限為每八度 8 個週期。
3. **表示。** 皮質輸出是四維的，維度為時間、頻率、尺度與速率。為了顯示，會先對時間積分，得到三維形式。
4. **重建。** 把表示反轉，從聽覺頻譜圖與皮質表示重新合成聲音。將結果與原始聲音，以及聽者的表現相比較。

論文中的濾波器頻寬與 Dau 模型相近，但兩者組合來自不同頻道之時間調變的方式不同：Dau 模型是可分離的，本模型則不可分離。

### 辨識時間速率與頻譜尺度

<div class="concept-motion-scroll" role="region" tabindex="0" aria-label="垂直游標掃過相同時間內的一個與三個調變週期；水平游標沿相同對數頻率範圍掃過一個與三個頻譜週期。" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img data-source-asset-urls="true" src="../../../assets/concept-animations/auditory-rate-scale-still.svg" data-motion-src="../../../assets/concept-animations/auditory-rate-scale-motion.svg" data-still-src="../../../assets/concept-animations/auditory-rate-scale-still.svg" alt="垂直游標掃過相同時間內的一個與三個調變週期；水平游標沿相同對數頻率範圍掃過一個與三個頻譜週期。" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block">
</div>
</div>

*AI Wiki 原創教學動畫，CC BY-SA 4.0。* 較深的藍色表示較強的示意頻譜圖強度。左側垂直游標掃過相同時間區間，對比與頻率無關的一個和三個強度週期；右側水平游標沿相同對數頻率範圍移動，對比與時間無關的一個和三個週期。若時間區間為 T 秒，頻率跨度為 F 個八度，對應時間速率為 1/T 與 3/T Hz，頻譜尺度為每八度 1/F 與 3/F 個週期。圖樣是人工建立的分段線性週期強度漸層，並非聲波、實測耳蝸頻譜圖、計算所得的濾波器輸出，也不是 Chi 等人（2005）的數值重現。實際頻譜時間濾波器可以同時結合兩個向度與調變方向。游標返回僅用於重設展示。

在 MkDocs 使用播放／暫停（聚焦按鈕後按 Enter 或 Space）；偏好減少動態效果時可看靜態圖。窄螢幕可聚焦圖區並水平捲動。GitHub 可閱讀[靜態回退圖](../../../assets/concept-animations/auditory-rate-scale-still.svg)。

## 結果

論文的證據著重於表示本身，以重建與可懂度測試衡量。

- 重新合成的語音達到約 4.0 的知覺品質分數（PESQ），屬於「電話品質」等級。
- 濾除約 4 赫茲附近的時間調變後，可懂度變得勉強。
- 當尺度濾波器寬達每八度 0.5 到 1 個週期時，可懂度仍然保持。失去尖銳的頻譜特徵會使可懂度逐漸下降，大約在濾波器寬度超過臨界頻寬（約每八度 3 個週期）時開始。
- 僅由振幅重建的聲音被描述為完全可懂，但作者也報告了失真，並指出重建聲音的品質並不很好。
- 模型的可懂度指標與聽者的分數在某些地方彼此有偏差。

## 限制

- **固定設計。** 濾波器是人工設計的，而非從資料中學得，因此模型無法適應它所聽到之聲音的統計特性。
- **並非生物物理模型。** 作者表明「我們所描述的模型在精神上並非生物物理的」。它是各階段的計算實現，而不是對其中神經元的描述。
- **解釋力低於訓練模型。** 在隨後的研究中，頻譜時間濾波器模型所解釋的聽覺皮質 fMRI 變異量，少於訓練網路（中位數為 55.1% 對 69.9%）。因此，人工設計的特徵可能遺漏了學習所能捕捉的某些反應結構（[Kell 等人，2018](../kell-2018/index.md)）。
- **重建並不完美。** 重新合成聲音中的失真，代表此表示會丟棄或改變一些資訊。

## 相關主題

- **耳蝸前端**：模型從類似耳蝸所產生的頻譜圖開始。參見[聽覺系統](../index.md)。
- **訓練式替代方案**：同樣的問題，即什麼特徵最能描述聽覺皮質，在[任務最佳化網路](../kell-2018/index.md)中由學得的特徵回答。
- **感受野**：對頻率與時間中特定模式的調諧，與[視覺皮質的感受野](../../neuroscience/receptive-fields-hubel-wiesel/index.md)的概念相呼應。
- **稀疏編碼**：自然訊號的高效、選擇性表示，在[稀疏編碼](../../computational-neuroscience/sparse-coding/index.md)中有所討論。

## 應用

- **模型比較**：Kell 等人（2018）以此類頻譜濾波器模型作為常用基線，來比較訓練網路與皮質 fMRI 反應。

## 開放問題

- **皮質使用哪些解析度？** 要與皮質調諧相符，所需的頻譜尺度與時間速率集合仍在研究中。
- **學得或固定？** 學得的前端是否比人工設計的前端更能貼合皮質，如 Kell 等人（2018）所示，尚無定論。
- **噪音中的語音。** 此表示能否分離重疊的說話者，而不只是描述單一聲音，仍是開放問題。

## 參考文獻

### 開創性論文

- Chi, T., Ru, P. & Shamma, S. A. (2005). Multiresolution spectrotemporal analysis of complex sounds. *Journal of the Acoustical Society of America*, 118(2), 887–906. https://doi.org/10.1121/1.1945807 — 原始論文，提出頻譜與時間特徵的統一多解析度表示，並包含重建與可懂度測試。
- Kell, A. J. E., Yamins, D. L. K., Shook, E. N., Norman-Haignere, S. V. & McDermott, J. H. (2018). A task-optimized neural network replicates human auditory behavior, predicts brain responses, and reveals a cortical processing hierarchy. *Neuron*, 98(3), 630–644. https://doi.org/10.1016/j.neuron.2018.03.044 — 在聽覺皮質 fMRI 上比較訓練網路與頻譜濾波器模型。
- Theunissen, F. E., Sen, K. & Doupe, A. J. (2000). Spectral-Temporal Receptive Fields of Nonlinear Auditory Neurons Obtained Using Natural Sounds. *The Journal of Neuroscience*, 20(6), 2315–2331. https://doi.org/10.1523/JNEUROSCI.20-06-02315.2000 — 介紹從自然聲音估計的頻譜時間感受野，是頻譜時間模型所建立的感受野框架。

### 綜述與教科書

- Robles, L. & Ruggero, M. A. (2001). Mechanics of the Mammalian Cochlea. *Physiological Reviews*, 81(3), 1305–1352. https://doi.org/10.1152/physrev.2001.81.3.1305 — 耳蝸力學的綜述，是頻譜圖階段所依據的前端。
- Rauschecker, J. P. & Scott, S. K. (2009). Maps and streams in the auditory cortex: nonhuman primates illuminate human speech processing. *Nature Neuroscience*, 12(6), 718–724. https://doi.org/10.1038/nn.2331 — 聽覺皮質中的地圖與串流的綜述，參考非人靈長類研究及其與人類語音處理的關係。
