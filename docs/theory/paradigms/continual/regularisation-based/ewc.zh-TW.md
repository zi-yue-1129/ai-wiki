---
translation_reviewed: 2026-11-15
related:
  - theory/paradigms/continual/regularisation-based
  - theory/paradigms/continual/replay-and-memory
  - theory/paradigms/transfer/fine-tuning-and-adaptation
---

# EWC：彈性權重鞏固

EWC 是持續學習中的一種正則化方法。網路學習新任務時，會加上一項懲罰，把每個權重拉回舊任務結束時的數值。每個權重的懲罰強度，取決於該權重對舊任務的重要程度。家族層級的全貌見[基於正則化的持續學習](index.md)頁。

## 概述

Kirkpatrick 等人（2017）從災難性遺忘出發：依序訓練多個任務的網路，會逐漸失去在較早任務上的表現。他們的解法是減慢對舊任務重要權重的學習，同時讓其他權重自由移動。方法的名稱借自神經科學中的突觸鞏固概念。論文在一系列置換 MNIST 任務，以及依序學習數款 Atari 2600 遊戲的實驗上測試此方法，並宣稱單一網路可以在長時間未見的任務上保有其能力。預印本（arXiv）為 2016 年 12 月，正式發表於 2017 年的 PNAS。

## 核心概念

- **災難性遺忘**：在新任務上做梯度下降，會覆寫編碼舊任務的權重。
- **錨點** \(\theta^*_{A}\)：在舊任務 A 上學到的參數值。
- **費雪資訊** \(F_i\)：每個參數 \(i\) 對應的一個數值，衡量舊任務的概似對該權重變化的敏感程度。論文只使用對角線。論文指出，它在損失接近極小值處等於二階導數，可以只用一階導數計算，而且是半正定的。
- **強度** \(\lambda\)：決定相對於新任務，舊任務受保護的程度。
- **拉普拉斯式近似**：論文把舊任務參數的後驗視為以 \(\theta^*_A\) 為中心的高斯分布，其精度由對角費雪矩陣給出。作者把這個點估計列為限制（見下文）。

## 運作方式

學習任務 B 時，從任務 A 找到的參數出發。任務 B 的損失再加上一項二次懲罰：

\[
L(\theta) = L_B(\theta) + \sum_i \frac{\lambda}{2}\,F_i\,(\theta_i - \theta^*_{A,i})^2
\]

每個權重都像一根連在舊值上的彈簧，剛度為 \(\lambda F_i\)。費雪值小的權重可以自由移動，費雪值大的權重則留在任務 A 結束時的位置附近。任務 A 學完後，會計算對角費雪值，並與錨點一起儲存。有更多任務時，每個較早的任務各加一項懲罰，並把這些懲罰加總。

在 Atari 實驗中，論文在每次切換任務時，用重播緩衝區中的 100 個小批次重新計算對角費雪值。正文並未說明費雪值是由模型的抽樣預測估計，還是由經驗梯度估計。


## 動畫解讀：受約束的新任務適應

<div role="region" tabindex="0" aria-label="可左右捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/ewc-fisher-springs-still.svg" data-motion-src="../../../../assets/concept-animations/ewc-fisher-springs-motion.svg" data-still-src="../../../../assets/concept-animations/ewc-fisher-springs-still.svg" alt="兩個舊任務重要性不同的 EWC 參數，從共同錨點移向不同的新任務正則化最佳值" />
</div></div>

[GitHub 靜態與減少動態效果預覽](../../../../assets/concept-animations/ewc-fisher-springs-still.svg)。在 MkDocs 網站可操作**播放／暫停**控制；鍵盤可按 Tab 聚焦，再按 Enter 或空白鍵操作。

這是**人工建構、各維度可分離的二次損失**：舊任務參數錨點為 \(\theta_A^*=0\)，新任務每個座標的損失為 

\[
L_B(\theta)=\tfrac12(\theta-1)^2
\]

