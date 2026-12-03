---
related:
  - engineering/evaluation
tags:
  - evaluation
  - metrics
  - regression
translation_reviewed: 2026-11-15
---

# 均方根誤差

均方根誤差（RMSE）是預測值與真實值之差的平方之平均，再取平方根。它與[MAE](mae.md)一樣，與目標值的單位相同，但對大誤差的懲罰更重。

## 定義

$$\text{RMSE} = \sqrt{\frac{1}{n} \sum_{i=1}^{n} (\hat{y}_i - y_i)^2}$$

完美的模型得分為 0。取平方根是為了把數值換回目標值的單位。

## 動畫解讀：離群誤差為何放大 RMSE

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="RMSE 與 MAE 動畫；可聚焦並在窄螢幕水平捲動">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/outlier-mae-rmse-still.svg" data-motion-src="../../../../assets/concept-animations/outlier-mae-rmse-motion.svg" data-still-src="../../../../assets/concept-animations/outlier-mae-rmse-still.svg" alt="四個殘差維持一，第五個逐漸增加至六再下降，RMSE 比 MAE 對此變動更敏感。">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。GitHub 顯示靜態離群值案例；MkDocs 提供播放／暫停，窄螢幕可使用鍵盤水平捲動。* [完整 SVG 動畫](../../../../assets/concept-animations/outlier-mae-rmse-motion.svg)。

對**人工設定**的五個絕對殘差 $(1,1,1,1,d)$，當 $d$ 從 1 增加至 6 時，$\mathrm{MAE}=(4+d)/5$，但 $\mathrm{RMSE}=\sqrt{(4+d^2)/5}$。當 $d=6$，兩者分別為 $2$ 與 $\sqrt8\approx2.83$。圖右側數字是峰值而非連續更新的讀值，本例不是模型訓練結果。

### 互動實驗：離群殘差敏感度

<div data-regression-lab="outlier" data-lang="zh"></div>

可拖曳第五筆絕對殘差 $d$（1 至 6），或使用**上一步／下一步、播放／暫停、重設與速度選單**。圖中的 MAE 與 RMSE 依目前數值重新計算；兩者差距擴大的原因，是 $d^2$ 比 $d$ 成長得更快。滑桿與按鈕支援鍵盤操作，手機可在 680 px 圖面內水平捲動；系統設定減少動態效果時停用自動播放。**所有數值為人工示意，不是模型實測結果。** GitHub Markdown 不執行互動程式，但前方靜態 SVG 仍可直接理解。

下方的 **Σe²** 堆疊長條顯示 RMSE 公式在除以五、開平方根之前的平方誤差總和：藍色是四筆固定殘差的平方和 4，橘色是隨 $d$ 改變的 $d^2$。長條共用 0 至 40 的固定尺度；$d=1$ 時總和為 5，$d=6$ 時為 40。**這不是最終 RMSE 數值。**

## 動畫解讀：跨摺合併平方誤差

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="教學動畫；可聚焦並水平捲動">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/rmse-fold-pooling-still.svg" data-motion-src="../../../../assets/concept-animations/rmse-fold-pooling-motion.svg" data-still-src="../../../../assets/concept-animations/rmse-fold-pooling-still.svg" alt="兩個互斥的摺分別包含 2 與 8 筆觀測；第一摺平方誤差增加、第二摺不變，合併 RMSE 與各摺 RMSE 的算術平均不同。">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。GitHub 顯示靜態最終狀態；MkDocs 可播放／暫停，窄螢幕可聚焦並水平捲動。* [完整動畫](../../../../assets/concept-animations/rmse-fold-pooling-motion.svg) · [靜態預覽](../../../../assets/concept-animations/rmse-fold-pooling-still.svg).

考慮兩個互斥的摺，分別有 2 與 8 筆觀測，第一摺每筆絕對殘差為 $d$，第二摺為 1，均為**人工示意**。動畫讓 $d$ 從 1 增至 4 再返回。上方長條是平方誤差總和（SSE），而非 RMSE。若要計算全部十筆留出預測的 RMSE，須先合併平方誤差總和、除以總樣本數，再開平方根：$\mathrm{RMSE}_{\mathrm{pool}}=\sqrt{(2d^2+8)/10}$。各摺 RMSE 的等權平均則為 $(d+1)/2$。當 $d=4$，兩者分別為 2 與 2.5；依樣本數加權的各摺 RMSE 算術平均為 1.6，也不同。一般而言，互斥、非空且觀測值無權重的各摺滿足 $\mathrm{RMSE}_{\mathrm{pool}}=\sqrt{\sum_j n_j\mathrm{RMSE}_j^2/\sum_j n_j}$。若以摺為評估單位，各摺平均是另一種合理的估計目標，但不應稱為逐筆合併 RMSE。數值均為人工示意，不是模型實測結果。

