---
related:
  - engineering/evaluation
tags:
  - evaluation
  - metrics
  - ranking
---

# 平均精確率均值

平均精確率均值（MAP）是各查詢的平均精確率（average precision）再對所有查詢取平均。單一查詢的平均精確率，是排序列表中每個出現相關項目的位置上，精確率的平均。MAP 以二元相關性標籤來總結排序品質。

## 定義

對於一個查詢，設排序列表為 $1..N$，$P(k)$ 為前 $k$ 個結果中的精確率，且若第 $k$ 個項目相關則 $\text{rel}(k) = 1$。則

$$\text{AP} = \frac{1}{R} \sum_{k=1}^{N} P(k)\, \text{rel}(k)$$

其中 $R$ 是相關項目的數量。MAP 是所有查詢的 AP 平均。參考文獻中的 Manning 等人章節以此方式定義平均精確率。

請注意，scikit-learn 的 `average_precision_score` 是對一組分數計算 AP，即精確率—召回率曲線下面積的階梯式形式，對單一排序而言是同一個概念（見參考文獻）。

## 解讀

當相關項目被一致地放在前面時，MAP 會很高。它也獎勵找出所有相關項目，因為從未被檢索到的相關項目，對總和沒有任何貢獻。

## 何時使用

在相關性為是或否、且每個相關項目都重要的資訊檢索基準中，使用 MAP。當相關性有多個等級，或只有前幾名結果重要時，應改用 [NDCG](ndcg.md)。


## 視覺解讀：由兩個查詢得到 MAP

<div role="region" tabindex="0" aria-label="可水平捲動的排序指標視覺示範" style="width:100%;overflow-x:auto">
  <img data-source-asset-urls src="../../../../assets/concept-animations/map-precision-at-hits-still.svg" data-motion-src="../../../../assets/concept-animations/map-precision-at-hits-motion.svg" data-still-src="../../../../assets/concept-animations/map-precision-at-hits-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="MAP：兩個查詢的二元相關性排序，掃描相關項目的精確率並累積各查詢 AP。">
</div>

*原創教學視覺，CC BY-SA 4.0。* 此原創連續動畫不只顯示單一 AP，而是計算兩個查詢後再取平均。查詢 A 的二元相關性為 $(1,0,1,0,0,1)$，相關位置 1、3、6 的精確率為 $1$、$2/3$、$1/2$，所以 $\mathrm{AP}_A=0.722$。查詢 B 為 $(0,1,1,0,1,0)$，相關位置 2、3、5 的精確率為 $1/2$、$2/3$、$3/5$，故 $\mathrm{AP}_B=0.589$，而 $\mathrm{MAP}=(\mathrm{AP}_A+\mathrm{AP}_B)/2=0.656$。橘色外框隨名次移動；只有相關項目才增加 AP 的貢獻，灰色不相關項目不加分。每個查詢右側標示的是**最終 AP**；長條依序累積。所有資料與數值皆為人工設計、由公式驗算的教材示例，並非模型輸出。

網站可使用播放／暫停按鈕（鍵盤 Enter／Space），啟用降低動態效果偏好時預設顯示靜態預覽；手機可聚焦圖像區後以方向鍵橫向捲動。GitHub 直接顯示靜態圖。 [靜態 SVG 預覽](../../../../assets/concept-animations/map-precision-at-hits-still.svg)；[完整 SVG 動畫](../../../../assets/concept-animations/map-precision-at-hits-motion.svg)。

## 視覺解讀：未檢索相關項目與 AP 分母

<div role="region" tabindex="0" aria-label="可水平捲動的排序指標視覺示範" style="width:100%;overflow-x:auto">
  <img data-source-asset-urls src="../../../../assets/concept-animations/map-missed-relevance-still.svg" data-motion-src="../../../../assets/concept-animations/map-missed-relevance-motion.svg" data-still-src="../../../../assets/concept-animations/map-missed-relevance-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="六個檢索名次中只找回四個相關項目中的三個；固定分母 AP 與僅對命中取平均的數值隨截斷名次而分歧。">
</div>

*原創教學視覺，CC BY-SA 4.0。* 此查詢共有四個已知相關項目，但六個檢索結果的標籤為 (1, 0, 1, 0, 1, 0)，其中一個相關項目始終未被找回。採固定總數分母的定義時，各截斷名次的 AP 均以 R = 4 除相關命中處的精確率總和。截斷名次 1 時為 0.25；名次 6 時為 (1 + 2/3 + 3/5)/4 = 0.567。若改除以已找回的相關項目數，兩者分別為 1.000 與 0.756；這種僅對命中取平均的數值並非此定義下的 AP。橘色底帶涵蓋第 1 名至截斷名次；實心圓表示已納入的相關命中，空心圓表示尚未納入，虛線圓代表始終未被檢索到的相關項目。兩個標記依整數截斷名次同步移動，折線僅輔助閱讀。其他 AP@k 分母慣例也存在，必須清楚說明。MAP 平均的是各查詢 AP，而非僅對命中取平均的數值。所有標籤與分數皆為人工算例，非模型實測。

