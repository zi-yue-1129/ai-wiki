---
related:
  - engineering/evaluation
tags:
  - evaluation
  - metrics
  - calibration
translation_reviewed: 2026-11-12
---

# 對數損失

對數損失又稱交叉熵損失，是模型對真實標籤所指定的機率的負對數概似之平均值。它獎勵那些對正確結果給出高權重的預測機率，並且嚴厲懲罰自信的錯誤。

## 定義

對於二元標籤 $y \in \{0, 1\}$ 與預測機率 $p = \Pr(y = 1)$，單一樣本的損失為

$$L_{\log}(y, p) = -\big(y \log p + (1 - y) \log(1 - p)\big)$$

回報的數值是所有樣本的平均。邏輯迴歸與神經網路分類器在訓練時最小化的，正是這個量。

## 動態解說：過度自信的錯誤

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="對數損失比較動畫；窄螢幕可聚焦此區域並水平捲動">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/log-loss-tail-penalty-still.svg" data-motion-src="../../../../assets/concept-animations/log-loss-tail-penalty-motion.svg" data-still-src="../../../../assets/concept-animations/log-loss-tail-penalty-still.svg" alt="同一垂直刻度下，對真正例的對數損失與 Brier 平方損失。預測正例機率接近零時，紅色對數損失標記急遽上升，而 Brier 標記維持在一以下。">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。MkDocs 播放器支援播放／暫停；手機可將圖像區域設為鍵盤焦點並水平捲動。GitHub 顯示完整靜態曲線。* [查看完整 SVG 動畫](../../../../assets/concept-animations/log-loss-tail-penalty-motion.svg)。

對單筆**人工示意**的真正例（$y=1$），圖中以**相同的縱軸刻度**比較 $-\ln p$ 與 $(1-p)^2$，並讓預測正例機率 $p$ 從 0.95 降到 0.01。在 $p=0.10$ 時，對數損失為 $2.303$、Brier 損失為 $0.81$；在 $p=0.01$ 時則分別為 $4.605$ 與 $0.9801$。兩條曲線沒有另外縮放以誇大差異。圖形止於 $p=0.01$，因為 $p\to0^+$ 時 $-\ln p\to\infty$，Brier 損失則不超過 1。所有數字均為解析式計算，**不是模型實測結果**。

## 動態解說：熵與額外對數損失

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="教學動畫；窄螢幕可聚焦此區域並水平捲動">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/log-loss-entropy-kl-still.svg" data-motion-src="../../../../assets/concept-animations/log-loss-entropy-kl-motion.svg" data-still-src="../../../../assets/concept-animations/log-loss-entropy-kl-still.svg" alt="預測機率由 0.25 移向真實事件比例 0.75；期望負對數概似的熵分量保持不變，KL 額外損失逐漸消失。虛線標示初始值。">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。MkDocs 播放器支援播放／暫停；手機可聚焦圖像區域並水平捲動。* [靜態預覽](../../../../assets/concept-animations/log-loss-entropy-kl-still.svg) · [完整 SVG 動畫](../../../../assets/concept-animations/log-loss-entropy-kl-motion.svg).

若伯努利事件的真實機率為 $q$、預測機率為 $p$，期望負對數概似可拆解為熵與額外風險：

$$
\begin{aligned}
R(p)&=-q\ln p-(1-q)\ln(1-p)\\
&=H(q)+D_{\mathrm{KL}}(\mathrm{Bern}(q)\Vert\mathrm{Bern}(p)).
\end{aligned}
$$

人工示意中 $q=0.75$，預測機率由 $0.25$ 移向 $0.75$。期望損失由 $1.112$ 降至 $0.562$ nats，KL 額外損失由 $0.549$ 降至零。熵下界取決於真實事件分布，而非預測值。由於 KL 散度非負且僅在分布相同時為零，本例唯一最佳解為 $p=q$。這是母體期望值，不保證特定有限樣本的損失也相同。虛線標示初始值。所有數值均為解析式計算，**不是模型實測結果**。