## 動畫解讀：相同 RMSE，不同殘差結構

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="教學動畫；可聚焦並水平捲動">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/rmse-mean-error-decomposition-still.svg" data-motion-src="../../../../assets/concept-animations/rmse-mean-error-decomposition-motion.svg" data-still-src="../../../../assets/concept-animations/rmse-mean-error-decomposition-still.svg" alt="兩筆帶符號殘差從負 2 與正 2 變為皆為正 2；殘差變異數下降而平均殘差平方上升，RMSE 維持 2。">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。GitHub 顯示靜態最終狀態；MkDocs 可播放／暫停，窄螢幕可聚焦並水平捲動。* [完整動畫](../../../../assets/concept-animations/rmse-mean-error-decomposition-motion.svg) · [靜態預覽](../../../../assets/concept-animations/rmse-mean-error-decomposition-still.svg).

對帶符號殘差 $e_i=\hat y_i-y_i$，令其實證平均為 $\bar e$，以 $n$ 為分母的中心化變異數為 $v_e$。展開平方可得 $\mathrm{MSE}=v_e+\bar e^2$（不是以 $n-1$ 為分母的樣本變異數）。在**人工示意**動畫中，殘差為 $(b-a,b+a)$，其中 $b=4t/(1+t^2)$、$a=2(1-t^2)/(1+t^2)$，$t$ 由 0 移至 1 再返回。橘色虛線標記平均殘差 $b$。由於 $a^2+b^2=4$，MSE 固定為 4、RMSE 固定為 2；藍色中心化變異數從 4 降至 0，橘色平均殘差平方從 0 升至 4。端點為 $(-2,2)$ 與 $(2,2)$：前者沒有平均殘差，後者只有系統性偏移。非線性動畫軌跡由解析取樣點插值。單看 RMSE 無法區分兩者，亦應報告帶符號平均殘差並檢查殘差分布。這是有限資料集的恆等式，不是重複訓練模型的偏差－變異數分解，也不是模型實測結果。

## 動畫解讀：RMSE 的共同分母使殘差梯度彼此耦合

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="教學動畫；可聚焦並水平捲動">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/rmse-gradient-coupling-still.svg" data-motion-src="../../../../assets/concept-animations/rmse-gradient-coupling-motion.svg" data-still-src="../../../../assets/concept-animations/rmse-gradient-coupling-still.svg" alt="第一個正殘差固定為 1，第二個增至 4；第一個 RMSE 偏導數縮小而第二個增大。">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。GitHub 顯示靜態最終狀態；MkDocs 可播放／暫停，窄螢幕可聚焦並水平捲動。* [完整動畫](../../../../assets/concept-animations/rmse-gradient-coupling-motion.svg) · [靜態預覽](../../../../assets/concept-animations/rmse-gradient-coupling-still.svg).

令 R 為 n 個純量殘差 e_i（預測減目標）的 RMSE。當 R > 0 時，對各預測值的偏導數為 e_i/(nR)，而 MSE 的偏導數為 2e_i/n。在此**人工示意**的兩筆資料中，殘差為 (1,d)，d 由 1 增至 4 再返回。R = sqrt((1+d²)/2)；即使第一筆殘差固定，其 RMSE 偏導數仍從 0.5 降至 1/sqrt(34) ≈ 0.1715，第二筆則從 0.5 升至 4/sqrt(34) ≈ 0.6860。兩個梯度長條共用固定尺度。第一筆的 MSE 偏導數則始終為 1。因此，共同分母讓同一批次內各預測值的偏導數彼此耦合；改變批次組成可能改變其大小。所有殘差皆為零時，RMSE 範數不可微；實作可採明確約定或平滑處理。動畫使用解析取樣後線性插值，並非訓練軌跡或模型實測結果。

## 動畫解讀：平滑 RMSE 在零殘差附近的梯度

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="教學動畫；必要時聚焦並水平捲動">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/rmse-smoothed-cusp-still.svg" data-motion-src="../../../../assets/concept-animations/rmse-smoothed-cusp-motion.svg" data-still-src="../../../../assets/concept-animations/rmse-smoothed-cusp-still.svg" alt="單筆殘差、ε 為 0.5 時，原始符號導數在零點以空心端點表示，平滑後的梯度標記則連續穿越零點。">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。GitHub 顯示具代表性的靜態畫面；MkDocs 可使用播放／暫停。窄螢幕可將焦點移至圖片後水平捲動。* [完整動畫](../../../../assets/concept-animations/rmse-smoothed-cusp-motion.svg) · [靜態預覽](../../../../assets/concept-animations/rmse-smoothed-cusp-still.svg)。

