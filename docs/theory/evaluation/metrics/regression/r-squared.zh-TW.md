---
related:
  - engineering/evaluation
tags:
  - evaluation
  - metrics
  - regression
translation_reviewed: 2026-11-15
---

# R²（決定係數）

$R^2$ 比較模型的平方誤差與一個永遠預測真實值平均數的基準所產生的誤差。它可以解讀為模型所解釋的變異比例，而且無單位，因此可以跨不同尺度的目標值比較。

## 定義

$$R^2 = 1 - \frac{\sum_{i}(y_i - \hat{y}_i)^2}{\sum_{i}(y_i - \bar{y})^2}$$

其中 $\bar{y}$ 是真實值的平均數。完美的模型得分為 1.0。一個永遠預測 $\bar{y}$ 的模型得分為 0.0，比它還差的模型得分為負數。scikit-learn 的文件給出一個例子：預測值與真實值完全相反時，得分為 −3.0（見參考文獻）。

## 動畫解讀：與預測平均數的基準相比

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="R 平方與平均數基準的比較動畫；可聚焦並水平捲動">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/r2-mean-baseline-still.svg" data-motion-src="../../../../assets/concept-animations/r2-mean-baseline-motion.svg" data-still-src="../../../../assets/concept-animations/r2-mean-baseline-still.svg" alt="四個真實值維持固定，預測值移動；殘差平方和超過平均數基準平方和後，R 平方變為負數。">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。GitHub 顯示比平均數基準更差的靜態狀態；MkDocs 提供播放／暫停與鍵盤可聚焦的水平捲動。* [完整 SVG 動畫](../../../../assets/concept-animations/r2-mean-baseline-motion.svg)。

取**人工設定**的目標值 $y=(1,2,3,4)$，其平均數為 $\bar y=2.5$，因此 $\mathrm{TSS}=5$。預測值 $\hat y_i=y_i+k(\bar y-y_i)$ 由平均數基準（$k=1$、$R^2=0$）移向完美預測（$k=0$、$R^2=1$），再變成比基準更差的預測（$k=1.5$、$\mathrm{RSS}=11.25$、$R^2=-1.25$），最後返回。由於 $\mathrm{RSS}=5k^2$，因此 $R^2=1-k^2$，下方指示點隨公式移動。本動畫不是模型訓練軌跡，也不是實測評分。

### 互動實驗：跨越平均數基準

<div data-regression-lab="r2" data-lang="zh"></div>

調整 $k$（0 至 1.5），即可重新計算四個預測值、殘差平方和與 $R^2=1-k^2$。當 $k=0$，預測與真實值相同；$k=1$ 時等於只預測平均數的基準（$R^2=0$）；$k=1.5$ 時得分為 $-1.25$。藍色圓點為固定真實值、橘色圓點為變動預測值，虛線表示真實值平均數。支援播放／暫停、單步、重設、調速、鍵盤操作與減少動態效果設定。**這是決定性人工示例，不是模型訓練軌跡。** GitHub 可直接閱讀前方的靜態圖。

預測點下方的 **TSS** 與 **RSS** 長條使用相同的固定尺度，垂直虛線標示 TSS = 5。當 $k=1$，兩條等長（$\mathrm{RSS}=\mathrm{TSS}$，故 $R^2=0$）；當 $k>1$，RSS 超過 TSS，$R^2$ 因而變成負數。這些長條代表平方和，**不是實測評分軌跡**。

## 完美相關不代表決定係數良好