，EWC 額外懲罰為 \(\tfrac{\lambda F}{2}\theta^2\)。因此最佳值為 \(\theta^*=1/(1+\lambda F)\)。高重要性參數 \(\lambda F=4\) 停在 **0.20**，較低重要性參數 \(\lambda F=0.25\) 可移至 **0.80**。圓點的連續移動只是便於理解的插值，**不是梯度下降實際迭代、Fisher 實測值或論文實驗曲線**。對角 Fisher 近似也未捕捉參數間的耦合。此圖對應下方 Kirkpatrick 等人（2017）提出的正則化項。

*原創教學動畫與靜態回退，CC BY-SA 4.0。*

### 可重現的參數更新（人工二次損失）

上方動畫只是移向解析駐點的插值，**沒有執行最佳化演算法**。若固定學習率 \(\eta=0.024\)，從兩個座標的 \(\theta_0=0\) 出發，可對相同二次損失執行真正的離散梯度下降：

\[
\theta_{k+1}=\theta_k-\eta\bigl[(\theta_k-1)+(\lambda F)\theta_k\bigr].
\]

令剛度 \(s=\lambda F\)，則 

\[
\theta_k=\tfrac{1}{1+s}[1-(1-\eta(1+s))^k]
\]

。同一個**固定學習率**會產生不同的參數軌跡：

| 更新次數 \(k\) | 高剛度 \(s=4\) | 低剛度 \(s=0.25\) |
| ---: | ---: | ---: |
| 0 | 0.000 | 0.000 |
| 1 | 0.024 | 0.024 |
| 4 | 0.080 | 0.092 |
| 8 | 0.128 | 0.173 |
| 18 | 0.180 | 0.338 |
| 極限 \(k\to\infty\) | 0.200 | 0.800 |

極限位置取決於 Fisher 剛度，**收斂速度也受到學習率影響**。表中皆為人工計算，不是實際訓練網路的權重；此表與 SVG 的插值動畫是不同的示例。



### 互動實驗：真實梯度步驟與 Fisher 剛度

調整學習率與兩組剛度，再使用**上一步／下一步、播放／暫停、步驟滑桿、速度及重設**來觀察實際離散更新；虛線標示解析駐點。滑桿支援 Tab 與方向鍵操作，手機可聚焦圖面並水平捲動。數值為**人工建構的二次損失示例**，不是訓練網路的參數或 Fisher 實測值。若停用 JavaScript，仍可閱讀上方靜態圖與迭代表格。

<div data-ewc-neat-lab="ewc" data-locale="zh-TW"><p>不使用 JavaScript 時，請參閱上方更新次數 0、1、4、8、18 與解析極限的數值表格。</p></div>


互動控制以座標 1、2 區分，不假設剛度排序固定，因為兩個可調範圍會重疊；預設座標 1 較硬。所有滑桿設定都滿足 0 < η(1+s) < 2，因此人工迭代收斂；當 η(1+s) > 1 時誤差會交替正負，不是單調移動。原 SVG 仍是插值，停留在終點，下一輪才重設。


### 動畫解讀：多個舊任務錨點

<div role="region" tabindex="0" aria-label="可左右捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/ewc-multiple-anchors-still.svg" data-motion-src="../../../../assets/concept-animations/ewc-multiple-anchors-motion.svg" data-still-src="../../../../assets/concept-animations/ewc-multiple-anchors-still.svg" alt="兩個不同剛度的舊任務錨點合成加權中心，新任務最佳值把共同駐點拉向負一" />
</div></div>

[GitHub 靜態與減少動態效果預覽](../../../../assets/concept-animations/ewc-multiple-anchors-still.svg). 在 MkDocs 可按播放／暫停；使用 Tab 聚焦，再按 Enter 或空白鍵操作。

對單一參數，設兩項舊任務懲罰的錨點為 $-2$ 與 $2$、剛度為 $1$ 與 $3$（剛度已包含 $\lambda$）。引入人工建構的新任務損失 $\tfrac{s}{2}(\theta+1)^2$，則

$$
L_s(\theta)=\tfrac12(\theta+2)^2+\tfrac32(\theta-2)^2+\tfrac{s}{2}(\theta+1)^2,
\qquad \theta^*(s)=\frac{4-s}{4+s}.
$$

