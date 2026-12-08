---
translation_reviewed: 2026-10-28
related:
- brain-mind/neuroscience
- brain-mind/language-in-brain
tags:
- neuroscience
- methods
aliases:
  - Ogawa 1990
  - BOLD 功能性磁振造影
  - 血氧水平依賴對比
---

# BOLD 功能性磁振造影（Ogawa 等人，1990）

Ogawa 等人（1990）顯示，磁共振對比取決於血氧含量。去氧血紅素會改變局部的磁訊號，因此影像可以反映某個區域血液的氧合狀態。由於活躍的神經元會取用局部的血液供應，這些變化會追蹤神經活動，這就是功能性磁振造影所用的血氧水平依賴（BOLD）訊號的基礎。

本頁是[神經影像與記錄方法](../index.md)的子頁。上層頁面提供概述，本頁說明方法與證據。

## 問題

在這項工作之前，磁共振能成像大腦的結構，卻無法成像其活動。研究者需要一種非侵入式、會隨神經活動變化的訊號，而且能在活體的人身上測量，不需注射任何造影劑。

## 方法

這篇論文以磁共振成像，在受控的動物條件下測量對比如何隨血氧含量改變。它顯示訊號取決於血液的含氧量，這為成像局部活動變化提供了途徑。

在後來的功能性磁振造影中，這個方法的步驟如下：

1. 當人執行任務或接受刺激時，重複取得大腦的磁振影像。
2. 測量每個體素隨時間變化的 BOLD 對比。
3. 把訊號建模為對任務的延遲且平滑的反應，因為血液反應比神經活動晚數秒。
4. 比較不同條件下的反應，找出隨任務改變的區域。

第 3 步是詮釋的關鍵。血液反應的延遲與形狀，使這個訊號成為神經活動間接而緩慢的測量。

### 視覺直覺：血流動力學反應的疊加

<div class="concept-motion-scroll" role="region" tabindex="0" aria-label="水平捲動教學圖" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img data-source-asset-urls="true" src="../../../assets/concept-animations/bold-hrf-superposition-still.svg" data-motion-src="../../../assets/concept-animations/bold-hrf-superposition-motion.svg" data-still-src="../../../assets/concept-animations/bold-hrf-superposition-still.svg" alt="時間 1 與 3 的兩次短暫事件產生時間平移後的重疊反應曲線；時間游標逐步揭露總和，在時間 5 達到 1.50。" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。* 在線性時不變系統的近似下，預測反應為神經輸入與血流動力學反應核的卷積（Boynton 等人，1996）。此處兩個單位事件分別出現在時間 1 與 3，示意反應核在整數延遲 0 至 6 的取值為 (0, 0.25, 0.75, 1, 0.75, 0.25, 0)，取樣點之間以直線插值，範圍之外為零。在時間 5，兩個平移後的反應核各貢獻 0.75，總和為 1.50。因此兩個不同輸入事件可能形成單一寬廣的反應峰值。振幅及時間單位均為示意，不是 BOLD 實測訊號或標準生理 HRF；此例省略雜訊、後續負向反應、取樣與可能的非線性血管效應。

在 MkDocs 使用播放／暫停控制（Enter 或空白鍵）；將焦點移至圖示區域後可用方向鍵捲動，窄螢幕也可水平滑動。[GitHub 靜態預覽](../../../assets/concept-animations/bold-hrf-superposition-still.svg) 不需播放動畫即可查看完整算例。

### 時間取樣與血流動力學平滑的差異

<div class="concept-motion-scroll" role="region" tabindex="0" aria-label="水平捲動教學圖" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img data-source-asset-urls="true" src="../../../assets/concept-animations/bold-temporal-sampling-still.svg" data-motion-src="../../../assets/concept-animations/bold-temporal-sampling-motion.svg" data-still-src="../../../assets/concept-animations/bold-temporal-sampling-still.svg" alt="相同反應曲線在時間 3 達到振幅 1.0；移動游標依序揭露各整數時間的密集取樣，以及時間 0、2、4、6 的稀疏取樣，其最大值為 0.6。" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。* Boynton 等人（1996）檢驗的線性轉換近似描述血流動力學反應的形成；對該反應取樣則是另一項操作。兩圖使用完全相同的分段線性示意曲線，時間 0 至 6 的值依序為 (0, 0.2, 0.6, 1, 0.6, 0.2, 0)。密集取樣涵蓋時間 3，樣本最大值為 1；時間 0、2、4、6 的稀疏取樣，樣本最大值為 0.6。橘色游標逐步揭露各取樣點。改變取樣間隔可能改變觀測到的最大值，而底層反應保持不變。此例假設無雜訊的瞬時取樣與固定取樣相位，不是 BOLD 實測資料、生理 HRF 或完整磁振造影擷取模型。僅提高擷取速率並不能逆轉血流動力學的平滑效應。

