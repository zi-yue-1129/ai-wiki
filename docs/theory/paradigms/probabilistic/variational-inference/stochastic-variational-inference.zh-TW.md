---
translation_reviewed: 2026-11-13
---

# 隨機變分推論

隨機變分推論（SVI）以小批次資料計算的雜訊梯度，把變分近似套用到非常大的資料集。它對全域潛在變數使用自然梯度更新，並採用 Robbins–Monro 步長條件；收斂仍需滿足其他假設。本頁是[變分推論](index.md)的一部分。

## 概述

平均場更新每一步都需要完整掃描資料，對數百萬份文件來說不切實際。SVI 以隨機抽出的小批次取代完整掃描。每一步使用由小批次計算、經過縮放的更新估計，因此平均而言與精確更新方向相同，只是多了雜訊。Hoffman 等人（2013）針對具有局部與全域潛在變數的共軛模型發展了此方法。

## 關鍵概念

- **全域與局部變數**：全域變數由整個資料集共享，局部變數則只屬於個別資料點。
- **自然梯度**：依變分分布族幾何結構縮放後的梯度。對指數族而言，其形式簡單，且與共軛更新一致。
- **Robbins–Monro 條件**：步長 \(\rho_t\) 滿足 \(\sum_t \rho_t = \infty\) 與 \(\sum_t \rho_t^2 < \infty\)，是隨機近似的步長要求；收斂仍須滿足雜訊及目標函數的其他假設（Robbins & Monro, 1951）。
- **小批次縮放**：小批次估計乘上資料集大小與批次大小之比，使其期望值等於完整更新。

## 運作方式

每一步取出一個資料小批次，對這些資料點最佳化局部變數，由小批次計算全域變數的自然梯度估計，再以步長 \(\rho_t\) 移動全域變數：

\[
\lambda_{t+1} = (1-\rho_t)\,\lambda_t + \rho_t\,\hat\lambda_t,
\]

其中 \(\lambda\) 為全域變分參數，\(\hat\lambda_t\) 為由小批次得到的最佳值估計。更新是當前值與小批次估計之間的加權平均。

對於非共軛模型，SVI 可以改用黑箱梯度估計量，以精確性換取一般性（Ranganath et al., 2014）。


### 教學動畫：小批次如何更新全域參數

<div class="concept-motion-scroll" tabindex="0" style="max-width:100%;overflow-x:auto" role="region" aria-label="隨機變分推論教學動畫">
<div style="width:640px;min-width:640px">
<img data-source-asset-urls style="display:block;width:640px;min-width:640px;max-width:none;height:auto" src="../../../../assets/concept-animations/svi-minibatch-global-still.svg" data-motion-src="../../../../assets/concept-animations/svi-minibatch-global-motion.svg" data-still-src="../../../../assets/concept-animations/svi-minibatch-global-still.svg" alt="從十二筆資料依次抽出三組不同顏色的小批次，計算示意的縮放估計，再讓共用的全域變分參數逐次朝估計值移動。" width="640" height="360">
</div>
</div>

*原創連續教學動畫（CC BY-SA 4.0）。* 十二筆資料僅用於說明抽樣：每批 $B=3$，對全資料充分統計量的估計須依 $N/B=4$ 縮放。三個**人工設定**的提議值 $\hat\lambda_t=(0.8,0.5,0.65)$，搭配步長 $\rho_t=(0.25,0.30,0.20)$，使單一參數座標依 

\[
\lambda_{t+1}=(1-\rho_t)\lambda_t+\rho_t\hat\lambda_t
\]

，由 $0.20$ 依序更新為 $0.35$、$0.395$、$0.446$。此圖僅呈現局部最佳化之後，**全域參數其中一個座標**的共軛自然梯度示意更新，不是實測訓練軌跡，也不代表任何模型均保證 ELBO 收斂。畫面三個小批次是示意的獨立抽樣，並非必須不重複取樣。MkDocs 可播放／暫停；[GitHub 靜態回退圖](../../../../assets/concept-animations/svi-minibatch-global-still.svg)保留各次更新結果。偏好減少動態效果時預設暫停；手機可水平捲動。理論依據見 Hoffman 等人（2013）。

批次選取與作用列共用同一時鐘；僅目前批次估計值脈動，之後全域標記在精確離散更新間移動。移動只是視覺內插，不是額外最佳化步驟。小型歷史軌跡是三次更新的固定參考，不表示已觀測到未來資料。迴圈直接重設，不執行反向最佳化步驟。


