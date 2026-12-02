---
translation_reviewed: 2026-11-12
---

# 深度集成

深度集成獨立訓練數個神經網路，每個網路使用不同的隨機初始化與資料順序，然後平均它們的預測分布。成員之間預測的分散程度可以估計不確定性。本頁是[不確定性量化與校準](index.md)的一部分。

## 概述

平均多個模型通常能提升準確率，這是早期神經網路集成研究的既有結論（Hansen 與 Salamon，1990）。Lakshminarayanan 等人（2017）指出，以適當評分規則訓練的網路集成，也能給出校準良好的不確定性，包括對遠離訓練資料的輸入。此方法不需改變架構，實作也簡單。

## 關鍵概念

- **集成成員**：一個擁有自己隨機初始化與訓練順序的網路。
- **混合預測**：各成員預測分布的平均，即 \(p(y\mid x)=\frac{1}{M}\sum_m p_m(y\mid x)\)。
- **分歧**：成員之間的差異，在不熟悉的資料上通常較大。
- **適當評分規則**：負對數概似，它使每個成員學會回報校準後的機率。

## 運作方式

在相同資料上訓練 \(M\) 個網路，各自使用不同的隨機種子。對新輸入，平均它們預測的分布。這個平均就是集成的預測，其熵或成員之間的分歧可作為不確定性的度量。Lakshminarayanan 等人（2017）還加入對抗訓練以鼓勵平滑性，並在迴歸中讓每個成員同時輸出平均值與變異數。

Fort、Hu 與 Lakshminarayanan（2019）認為，集成成員的多樣性來自它們位於損失地形的不同盆地中，這也解釋了為何獨立訓練的網路比同一次訓練的網路更容易分歧。


<div style="max-width:100%;overflow-x:auto" tabindex="0" role="group" aria-label="深度集成機率平均與成員分歧動畫">
<div style="width:720px">
<img data-source-asset-urls src="../../../../assets/concept-animations/deep-ensemble-spread-still.svg" data-motion-src="../../../../assets/concept-animations/deep-ensemble-spread-motion.svg" data-still-src="../../../../assets/concept-animations/deep-ensemble-spread-still.svg" alt="三個假設分類器對兩種輸入各產生機率；較一致的 0.72、0.76、0.80 平均為 0.76，分歧較大的 0.20、0.50、0.80 平均為 0.50。" width="720" height="400">
</div>
</div>

*原創教學動畫（CC BY-SA 4.0）。* 不同顏色的點是**獨立集成成員的預測，不是訓練軌跡**。第一種示意輸入得到 (0.72, 0.76, 0.80)，平均 0.76、成員分歧小；第二種得到 (0.20, 0.50, 0.80)，平均 0.50、成員分歧較大。點沿機率軸移動後才顯示成員範圍與集成平均。**上述數值完全為人工示意，非模型實測**。成員分歧可作為不確定性的經驗線索，但不等同已校準的認知不確定性後驗，也不保證能偵測分布外資料。MkDocs 網站可用 Play／Pause；[GitHub 靜態預覽](../../../../assets/concept-animations/deep-ensemble-spread-still.svg)呈現兩組完整比較。窄螢幕可水平捲動。依據 References 中的 Lakshminarayanan 等人（2017）。

點在抵達前的位置只是由來源送入圖表的閱讀引導，不是中間預測機率；抵達後才顯示平均與最小至最大值的範圍，該範圍不是信賴區間。兩列是不同輸入，不能把列間差異解讀為只改變分歧的控制實驗。聚焦圖框後可用左右方向鍵捲動。

### 迴歸：預測變異數分解

對具有平均數 $\mu_m$ 與變異數 $\sigma_m^2$ 的等權重預測分布，全變異數定律給出精確的混合變異數：

$$
\begin{aligned}
\bar\mu &= \frac{1}{M}\sum_m\mu_m,\\
\operatorname{Var}(Y\mid x)&=\frac{1}{M}\sum_m\sigma_m^2\\
&\quad+\frac{1}{M}\sum_m(\mu_m-\bar\mu)^2.
\end{aligned}
$$

<div class="reviewed-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="group" aria-label="集成預測變異數分解動畫">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/ensemble-regression-variance-still.svg" data-motion-src="../../../../assets/concept-animations/ensemble-regression-variance-motion.svg" data-still-src="../../../../assets/concept-animations/ensemble-regression-variance-still.svg" alt="兩組等權重高斯集成的平均皆為零、變異數皆為二；第一組平均相同、成員變異數皆為二，第二組平均為負一與一、變異數皆為一。先累積成員內變異，再累積成員間變異。" width="640" height="360">
</div>
</div>

[GitHub 靜態預覽](../../../../assets/concept-animations/ensemble-regression-variance-still.svg).

藍色區間表示成員平均數 ± 一個標準差，虛線中心為零。上列平均數 (0,0)、變異數 (2,2)，得到 2+0=2；下列平均數 (-1,1)、變異數 (1,1)，得到 1+1=2。兩組混合分布的前兩階動差相同，但分布不一定相同。藍綠色長條先累積平均成員變異數，再加入橘色成員平均數之間的變異數；中間長度僅為閱讀引導，不是部分推論結果。此為 Lakshminarayanan 等人（2017）使用的變異數公式，輸入為人工示意。