## 動態解說：從機率到 Logit 梯度

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="教學動畫；窄螢幕可聚焦此區域並水平捲動">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/log-loss-logit-gradient-still.svg" data-motion-src="../../../../assets/concept-animations/log-loss-logit-gradient-motion.svg" data-still-src="../../../../assets/concept-animations/log-loss-logit-gradient-still.svg" alt="真實類別為 A，其預測機率由 0.20 增至 0.80，B、C 的機率下降。帶符號的 Logit 梯度幅度縮小，且每一步總和皆為零；虛線標示初始值。">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。MkDocs 播放器支援播放／暫停；手機可聚焦圖像區域並水平捲動。* [靜態預覽](../../../../assets/concept-animations/log-loss-logit-gradient-still.svg) · [完整 SVG 動畫](../../../../assets/concept-animations/log-loss-logit-gradient-motion.svg).

對單筆硬標籤樣本，令 $p_k=\operatorname{softmax}(z)_k$，$y_k$ 為 one-hot 目標。對 $L=-\sum_k y_k\ln p_k$ 微分可得：

$$
\frac{\partial L}{\partial z_k}=p_k-y_k.
$$

三類人工算例的真實類別為 A，預測機率由 $(0.20,0.50,0.30)$ 移至 $(0.80,0.125,0.075)$，對應 Logit 梯度由 $(-0.80,0.50,0.30)$ 移至 $(-0.20,0.125,0.075)$。梯度下降時，負梯度使目標 Logit 傾向增加，正梯度使其他 Logit 傾向下降。由於預測機率與目標向量的總和皆為一，梯度總和為零。不同於機率空間的導數 $-1/p_y$，各 Logit 的導數介於負一與一之間。這是機率空間的人工示意路徑，**不是模型實測訓練軌跡**，也不是網路深層參數梯度的上界。虛線標示初始值。

## 動態解說：Logit 共同平移與穩定計算

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="教學動畫；窄螢幕可聚焦此區域並水平捲動">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/log-loss-shift-invariance-still.svg" data-motion-src="../../../../assets/concept-animations/log-loss-shift-invariance-motion.svg" data-still-src="../../../../assets/concept-animations/log-loss-shift-invariance-still.svg" alt="三個彩色 Logit 標記由 (0, -1, -2) 共同平移至 (8, 7, 6)；減去最大值後的 Logit 與機率長條皆保持不變。">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。MkDocs 播放器支援播放／暫停；手機可聚焦圖像區域並水平捲動。* [靜態預覽](../../../../assets/concept-animations/log-loss-shift-invariance-still.svg) · [完整 SVG 動畫](../../../../assets/concept-animations/log-loss-shift-invariance-motion.svg).

所有 Logit 加上相同常數，不會改變 Softmax 與交叉熵。先減去最大值再取指數，可以得到等價的式子：

$$
L(z,y)=\log\sum_k e^{z_k-m}-(z_y-m),\quad m=\max_k z_k.
$$

人工算例中，Logit 由 (0, −1, −2) 共同平移至 (8, 7, 6)。中心化後仍為 (0, −1, −2)，機率約為 (0.665, 0.245, 0.090)，目標類別 A 的損失保持 0.408 nats。虛線圓圈標示初始位置。這說明減去最大值如何穩定計算 log-sum-exp：指數的引數皆不大於零，可避免直接對很大的正 Logit 取指數而溢位。有限精度下極小項仍可能下溢；本例為精確算術示意，**不是浮點數實測結果**。實務宜使用整合式 log-softmax 或交叉熵實作，而非對已捨入的機率取對數。

## 動態解說：類別權重改變最佳預測機率

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="教學動畫；窄螢幕可聚焦此區域並水平捲動">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/log-loss-class-weighting-still.svg" data-motion-src="../../../../assets/concept-animations/log-loss-class-weighting-motion.svg" data-still-src="../../../../assets/concept-animations/log-loss-class-weighting-still.svg" alt="真實正類比例固定為 0.20；正類加權質量從 0.20 增至 0.80，負類質量固定為 0.80，最佳預測機率升至 0.50。">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。MkDocs 播放器支援播放／暫停；手機可聚焦圖像區域並水平捲動。* [靜態預覽](../../../../assets/concept-animations/log-loss-class-weighting-still.svg) · [完整 SVG 動畫](../../../../assets/concept-animations/log-loss-class-weighting-motion.svg).

