---
related:
  - engineering/evaluation
tags:
  - evaluation
  - metrics
  - ranking
---

# NDCG

正規化折損累積增益（NDCG）對排序列表的評分方式是：把每個項目的相關性加總，依其在列表中出現的位置折損，最後除以同一組項目的最佳可能分數。它的值介於 0 與 1 之間。

## 定義

對一組預測分數，項目依分數排序。每個項目的貢獻是其真實相關性除以位置的對數，因此排在越後面的項目權重越小。折損累積增益（DCG）是這些貢獻的總和。NDCG 是把 DCG 除以理想 DCG，後者是依真實相關性排序所得的值。

在 scikit-learn 中，`ndcg_score` 接受真實相關性與預測分數，並可選擇截斷值 $k$，只計算前 $k$ 個項目（見參考文獻）。

## 解讀

NDCG 為 1.0 表示排序已是理想的。由於每個位置都有折損，把一個高度相關的項目從第 1 名移到第 5 名，代價比從第 50 名移到第 54 名更大。此指標可以使用分級的相關性（例如 0 到 10），這是 MAP 做不到的。

## 何時使用

在搜尋與推薦中比較排序時使用 NDCG，特別是當相關性有多個等級，或只有前幾名結果重要時。此時應設定截斷值 $k$，並一併報告。


## 視覺解讀：逐名次累積 NDCG

<div role="region" tabindex="0" aria-label="可水平捲動的排序指標視覺示範" style="width:100%;overflow-x:auto">
  <img data-source-asset-urls src="../../../../assets/concept-animations/ndcg-position-discount-still.svg" data-motion-src="../../../../assets/concept-animations/ndcg-position-discount-motion.svg" data-still-src="../../../../assets/concept-animations/ndcg-position-discount-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="NDCG：左右比較模型排序與理想排序，依序顯示每個名次的折損增益貢獻。">
</div>

*原創教學視覺，CC BY-SA 4.0。* 此原創連續動畫使用與上方範例相同的六個相關性等級 $(3,2,3,0,1,2)$。藍色長條是模型排序在各名次的線性折損貢獻 $\mathrm{rel}_i/\log_2(i+1)$；綠色是理想排序 $(3,3,2,2,1,0)$。橘色指示器沿名次移動，長條逐步伸展，最後得到 $\mathrm{DCG}=6.861$、$\mathrm{IDCG}=7.141$ 與 $\mathrm{NDCG}\approx0.961$。畫面底部顯示的是完整排序的**最終分數**，不是每一影格的中途累積值。這些數值是人工設計且可由公式重算的示意數值，並非實際搜尋系統的評測結果。

網站可使用播放／暫停按鈕（鍵盤 Enter／Space），啟用降低動態效果偏好時預設顯示靜態預覽；手機可聚焦圖像區後以方向鍵橫向捲動。GitHub 直接顯示靜態圖。 [靜態 SVG 預覽](../../../../assets/concept-animations/ndcg-position-discount-still.svg)；[完整 SVG 動畫](../../../../assets/concept-animations/ndcg-position-discount-motion.svg)。

## 視覺解讀：截斷名次改變排序器優劣

<div role="region" tabindex="0" aria-label="可水平捲動的排序指標視覺示範" style="width:100%;overflow-x:auto">
  <img data-source-asset-urls src="../../../../assets/concept-animations/ndcg-cutoff-reversal-still.svg" data-motion-src="../../../../assets/concept-animations/ndcg-cutoff-reversal-motion.svg" data-still-src="../../../../assets/concept-animations/ndcg-cutoff-reversal-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="兩個排序器排列相同的分級相關項目；截斷名次指示器選取 NDCG 分數，顯示優劣反轉。">
</div>

*原創教學視覺，CC BY-SA 4.0。* 兩個排序器排列相同六個項目：A 為 (3, 0, 0, 0, 2, 2)，B 為 (2, 3, 2, 0, 0, 0)。理想相關性順序為 (3, 2, 2, 0, 0, 0)。採線性增益時，截斷名次 1 的 A 較佳（1.000 對 0.667）；截斷名次 2 時 B 反超（0.913 對 0.704），至名次 6 仍領先（0.930 對 0.853）。橘色底帶涵蓋第 1 名至截斷名次，圖表中的橘色欄位與分數標記則同步切換整數截斷名次。折線僅輔助閱讀，不代表非整數名次的分數；縱軸為 0.5 至 1，以呈現差異。DCG 與理想 DCG 必須使用相同截斷名次；比較模型時應一併報告。數值皆為人工解析算例，非模型實測值。