<div class="concept-motion-scroll" style="width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="可使用鍵盤水平捲動的決定係數動畫">
<div style="width:640px">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto;display:block" src="../../../../assets/concept-animations/r2-correlation-offset-still.svg" data-still-src="../../../../assets/concept-animations/r2-correlation-offset-still.svg" data-motion-src="../../../../assets/concept-animations/r2-correlation-offset-motion.svg" alt="四個固定目標值為零至三，所有預測值共同增加 1.5；Pearson 相關係數維持一，RSS 從零增至九，決定係數從一降至負 0.8。" width="640" height="360">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。MkDocs 可播放／暫停；減少動態效果時使用靜態回退。窄螢幕可聚焦圖面後使用方向鍵水平捲動。* [GitHub 靜態預覽](../../../../assets/concept-animations/r2-correlation-offset-still.svg) · [完整 SVG 動畫](../../../../assets/concept-animations/r2-correlation-offset-motion.svg).

在此人工算例中，目標值為 (0, 1, 2, 3)，每筆預測值等於目標值加上共同偏移量 c。藍點位於恆等線上，橘點起初與其重合，再沿垂直方向移動；連接線代表殘差。當 0 ≤ c ≤ 1.5 時，TSS = 5、RSS = 4c²、R² = 1 − 4c²/5。由於加上常數不改變相關性，目標值與預測值的 Pearson 相關係數始終為 1。當 c = 1.5 時，RSS = 9、R² = −0.8。圖中的決定係數指標隨殘差改變，但相關係數不變。

任意預測值與目標值的相關係數平方不必然等於決定係數。含截距的普通最小平方法於訓練資料上的等式，不適用於所有預測器或保留評估資料。以上為人工示意而非模型實測；非線性動畫軌跡使用解析取樣值進行線性插值。

## 相同 RMSE，不同目標值離散程度

<div class="concept-motion-scroll" style="width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="可使用鍵盤水平捲動的決定係數動畫">
<div style="width:640px">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto;display:block" src="../../../../assets/concept-animations/r2-target-spread-still.svg" data-still-src="../../../../assets/concept-animations/r2-target-spread-still.svg" data-motion-src="../../../../assets/concept-animations/r2-target-spread-motion.svg" alt="兩筆目標從負一與正一移至負二與正二，每筆預測始終高於目標一個單位。RSS 維持二，TSS 從二增至八，RMSE 維持一，而決定係數從零增至 0.75。" width="640" height="360">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。MkDocs 可播放／暫停；減少動態效果時使用靜態回退。窄螢幕可聚焦圖面後使用方向鍵水平捲動。* [GitHub 靜態預覽](../../../../assets/concept-animations/r2-target-spread-still.svg) · [完整 SVG 動畫](../../../../assets/concept-animations/r2-target-spread-motion.svg).

比較人工評估集：目標值為 (−s, s)，預測值為 (−s + 1, s + 1)，其中 s 從 1 增至 2。每筆殘差的絕對值皆為 1，因此 MAE = RMSE = 1，RSS = 2 始終不變。平均數維持零，TSS = 2s²，因此 R² = 1 − 1/s²，隨目標值分散程度增加而由 0 上升至 0.75。虛線刻度代表起始目標位置；藍色 TSS 長條增加，橘色 RSS 長條在相同尺度下不變。

分數改善僅代表相對於變動的平均數基準有所提升，並非絕對誤差縮小。這是不同人工目標集合的比較，不是模型訓練軌跡，也不能保證真實分布偏移下有相同效果。非線性動畫軌跡由解析取樣值插值。

## 多輸出決定係數：等權平均與變異數加權

<div class="concept-motion-scroll" style="width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="可使用鍵盤水平捲動的決定係數動畫">
<div style="width:640px">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto;display:block" src="../../../../assets/concept-animations/r2-multioutput-weighting-still.svg" data-still-src="../../../../assets/concept-animations/r2-multioutput-weighting-still.svg" data-motion-src="../../../../assets/concept-animations/r2-multioutput-weighting-motion.svg" alt="輸出 A 的決定係數為零，B 為 0.75。放大 B 的尺度使其 TSS 與 RSS 增加，個別分數不變。變異數加權總分從 0.375 增至 0.675，等權平均維持 0.375。" width="640" height="360">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。MkDocs 可播放／暫停；減少動態效果時使用靜態回退。窄螢幕可聚焦圖面後以方向鍵水平捲動。* [GitHub 靜態預覽](../../../../assets/concept-animations/r2-multioutput-weighting-still.svg) · [完整 SVG 動畫](../../../../assets/concept-animations/r2-multioutput-weighting-motion.svg).