兩項舊任務懲罰的總剛度為 4、加權中心為 1，總和等於 $2(\theta-1)^2+6$。新任務剛度 $s$ 依序增加至 0、1、2、4 時，藍色標記顯示精確駐點 1、0.6、1/3、0。固定二次懲罰的加總可用加權中心與總剛度表示（相差一個常數），但這項代數等價不是 Fisher 的估計方法，也不代表所有循序 EWC 變體都採用此中心。動畫掃描的是不同的目標函數，不是訓練迭代。

*原創教學動畫與靜態回退，CC BY-SA 4.0。*

### 動畫解讀：對角近似遺失的資訊

<div role="region" tabindex="0" aria-label="可左右捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/ewc-correlated-curvature-still.svg" data-motion-src="../../../../assets/concept-animations/ewc-correlated-curvature-motion.svg" data-still-src="../../../../assets/concept-animations/ewc-correlated-curvature-still.svg" alt="兩個等長但方向不同的參數位移，在完整曲率矩陣下產生不同懲罰，對角近似卻給出相同值" />
</div></div>

[GitHub 靜態與減少動態效果預覽](../../../../assets/concept-animations/ewc-correlated-curvature-still.svg). 在 MkDocs 可按播放／暫停；使用 Tab 聚焦，再按 Enter 或空白鍵操作。

設 $\lambda=1$，並人工建構二維正定曲率矩陣：

$$
F=\begin{bmatrix}2&1.5\\1.5&2\end{bmatrix},
\quad F_{\mathrm{diag}}=\begin{bmatrix}2&0\\0&2\end{bmatrix},
\quad P(\delta)=\tfrac12\delta^\top F\delta.
$$

位移 $(a,a)$ 與 $(a,-a)$ 的完整懲罰分別為 $3.5a^2$ 與 $0.5a^2$，對角近似則皆為 $2a^2$。動畫同步增加兩個位移的尺度至 0、0.5、1；實線橢圓與虛線圓形分別為完整及對角懲罰值等於 2 的等高線。尺度為 1 時，兩個向量的歐氏長度相同，完整懲罰卻相差七倍。即使對角元素完全正確，對角近似仍會遺失方向資訊。這是人工曲率示例，並非 Fisher 實測矩陣，也不代表經驗 Fisher 必然等於精確 Hessian。

*原創教學動畫與靜態回退，CC BY-SA 4.0。*

### 動畫解讀：模型 Fisher 與經驗 Fisher

固定輸入與純量 Bernoulli logit $a$，令 $p=\sigma(a)$，分數梯度為 $g(y)=\partial_a\log p(y\mid a)=y-p$。模型 Fisher 對模型自身分布下的標籤取分數平方的期望；經驗 Fisher 則使用觀測標籤。[^fisher-estimator] 採用樣本平均正規化時，兩者是不同的估計量，一般不能互換。

$$
F=p(1-p)^2+(1-p)p^2=p(1-p),\qquad \widetilde F=(y_{\rm obs}-p)^2
$$

<div role="region" tabindex="0" aria-label="可左右捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/ewc-fisher-label-source-still.svg" data-motion-src="../../../../assets/concept-animations/ewc-fisher-label-source-motion.svg" data-still-src="../../../../assets/concept-animations/ewc-fisher-label-source-still.svg" width="640" height="360" alt="當 p=0.8 時，標籤 1 對模型 Fisher 的貢獻是 0.032，標籤 0 是 0.128，合計 0.16；單一觀測標籤 1 的經驗 Fisher 為 0.04。" />
</div></div>

[GitHub 靜態與減少動態效果預覽](../../../../assets/concept-animations/ewc-fisher-label-source-still.svg). 在 MkDocs 網站可按播放／暫停（Tab 聚焦，再按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；數值為人工算例，非模型實測。