網站可使用播放／暫停按鈕（鍵盤 Enter／Space），啟用降低動態效果偏好時預設顯示靜態預覽；手機可聚焦圖像區後以方向鍵橫向捲動。[靜態 SVG 預覽](../../../../assets/concept-animations/ndcg-cutoff-reversal-still.svg)；[完整 SVG 動畫](../../../../assets/concept-animations/ndcg-cutoff-reversal-motion.svg)。

## 視覺解讀：增益函數可反轉 NDCG 排名

<div role="region" tabindex="0" aria-label="可水平捲動的排序指標視覺示範" style="width:100%;overflow-x:auto">
  <img data-source-asset-urls src="../../../../assets/concept-animations/ndcg-gain-convention-still.svg" data-motion-src="../../../../assets/concept-animations/ndcg-gain-convention-motion.svg" data-still-src="../../../../assets/concept-animations/ndcg-gain-convention-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="固定的分級相關性排序；線性與指數增益之間切換時，增益及 NDCG 長條同步改變。">
</div>

*原創教學視覺，CC BY-SA 4.0。* 兩個排序器排列相同的四個相關性等級：A = (0, 3, 2, 1)，B = (1, 2, 0, 3)。使用全部四個名次及相同的對數位置折損。橘色增益長條共用固定 0–7 尺度。線性增益下 A 的 NDCG 為 0.6979、B 為 0.7463；指數增益下 A 為 0.6758、B 為 0.6289。為了教學，動畫連續混合兩種增益函數，每個取樣狀態以相同增益重新計算理想 DCG；正規化分數長條共用 0–1 尺度。靜態預覽為指數增益端點。比較時應同時報告增益慣例與截斷名次。中間的混合函數只是示意，並非標準評測慣例或模型實測。

網站可使用播放／暫停按鈕（鍵盤 Enter／Space），啟用降低動態效果偏好時預設顯示靜態預覽；手機可聚焦圖像區後以方向鍵橫向捲動。 [靜態 SVG 預覽](../../../../assets/concept-animations/ndcg-gain-convention-still.svg)；[完整 SVG 動畫](../../../../assets/concept-animations/ndcg-gain-convention-motion.svg)。

## 視覺解讀：相同預測分數跨越截斷名次

<div role="region" tabindex="0" aria-label="可水平捲動的排序指標視覺示範" style="width:100%;overflow-x:auto">
  <img data-source-asset-urls src="../../../../assets/concept-animations/ndcg-tied-cutoff-still.svg" data-motion-src="../../../../assets/concept-animations/ndcg-tied-cutoff-motion.svg" data-still-src="../../../../assets/concept-animations/ndcg-tied-cutoff-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="三個同分項目改變排序，前兩名截斷範圍與第四項固定；比較六種 NDCG 分數及平均值。">
</div>

*原創教學視覺，CC BY-SA 4.0。* 三個項目的預測分數同為 0.8，相關性等級為 3、1、0；第四個項目的分數為 0.2、等級為 2。採線性增益及截斷名次 2 時，理想排序前兩個等級為 3 與 2。橘色底帶涵蓋前兩名；橘框選取六種等機率排列之一（長條下方三位數代表同分項目的等級順序）。藍色長條為 NDCG，縱軸固定 0–1，綠色虛線為平均值約 0.510。等價地，前兩名的期望等級均為 4/3，理想 DCG 固定。Scikit-learn 的 `ndcg_score` 預設對同分取平均，`ignore_ties=True` 假設沒有同分（見參考文獻）。使用確定性的次要排序鍵是另一種慣例。動畫只在離散時間切換同分順序，不改變預測分數。數值皆為人工解析算例，非模型實測值。

網站可使用播放／暫停按鈕（鍵盤 Enter／Space），啟用降低動態效果偏好時預設顯示靜態預覽；手機可聚焦圖像區後以方向鍵橫向捲動。 [靜態 SVG 預覽](../../../../assets/concept-animations/ndcg-tied-cutoff-still.svg)；[完整 SVG 動畫](../../../../assets/concept-animations/ndcg-tied-cutoff-motion.svg)。

## 視覺解讀：理想排序集合與候選集合限定的 NDCG

<div role="region" tabindex="0" aria-label="可水平捲動的排序評估指標圖示" style="width:100%;overflow-x:auto">
  <img data-source-asset-urls src="../../../../assets/concept-animations/ndcg-candidate-pool-still.svg" data-motion-src="../../../../assets/concept-animations/ndcg-candidate-pool-motion.svg" data-still-src="../../../../assets/concept-animations/ndcg-candidate-pool-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="返回的前兩筆相關性等級固定；兩個未返回的已評判項目加入理想排序集合，使 IDCG 增大、NDCG 下降。">