考慮同一組兩筆觀測的兩個輸出，初始目標皆為 (−1, 1)，A 的預測為 (0, 0)，B 的預測為 (−0.5, 0.5)。個別決定係數分別為 0 與 0.75。將 B 的目標與預測同時乘以正比例因子 s，令 s 由 1 增至 3。A 的 TSS = RSS = 2 不變；B 的 TSS = 2s²、RSS = 0.5s²。每個輸出的個別決定係數皆不變。左側三條長條採用同一平方和尺度。

等權平均維持 0.375。在樣本數相同且無樣本權重的情況下，以目標變異數加權等同於以 TSS 加權。變異數加權分數為 0.75s²/(1+s²)，由 0.375 增至 0.675。這就是 scikit-learn 提供個別輸出分數、等權平均與變異數加權平均等不同選項的原因（見既有 r2_score 參考文獻）。改變其中一個輸出的單位即可改變加權總分，即使所有個別分數都不變。應報告聚合方式並檢查各輸出；不同物理單位可能使變異數加權不適合。

## 合併決定係數與群組內預測

<div class="concept-motion-scroll" style="width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="可使用鍵盤水平捲動的決定係數動畫">
<div style="width:640px">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto;display:block" src="../../../../assets/concept-animations/r2-pooled-group-separation-still.svg" data-still-src="../../../../assets/concept-animations/r2-pooled-group-separation-still.svg" data-motion-src="../../../../assets/concept-animations/r2-pooled-group-separation-motion.svg" alt="兩個各含兩筆目標的群組隨群組平均數逐漸分離。每筆預測皆為所屬群組平均數，殘差絕對值維持一。群組內決定係數維持零，合併決定係數因群組間 TSS 增加而上升至 0.8。" width="640" height="360">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。MkDocs 可播放／暫停；減少動態效果時使用靜態回退。窄螢幕可聚焦圖面後以方向鍵水平捲動。* [GitHub 靜態預覽](../../../../assets/concept-animations/r2-pooled-group-separation-still.svg) · [完整 SVG 動畫](../../../../assets/concept-animations/r2-pooled-group-separation-motion.svg).

人工資料中，A 組目標為 (−d−1, −d+1)，B 組為 (d−1, d+1)，預測分別固定為群組常數 −d 與 d。當 d 由 0 增至 2，每筆殘差絕對值皆為 1，因此 RSS = 4。每組的 TSS = 2，群組內決定係數皆為 0；合併資料的目標平均數維持零。

合併 TSS 可分解為群組內 TSS 之和（4）及群組間 TSS（4d²）。堆疊長條呈現兩者，橘色 RSS 長條在相同尺度下保持固定。合併決定係數為 1 − 1/(1+d²)，由 0 增至 0.8，但預測器在任一群組內都無法區分兩筆觀測。整體分數反映群組間的有效區分資訊，卻可能掩蓋群組內預測不足。實務上的群組預測值必須能獨立於保留資料標籤取得；這裡的常數是人工資料生成時預先指定的，而非用測試資料估計。

兩個例子皆為人工解析算例，而非模型實測；非線性動畫軌跡採解析取樣值插值。

## 調整後 R²：增加預測變數何時有幫助？