網站可使用播放／暫停按鈕（鍵盤 Enter／Space），啟用降低動態效果偏好時預設顯示靜態預覽；手機可聚焦圖像區後以方向鍵橫向捲動。[靜態 SVG 預覽](../../../../assets/concept-animations/map-missed-relevance-still.svg)；[完整 SVG 動畫](../../../../assets/concept-animations/map-missed-relevance-motion.svg)。

## 視覺解讀：查詢權重可反轉整體排序器優劣

<div role="region" tabindex="0" aria-label="可水平捲動的排序指標視覺示範" style="width:100%;overflow-x:auto">
  <img data-source-asset-urls src="../../../../assets/concept-animations/map-query-weighting-still.svg" data-motion-src="../../../../assets/concept-animations/map-query-weighting-motion.svg" data-still-src="../../../../assets/concept-animations/map-query-weighting-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="兩個排序器各有兩個固定的查詢 AP；改變查詢權重使整體排序器的優劣反轉。">
</div>

*原創教學視覺，CC BY-SA 4.0。* 兩個查詢分別有一個及四個相關項目。採固定相關項目總數為 AP 分母時，排序器 A 在 Q1 第 1 名找回唯一相關項目，在 Q2 只於第 1 名找回一個相關項目；B 在 Q1 第 2 名找回相關項目，在 Q2 只於第 1、2 名找回兩個相關項目。各查詢 AP 分別為 A = (1, 0.25) 與 B = (0.5, 0.5)。標準 MAP 給予相同查詢權重：A = 0.625、B = 0.5。將權重改為與相關項目數成比例的 (0.2, 0.8)，則 A = 0.4、B = 0.5。上方橘色與灰藍色區段表示查詢權重，中間長條為固定的各查詢 AP，下方為聚合分數。靜態預覽是依相關項目數加權的端點。此加權平均不是標準 MAP，也不同於將不同查詢的預測分數合併後計算 AP。所有數值均為人工算例，非模型實測。

網站可使用播放／暫停按鈕（鍵盤 Enter／Space），啟用降低動態效果偏好時預設顯示靜態預覽；手機可聚焦圖像區後以方向鍵橫向捲動。 [靜態 SVG 預覽](../../../../assets/concept-animations/map-query-weighting-still.svg)；[完整 SVG 動畫](../../../../assets/concept-animations/map-query-weighting-motion.svg)。

## 視覺解讀：同分排序平均 AP 與門檻式 AP

<div role="region" tabindex="0" aria-label="可水平捲動的排序指標視覺示範" style="width:100%;overflow-x:auto">
  <img data-source-asset-urls src="../../../../assets/concept-animations/map-tied-threshold-still.svg" data-motion-src="../../../../assets/concept-animations/map-tied-threshold-motion.svg" data-still-src="../../../../assets/concept-animations/map-tied-threshold-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="相關項目在三個同分位置間移動；比較排序 AP、其平均值及門檻式 AP。">
</div>

*原創教學視覺，CC BY-SA 4.0。* 四個已標註項目的相關性標籤為 (1, 0, 0, 1)，預測分數為 (0.8, 0.8, 0.8, 0.2)。兩個相關項目皆已檢索到。若均勻隨機打破同分，第一個相關項目等機率位於第 1、2 或 3 名，另一個固定在第 4 名。橘框同步選取目前排序，排序式 AP 分別為 0.750、0.500、0.417，均勻平均為 5/9（綠色虛線）。`average_precision_score` 採用的分數門檻式 AP 則一次納入三個同分項目：Recall 為 1/2 時 Precision 為 1/3，Recall 為 1 時 Precision 為 1/2。依 Recall 增量加權得 5/12（橘色點線），不是 5/9。長條下方三位數表示同分區塊的二元相關性順序。兩種慣例皆不改變原始預測分數；比較時應說明同分處理方式（見參考文獻）。數值皆為人工解析算例，非模型實測值。

網站可使用播放／暫停按鈕（鍵盤 Enter／Space），啟用降低動態效果偏好時預設顯示靜態預覽；手機可聚焦圖像區後以方向鍵橫向捲動。 [靜態 SVG 預覽](../../../../assets/concept-animations/map-tied-threshold-still.svg)；[完整 SVG 動畫](../../../../assets/concept-animations/map-tied-threshold-motion.svg)。

