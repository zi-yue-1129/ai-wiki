---
translation_reviewed: 2026-10-30
---

# 溫度縮放

溫度縮放是一種事後校準方法，在 softmax 之前，把神經網路的 logits 除以一個學得的純量，也就是溫度。它不改變預測的標籤，只調整機率的信心程度。本頁是[不確定性量化與校準](index.md)的一部分。

## 概述

以交叉熵損失訓練的現代神經網路，即使準確，在測試資料上往往也過度自信。Guo 等人（2017）發現，校準偏差隨模型大小與深度增加，而以保留資料擬合的單一純量就能修正大部分偏差。溫度縮放是最簡單的此類修正，以其成本而言很難被超越。

## 關鍵概念

- **Logits**：網路在 softmax 之前產生的未正規化分數 \(z\)。
- **溫度**：一個正的純量 \(T\)。大於一的值使分布變得平滑，小於一的值則使其變得尖銳。
- **負對數概似（NLL）**：在保留集上最小化的損失，用來擬合 \(T\)。
- **事後**：在訓練之後套用，因此不改變網路的權重。

## 運作方式

校準後的機率為

\[
\hat p_k = \frac{\exp(z_k/T)}{\sum_j \exp(z_j/T)}.
\]

參數 \(T\) 的選擇使驗證集上標籤的 NLL 最小。由於把所有 logits 除以同一個正數不會改變它們的排序，預測的類別以及準確率都不會改變，只有信心程度改變。Guo 等人（2017）以簡單的一維最佳化來擬合 \(T\)，並報告它在影像基準上大幅降低深度網路的期望校準誤差。


<div class="reviewed-motion-scroll" tabindex="0" style="max-width:100%;overflow-x:auto" role="region" aria-label="溫度縮放動畫">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/temperature-softmax-still.svg" data-motion-src="../../../../assets/concept-animations/temperature-softmax-motion.svg" alt="固定示意 logits 為 A=3、B=1、C=0；溫度從 0.5 上升至 2 再下降時，softmax 機率長條連續變化，但預測類別始終為 A。" width="640" height="360">
</div>
</div>

*原創教學動畫（CC BY-SA 4.0）。* 以固定示意 logits（3、1、0）計算溫度由 0.5 增至 2 再返回時的 softmax 機率。動畫計算 41 個精確取樣點，點與點之間採視覺插值，**插值影格不是額外的模型運算結果**；所有正溫度下的 argmax 均為 A。**數值並非實際模型輸出，也不是透過驗證集擬合的校準溫度。** MkDocs 網站可播放／暫停；[GitHub 靜態預覽](../../../../assets/concept-animations/temperature-softmax-still.svg) 顯示 T=1。手機可水平捲動查看原尺寸圖。理論來源見參考文獻中的 Guo 等人（2017）。

### 擬合溫度：逆溫度下的凸目標函數

驗證集目標函數對逆溫度 $\beta=1/T>0$ 為凸函數，但對 $T$ 本身不一定為凸函數。固定 logits 時，每筆樣本的損失為 $\beta z$ 的 log-sum-exp 減去真實類別的線性項；二階導數為縮放後 softmax 分布下 logits 的變異數，因此非負。

考慮四筆人工設定的二元分類驗證樣本，每筆最高 logit 與另一個 logit 的差皆為 $\log 3$，其中三筆預測正確、一筆錯誤。信心為 $p(\beta)=1/(1+3^{-\beta})$。以自然對數計算的平均負對數概似（nats）為

$$
L(\beta)=\log(1+3^{-\beta})+\frac{\beta\log3}{4}.
$$

其導數為 $(p(\beta)-3/4)\log3$，所以最小值位於 $\beta=1$（即 $T=1$），此時 $p=0.75$、$L\approx0.562335$。曲線上的 $\beta=0$ 表示均勻分布的極限，而非有限溫度。這是目標函數的解析示意掃描，不是梯度下降軌跡或實際校準結果。

<div class="reviewed-motion-scroll" tabindex="0" style="max-width:100%;overflow-x:auto" role="region" aria-label="逆溫度驗證集目標函數">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/temperature-inverse-nll-still.svg" data-motion-src="../../../../assets/concept-animations/temperature-inverse-nll-motion.svg" data-still-src="../../../../assets/concept-animations/temperature-inverse-nll-still.svg" alt="負對數概似標記沿凸曲線掃描後返回逆溫度一，信心長條隨之變化，觀測準確率固定為零點七五。" width="640" height="360">
</div>
</div>

[GitHub 靜態預覽](../../../../assets/concept-animations/temperature-inverse-nll-still.svg).

*原創教學動畫（CC BY-SA 4.0）。* 標記與預測信心長條同步變化，固定的觀測準確率長條與最小值虛線提供參照。取樣值由解析式計算，中間影格為視覺插值。MkDocs 網站可播放／暫停；窄螢幕可水平捲動。驗證集 NLL 擬合方法見參考文獻 Guo 等人（2017）。

### 單筆樣本的 argmax 與跨樣本信心排序