<div class="concept-motion-scroll" style="width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="可使用鍵盤水平捲動的決定係數動畫">
<div style="width:640px">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto;display:block" src="../../../../assets/concept-animations/r2-adjusted-complexity-still.svg" data-still-src="../../../../assets/concept-animations/r2-adjusted-complexity-still.svg" data-motion-src="../../../../assets/concept-animations/r2-adjusted-complexity-motion.svg" alt="十二筆訓練資料中，單一預測變數的 RSS 為 40；兩個預測變數的 RSS 從 40 降到 32，於 RSS 等於 36 時兩者調整後的決定係數相同。" width="640" height="360">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。MkDocs 提供播放／暫停；減少動態效果時使用靜態回退。窄螢幕可聚焦圖面後使用方向鍵水平捲動。* [GitHub 靜態預覽](../../../../assets/concept-animations/r2-adjusted-complexity-still.svg) · [完整 SVG 動畫](../../../../assets/concept-animations/r2-adjusted-complexity-motion.svg).

對含截距、設計矩陣滿秩、目標值非常數且 n > p + 1 的普通最小平方法，調整後的決定係數為

R²_adj = 1 − (RSS/TSS) × (n − 1)/(n − p − 1)，

其中 p 不包含截距。這相當於以一減去殘差均方與總均方的比值。[^adjusted-r2-df] 巢狀設計增加一欄後，最佳訓練 RSS 不會增加，但殘差自由度也會減少。

圖中比較同一組 n = 12、TSS = 100 的人工訓練資料上，一系列候選的第二個預測變數。單一預測變數的模型 RSS = 40、R² = 0.60，調整後 R² = 0.56。兩個預測變數的模型 RSS 從 40 降至 32，原始 R² 從 0.60 升至 0.68，但調整後 R² 起初為 0.5111，於 RSS = 36（原始 R² = 0.64）時與 0.56 相等，最後達到 0.6089。虛線標示調整後分數相等的位置。每個候選設計皆有兩個預測變數，並非對變數數量進行插值。數值為人工示意的擬合摘要，而非實測訓練軌跡；調整後 R² 也不是保留資料的泛化估計。

[^adjusted-r2-df]: statsmodels contributors. *OLSResults.rsquared_adj*. https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLSResults.rsquared_adj.html — 定義依殘差自由度調整的 R²，區分含截距與不含截距的情況。

## 常數目標值：分母趨近零

<div class="concept-motion-scroll" style="width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="可使用鍵盤水平捲動的決定係數動畫">
<div style="width:640px">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto;display:block" src="../../../../assets/concept-animations/r2-constant-target-boundary-still.svg" data-still-src="../../../../assets/concept-animations/r2-constant-target-boundary-still.svg" data-motion-src="../../../../assets/concept-animations/r2-constant-target-boundary-motion.svg" alt="兩筆目標值逐漸收斂至相同平均數，每個預測值始終比對應目標高 0.5。TSS 從二降至零，RSS 維持 0.5；分母為零時有限的決定係數無定義。" width="640" height="360">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。MkDocs 提供播放／暫停；減少動態效果時使用靜態回退。窄螢幕可聚焦圖面後使用方向鍵水平捲動。* [GitHub 靜態預覽](../../../../assets/concept-animations/r2-constant-target-boundary-still.svg) · [完整 SVG 動畫](../../../../assets/concept-animations/r2-constant-target-boundary-motion.svg).

取人工設定的目標值 (−s, s)、預測值 (−s + 0.5, s + 0.5)，令 s 從 1 降至 0。平均數維持零，TSS = 2s²、RSS = 0.5、RMSE = 0.5。當 s > 0 時，R² = 1 − 0.25/s²；s 趨近零時，R² 趨近負無限大。當 s = 0，兩個目標點重合，兩個預測點也各自重合；除以零無法定義有限的決定係數。動畫同步移動目標點與預測點，縮短分母長條；非線性長條使用解析取樣值插值。

依既有 scikit-learn r2_score API 參考資料，當目標為常數且 force_finite=False，完美預測得到 NaN，不完美預測得到負無限大。預設 force_finite=True 則分別以 1、0 取代。[^r2-constant-policy] 這是軟體約定，而非基準比值在數學上已有定義的證據。報告時應註明採用的約定、檢查是否存在常數目標的驗證折，並視情況搭配絕對誤差指標。所有數值皆為人工示意。