### 教學動畫：小批次無偏縮放與估計量變異數

<div class="concept-motion-scroll" tabindex="0" style="max-width:100%;overflow-x:auto" role="region" aria-label="小批次估計量分布教學動畫">
<div style="width:640px;min-width:640px">
<img data-source-asset-urls style="display:block;width:640px;min-width:640px;max-width:none;height:auto" src="../../../../assets/concept-animations/svi-batch-estimator-distribution-still.svg" data-motion-src="../../../../assets/concept-animations/svi-batch-estimator-distribution-motion.svg" data-still-src="../../../../assets/concept-animations/svi-batch-estimator-distribution-still.svg" alt="依序標記四個數值的六組索引配對，每組配對將六分之一的機率加入縮放總和對應的長條，並與單筆估計量比較。" width="640" height="360">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。* 固定局部貢獻為 $(0,0,2,2)$，在每個批次內均勻、不放回地抽取不同索引。完整總和為四，大小為 $B$ 的批次以此式估計總和：

$$
\widehat T_B=\frac4B\sum_{i\in S_B}u_i.
$$

當 $B=1$，總和 0 與 8 的機率皆為二分之一。當 $B=2$，六組等機率索引配對產生總和 $(0,4,4,4,4,8)$，故 0、4、8 的機率依序為 $(1/6,4/6,1/6)$。兩個估計量的期望皆為四，變異數分別為 16 與 $16/3$。綠色長條每列舉一組配對便累積六分之一的最終機率，因此在第六組配對之前總和不必為一。虛線是完整資料總和（也就是估計量的期望），而不是列舉過程的即時估計值。這是 Hoffman 等人（2013）小批次縮放機制的固定統計量控制算例與精確列舉，不是實測訓練軌跡，也不表示所有 SVI 梯度估計量都無偏。以 Tab 和 Enter 操作播放／暫停；窄螢幕可聚焦捲動區域後使用方向鍵，或以觸控滑動。[最終靜態預覽](../../../../assets/concept-animations/svi-batch-estimator-distribution-still.svg)。

### 教學動畫：步長如何影響更新的記憶

<div class="concept-motion-scroll" tabindex="0" style="max-width:100%;overflow-x:auto" role="region" aria-label="SVI 步長比較">
<div style="width:640px;min-width:640px">
<img data-source-asset-urls style="display:block;width:640px;min-width:640px;max-width:none;height:auto" src="../../../../assets/concept-animations/svi-step-size-memory-still.svg" data-motion-src="../../../../assets/concept-animations/svi-step-size-memory-motion.svg" data-still-src="../../../../assets/concept-animations/svi-step-size-memory-still.svg" alt="兩個全域參數接收相同的交替估計值零與二；固定步長持續震盪，而調和步長逐漸接近參考均值。" width="640" height="360">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。* 取 Hoffman 等人（2013）共軛全域更新中的單一純量座標，從一開始，讓兩種遞迴接收相同的控制估計值序列：零與二交替出現。令更新索引為 $t=1,2,\ldots$：

$$
\lambda_t=(1-\rho_t)\lambda_{t-1}
+\rho_t\widehat\lambda_t.
$$

固定步長 $1/2$ 對較早估計值賦予指數衰減權重；在此交替算例中，奇數與偶數次迭代分別趨近 $2/3$ 與 $4/3$。採用 $\rho_t=1/t$ 時，迭代值為前 $t$ 個估計值的算術平均，趨近一。紅色水平虛線是兩個交替輸入的均值，不是實測最佳值。第六次更新時，兩種迭代值分別為 1.328125 與 1。淡色線條是參考軌跡，移動標記在離散更新之間內插。此確定性序列僅說明記憶效應，並非隨機實驗或一般 SVI 收斂證明。Robbins–Monro 步長條件仍需要對隨機估計量及目標函數的適當假設（見參考文獻）。 以 Tab 和 Enter 操作播放／暫停；窄螢幕可聚焦捲動區域後使用方向鍵，或以觸控滑動。[最終靜態預覽](../../../../assets/concept-animations/svi-step-size-memory-still.svg)。

### 教學動畫：歷史權重的分配

