# 天氣預報與地球觀測

天氣預報是機器學習在科學中最明確的成功案例之一。在許多中期預報指標上，學習式模型已經追平或超越以物理為基礎的預報，而所需運算只是一小部分。地球觀測則把類似的模型應用於衛星與其他遙測資料，用來製作土地、災害與經濟活動的地圖。

## 概況

| 領域 | 方法 | 說明 |
|---|---|---|
| 中期全球預報 | GraphCast（圖神經網路）；Pangu-Weather（帶有地球特定先驗的三維 Transformer）；FourCastNet（自適應傅立葉神經算子） | 在 GPU 上只需數秒到數分鐘；數值模式仍是物理基準 |
| 地球系統基礎模型 | Aurora（Bodnar et al., 2025） | 在多樣的地球資料上預訓練，再適應多項預報任務 |
| 評估 | WeatherBench 2（Rasp et al., 2023） | 為學習式模型與數值模式提供共同的評分方式 |
| 衛星與遙測 | 影像的卷積與 Transformer 分割 | 土地覆蓋、洪水與火災製圖 |
| 由影像進行社經製圖 | 將影像特徵轉移，用以預測資產財富 | Jean et al.（2016） |
| 與氣候相關的機器學習 | 涵蓋預報與監測應用的綜述 | Rolnick et al.（2022） |

## 運作方式

數值天氣預報在網格上求解大氣物理方程，並以目前狀態的估計為起點。學習式模型通常以數十年的再分析資料訓練。再分析資料是把觀測與數值模式結合起來，對過去天氣的重建。給定目前的狀態，模型預測數小時後的狀態，並以自我迴歸的方式逐步推進，得到數天後的預報。

### 學習式預報的自我迴歸推進

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="可水平捲動的教學動畫" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/graphcast-rolling-state-still.svg" width="640" data-motion-src="../../assets/concept-animations/graphcast-rolling-state-motion.svg" data-still-src="../../assets/concept-animations/graphcast-rolling-state-still.svg" alt="三個六小時步驟依序將相鄰兩個天氣狀態送入同一模型，預測的正六小時及正十二小時狀態會成為後續步驟的輸入。">
</div>