對單筆**示意**帶符號殘差 $e=\hat y-y$，RMSE 等於 $|e|$，在 $e\ne0$ 時導數為 $\operatorname{sign}(e)$，在零點不可微。藍色虛線及空心端點表示左右極限，而非零點具有兩個導數。最佳化時可採用平滑替代損失 $R_\epsilon(e)=\sqrt{e^2+\epsilon^2}-\epsilon$，其中 $\epsilon>0$；減去 $\epsilon$ 使零殘差時損失為零，且不改變導數 $e/\sqrt{e^2+\epsilon^2}$。固定 $\epsilon=0.5$，橘色標記沿綠色梯度曲線由 $e=-2$ 移至 $e=2$ 再返回，連續穿越零點。對批次，對應的替代損失為 $\sqrt{\mathrm{MSE}+\epsilon^2}-\epsilon$，對每筆預測的偏導數為 $e_i/(n\sqrt{\mathrm{MSE}+\epsilon^2})$。原始 RMSE 僅在整個殘差向量為零時不可微，而不是任一殘差為零就不可微。平滑會改變目標函數並抑制小殘差梯度，不能當作標準 RMSE 評估值。圖中呈現梯度而非損失值，影格間由解析取樣點插值；未訓練任何模型。

## 解讀

平方使一個大小為 10 的誤差，其影響等同於一百個大小為 1 的誤差。因此 RMSE 對離群值與稀有的大誤差很敏感。它正是最小平方擬合所最小化的量，這也是它在迴歸訓練與預測中常見的原因。Willmott 與 Matsuura（2005）指出，RMSE 把平均誤差與誤差的變異混在一起，因此 RMSE 很大不一定表示平均誤差很大。

## 何時使用

當大誤差的代價特別高，或假設目標值的誤差大致為高斯分布時，使用 RMSE。若兩者結果不一致，應與 MAE 一起報告，因為兩者的差距顯示了少數大誤差對分數的影響有多大。

## 範例

取真實值 $(3, -0.5, 2, 7)$ 與預測值 $(2.5, 0, 2, 8)$，平方誤差為 $0.25, 0.25, 0, 1$，平均為 $0.375$，開根號後得到 RMSE $\approx 0.61$。RMSE 大於 MAE 的 0.5，因為平方後，單一誤差 1 的權重被放大了。

## 性質與變體

- **最小化者。** 使 RMSE（或等價的 MSE）最小的常數是目標值的平均數。
- **與 MAE 的關係。** 對同一組誤差，RMSE 永遠不小於 MAE，兩者相等僅當所有絕對誤差都相同。
- **變體。** 正規化 RMSE 會除以目標值的範圍或平均，以便跨資料集比較。MSE 是去掉開根號的同一量，處處平滑，因此常作為訓練損失。
- **限制。** 少數大誤差就可能主導數值，因此典型誤差很小時 RMSE 仍可能很差。

## 常見陷阱

- **離群值。** 少數極端誤差就可能主導 RMSE。應檢查誤差分布，而不只是摘要數字。
- **與 MAE 比較。** 同一資料上，RMSE 一定不小於 MAE，因此兩者不能當作同一個量來比較。

## 相關指標

[MAE](mae.md)是線性的對應指標。[R²](r-squared.md)則把誤差與基準相比。家族概述見[迴歸指標](index.md)。

## 參考文獻

### 文章與文件

- Willmott, C. J. & Matsuura, K. (2005). Advantages of the mean absolute error (MAE) over the root mean square error (RMSE) in assessing average model performance. *Climate Research* 30, 79–82. https://www.int-res.com/abstracts/cr/v30/n1/p79-82/ — 討論 RMSE 如何把平均誤差與誤差的變異混在一起。
- scikit-learn contributors. *root_mean_squared_error*. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.root_mean_squared_error.html — 均方根誤差的 API 參考，包括參數與範例。

### 補充來源

- scikit-learn contributors. *Metrics and scoring: quantifying the quality of predictions*. https://scikit-learn.org/stable/modules/model_evaluation.html — 分類、迴歸與排序評分器的概述，以及各自的適用時機。
- Murphy, K. P. *Probabilistic Machine Learning: An Introduction*. MIT Press, 2022. https://probml.github.io/pml-book/book1.html — 提供免費線上草稿的機率機器學習教科書。
- scikit-learn contributors. *mean_squared_error*. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.mean_squared_error.html — 均方誤差的 API 參考，即 RMSE 的平方形式，附有範例。
