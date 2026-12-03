---
related:
  - engineering/evaluation
tags:
  - evaluation
  - metrics
  - regression
translation_reviewed: 2026-11-15
---

# 平均絕對誤差

平均絕對誤差（MAE）是預測值與真實值之差的絕對值之平均。它與目標值的單位相同，並且對每一單位的誤差一視同仁，無論誤差大小。

## 定義

$$\text{MAE} = \frac{1}{n} \sum_{i=1}^{n} |\hat{y}_i - y_i|$$

完美的模型得分為 0。這個數值代表典型的誤差大小，因此 MAE 為 2 表示預測平均差 2 個單位。

## 動畫解讀：線性誤差與平方誤差的差異

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="MAE 與 RMSE 動畫；可聚焦此圖並在窄螢幕水平捲動">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/outlier-mae-rmse-still.svg" data-motion-src="../../../../assets/concept-animations/outlier-mae-rmse-motion.svg" data-still-src="../../../../assets/concept-animations/outlier-mae-rmse-still.svg" alt="五個絕對殘差中，四個固定為一，第五個從一增加到六再返回；MAE 的增幅小於 RMSE。">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。GitHub 顯示高誤差狀態的靜態圖；MkDocs 網站可播放或暫停，手機版可聚焦後水平捲動。* [完整 SVG 動畫](../../../../assets/concept-animations/outlier-mae-rmse-motion.svg)。

在**人工示意**的五筆資料中，四個絕對殘差固定為 1，最後一筆從 1 連續增加到 6，再返回 1。MAE 由 $1$ 線性上升至 $(4+6)/5=2$；RMSE 則從 $1$ 上升至 $\sqrt{(4+6^2)/5}=\sqrt8\approx2.83$。右側數字是**峰值**，不是即時量測讀值；此處沒有訓練或評測模型。

### 互動實驗：離群殘差敏感度

<div data-regression-lab="outlier" data-lang="zh"></div>

可拖曳第五筆絕對殘差 $d$（1 至 6），或使用**上一步／下一步、播放／暫停、重設與速度選單**。圖中的 MAE 與 RMSE 依目前數值重新計算；兩者差距擴大的原因，是 $d^2$ 比 $d$ 成長得更快。滑桿與按鈕支援鍵盤操作，手機可在 680 px 圖面內水平捲動；系統設定減少動態效果時停用自動播放。**所有數值為人工示意，不是模型實測結果。** GitHub Markdown 不執行互動程式，但前方靜態 SVG 仍可直接理解。

下方的 **Σe²** 堆疊長條顯示 RMSE 公式在除以五、開平方根之前的平方誤差總和：藍色是四筆固定殘差的平方和 4，橘色是隨 $d$ 改變的 $d^2$。長條共用 0 至 40 的固定尺度；$d=1$ 時總和為 5，$d=6$ 時為 40。**這不是最終 RMSE 數值。**

## 動畫解讀：中位數與平均數

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="教學動畫；可聚焦並水平捲動">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/mae-median-mean-still.svg" data-motion-src="../../../../assets/concept-animations/mae-median-mean-motion.svg" data-still-src="../../../../assets/concept-animations/mae-median-mean-still.svg" alt="五個目標值為 1、2、3、4、15；常數預測從 3 移到 5，MAE 增加但 RMSE 降低。">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。GitHub 顯示靜態最終狀態；MkDocs 可播放／暫停，窄螢幕可聚焦並水平捲動。* [完整動畫](../../../../assets/concept-animations/mae-median-mean-motion.svg) · [靜態預覽](../../../../assets/concept-animations/mae-median-mean-still.svg).

對五個**人工示意**目標值 (1, 2, 3, 4, 15)，中位數為 3，平均數為 5。將共同的常數預測從 3 移到 5 再返回。MAE 由 16/5 = 3.2 增至 20/5 = 4，平方誤差總和則由 150 降至 130，因此 RMSE 從 sqrt(30) 降至 sqrt(26)。兩個指標長條共用 0–6 尺度；圖中文字是端點比較，並非即時讀值。移動預測會改變它與左右兩側觀測值的絕對距離，因此中位數可最小化絕對損失；平均數則因帶符號的殘差總和為零而最小化平方損失。這是人工目標值的常數預測比較，不是訓練軌跡或模型實測表現。對條件點預測而言，在相關期望存在時，對應的母體最佳解分別為條件中位數及條件平均數。

