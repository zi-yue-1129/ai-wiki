# 農業與食品

## 概況

| 領域 | 例子 |
|---|---|
| 作物監測 | 以衛星與無人機影像判斷作物種類與健康狀況（NDVI 及學習式指標）、產量預測 |
| 精準施作 | 「看到就噴」的除草系統，把除草劑精準噴在個別雜草上（例如 John Deere See & Spray）、變量施肥 |
| 病蟲害診斷 | 用於植物病害的手機影像分類器（PlantVillage）；病蟲害爆發預測 |
| 機器人 | 草莓與蘋果採收機器人、雷射除草、自動駕駛拖拉機 |
| 畜牧 | 以電腦視覺監測動物健康與行為、跛行偵測、精準餵養 |
| 育種與基因組學 | 基因組選拔、以影像進行表型分析、基因編輯標靶發現 |
| 灌溉與水資源 | 土壤濕度模型、蒸發散估算 |
| 供應鏈與食品 | 需求預測、食品安全檢測、減少浪費、替代蛋白質 |
| 諮詢服務 | 以當地語言提供給小農的 LLM 諮詢服務（例如 Farmer.CHAT、Digital Green） |

## 從光譜量測到空間標籤

### NDVI：配對同一像素的波段

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="可水平捲動的教學圖" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/agriculture-ndvi-band-pair-still.svg" width="640" data-motion-src="../../assets/concept-animations/agriculture-ndvi-band-pair-motion.svg" data-still-src="../../assets/concept-animations/agriculture-ndvi-band-pair-still.svg" alt="三個對齊的像素 A、B、C，其紅光與近紅外光反射率依序為 0.2 與 0.6、0.4 與 0.4、0.3 與 0.1，對應的 NDVI 分別為 +0.50、0.00、−0.50。">
</div>

*原創教學動畫，CC BY-SA 4.0。* Chiu 等人（2020）說明農業影像標註如何運用紅光、近紅外光（NIR）波段及常態化差值植生指數（NDVI）。對每個已對齊的空間位置，將近紅外光反射率減去紅光反射率，再除以兩者總和，前提是總和不為零。移動標記選取同一像素的兩個波段，再揭露計算出的指數。三組合成數值的結果為 +0.50、0.00 與 −0.50。NDVI 是人工定義的光譜特徵，不是學習式分類器輸出的機率，也不是作物健康程度的直接量測；圖中的數值不是感測器實測值或診斷門檻。實際影像須進行適當的輻射前處理與空間對齊。

在 MkDocs 網站上使用 **播放／暫停** 檢視運算過程；窄螢幕可水平捲動。GitHub 提供[靜態 SVG 預覽](../../assets/concept-animations/agriculture-ndvi-band-pair-still.svg)。

### Agriculture-Vision：重疊的農地樣態標籤

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="可水平捲動的教學圖" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/agriculture-overlapping-pattern-masks-still.svg" width="640" data-motion-src="../../assets/concept-animations/agriculture-overlapping-pattern-masks-motion.svg" data-still-src="../../assets/concept-animations/agriculture-overlapping-pattern-masks-still.svg" alt="兩個獨立的 3×3 二元遮罩分別標記雲影及積水，框選的中央像素在兩個遮罩中均為 1。合併顯示以對角分色的格子及標籤向量 [1, 1] 呈現。">
</div>

*原創教學動畫，CC BY-SA 4.0。* [Agriculture-Vision 競賽資料集](https://www.agriculture-vision.com/agriculture-vision-2020/dataset) 是原始資料集的子集；由於各類農地樣態可能重疊，六類標註以獨立的二元遮罩儲存。本例使用雲影與積水兩個合成遮罩。依序加入各遮罩時，框選的同一空間位置仍保有兩個正標籤，以向量 [1, 1] 表示，而非互斥類別或數值為 2 的純量類別 ID。對角分色只代表同一像素的兩個標籤，不代表兩個空間子像素。多標籤分割可用獨立輸出表示兩種標註；本圖未指定特定網路、損失函數或競賽評估指標。實際資料還須考量田區邊界及有效像素遮罩。本例為合成標籤，並非實際航拍觀測或模型預測結果。

在 MkDocs 網站上使用 **播放／暫停** 檢視運算過程；窄螢幕可水平捲動。GitHub 提供[靜態 SVG 預覽](../../assets/concept-animations/agriculture-overlapping-pattern-masks-still.svg)。

## 挑戰

- **變異性大**：天氣、土壤、作物品種與光線因田區而異——分布偏移是常態
- **標註資料稀缺**，對小農與熱帶農業系統尤其明顯
- 農村地區的**連線與成本**限制 → 需要邊緣模型
- **季節性**：每個地點每年只能做一次實驗
- 農民、設備製造商與平台之間的**資料所有權**

## 與氣候的連結

農業既容易受到氣候變遷的衝擊，也是主要的排放來源。AI 可支援乾旱早期預警、氣候韌性作物育種、甲烷監測與碳農法的查證（見[氣候與能源](../climate-energy/index.md)）。

## 關鍵方法

下列三種方法與本頁最相關。每一項都連結到解釋該方法的頁面。

- [ResNet](../../theory/models/cnn/backbones-and-scaling/resnet/index.md)：殘差 CNN，可從葉片與田間影像分類作物病害與雜草，如 PlantVillage 相關研究（He et al., 2016；Mohanty et al., 2016）。
- [主動學習](../../theory/paradigms/active/index.md)：標註稀少時，決定先標註哪些田間影像。
- [InstructGPT 與 RLHF](../../theory/models/llm/instructgpt-rlhf/index.md)：對話式助手背後的訓練方法，例如給農民的諮詢工具（Ouyang et al., 2022）。

## 參考文獻

### 開創性論文

- He, K. et al. (2016). Deep Residual Learning for Image Recognition. CVPR. https://doi.org/10.1109/CVPR.2016.90 — 殘差連接，使非常深的 CNN 能夠訓練。
- Ouyang, L. et al. (2022). Training language models to follow instructions with human feedback. NeurIPS. https://arxiv.org/abs/2203.02155 — InstructGPT，以人類偏好回饋進行指令微調。
- Hughes, Salathé (2015). An open access repository of images on plant health to enable the development of mobile disease diagnostics. arXiv. https://arxiv.org/abs/1511.08060 — PlantVillage 植物健康影像資料庫，是許多手機病害分類器的基礎。
- Mohanty, Hughes & Salathé (2016). Using Deep Learning for Image-Based Plant Disease Detection. *Frontiers in Plant Science*. https://doi.org/10.3389/fpls.2016.01419 — 在 PlantVillage 葉片影像上訓練 CNN，以分類作物病害。
- Chiu et al. (2020). Agriculture-Vision: A Large Aerial Image Database for Agricultural Pattern Analysis. CVPR. https://doi.org/10.1109/cvpr42600.2020.00290 — 用於農業圖樣分析的標註航拍影像資料集。

### 綜述與教科書

- Kamilaris & Prenafeta-Boldú (2018). Deep learning in agriculture: A survey. *Computers and Electronics in Agriculture*. https://doi.org/10.1016/j.compag.2018.02.016 — 綜述深度學習在作物與畜牧任務上的應用。