## 視覺解讀：查詢內分數平移改變合併 AP

<div role="region" tabindex="0" aria-label="可水平捲動的排序評估指標圖示" style="width:100%;overflow-x:auto">
  <img data-source-asset-urls src="../../../../assets/concept-animations/map-pooled-score-shift-still.svg" data-motion-src="../../../../assets/concept-animations/map-pooled-score-shift-motion.svg" data-still-src="../../../../assets/concept-animations/map-pooled-score-shift-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="兩個查詢都維持相關項目排在不相關項目前；平移查詢 B 的分數會改變合併排序及合併 AP，但 MAP 維持 1。">
</div>

*原創教學視覺，CC BY-SA 4.0.* 兩個查詢各有一個相關 (+) 與一個不相關 (−) 項目。查詢 A 分數固定為 (0.80, 0.70)；查詢 B 分數初始為 (0.50, 0.40)，後兩個狀態分別加上 0.25 與 0.45。各查詢內的相關項目始終位於首位，因此兩個 AP 與等權 MAP 都維持 1。將四筆分數一起排序時，合併順序從 A+, A−, B+, B− 變成 A+, B+, A−, B−，最後為 B+, B−, A+, A−；合併 AP 依序為 5/6、1、5/6。四個分數點共用 0–1 尺度，色塊顯示合併排序，長條共用 0–1 尺度。三個展示狀態都沒有同分。合併 AP 假設不同查詢的分數可直接比較；MAP 不需要此可比較性。靜態圖顯示中間狀態。所有數值皆為人工算例，非實測值。

網站上可用播放／暫停按鈕（鍵盤 Enter／Space）。啟用減少動態效果偏好時預設顯示靜態圖。窄螢幕可聚焦圖示並用方向鍵水平捲動。 [GitHub 可讀靜態 SVG](../../../../assets/concept-animations/map-pooled-score-shift-still.svg); [完整 SVG 動畫](../../../../assets/concept-animations/map-pooled-score-shift-motion.svg).

## 範例

取一個查詢，排序後的二元相關性標籤為 $(1, 0, 1, 0, 0, 1)$，其中 1 表示相關。在三個相關位置上的精確率分別為 $1/1$、$2/3$ 與 $3/6$。平均精確率為 $(1 + 2/3 + 1/2) / 3 \approx 0.72$。多個查詢的 MAP 就是這些值的平均。

## 性質與變體

- **二元相關性與召回率。** AP 除以 $R$（相關項目總數），而不是除以檢索到的數量。因此沒被檢索到的相關項目會拉低分數，使 MAP 對召回率敏感。
- **截斷變體。** MAP@$k$ 只計入前 $k$ 個結果中的相關項目。分母依慣例可為相關項目總數或 $k$，應說明採用的慣例。
- **幾何平均。** GMAP 取各查詢 AP 的幾何平均，對接近零的查詢懲罰更重。
- **限制。** MAP 假設判斷是完整的。未被標註的相關項目會被當作不相關，使分數偏低。

## 常見陷阱

- **查詢權重。** MAP 對每個查詢給予相同權重，因此少數有很多相關項目的查詢不會主導結果。應報告查詢數量。
- **判斷不完整。** 若有些相關項目沒有被標記，MAP 會被低估。這是測試集合的特性，不是排序本身的問題。

## 相關指標

[NDCG](ndcg.md)使用分級相關性，並依位置折損。家族概述見[排序指標](index.md)。

## 參考文獻

### 文章與文件

- Manning, C. D., Raghavan, P. & Schütze, H. *Evaluation of ranked retrieval results*, online edition of *Introduction to Information Retrieval*. https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-ranked-retrieval-results-1.html — 為單一排序列表定義平均精確率，MAP 即是對查詢取平均。
- scikit-learn contributors. *average_precision_score*. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.average_precision_score.html — 由分數計算平均精確率的 API 參考，以及其階梯式公式。

### 補充來源

- scikit-learn contributors. *Metrics and scoring: quantifying the quality of predictions*. https://scikit-learn.org/stable/modules/model_evaluation.html — 分類、迴歸與排序評分器的概述，以及各自的適用時機。
- Robertson, S. (2008). A new interpretation of average precision. 收於 *SIGIR 2008 論文集*。https://doi.org/10.1145/1390334.1390453 — 為平均精確率提出新的詮釋，並將其視為單一數字的檢索指標。
- Järvelin, K. & Kekäläinen, J. (2002). Cumulated gain-based evaluation of IR techniques. *ACM Transactions on Information Systems*。https://doi.org/10.1145/582415.582418 — 提出折扣累積增益，這是 NDCG 的基礎。