## 動畫解讀：相同絕對誤差，不同相對誤差

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="教學動畫；可聚焦並水平捲動">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/mae-mape-denominator-still.svg" data-motion-src="../../../../assets/concept-animations/mae-mape-denominator-motion.svg" data-still-src="../../../../assets/concept-animations/mae-mape-denominator-still.svg" alt="兩筆預測均比正目標值大 1；第二筆目標從 8 縮小至 2，MAE 固定但 MAPE 上升。">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。GitHub 顯示靜態最終狀態；MkDocs 可播放／暫停，窄螢幕可聚焦並水平捲動。* [完整動畫](../../../../assets/concept-animations/mae-mape-denominator-motion.svg) · [靜態預覽](../../../../assets/concept-animations/mae-mape-denominator-still.svg).

考慮兩筆**人工示意**的正目標值 $(8,s)$ 與預測值 $(9,s+1)$，讓 $s$ 從 8 降至 2 再返回。兩筆帶符號殘差皆為 +1，因此 MAE 固定為 1。平均絕對百分比誤差（MAPE）為 $50(1/8+1/s)\%$，從 12.5% 升至 31.25%。堆疊長條的每段表示該筆資料對平均值的貢獻（百分點）：第一筆固定為 6.25，第二筆從 6.25 增至 25。圖中數字為端點比較，並非即時讀值。以目標值絕對值為分母，等同以目標值大小的倒數加權絕對誤差再取平均，因此小目標值的影響較大。目標值為零時原始數學式無定義，故動畫不移至零。這是人工資料集的比較，不是模型實測表現。

## 動畫解讀：MAE 的最佳解可以是一整段區間

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="教學動畫；可聚焦並水平捲動">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/mae-median-interval-still.svg" data-motion-src="../../../../assets/concept-animations/mae-median-interval-motion.svg" data-still-src="../../../../assets/concept-animations/mae-median-interval-still.svg" alt="四個目標值為 1、3、5、9；預測由 2 移至 6，MAE 曲線在 3 至 5 之間保持水平。">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。GitHub 顯示靜態最終狀態；MkDocs 可播放／暫停，窄螢幕可聚焦並水平捲動。* [完整動畫](../../../../assets/concept-animations/mae-median-interval-motion.svg) · [靜態預覽](../../../../assets/concept-animations/mae-median-interval-still.svg).

對四個**人工示意**目標值 (1, 3, 5, 9)，將共同預測值由 2 移至 6 再返回。在 [3, 5] 內，預測值兩側各有兩筆目標（端點允許相等），絕對距離總和為 10，MAE 固定為 2.5。區間之外的損失較大，例如預測為 2 或 6 時 MAE 為 3。陰影表示完整的最小化解區間，而非不確定性區間。一般而言，偶數筆等權觀測的兩個中央順序統計量之間，任一點皆可最小化絕對損失；兩者的算術平均只是其中一個解。曲線僅顯示動畫掃過的範圍，而非整條實數軸。數值為人工算例，不是模型實測結果。

## 動畫解讀：樣本權重可以改變絕對損失的最佳解

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="教學動畫；必要時聚焦並水平捲動">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/mae-weighted-median-still.svg" data-motion-src="../../../../assets/concept-animations/mae-weighted-median-motion.svg" data-still-src="../../../../assets/concept-animations/mae-weighted-median-still.svg" alt="目標值 1、4、7 的正規化累積權重隨最後一筆權重增加而改變，跨越 50% 的位置由 4 移至 7。">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。GitHub 顯示具代表性的靜態畫面；MkDocs 可使用播放／暫停。窄螢幕可將焦點移至圖片後水平捲動。* [完整動畫](../../../../assets/concept-animations/mae-weighted-median-motion.svg) · [靜態預覽](../../../../assets/concept-animations/mae-weighted-median-still.svg)。

取**示意**目標值 $(1,4,7)$ 與正權重 $(1,1,w)$，最小化加權絕對損失：