當 $p=0.8$ 時，標籤 1 的分數梯度為 $+0.2$，標籤 0 則為 $-0.8$。動畫長條依序累加機率加權的平方值 $0.8(0.2)^2=0.032$ 與 $0.2(0.8)^2=0.128$，合計 0.16。若唯一觀測標籤為 1，其經驗 Fisher 貢獻為 0.04；若觀測標籤為 0，則為 0.64。動畫呈現固定項的加總，而非模型的變化。在相同參數位移與 EWC 強度下，此人工算例的模型 Fisher 會給出經驗值 0.04 的四倍懲罰。對一般網路參數，分數梯度還包含 logit 的 Jacobian。這項比較並未判定特定 EWC 實作採用哪種估計量。

### 動畫解讀：逐樣本平方後再平均

經驗 Fisher 對角元素需要逐樣本的分數梯度平方後取平均，而不是先平均 mini-batch 梯度再平方。對單一座標的分數梯度 $g_j$ 與批次大小 $B$，

$$
\frac1B\sum_j g_j^2-\left(\frac1B\sum_j g_j\right)^2
=\frac1B\sum_j(g_j-\bar g)^2\ge 0.
$$

<div role="region" tabindex="0" aria-label="可左右捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/ewc-fisher-batch-cancellation-still.svg" data-motion-src="../../../../assets/concept-animations/ewc-fisher-batch-cancellation-motion.svg" data-still-src="../../../../assets/concept-animations/ewc-fisher-batch-cancellation-still.svg" width="640" height="360" alt="兩個樣本分數梯度為正負 0.5，個別平方皆為 0.25，平均得到 0.25；若先平均，兩者抵銷，平方後為零。" />
</div></div>

[GitHub 靜態與減少動態效果預覽](../../../../assets/concept-animations/ewc-fisher-batch-cancellation-still.svg). 在 MkDocs 網站可按播放／暫停（Tab 聚焦，再按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；數值為人工算例，非模型實測。

設兩個樣本的標籤為 1 與 0，且 logit 皆為 $a=0$（$p=0.5$）。左側先平方，再累加兩項各為 $0.125$ 的平均值貢獻；右側將帶符號分數梯度移向中點，再將零均值平方。移動標記是平均運算示意，而非參數更新。若使用批次平均損失梯度再平方，結果仍為零，因為全部分數梯度反號不影響平方。錯誤聚合可能讓個別梯度非零的座標失去保護。此結論針對特定聚合方式，並非所有批次 Fisher 估計器都不正確；可以使用向量化逐樣本梯度或其他正確正規化的估計器。報告 EWC 實作時，應說明標籤來源、聚合方式及正規化。

### 動畫解讀：Monte Carlo 模型 Fisher

除了列舉全部標籤，也可以從固定模型分布獨立抽樣，以估計模型標籤期望。固定 Bernoulli logit 的 $p=0.75$，令 $Y_j\sim\operatorname{Bernoulli}(p)$ 且彼此獨立，估計量為

$$
\widehat F_n=\frac{1}{n}\sum_{j=1}^n(Y_j-p)^2
$$

其期望為 $p(1-p)=0.1875$，變異數為 $\operatorname{Var}[(Y-p)^2]/n=0.046875/n$。在固定模型參數與輸入下，它是無偏估計量，但有限次抽樣會產生波動，不保證單調收斂或在某次抽樣後恰好等於精確值。這與直接使用訓練資料的觀測標籤不同。[^fisher-estimator]

<div role="region" tabindex="0" aria-label="可左右捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/ewc-fisher-monte-carlo-still.svg" data-motion-src="../../../../assets/concept-animations/ewc-fisher-monte-carlo-motion.svg" data-still-src="../../../../assets/concept-animations/ewc-fisher-monte-carlo-still.svg" width="640" height="360" alt="模型標籤依序抽得 1、1、0、1；逐次平方分數平均為 0.0625、0.0625、0.2292、0.1875，與精確 Fisher 0.1875 比較。" />
</div></div>

[GitHub 靜態與減少動態效果預覽](../../../../assets/concept-animations/ewc-fisher-monte-carlo-still.svg). 在 MkDocs 網站可按播放／暫停（Tab 聚焦，再按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；數值為人工算例，非模型實測。