以動差配對的高斯分布近似混合分布時，並不保證兩者相同。本例上列混合分布的四階原點動差為 12，下列為 10；平均數為 $\mu$、變異數為 $v$ 的高斯分布，其四階原點動差為 $\mu^4+6\mu^2v+3v^2$。因此即使平均數與變異數相同，混合密度與尾端機率仍可能不同；圖中各成員的區間並非混合分布的可信區間。

### 分類：預測熵與成員分歧

令 $q_m$ 為各成員的類別分布，$\bar q=M^{-1}\sum_m q_m$。以二為對數底數，

$$
\begin{aligned}
H(\bar q)&=\frac{1}{M}\sum_m H(q_m)\\
&\quad+\frac{1}{M}\sum_m D_{\mathrm{KL}}(q_m\Vert\bar q).
\end{aligned}
$$

<div class="reviewed-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="group" aria-label="集成預測熵分解動畫">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/ensemble-predictive-entropy-still.svg" data-motion-src="../../../../assets/concept-animations/ensemble-predictive-entropy-motion.svg" data-still-src="../../../../assets/concept-animations/ensemble-predictive-entropy-still.svg" alt="兩組二元分類集成的第一類平均機率皆為二分之一。第一組成員皆預測二分之一；第二組分別預測 0.1 與 0.9。平均成員熵與 Jensen-Shannon 分歧皆合計為一位元。" width="640" height="360">
</div>
</div>

[GitHub 靜態預覽](../../../../assets/concept-animations/ensemble-predictive-entropy-still.svg).

深藍色代表第一類機率，淺藍色為其補數。上列成員機率 (0.5,0.5) 得到 1+0=1 位元；下列機率 (0.1,0.9) 得到約 0.469+0.531=1 位元。兩者混合熵相同，但成員分歧不同。第二項是等權重 Jensen–Shannon 散度，亦即均勻選取的成員索引與從該成員抽取的類別標籤之間的互資訊，不必然等同於貝氏參數後驗下的互資訊。動畫依序累積熵與分歧長條；數值為固定解析算例，非神經網路實測。若無額外假設，兩種分解都不能保證各分量是已校準的偶然不確定性或認知不確定性估計。

評估已觀察到的類別時也必須區分兩者。若觀測標籤為第一類，兩組混合預測的負對數概似皆為 $-\ln(0.5)\approx0.693$ nats。下列的平均成員負對數概似則為 $-[\ln(0.1)+\ln(0.9)]/2\approx1.204$ nats，並非混合分布的損失。計算混合分布的評分時必須先平均機率再取對數；在各機率皆為正值時，Jensen 不等式保證混合損失不大於成員損失的平均。這是針對單一固定觀測標籤的比較，不是校準保證。

### 誤差相關性與平均的效益

假設在指定的輸入與目標分布下，各成員的純量預測誤差具有相同變異數 $v$，且任兩成員的誤差相關係數皆為 $\rho$。其算術平均誤差的變異數為

$$
\operatorname{Var}(\bar e)=v\left[\frac1M+\rho\left(1-\frac1M\right)\right].
$$

<div class="reviewed-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="group" aria-label="集成誤差相關性與變異數">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/ensemble-correlated-errors-still.svg" data-motion-src="../../../../assets/concept-animations/ensemble-correlated-errors-motion.svg" data-still-src="../../../../assets/concept-animations/ensemble-correlated-errors-still.svg" alt="成員誤差變異數為一，成員數依序為一、二、四、八；獨立基準由一縮至八分之一，相關係數為二分之一時額外共變異數項使總變異數依序為一、0.75、0.625、約 0.563。" width="640" height="360">
</div>
</div>

[GitHub 靜態預覽](../../../../assets/concept-animations/ensemble-correlated-errors-still.svg).

藍綠色長條是誤差獨立時的變異數，橘色延伸區段是 $\rho=0.5$ 時額外的共變異數貢獻。各列依序累積 $M=1,2,4,8$ 且 $v=1$ 的兩項分量；八位成員的總變異數精確為 0.5625。固定非負相關係數時，成員數增加會使變異數趨近 $v\rho$。此為人工設定的二階動差計算，非模型誤差實測、非預測混合分布變異數，也不代表所有網路都具有相同誤差相關性。此恆等式不會消除偏差：均方誤差還包含偏差平方項。

### 機率平均與 logit 平均

將深度集成視為混合分布時，平均的是機率而非 logit。兩個二元分類器的第一類機率為 0.9 與 0.5 時，機率平均為 0.70；其對數勝算（log odds）平均則為 $(\ln9+0)/2=\ln3$，經 sigmoid 轉換後得到 $3/(1+3)=0.75$。

<div class="reviewed-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="group" aria-label="機率平均與 logit 平均比較">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/ensemble-probability-logit-pooling-still.svg" data-motion-src="../../../../assets/concept-animations/ensemble-probability-logit-pooling-motion.svg" data-still-src="../../../../assets/concept-animations/ensemble-probability-logit-pooling-still.svg" alt="上列機率軸的 0.9 與 0.5 移向平均值 0.70；下列對數勝算軸的 ln 9 與零移向 ln 3，經 sigmoid 得第一類機率 0.75。" width="640" height="360">
</div>
</div>