設條件事件機率為 $q$，正、負類的固定正值權重為 $w_+,w_-$，則條件期望加權二元損失為 $-w_+q\ln p-w_-(1-q)\ln(1-p)$。對預測機率微分，在非退化事件比例下可得唯一內部最小值：

$$
p^*=\frac{w_+q}{w_+q+w_-(1-q)}.
$$

人工算例的真實事件比例為 0.20。正類權重由 1 增至 4、負類權重維持 1，正類加權質量由 0.20 增至 0.80，負類質量保持 0.80。中間長條的質量刻度為 0 至 1.60，而非機率刻度。將兩類質量正規化後，最佳預測機率由 0.20 升至 0.50。類別加權有助於成本敏感的決策，但不等權重一般會使母體最佳預測偏離原始後驗機率。本例為條件風險的解析示意，**不是模型實測校準結果或訓練軌跡**；若要恢復校準機率，需要額外假設或另行校準。

## 動態解說：標籤平滑可能反轉梯度

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="教學動畫；窄螢幕可聚焦此區域並水平捲動">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/log-loss-smoothed-target-gradient-still.svg" data-motion-src="../../../../assets/concept-animations/log-loss-smoothed-target-gradient-motion.svg" data-still-src="../../../../assets/concept-animations/log-loss-smoothed-target-gradient-still.svg" alt="固定預測為 (0.8, 0.1, 0.1)，A 的目標機率從 1 降至 0.7，B、C 的目標機率增至 0.15；平滑權重為 0.30 時，帶符號的 Logit 梯度穿越零點。">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。MkDocs 播放器支援播放／暫停；窄螢幕可聚焦圖像區域並水平捲動。* [靜態預覽](../../../../assets/concept-animations/log-loss-smoothed-target-gradient-still.svg) · [完整 SVG 動畫](../../../../assets/concept-animations/log-loss-smoothed-target-gradient-motion.svg).

均勻標籤平滑（Label Smoothing）依 Szegedy 等人（2016）的定義，將 one-hot 目標與 K 類別的均勻分布混合。[^label-smoothing] 對軟目標機率 q 與模型機率 p，交叉熵的梯度為：

$$
q_k=(1-\epsilon)y_k+\epsilon/K,\qquad \frac{\partial L}{\partial z_k}=p_k-q_k.
$$

人工算例固定預測為 (0.8, 0.1, 0.1)。平滑權重由 0 增至 0.45 時，目標由 (1, 0, 0) 移至 (0.7, 0.15, 0.15)。權重為 0.30 時三個梯度皆為零，之後方向反轉：目標類別 A 的梯度由 −0.20 變成 +0.10，其餘兩類各由 +0.10 變成 −0.05。虛線標示原始硬標籤，實線為梯度零點。直接對 Logit 執行梯度下降時，正梯度傾向降低該 Logit。這是固定預測下的解析導數示意，**不是模型實測訓練軌跡**，亦不保證校準改善。