長條依序呈現各次累積樣本平均值（四捨五入至小數第四位），不是梯度更新。人工抽樣序列 $1,1,0,1$ 的平方分數依序為 $1/16,1/16,9/16,1/16$。第三次的平均值高於精確期望，第四次剛好相等，只是因為此特定序列的標籤比例恰好符合模型分布。一般分類器的分數梯度還包含參數 Jacobian；若也對輸入取期望，則必須明確定義輸入抽樣或加權方式。

### 動畫解讀：不同大小的 mini-batch 加權

即使已正確計算逐樣本平方分數，忽略各 mini-batch 的樣本數，直接平均各批次的平均值仍可能改變估計結果。若第 $b$ 個批次含有 $n_b$ 個樣本，某參數的平均平方分數為 $M_b$，則每個**樣本**等權的估計量為

$$
\widehat F=\frac{\sum_b n_b M_b}{\sum_b n_b}.
$$

<div role="region" tabindex="0" aria-label="可左右捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/ewc-fisher-batch-weighting-still.svg" data-motion-src="../../../../assets/concept-animations/ewc-fisher-batch-weighting-motion.svg" data-still-src="../../../../assets/concept-animations/ewc-fisher-batch-weighting-still.svg" width="640" height="360" alt="第一批三個平方分數都是 0.04，第二批一個平方分數為 0.64；樣本等權平均為 0.19，批次等權平均為 0.34。" />
</div></div>

[GitHub 靜態與減少動態效果預覽](../../../../assets/concept-animations/ewc-fisher-batch-weighting-still.svg). 在 MkDocs 網站可按播放／暫停（Tab 聚焦，再按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；數值為人工算例，非模型實測。

人工算例的 $n_1=3$、$M_1=0.04$、$n_2=1$、$M_2=0.64$。上方長條依樣本數累加 $0.03+0.16=0.19$；下方長條依批次等權累加 $0.02+0.32=0.34$。兩者採用相同線性比例尺。後者給予較小批次的每筆樣本更高權重。實作時可累計平方分數總和與有效樣本數，最後僅除一次，涵蓋最後不完整批次或大小不一的分散式資料分片。若研究目標並非樣本等權平均，也可能有意採用其他權重。此算例假設沒有額外樣本權重，且各批次間模型不變。

### 動畫解讀：座標縮放下的 Fisher

令 Bernoulli 模型的 logit 為 $a=w=2u$，兩種參數化描述完全相同的分布。在舊任務錨點 $w^*=u^*=0$，相對於 $w$ 的模型 Fisher 為 $F_w=1/4$。由分數梯度的鏈鎖律 $\partial_u\log p=2\partial_w\log p$，可得 $F_u=4F_w=1$。對應位移滿足 $\Delta w=2\Delta u$；固定二次 EWC 懲罰在 $\lambda=1$ 時有

$$
P_w=\tfrac12F_w(\Delta w)^2=\tfrac12F_u(\Delta u)^2=P_u.
$$

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/ewc-fisher-coordinate-scale-still.svg" data-motion-src="../../../../assets/concept-animations/ewc-fisher-coordinate-scale-motion.svg" data-still-src="../../../../assets/concept-animations/ewc-fisher-coordinate-scale-still.svg" width="640" height="360" alt="等價線性座標 w 與 u 的 Fisher 值為 0.25 與 1；位移 1 與 0.5 得到相同懲罰 0.125。" />
</div></div>

[GitHub 與減少動態效果的靜態預覽](../../../../assets/concept-animations/ewc-fisher-coordinate-scale-still.svg)。在 MkDocs 網站使用播放／暫停控制（Tab 聚焦後按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；數值為人工算例，並非模型實測統計。

兩個長條使用 0 到 2 的共同位移尺度，以 2:1 的比例增長；最終懲罰均為 0.125。圖中位移標籤指終點，而非動畫中途的即時數值。這是固定二次函數的對應位移，而非最佳化迭代。因此，較大的對角 Fisher 數值本身未必代表更強的功能保護，還需考慮參數單位。此精確等式限於具有對應錨點的純量線性縮放，並不證明對角 EWC 在一般座標混合或非線性重新參數化下具有不變性。

### 動畫解讀：輸入權重如何影響 Fisher