</div>

*原創教學視覺，CC BY-SA 4.0.* 返回的前兩筆相關性等級維持 (1, 1)。採線性增益及截斷名次 2，將參考集合從 (1, 1) 擴展至 (1, 1, 2)，再到 (1, 1, 2, 3)，理想前兩筆依序為 (1, 1)、(2, 1)、(3, 2)。分子 DCG 維持 1.631，IDCG 則從 1.631 增至 2.631、4.262，因此 NDCG 從 1.000 降至 0.620、0.383。DCG 與 IDCG 長條共用 0–5 尺度，NDCG 使用 0–1 尺度。這裡改變的是評估參考集合，而非模型返回的排序。僅依候選集合正規化可以評估重新排序品質，卻可能掩蓋漏檢的相關項目；端到端檢索評估應使用共同的已評判參考集合，並註明其範圍。靜態圖顯示完整集合的情境。所有數值皆為教學算例，非模型實測值。

網站上可用播放／暫停按鈕（鍵盤 Enter／Space）。啟用減少動態效果偏好時預設顯示靜態圖。窄螢幕可聚焦圖示並用方向鍵水平捲動。 [GitHub 可讀靜態 SVG](../../../../assets/concept-animations/ndcg-candidate-pool-still.svg); [完整 SVG 動畫](../../../../assets/concept-animations/ndcg-candidate-pool-motion.svg).

## 範例

取六個項目，依模型排序後的分級相關性為 $(3, 2, 3, 0, 1, 2)$。折扣累積增益為 $\mathrm{DCG} = \sum_{i=1}^{6} \mathrm{rel}_i / \log_2(i + 1) \approx 6.86$。理想排序 $(3, 3, 2, 2, 1, 0)$ 的值為 $\mathrm{IDCG} \approx 7.14$，因此 NDCG 為 $6.86 / 7.14 \approx 0.96$。

## 性質與變體

- **增益與折扣。** 增益為相關性，折扣 $1 / \log_2(i + 1)$ 隨排名 $i$ 下降。Järvelin 與 Kekäläinen（2002）提出這一系列折扣累積增益。Scikit-learn 採用線性增益；網路搜尋常用指數增益 $2^{\mathrm{rel}} - 1$，更重視高等級的結果。
- **正規化。** 除以理想 DCG 後，同一組項目的最佳排序得 1，因此不同相關項目數的查詢之間可以比較。
- **截斷變體。** NDCG@$k$ 只在前 $k$ 個位置上計算 DCG 與理想 DCG，因此只衡量列表的前段。
- **限制。** 折扣的底數與增益函數都是慣例。兩篇論文報告的「NDCG」可能使用不同定義，因此應說明公式。

## 常見陷阱

- **依查詢正規化。** NDCG 先對每個查詢計算，再取平均。沒有相關項目的查詢需要說明採用的慣例。
- **截斷值。** $k = 10$ 與考慮所有項目的結果，回答的是不同問題。應連同分數一起報告截斷值。

## 相關指標

[MAP](map.md)使用二元相關性，並對相關項目的精確率取平均。家族概述見[排序指標](index.md)。

## 參考文獻

### 文章與文件

- scikit-learn contributors. *ndcg_score*. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.ndcg_score.html — API 參考，給出定義、前 $k$ 名選項與範例。
- Manning, C. D., Raghavan, P. & Schütze, H. *Evaluation of ranked retrieval results*, online edition of *Introduction to Information Retrieval*. https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-ranked-retrieval-results-1.html — 說明排序檢索的評估，這是發展折損增益指標的情境。

### 補充來源

- scikit-learn contributors. *Metrics and scoring: quantifying the quality of predictions*. https://scikit-learn.org/stable/modules/model_evaluation.html — 分類、迴歸與排序評分器的概述，以及各自的適用時機。
- scikit-learn contributors. *average_precision_score*. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.average_precision_score.html — 由預測分數計算平均精確率的 API 參考，附階梯式公式。
- Wang, Y., Wang, L., Li, Y., He, D., Chen, W. & Liu, T.-Y. (2013). A theoretical analysis of NDCG type ranking measures. arXiv:1304.6480. https://arxiv.org/abs/1304.6480 — 對 NDCG 類排序指標及其位置折扣的理論分析。