[GitHub 靜態預覽](../../../../assets/concept-animations/ensemble-probability-logit-pooling-still.svg).

空心標記保留成員原始輸入，實心標記在兩種座標系中各自收斂至算術平均；中間位置僅為閱讀引導，不是預測值。平均完成後才顯示輸出長條。對多類別 softmax 而言，在 logit 有限且類別順序一致的前提下，先平均 logit 再套用 softmax，等價於成員機率的正規化幾何平均，而非算術混合。兩種聚合規則不具有普遍的校準優劣保證。所有機率皆為人工解析算例，非模型實測。

*四項原創動畫與靜態預覽：CC BY-SA 4.0。* 網站可透過 Play／Pause 控制（Tab、Enter），窄螢幕可聚焦圖框並用方向鍵水平捲動。靜態預覽直接呈現完成的計算，不需播放動畫。

## 變體

- **快照集成**從同一次訓練的不同時點收集模型，成本較低，但多樣性較少。
- **隨機化集成**在各成員之間改變資料順序、資料增強或架構。
- **參數高效的集成**，例如 BatchEnsemble，讓大部分權重在各成員之間共享，降低記憶體與計算成本（Wen 等人，2020）。
- **貝氏風格的集成**把平均與先驗或近似後驗樣本結合，使此方法與貝氏推論相連（Gal 與 Ghahramani，2016）。

## 結果與限制

- 集成通常同時改善準確率與校準，並且在各種任務中都穩健，因此是強勁的基準。Ovadia 等人（2019）發現，在資料集偏移下，集成仍是最可靠的方法之一。
- 無論訓練或推論，成本都隨成員數線性增加。
- 成員可能過於相似，因此用來估計不確定性的多樣性可能比預期小。
- 集成並不是參數上的真正後驗。其不確定性是經驗性的估計，沒有一般性的保證。

## 應用

- **影像分類與迴歸**：在準確率與校準信心上的強勁基準（Lakshminarayanan 等人，2017）。
- **分布外偵測**：標記成員之間意見分歧的輸入。
- **安全關鍵的預測**：以分歧決定何時交由人工判斷。

## 開放問題

- 在固定的計算預算下，需要多少成員、多大的多樣性，才能得到好的不確定性。
- 對於訓練每個成員都很昂貴的超大型模型，集成能否提供可靠的不確定性。

## 參考文獻

### 奠基性論文

- Lakshminarayanan, B., Pritzel, A. & Blundell, C. (2017). Simple and scalable predictive uncertainty estimation using deep ensembles. In *Advances in Neural Information Processing Systems* 30. https://proceedings.neurips.cc/paper/2017/hash/9ef2ed4b7fd2c810847ffa5fa85bce38-Abstract.html — 提出以深度集成估計預測不確定性。
- Hansen, L. K. & Salamon, P. (1990). Neural network ensembles. *IEEE Transactions on Pattern Analysis and Machine Intelligence* 12(10), 993–1001. https://doi.org/10.1109/34.58871 — 早期分析，顯示平均神經網路能改善泛化。
- Gal, Y. & Ghahramani, Z. (2016). Dropout as a Bayesian approximation: representing model uncertainty in deep learning. In *Proceedings of the 33rd International Conference on Machine Learning*, PMLR 48. https://proceedings.mlr.press/v48/gal16.html — 把以 dropout 訓練的網路集成與近似貝氏推論連結起來。

### 綜述與教科書
- Ovadia, Y., Fertig, E., Ren, J., Nado, Z. et al. (2019). Can you trust your model's uncertainty? Evaluating predictive uncertainty under dataset shift. In *Advances in Neural Information Processing Systems* 32. arXiv:1906.02530. https://arxiv.org/abs/1906.02530 — 在資料集偏移下比較包括集成在內的不確定性方法。
- Wen, Y., Tran, D. & Ba, J. (2020). BatchEnsemble: an alternative approach to efficient ensemble and lifelong learning. In *International Conference on Learning Representations*. arXiv:2002.06715. https://arxiv.org/abs/2002.06715 — 在成員之間共享權重，以降低集成的成本。

- Fort, S., Hu, H. & Lakshminarayanan, B. (2019). Deep ensembles: a loss landscape perspective. arXiv:1912.02757. https://arxiv.org/abs/1912.02757 — 解釋獨立訓練的成員為何分歧，以及這如何影響不確定性。
- Guo, C., Pleiss, G., Sun, Y. & Weinberger, K. Q. (2017). On calibration of modern neural networks. In *Proceedings of the 34th International Conference on Machine Learning*, PMLR 70. https://proceedings.mlr.press/v70/guo17a.html — 比較集成與事後校準。
- Murphy, K. P. (2022). *Probabilistic Machine Learning: An Introduction*. MIT Press. https://github.com/probml/pml-book — Murphy 教科書系列的儲存庫；涵蓋集成與貝氏模型平均。