模型 Fisher 對模型分布下的標籤及所選輸入分布取平均（參見 Kunstner 等人，2019，第 3.2 節）。[^fisher-estimator] 對 logit 為 $a=wx$ 的純量邏輯斯模型，相對於 $w$ 的分數梯度為 $x(y-p)$，因此條件模型 Fisher 為 $F(w\mid x)=x^2p(1-p)$。當 $w=0$ 時，所有輸入的 $p=0.5$，但條件 Fisher 不一定相同。

$$
F_q(w)=\mathbb E_{x\sim q}[x^2p(1-p)].
$$

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/ewc-fisher-input-mixture-still.svg" data-motion-src="../../../../assets/concept-animations/ewc-fisher-input-mixture-motion.svg" data-still-src="../../../../assets/concept-animations/ewc-fisher-input-mixture-still.svg" width="640" height="360" alt="輸入 x=1 與 x=3 的條件 Fisher 為 0.25 與 2.25；兩種輸入混合的加權總和為 0.75 與 1.75。" />
</div></div>

[GitHub 與減少動態效果的靜態預覽](../../../../assets/concept-animations/ewc-fisher-input-mixture-still.svg)。在 MkDocs 網站使用播放／暫停控制（Tab 聚焦後按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；數值為人工算例，並非模型實測統計。

藍色與橘色貢獻共用線性尺度。對輸入 $(1,3)$ 採用機率 $(0.75,0.25)$ 時，總和為 $0.1875+0.5625=0.75$；採用機率 $(0.25,0.75)$ 時，則為 $0.0625+1.6875=1.75$。模型與錨點始終不變。兩者是不同正規化輸入期望，而非同一目標的兩種估計量。因此，即使固定模型參數與標籤抽樣策略，輸入選取、回放資料組成及顯式加權也可能改變 EWC 懲罰。報告估計值時應說明輸入分布及正規化方式。

### 動畫解讀：局部 Fisher 二次近似並非精確 KL

固定輸入，考慮舊 Bernoulli 模型的 logit 為零，新 logit 的位移為 $\delta$。使用自然對數時，舊分布到新分布的精確 KL 散度，以及 $\lambda=1$ 的固定錨點 Fisher 懲罰分別為

$$
D_{\mathrm{KL}}(p_0\|p_\delta)=\log\cosh(\delta/2),\qquad
P(\delta)=\tfrac12 F_0\delta^2=\delta^2/8.
$$

Fisher 度量描述 KL 的局部二階展開，而非全域精確距離。[^fisher-local]
<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/ewc-local-kl-still.svg" data-motion-src="../../../../assets/concept-animations/ewc-local-kl-motion.svg" data-still-src="../../../../assets/concept-animations/ewc-local-kl-still.svg" width="640" height="360" alt="精確 KL 與固定 Fisher 二次曲線在原點附近相近；logit 位移達四時，兩者分別約為 1.325 與 2。" />
</div></div>

[GitHub 與減少動態效果的靜態預覽](../../../../assets/concept-animations/ewc-local-kl-still.svg)。在 MkDocs 網站使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；人工算例，非模型實測。

兩個標記沿取樣曲線同步掃描零到四的位移（17 個取樣點，線性插值）。當 $\delta=4$，精確 KL 約為 1.325 nat，二次懲罰則為 2。即使只有單一座標且錨點的模型 Fisher 完全精確，仍有此差距，與對角化及抽樣誤差無關。在此對稱 Bernoulli 算例中二次式高估 KL，但不代表一般情況都會高估。掃描不是最佳化軌跡，也不表示任意模型的 EWC 目標等於預測 KL。

### 動畫解讀：個別序列錨點與遞迴 Laplace 近似

前述固定二次懲罰的合併代數完全成立，但中心的選擇很重要。Huszár（2018）指出，在遞迴 Laplace 的詮釋下，分別以每次序列最佳點為中心可能重複計入較早的證據。[^ewc-recursive] Kirkpatrick 等人（2018）承認多任務下兩種目標不同，同時維護原懲罰的實證效用。[^ewc-reply]

考慮人工損失 $L_A(\theta)=\theta^2$、$L_B(\theta)=(\theta-6)^2$，EWC 強度為 1，各任務精確曲率為 2。A 的最佳點為 0；最小化 B 加上 A 的懲罰得到聯合最佳點 3。在學習 C 前比較