<div class="concept-motion-scroll" tabindex="0" style="max-width:100%;overflow-x:auto" role="region" aria-label="SVI 歷史權重分配">
<div style="width:640px;min-width:640px">
<img data-source-asset-urls style="display:block;width:640px;min-width:640px;max-width:none;height:auto" src="../../../../assets/concept-animations/svi-history-weight-allocation-still.svg" data-motion-src="../../../../assets/concept-animations/svi-history-weight-allocation-motion.svg" data-still-src="../../../../assets/concept-animations/svi-history-weight-allocation-still.svg" alt="兩組七個長條比較初始參數與六個估計值的權重；固定步長偏重近期估計值，調和步長則均分權重。" width="640" height="360">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。* 將純量全域更新式展開，可得到第 $t$ 次更新後初始參數及第 $i$ 個估計值的係數：

$$
\begin{aligned}
w_{t,0}&=\prod_{j=1}^{t}(1-\rho_j),\\
w_{t,i}&=\rho_i\prod_{j=i+1}^{t}(1-\rho_j).
\end{aligned}
$$

其中 $1\le i\le t$，空乘積為一，且所有係數總和為一。灰色長條代表初始值的係數。從初始值權重一開始，動畫比較固定步長 $1/2$ 及調和步長 $1/t$ 的六次更新。第六次更新後，固定步長對初始值與六個估計值的權重為 $(1,1,2,4,8,16,32)/64$；調和步長對初始值的權重為零，對六個估計值各給予 $1/6$。長條在精確離散更新之間內插係數，而非額外估計值。此例說明 Hoffman 等人（2013）全域更新式的代數性質，與輸入數值無關，不假設真實 SVI 估計量相互獨立，也不保證收斂。以 Tab 和 Enter 操作播放／暫停；窄螢幕可聚焦捲動區域後使用方向鍵或觸控滑動。[最終靜態預覽](../../../../assets/concept-animations/svi-history-weight-allocation-still.svg)。

## 主要方法

- [平均場變分推論](mean-field.md)：全批次方法，SVI 以小批次近似其更新。
- [變分自編碼器](../../unsupervised/density-and-generative-models/vae/index.md)：另一種可擴展的方法，以編碼器網路配合隨機梯度，是 VI 的攤銷形式。

## 與其他頁面的連結

- [變分推論](index.md)說明 SVI 所最大化的 ELBO。
- [機率與統計](../../../math/probability-statistics/index.md)提供自然梯度所用的指數族背景。
- Robbins–Monro 的想法與訓練神經網路時的[隨機梯度下降](../../../math/calculus/index.md)共通。

## 應用

- **大型語料的主題模型**：SVI 把潛在狄利克雷分配擬合到非常大的文件集合，這是該論文的主要目標（Hoffman et al., 2013）。
- **大規模貝氏模型**：當完整掃描資料的成本太高時，用於可擴展的後驗近似。

## 開放問題

- 小批次雜訊與步長的選擇強烈影響收斂速度，而針對新模型調整它們大多仍依經驗。
- 此方法最適用於共軛的指數族模型。把它擴展到深層、非共軛模型，是目前研究的主要方向。

## 參考文獻

### 奠基性論文

- Hoffman, M. D., Blei, D. M., Wang, C. & Paisley, J. (2013). Stochastic variational inference. *Journal of Machine Learning Research* 14. https://www.jmlr.org/papers/v14/hoffman13a.html — 以自然梯度小批次更新，為大型共軛模型提出 SVI。
- Robbins, H. & Monro, S. (1951). A stochastic approximation method. *Annals of Mathematical Statistics* 22(3), 400–407. https://doi.org/10.1214/aoms/1177729586 — 介紹隨機近似及適當條件下的收斂性。
- Ranganath, R., Gerrish, S. & Blei, D. M. (2014). Black box variational inference. *AISTATS*. https://proceedings.mlr.press/v33/ranganath14.html — 為 VI 提出適用於非共軛模型的隨機梯度估計量。

### 綜述與教科書

- Blei, D. M., Kucukelbir, A. & McAuliffe, J. D. (2017). Variational inference: a review for statisticians. *Journal of the American Statistical Association* 112(518), 859–877. https://doi.org/10.1080/01621459.2017.1285773 — 綜述隨機與黑箱 VI，並說明二者的取捨。
- Murphy, K. P. (2022). *Probabilistic Machine Learning: An Introduction*. MIT Press. https://github.com/probml/pml-book — 免費教科書；涵蓋大型資料集的可擴展變分方法。
- Kingma, D. P. & Welling, M. (2014). Auto-encoding variational Bayes. *ICLR*. arXiv:1312.6114. https://arxiv.org/abs/1312.6114 — 以小批次隨機梯度實現攤銷形式的 VI。