正溫度縮放保留**同一筆樣本內**的 logit 排序，但不一定保留不同多類別樣本之間的最大 softmax 機率排序。例如，固定示意 logits 為 A = (0, −1, −1) 與 B = (0, −0.5, −4)，兩筆始終預測第一類。T = 0.25 時 A 的信心較高；T = 4 時 B 的信心較高。所有非最高 logit 都會影響 softmax 分母。因此，多類別模型若以最高信心進行選擇性預測，可能改變排序，即使一般 argmax 準確率維持不變。二元分類則不同：固定正溫度時，最大信心是絕對 logit 差距的單調函數。

<div class="reviewed-motion-scroll" tabindex="0" style="max-width:100%;overflow-x:auto" role="region" aria-label="多類別跨樣本信心排序反轉">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/temperature-confidence-order-still.svg" data-motion-src="../../../../assets/concept-animations/temperature-confidence-order-motion.svg" data-still-src="../../../../assets/concept-animations/temperature-confidence-order-still.svg" alt="兩條最高類別機率曲線隨溫度增加而交叉，長條同步改變排序，但兩筆樣本皆維持第一類為 argmax。" width="640" height="360">
</div>
</div>

[GitHub 靜態預覽](../../../../assets/concept-animations/temperature-confidence-order-still.svg).

*原創教學動畫（CC BY-SA 4.0）。* 兩個不同顏色的標記沿對應 softmax 信心曲線移動，垂直游標使兩者對齊於相同溫度。長條使用相同機率尺度。固定示意 logits 與 0.25 至 4 的 31 個取樣溫度不是模型實測值，中間影格為插值。網站可播放／暫停，窄螢幕可水平捲動。靜態回退圖顯示 T = 4。


## 變體

- **向量縮放**為每個類別使用各自的尺度與偏置，較有彈性，但需要更多資料。
- **矩陣縮放**對 logits 使用完整的線性映射，是此族中表達力最強的，也最容易過擬合。
- **直方圖分箱**擬合一個從信心到準確率的分段常數映射，是非參數的替代方法。
- **Platt 縮放**對分類器分數擬合一個邏輯映射，是參數化的替代方法，常用於二元任務。Lin 等人（2007）為其擬合給出數值穩定的演算法。

## 結果與限制

- 成本低、只有一個參數，且不改變分類器的預測，因此很容易部署。
- 它是全域的修正，無法修正隨類別或輸入而異的校準偏差。
- 它需要一個與測試分布相似的保留集，在分布偏移下效果較差。
- 當測試資料與校準資料不同時，其效益可能較弱，因為擬合得到的溫度假設兩者相似。

## 應用

- **部署分類器**：不需重新訓練，即可修正已訓練網路的信心程度。
- **基準比較**：影像分類器校準研究中的標準基準。
- **決策門檻**：校準後，對預測機率設定的門檻才有意義。

## 開放問題

- 分布偏移下的校準只得到部分解決，在某一分布上擬合的單一溫度可能無法遷移。
- 校準方法是否同樣有助於語言模型與其他大型生成式模型，仍是待實證的問題。

## 參考文獻

### 奠基性論文

- Guo, C., Pleiss, G., Sun, Y. & Weinberger, K. Q. (2017). On calibration of modern neural networks. In *Proceedings of the 34th International Conference on Machine Learning*, PMLR 70. https://proceedings.mlr.press/v70/guo17a.html — 為神經網路提出溫度縮放，並與其他校準方法比較。
- Brier, G. W. (1950). Verification of forecasts expressed in terms of probability. *Monthly Weather Review* 78(1), 1–3. https://doi.org/10.1175/1520-0493(1950)078<0001:VOFEIT>2.0.CO;2 — 提出機率預測的適當評分規則，是校準的對應指標。
- Zadrozny, B. & Elkan, C. (2002). Transforming classifier scores into accurate multiclass probability estimates. In *Proceedings of the 8th ACM SIGKDD International Conference on Knowledge Discovery and Data Mining*, 694–699. https://doi.org/10.1145/775047.775151 — 為多類別問題引入分類器分數的保序與分箱校準。
- Niculescu-Mizil, A. & Caruana, R. (2005). Predicting good probabilities with supervised learning. In *Proceedings of the 22nd International Conference on Machine Learning*, 625–632. https://doi.org/10.1145/1102351.1102430 — 比較分類器的校準方法，包括 Platt 縮放與等張迴歸。

### 綜述與教科書
- Lin, H.-T., Lin, C.-J. & Weng, R. C. (2007). A note on Platt's probabilistic outputs for support vector machines. *Machine Learning* 68(3), 267–276. https://doi.org/10.1007/s10994-007-5018-6 — 為 Platt 的 sigmoid 校準給出數值穩定的擬合演算法。

- DeGroot, M. H. & Fienberg, S. E. (1983). The comparison and evaluation of forecasters. *The Statistician* 32(1/2), 12–22. https://doi.org/10.2307/2987588 — 定義機率預測的校準。
- Murphy, K. P. (2022). *Probabilistic Machine Learning: An Introduction*. MIT Press. https://github.com/probml/pml-book — Murphy 教科書系列的儲存庫；涵蓋校準與事後方法。
- Gal, Y. & Ghahramani, Z. (2016). Dropout as a Bayesian approximation: representing model uncertainty in deep learning. In *Proceedings of the 33rd International Conference on Machine Learning*, PMLR 48. https://proceedings.mlr.press/v48/gal16.html — 為同類網路提供另一種不確定性的途徑。