$$
P_{\mathrm{separate}}(\theta)=\theta^2+(\theta-3)^2,\qquad
P_{\mathrm{recursive}}(\theta)=2(\theta-3)^2.
$$

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/ewc-recursive-anchor-still.svg" data-motion-src="../../../../assets/concept-animations/ewc-recursive-anchor-motion.svg" data-still-src="../../../../assets/concept-animations/ewc-recursive-anchor-still.svg" width="640" height="360" alt="任務 A 最佳點為零，單獨 B 最佳點為六，聯合最佳點為三。個別序列錨點的合併中心為 1.5，在三處梯度為 +6；遞迴錨點仍為三，梯度為零。" />
</div></div>

[GitHub 與減少動態效果的靜態預覽](../../../../assets/concept-animations/ewc-recursive-anchor-still.svg)。在 MkDocs 網站使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；人工算例，非模型實測。

個別懲罰的中心為 1.5，在 $\theta=3$ 處梯度為 $+6$，即使尚未加入新任務梯度，也會往 A 的方向拉回。遞迴懲罰的中心為 3，在此梯度為零，且與 $L_A+L_B$ 只差常數。兩者曲率均為 4。移動標記是計算所得中心間的插值，不是最佳化迭代；橘色箭頭表示聯合最佳點處的負梯度方向。此例假設精確二次損失、沒有 Fisher 衰減及額外先驗；實務的 Fisher 估計及線上變體可能不同，亦不代表遞迴 EWC 的實測結果必定較佳。

## 關鍵方法

### Overcoming catastrophic forgetting in neural networks（Kirkpatrick 等人，2017）

- **問題：**對一系列任務進行基於梯度的訓練，會覆寫早期任務所依賴的權重，因此網路會遺忘。論文把依序學習任務視為人工智慧的關鍵，並把遺忘視為障礙。
- **核心想法：**依每個權重對舊任務的估計重要性，懲罰其改變量，並以 Fisher 資訊作為重要性的度量。重要的權重維持在舊值附近，不重要的權重則適應新任務。
- **方程式或演算法：**即上方的受懲罰損失，在每個任務之後計算對角 Fisher。每個舊任務各加一項懲罰，即可把方法推廣到多個任務。
- **結果：**在 MNIST 排列任務上，結果只以圖形呈現，文字中沒有準確率數值。在依序的 Atari 2600 遊戲上，論文繪製的是上限為 10 的總人類正規化分數曲線，逐遊戲的分數也只在圖中，因此本頁不引用這些數值。論文的設定包括每個序列十個遊戲，從 DQN 達到人類水準或以上的遊戲中隨機抽取，並在附錄中使用 400 的 EWC 懲罰縮放係數。論文報告，EWC 單一網路的分數不及十個分開訓練的 DQN。
- **限制：**論文對權重採用的對角、點估計處理是一種近似。論文指出 EWC 能讓「大量任務依序學習，錯誤率僅適度增加」，但其圖形只呈現少數任務序列，因此擴展性的說法是定性的。

## 關聯

- 同一家族中的其他懲罰與蒸餾方法，例如突觸智慧與無遺忘學習，列於[基於正則化的持續學習](index.md)頁。它們是線上估計重要性，或改用蒸餾舊輸出，而非使用費雪資訊。
- 保留舊資料的主要替代方案是[重播與記憶](../replay-and-memory/index.md)。
- 從預訓練模型出發，如[微調與適應](../../transfer/fine-tuning-and-adaptation/index.md)所述，是許多實際情境中較簡單的減少遺忘方式。
- 學習快速適應的起始點，而非保護舊任務的方法，是 [MAML](../../meta-learning/optimisation-based/maml.md)。

## 開放問題

- 更完整的後驗，或對權重做貝氏處理，能否在可接受的成本下修正被低估的不確定性？論文提出這個方向，但未加以測試。
- 費雪估計器（抽樣或經驗）的選擇，會對結果造成多大影響？
- 對角重要性估計在許多任務上的可靠程度如何？