[^label-smoothing]: Szegedy 等人（2016），第 7 節，[Rethinking the Inception Architecture for Computer Vision](https://openaccess.thecvf.com/content_cvpr_2016/html/Szegedy_Rethinking_the_Inception_CVPR_2016_paper.html)。

## 動態解說：條件預測與邊際預測的對數損失

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="教學動畫；窄螢幕可聚焦此區域並水平捲動">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/log-loss-conditional-information-still.svg" data-motion-src="../../../../assets/concept-animations/log-loss-conditional-information-motion.svg" data-still-src="../../../../assets/concept-animations/log-loss-conditional-information-still.svg" alt="兩個等權重群組的真實事件比例為 0.1 與 0.9。兩組預測從 0.5 移向各自的真實比例，期望負對數概似由 0.693 降至 0.325 nats，額外損失逐漸消失。">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。MkDocs 播放器支援播放／暫停；窄螢幕可聚焦圖像區域並水平捲動。* [靜態預覽](../../../../assets/concept-animations/log-loss-conditional-information-still.svg) · [完整 SVG 動畫](../../../../assets/concept-animations/log-loss-conditional-information-motion.svg).

令 X 表示兩個等頻率的群組 A、B，其真實正類比例分別為 0.10 與 0.90。忽略 X 時，最佳常數預測為 0.50，母體期望對數損失為 0.693147 nats；若使用真實條件機率，則降至 0.325083 nats。對兩種母體最佳預測而言，損失降低量等於互資訊：

$$
H(Y)-H(Y\mid X)=I(X;Y).
$$

本例的降低量為 0.368064 nats。藍色長條從邊際預測（虛線）移向條件事件比例（綠色實線）；綠色損失分量為條件熵，橘色分量為平均條件 KL 額外損失。後者使用 13 個不同預測點取樣並進行插值。本例為母體解析比較，**不是模型實測結果**，亦不保證加入特徵的估計模型能在保留資料上改善。

## 解讀

對每個樣本都預測 $p = 0.5$，對數損失為 $\log 2 \approx 0.693$，這是一個有用的基準。一個自信的錯誤預測，例如對真正例給出 $p = 0.01$，單獨就要付出 $-\log 0.01 \approx 4.6$ 的代價，因此少數這類案例就可能主導平均值。數值越低越好，而且數值同時取決於類別比例與模型本身。

## 何時使用

當需要比較同一資料上的機率模型，或監控一個其機率會餵給後續決策的模型時，使用對數損失。由於它是一個恰當的評分規則，模型若回報其真實機率，就能使期望值最小化。

## 範例

取四個預測機率 $p = (0.9, 0.8, 0.3, 0.6)$，真實標籤為 $y = (1, 0, 0, 1)$。各案例的損失分別為 $0.105$、$1.609$、$0.357$ 與 $0.511$，其平均 $0.646$ 即為對數損失。第二個案例自信地預測錯誤，主導了總和。

## 性質與變體

- **適當評分規則。** 對數損失是伯努利模型的負對數似然。期望值 $-\mathbb{E}[\,y \log q + (1 - y) \log(1 - q)\,]$ 在 $q$ 等於真實機率時最小，因此它獎勵誠實的機率預測。
- **無上界。** 對真正例預測機率恰好為 0，損失會是無限大，因此實作上通常把機率截斷在 $[\epsilon, 1 - \epsilon]$。截斷常數是一項約定，應一併報告。
- **多類別。** 輸出為 softmax 時，同樣的量即為各類別上的交叉熵。
- **限制。** 少數自信的錯誤就可能主導平均值，因此模型可以排序良好，對數損失卻很差。

## 常見陷阱

- **離群值。** 單一極端的錯誤預測就能大幅拉高平均值。若要把機率限制在 0 與 1 之外，應說明所用的界限。
- **目標混雜。** 對數損失同時結合了排序與校準。若要判斷是哪一方出問題，應與[校準誤差](calibration-error.md)一起閱讀。

## 相關指標

[Brier 分數](brier-score.md)是對應的平方誤差版本。家族概述見[機率指標](index.md)。

## 參考文獻

### 文章與文件

- scikit-learn contributors. *log_loss*. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.log_loss.html — API 參考，給出二元與多類別的定義，並附有範例。
- scikit-learn contributors. *Metrics and scoring: quantifying the quality of predictions*. https://scikit-learn.org/stable/modules/model_evaluation.html — 說明對數損失屬於使用預測機率的評分器。

### 補充來源

- Szegedy, C. et al. (2016). *Rethinking the Inception Architecture for Computer Vision*. CVPR. https://openaccess.thecvf.com/content_cvpr_2016/html/Szegedy_Rethinking_the_Inception_CVPR_2016_paper.html — 第 7 節定義均勻標籤平滑及其 Logit 梯度。

- Murphy, K. P. *Probabilistic Machine Learning: An Introduction*. MIT Press, 2022. https://probml.github.io/pml-book/book1.html — 提供免費線上草稿的機率機器學習教科書。
- Guo, C. et al. (2017). On calibration of modern neural networks. ICML. https://arxiv.org/abs/1706.04599 — 顯示現代網路過度自信，並說明溫度縮放可以修正這一點。
- *The Elements of Statistical Learning: Data Mining, Inference, and Prediction*, 2nd edition. https://hastie.su.domains/ElemStatLearn/ — 統計學習的標準教科書，涵蓋其評估方法。