[^r2-constant-policy]: scikit-learn contributors. *r2_score*. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.r2_score.html — 說明常數目標值及 force_finite 的行為。

## 解讀

$R^2$ 回答的問題與 MAE 或 RMSE 不同。後兩者說明誤差有多大；$R^2$ 說明模型是否比平均值做得更好。當目標值的變異很小時，即使 RMSE 也很小，$R^2$ 仍可能很低，因此兩者應一起解讀。

## 何時使用

當要總結模型解釋了多少目標值的變異，或要在同一資料上比較模型時，使用 $R^2$。若要判斷預測在使用者關心的單位下準不準，它就較不適用。

## 範例

取真實值 $(3, -0.5, 2, 7)$ 與預測值 $(2.5, 0, 2, 8)$，真實值的平均為 $2.875$，總平方和為 $29.19$，殘差平方和為 $1.5$，因此 $R^2 = 1 - 1.5 / 29.19 \approx 0.949$。這裡模型解釋了約 95% 的變異，但這個數字本身無法說明 0.5 單位的誤差是否可以接受。

## 性質與變體

- **分解。** $R^2 = 1 - \mathrm{SS}_{\mathrm{res}} / \mathrm{SS}_{\mathrm{tot}}$。對含截距項、以最小平方法擬合並在訓練資料上評估的模型，$R^2$ 介於 0 與 1 之間，且等於預測值與目標值相關係數的平方。在簡單線性迴歸中，它等於 $x$ 與 $y$ 的皮爾森相關係數平方。
- **樣本外。** 在保留的資料上，$R^2$ 可以是負值，因為預測可能比測試集平均值還差。訓練集上的數值不是樣本外的分數。
- **調整與預測變體。** 調整後 $R^2$ 會懲罰預測變數的個數。預測用的 $R^2$（常寫為 $Q^2$）使用保留資料的預測，若目標是預測，應報告這個。
- **限制。** 高 $R^2$ 不能揭露偏差，也不能證明關係是線性的或模型是正確的。

## 常見陷阱

- **測試集的變異。** $R^2$ 取決於測試目標值的變異。同樣的誤差，在一個資料集上可能得高分，在另一個變異較大的資料集上卻得低分。
- **非線性與樣本外使用。** 在保留資料上，$R^2$ 可能為負數，它並不以零為下界。
- **不是擬合的保證。** $R^2$ 高並不表示模型正確，只表示相對於目標值的分散程度，誤差很小。

## 相關指標

[MAE](mae.md)與 [RMSE](rmse.md) 以目標值的單位給出誤差。家族概述見[迴歸指標](index.md)。

## 參考文獻

### 文章與文件

- scikit-learn contributors. *r2_score*. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.r2_score.html — API 參考，給出定義、最佳值 1.0、負值的意義與範例。
- scikit-learn contributors. *Metrics and scoring: quantifying the quality of predictions*. https://scikit-learn.org/stable/modules/model_evaluation.html — 迴歸評分器的概述與用法。

- statsmodels contributors. *OLSResults.rsquared_adj*. https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLSResults.rsquared_adj.html — 說明普通最小平方法的調整後 R² 定義、殘差自由度與截距約定。

### 補充來源

- Murphy, K. P. *Probabilistic Machine Learning: An Introduction*. MIT Press, 2022. https://probml.github.io/pml-book/book1.html — 提供免費線上草稿的機率機器學習教科書。
- scikit-learn contributors. *mean_squared_error*. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.mean_squared_error.html — 均方誤差的 API 參考，即 RMSE 的平方形式，附有範例。
- *The Elements of Statistical Learning: Data Mining, Inference, and Prediction*, 2nd edition. https://hastie.su.domains/ElemStatLearn/ — 統計學習的標準教科書，涵蓋其評估方法。