$$L(c)=\frac{\sum_{i=1}^3 w_i|y_i-c|}{2+w}$$

綠色階梯代表正規化累積權重（不是損失曲線），橘色虛線標示 50%。當 $w$ 由 1 增加到 4 再返回時，目標值 1、4 處的累積比例分別為 $1/(2+w)$ 與 $2/(2+w)$。最佳解的嚴格左側與嚴格右側各自都不超過總權重的一半，此時向左或向右微移都無法降低損失。當 $1\le w<2$，唯一最佳解為 4；當 $w=2$，$[4,7]$ 內所有值皆為最佳解；當 $w>2$，唯一最佳解為 7。首次達到 50% 的位置是較小的加權中位數，但不一定是唯一最佳解。圖下方標籤為端點比較，中間高度由解析取樣點插值。這是人工設定權重的目標函數示意，而非模型實測結果。

## 解讀

由於 MAE 隨每個誤差線性增長，每筆誤差依其大小按比例影響結果，但足夠大的誤差仍可能主導分數。最佳常數預測為目標值的中位數，因此以 MAE 訓練的模型會預測接近條件中位數的值，而不是平均值。Willmott 與 Matsuura（2005）主張，這使 MAE 成為衡量平均模型表現較自然的指標。

## 何時使用

當誤差的代價與誤差大小成正比，而且結果需要以目標值的單位回報時，使用 MAE。若目標值中的離群值是真實存在的，但不應主導分數，MAE 也是合理的預設選擇。

## 範例

取真實值 $(3, -0.5, 2, 7)$ 與預測值 $(2.5, 0, 2, 8)$。絕對誤差為 $0.5, 0.5, 0, 1$，因此 MAE 為其平均 $0.5$。最大的誤差 1 所貢獻的，等於兩個 0.5 誤差的總和。

## 性質與變體

- **最小化者。** 使平均絕對誤差最小的常數是目標值的中位數，而使平方誤差最小的常數是平均數。因此 MAE 反映的是典型誤差，而非平均誤差。
- **單位與穩健性。** MAE 與目標值的單位相同，且隨誤差大小線性增加，因此相較於平方損失，單一離群值的影響較小，但其對 MAE 的影響並沒有上界。
- **相對變體。** MAPE 把每個誤差除以真實值：$\frac{100\%}{n}\sum |y - \hat y| / |y|$。目標值為零時未定義；它也不對稱，低估的誤差最多為 100%，高估則無上限。
- **限制。** MAE 依賴尺度，若要比較以不同單位衡量的目標，需先做正規化。

## 常見陷阱

- **尺度。** 不同單位的目標值之間不能比較 MAE。應將目標值正規化，或改用如 [R²](r-squared.md) 這類相對指標來跨任務比較。
- **接近零的目標值。** 以 MAE 為基礎的相對誤差，在真實值接近零時需要小心；絕對形式可以避開這個問題，但看不出比例上的誤差。

## 相關指標

[RMSE](rmse.md) 是平方誤差的對應指標，對大誤差的懲罰更重。家族概述見[迴歸指標](index.md)。

## 參考文獻

### 文章與文件

- Willmott, C. J. & Matsuura, K. (2005). Advantages of the mean absolute error (MAE) over the root mean square error (RMSE) in assessing average model performance. *Climate Research* 30, 79–82. https://www.int-res.com/abstracts/cr/v30/n1/p79-82/ — 主張以 MAE 衡量平均模型誤差。
- scikit-learn contributors. *mean_absolute_error*. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.mean_absolute_error.html — 迴歸損失的 API 參考，附有範例。

### 補充來源

- scikit-learn contributors. *Metrics and scoring: quantifying the quality of predictions*. https://scikit-learn.org/stable/modules/model_evaluation.html — 分類、迴歸與排序評分器的概述，以及各自的適用時機。
- scikit-learn contributors. *mean_squared_error*. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.mean_squared_error.html — 均方誤差的 API 參考，即 RMSE 的平方形式，附有範例。
- Murphy, K. P. *Probabilistic Machine Learning: An Introduction*. MIT Press, 2022. https://probml.github.io/pml-book/book1.html — 提供免費線上草稿的機率機器學習教科書。