## 參考文獻

### 開創性論文

- Kirkpatrick, J. et al. (2017). Overcoming catastrophic forgetting in neural networks. *PNAS* 114(13), 3521–3526. https://pmc.ncbi.nlm.nih.gov/articles/PMC5380101 — 提出 EWC。預印本為 [arXiv:1612.00796](https://arxiv.org/abs/1612.00796)。
- Zenke, F., Poole, B. & Ganguli, S. (2017). Continual Learning Through Synaptic Intelligence. arXiv:1703.04200. https://arxiv.org/abs/1703.04200 — 每個連接在訓練中追蹤自己對早期任務的貢獻，是基於 Fisher 懲罰的替代方法。
- Li, Z. & Hoiem, D. (2016). Learning without Forgetting. arXiv:1606.09282. https://arxiv.org/abs/1606.09282 — 以在新資料上蒸餾舊模型的輸出來保留早期行為，因此不需要舊的訓練資料。

- Kunstner, F., Balles, L. & Hennig, P. (2019). Limitations of the empirical Fisher approximation for natural gradient descent. NeurIPS. https://papers.neurips.cc/paper_files/paper/2019/hash/46a558d97954d0692411c861cf78ef79-Abstract.html — 區分模型 Fisher 與觀測標籤的梯度外積，分析經驗 Fisher 近似的限制。

- Ollivier, Y., Arnold, L., Auger, A. & Hansen, N. (2017). Information-geometric optimization algorithms: A unifying picture via invariance principles. JMLR 18(18). https://jmlr.org/papers/v18/14-467.html — 第 2.1.2 節推導局部 KL 與 Fisher 的關係。
- Huszár, F. (2018). Note on the quadratic penalties in elastic weight consolidation. PNAS 115(11), E2496–E2497. https://pmc.ncbi.nlm.nih.gov/articles/PMC5856534/ — 推導序列任務的遞迴懲罰。
- Kirkpatrick, J. et al. (2018). Reply to Huszár: The elastic weight consolidation penalty is empirically valid. PNAS 115(11), E2498. https://pmc.ncbi.nlm.nih.gov/articles/PMC5856563/ — 討論兩種懲罰的差異與實證效用。

### 綜述與教科書

- De Lange, M. et al. (2021). A continual learning survey: Defying forgetting in classification tasks. IEEE TPAMI. https://doi.org/10.1109/TPAMI.2021.3057446 (arXiv:1909.08383, https://arxiv.org/abs/1909.08383) — 在常見基準上比較正則化、重播與架構方法。
- Parisi, G. I. et al. (2019). Continual Lifelong Learning with Neural Networks: A Review. arXiv:1802.07569. https://arxiv.org/abs/1802.07569 — 回顧減少災難性遺忘的持續學習方法，以及它們與生物學習的關聯。

[^fisher-estimator]: Kunstner, F., Balles, L. & Hennig, P. (2019). Limitations of the empirical Fisher approximation for natural gradient descent. NeurIPS. https://papers.neurips.cc/paper_files/paper/2019/hash/46a558d97954d0692411c861cf78ef79-Abstract.html — 以不同標籤分布定義模型 Fisher 與經驗 Fisher。

[^fisher-local]: Ollivier, Y., Arnold, L., Auger, A. & Hansen, N. (2017). Information-geometric optimization algorithms: A unifying picture via invariance principles. JMLR 18(18). https://jmlr.org/papers/v18/14-467.html — 第 2.1.2 節推導局部 KL 與 Fisher 的關係。

[^ewc-recursive]: Huszár, F. (2018). Note on the quadratic penalties in elastic weight consolidation. PNAS 115(11), E2496–E2497. https://pmc.ncbi.nlm.nih.gov/articles/PMC5856534/ — 推導序列任務的遞迴懲罰。

[^ewc-reply]: Kirkpatrick, J. et al. (2018). Reply to Huszár: The elastic weight consolidation penalty is empirically valid. PNAS 115(11), E2498. https://pmc.ncbi.nlm.nih.gov/articles/PMC5856563/ — 討論兩種懲罰的差異與實證效用。