*原創教學動畫，CC BY-SA 4.0。* GraphCast（[Lam et al., 2023](https://doi.org/10.1126/science.adi2336)）將間隔六小時的最近兩個大氣狀態輸入共用的學習式預測器。第一次使用負六小時與零小時的初始狀態，預測正六小時；下一次使用零小時與剛預測的正六小時狀態，預測正十二小時。自第三步起，兩個動態狀態輸入皆為預測值。虛線表示預測狀態的重用，移動標記表示正在執行的模型步驟。為簡化示意，省略已知的外部強迫變數與其他輸入。時間標籤是模型步長，不代表預報準確度的實測結果或特定天氣事件。預測誤差可能傳遞至後續步驟，但誤差大小不必然單調增加。

在 MkDocs 網站可使用 **播放／暫停** 控制動畫；在 GitHub 可直接查看[靜態 SVG 預覽](../../assets/concept-animations/graphcast-rolling-state-still.svg)。

### Pangu-Weather：組合不同的預報時間間隔

Pangu-Weather 分別訓練 1、3、6、24 小時轉移的預測器。其階層式時間聚合（hierarchical temporal aggregation）選擇不超過剩餘預報前置時間的最大間隔，並將每一步的預測狀態送入下一個選定的模型。[^weather-pangu]

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="可水平捲動的教學動畫" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/weather-pangu-step-composition-still.svg" width="640" data-motion-src="../../assets/concept-animations/weather-pangu-step-composition-motion.svg" data-still-src="../../assets/concept-animations/weather-pangu-step-composition-still.svg" alt="兩條時間軸都達到正三十小時：固定間隔需要五次六小時模型呼叫，混合間隔先呼叫一次二十四小時模型，再呼叫一次六小時模型；色塊依序填滿各間隔。">
</div>

*原創教學動畫，CC BY-SA 4.0。* 要達到正 30 小時，假設固定六小時推進的預測器需呼叫五次；混合排程只需呼叫一次 24 小時預測器及一次六小時預測器。色塊代表依序執行的模型呼叫，而不是一次呼叫內產生的逐小時預報。這是排程規則的算術示意，並非推論時間或準確度實測。較少呼叫可減少反覆傳遞誤差的機會，但不保證每個天氣狀態的誤差都較小。不同輸出頻率可能需要額外預報，而分別訓練的模型沿不同路徑達到同一前置時間時，結果不必相同。

在 MkDocs 網站使用 **播放／暫停**，窄螢幕可水平捲動。GitHub 提供[靜態 SVG 預覽](../../assets/concept-animations/weather-pangu-step-composition-still.svg)。

**將時間軸視為相依關係圖。** 若只需要正 30 小時的狀態，兩次呼叫的路徑為 0 → 24 → 30。若輸出還須包含正 6、12、18 小時的狀態，仍要另外產生這三個狀態；例如自初始狀態建立獨立的六小時推進鏈 0 → 6 → 12 → 18。此時混合排程共需五次呼叫，才能產出截至正 30 小時的五個六小時預報狀態，而非兩次。其中正 24 小時的狀態直接來自初始狀態，而非正 18 小時。這是人工設計的呼叫次數算例，不是基準實測，也不表示兩種排程的預報結果相同。

### WeatherBench 2：依代表的地表面積加權誤差

等角度間距的經緯度網格，在球面上並不代表等面積。WeatherBench 2 先依網格單元面積對誤差加權，再計算 RMSE 等全球評估指標。[^weather-area]

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="可水平捲動的教學動畫" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/weather-area-weighted-error-still.svg" width="640" data-motion-src="../../assets/concept-animations/weather-area-weighted-error-motion.svg" data-still-src="../../assets/concept-animations/weather-area-weighted-error-still.svg" alt="中心緯度為零度與六十度且角度跨度相同的兩個網格單元，面積比例為二比一。等權重各二分之一改為三分之二及三分之一；絕對誤差為一與二時，等權重 RMSE 為 1.58，面積加權 RMSE 為 1.41。">
</div>

*原創教學動畫，CC BY-SA 4.0。* 僅考慮經度跨度相同、緯度跨度相等且對稱、中心緯度分別為 0 度與 60 度的兩個網格單元。在球形地球上，面積正比於上緯度邊界與下緯度邊界的正弦值之差，比例為 2:1。色塊以示意寬度呈現此差異。假設絕對誤差分別為 1 和 2（任意單位），等權重平均的均方誤差為 (1 + 4)/2 = 2.5，RMSE 約為 1.58。面積正規化得到權重 2/3 和 1/3，均方誤差為 (2 + 4)/3 = 2，RMSE 約為 1.41。動畫的漸變呈現加權方式的切換，不是網格實際變形或最佳化軌跡。真正的基準使用完整網格、共同評估解析度及適當遮罩；依誤差的空間分布，面積加權可能讓分數上升或下降。上述皆為教學算例，非預報實測分數。

在 MkDocs 網站使用 **播放／暫停**，窄螢幕可水平捲動。GitHub 提供[靜態 SVG 預覽](../../assets/concept-animations/weather-area-weighted-error-still.svg)。

**試著反轉模型排名。** 固定動畫中的兩個網格面積，使用相同的網格及有效資料遮罩比較兩個假想預報。預報 A 的絕對誤差為 1、3，B 為 2、2。等權重 RMSE 分別約為 2.24、2.00；面積加權 RMSE 分別約為 1.91、2.00。等權重時 B 較佳，面積加權時則 A 較佳。此指標並非將每個預報的分數乘上相同常數，而是改變不同位置誤差的相對重要性。這些人工示意數值並非 WeatherBench 2 實測分數。

## 為什麼困難

- **極端事件**：颶風、熱浪與大氣河等事件在訓練紀錄中很罕見，模型可能低估其強度。
- **繼承偏誤**：再分析資料由數值模式產生，學習式模型可能吸收其中的誤差。
- **物理一致性**：模型可能平均上準確，卻違反守恆律，而這對下游應用很重要。
- **觀測稀疏**：許多地區與感測器的量測很少，限制了訓練與檢驗。

## 關鍵方法

- [圖神經網路](../../theory/models/gnn/index.md)：GraphCast 在覆蓋全球的網格上運作，在相鄰格點之間傳遞訊息。一般形式見[訊息傳遞](../../theory/models/gnn/message-passing/index.md)。
- [卷積網路與 U-Net](../../theory/models/cnn/unet/index.md)：分割衛星影像的標準架構，例如洪水或燒毀範圍地圖。
- [電腦視覺](../../theory/models/computer-vision/index.md)：遙測背後的影像任務，從分類到偵測。
- [領域適應](../../theory/paradigms/transfer/domain-adaptation/index.md)：當在某一感測器、地區或氣候下訓練的模型，必須用於另一種情況時需要。

## 相關連結

- 氣候減緩與能源見[氣候與能源](../climate-energy/index.md)。本頁談的是預報與觀測，該頁也會用到這些技術。
- AI 在科學預測中的更廣泛角色，包括對物理模擬器的代理模型，見[科學發現](../science/index.md)。

## 應用

- 業務化的中期預報與臨近預報
- 以衛星監測洪水、野火、乾旱與作物狀況（見[農業與食品](../agriculture/index.md)）
- 由影像估計貧窮與基礎建設
- 早期預警與災害應變

## 風險與限制

- **驗證缺口**：基準分數可能掩蓋模型在罕見而影響重大的事件上的表現不佳。
- **營運信任**：預報員需要知道學習式模型何時可能失效。
- **資料取得與公平**：各國的觀測覆蓋率並不均勻。
- **依賴性**：若預報來自少數幾個學習式模型，它們的錯誤可能彼此相關。

## 開放問題

- 學習式模型能否可靠地預報從未見過的極端事件。
- 如何在營運系統中結合資料驅動與以物理為基礎的預報。

## 參考文獻

### 開創性論文

- Lam, R. et al. (2023). Learning skillful medium-range global weather forecasting. *Science*. https://doi.org/10.1126/science.adi2336 — 介紹 GraphCast，一種圖神經網路，在許多中期預報指標上超越領先的數值預報。
- Bi, K. et al. (2023). Accurate medium-range global weather forecasting with 3D neural networks. *Nature*. https://doi.org/10.1038/s41586-023-06185-3 — 介紹 Pangu-Weather，一種帶有地球特定先驗的三維網路，用於中期預報。
- Pathak, J. et al. (2022). FourCastNet: A Global Data-driven High-resolution Weather Model using Adaptive Fourier Neural Operators. arXiv. https://arxiv.org/abs/2202.11214 — 以傅立葉神經算子在高空間解析度下進行的全球資料驅動預報模型。
- Ronneberger, O., Fischer, P. & Brox, T. (2015). U-Net: Convolutional Networks for Biomedical Image Segmentation. arXiv. https://arxiv.org/abs/1505.04597 — 廣泛用於稠密分割（包括衛星影像）的編碼器–解碼器架構。
- Jean, N. et al. (2016). Combining satellite imagery and machine learning to predict poverty. *Science*. https://doi.org/10.1126/science.aaf7894 — 利用從白天衛星影像學到的特徵，預測多個非洲國家的家戶財富。

### 綜述與教科書

- Schultz, M. G. et al. (2021). Can deep learning beat numerical weather prediction? *Philosophical Transactions of the Royal Society A*. https://doi.org/10.1098/rsta.2020.0097 — 檢視學習式模型相對於數值預報目前能做與不能做的事。
- Rolnick, D. et al. (2022). Tackling Climate Change with Machine Learning. *ACM Computing Surveys*. https://doi.org/10.1145/3485128 — 綜述機器學習在預報、監測與減緩上的應用，並討論其限制。
- Rasp, S. et al. (2023). WeatherBench 2: A benchmark for the next generation of data-driven global weather models. arXiv. https://arxiv.org/abs/2308.15560 — 比較學習式與數值天氣模型的共同評估框架。

### 文章與文件

- Bodnar, C. et al. (2025). A foundation model for the Earth system. *Nature*. https://doi.org/10.1038/s41586-025-09005-y — Aurora，在多樣的地球系統資料上預訓練，並適應多項預報任務的模型。

[^weather-pangu]: Bi et al.（2023），https://doi.org/10.1038/s41586-023-06185-3 — 介紹減少反覆預報迭代的階層式時間聚合。
[^weather-area]: Rasp et al.（2024），https://doi.org/10.1029/2023MS004019 — 第 4.3 節定義空間面積加權與確定性 RMSE。