在 MkDocs 使用播放／暫停控制（Enter 或空白鍵）；減少動態效果偏好會保留靜態圖。將焦點移至圖示區域後可用方向鍵捲動，窄螢幕也可水平滑動。[GitHub 靜態預覽](../../../assets/concept-animations/bold-temporal-sampling-still.svg) 不需播放動畫即可查看完整算例。

## 結果

1990 年的論文報告，磁共振對比隨血氧含量而改變，該效應在受控條件下於影像中呈現。在本頁所用的摘要中，這些結果是定性的。引用具體數字前，請查閱全文。

## 限制

- BOLD 訊號是間接的。它反映血氧的變化，而血氧取決於代謝、血流與血管反應，並非僅由脈衝決定。
- 這個反應很慢，延遲達數秒，因此快速的神經事件會被模糊。
- 人與人之間、區域之間的血管差異，可能在神經活動未改變時就改變訊號。

## 與其他主題的關聯

- **與神經元的耦合**：BOLD 訊號追蹤脈衝還是突觸活動，見 [Logothetis 等人（2001）](../fmri-electrophysiology/index.md)。
- **語言**：功能性磁振造影在個人層級定位語言區，見 [Fedorenko 等人（2010）](https://doi.org/10.1152/jn.00032.2010)，使用它的語言研究見[大腦中的語言](../../language-in-brain/index.md)。
- **神經科學背景**：訊號背後的血液供應與神經細胞，摘要於[神經科學基礎](../../neuroscience/index.md)。

## 開放問題

- **BOLD 訊號與神經脈衝的關係有多強？** 耦合取決於區域與任務，這種關係仍在持續測繪中。
- **以血液為基礎的訊號能否達到更精細的時間解析？** 血流動力學反應的延遲限制了功能性磁振造影，較快的成像方法仍在研究中。

## 參考文獻

### 開創性論文

- Ogawa, S., Lee, T.-M., Kay, A. R. & Tank, D. W.（1990）。Brain magnetic resonance imaging with contrast dependent on blood oxygenation. *Proceedings of the National Academy of Sciences*。https://doi.org/10.1073/pnas.87.24.9868 — 顯示磁共振對比取決於血氧含量，是 BOLD 功能性磁振造影的基礎。
- Logothetis, N. K., Pauls, J., Augath, M., Trinath, T. & Oeltermann, A.（2001）。Neurophysiological investigation of the basis of the fMRI signal. *Nature*。https://doi.org/10.1038/35084005 — 把 BOLD 訊號與電活動及脈衝相關聯。
- Fedorenko, E., Hsieh, P.-J., Nieto-Castañón, A., Whitfield-Gabrieli, S. & Kanwisher, N.（2010）。New method for fMRI investigations of language: defining ROIs functionally in individual subjects. *Journal of Neurophysiology*。https://doi.org/10.1152/jn.00032.2010 — 使用 BOLD 訊號的個人層級功能性磁振造影定位方法。

- Boynton, G. M., Engel, S. A., Glover, G. H. & Heeger, D. J.（1996）。Linear systems analysis of functional magnetic resonance imaging in human V1. *Journal of Neuroscience*, 16(13), 4207–4221. https://doi.org/10.1523/JNEUROSCI.16-13-04207.1996 — 在人類 V1 檢驗線性轉換近似，並由功能性磁振造影資料估計時間脈衝反應。

### 文章與原始研究

- Schrimpf, M., Blank, I. A., Tuckute, G., Kauf, C., Hosseini, E. A., Kanwisher, N., Tenenbaum, J. B. & Fedorenko, E.（2021）。The neural architecture of language: Integrative modeling converges on predictive processing. *PNAS*。https://doi.org/10.1073/pnas.2105646118 — 把句子反應的功能性磁振造影資料，作為兩個神經資料集之一。
- Goldstein, A., Zada, Z., Buchnik, E., Schain, M., Price, A., 等人（2022）。Shared computational principles for language processing in humans and deep language models. *Nature Neuroscience*。https://doi.org/10.1038/s41593-022-01026-4 — 比較較快的電方法皮質腦電圖，與較慢的血液基礎訊號。
