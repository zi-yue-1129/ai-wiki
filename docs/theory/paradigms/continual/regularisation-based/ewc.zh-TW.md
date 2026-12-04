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

$
L_s(\theta)=\tfrac12(\theta+2)^2+\tfrac32(\theta-2)^2+\tfrac{s}{2}(\theta+1)^2,
\qquad \theta^*(s)=\frac{4-s}{4+s}.
$

兩項舊任務懲罰的總剛度為 4、加權中心為 1，總和等於 $2(\theta-1)^2+6$。新任務剛度 $s$ 依序增加至 0、1、2、4 時，藍色標記顯示精確駐點 1、0.6、1/3、0。固定二次懲罰的加總可用加權中心與總剛度表示（相差一個常數），但這項代數等價不是 Fisher 的估計方法，也不代表所有循序 EWC 變體都採用此中心。動畫掃描的是不同的目標函數，不是訓練迭代。

*原創教學動畫與靜態回退，CC BY-SA 4.0。*

### 動畫解讀：對角近似遺失的資訊

<div role="region" tabindex="0" aria-label="可左右捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/ewc-correlated-curvature-still.svg" data-motion-src="../../../../assets/concept-animations/ewc-correlated-curvature-motion.svg" data-still-src="../../../../assets/concept-animations/ewc-correlated-curvature-still.svg" alt="兩個等長但方向不同的參數位移，在完整曲率矩陣下產生不同懲罰，對角近似卻給出相同值" />
</div></div>

[GitHub 靜態與減少動態效果預覽](../../../../assets/concept-animations/ewc-correlated-curvature-still.svg). 在 MkDocs 可按播放／暫停；使用 Tab 聚焦，再按 Enter 或空白鍵操作。

設 $\lambda=1$，並人工建構二維正定曲率矩陣：

$
F=\begin{bmatrix}2&1.5\\1.5&2\end{bmatrix},
\quad F_{\mathrm{diag}}=\begin{bmatrix}2&0\\0&2\end{bmatrix},
\quad P(\delta)=\tfrac12\delta^\top F\delta.
$

位移 $(a,a)$ 與 $(a,-a)$ 的完整懲罰分別為 $3.5a^2$ 與 $0.5a^2$，對角近似則皆為 $2a^2$。動畫同步增加兩個位移的尺度至 0、0.5、1；實線橢圓與虛線圓形分別為完整及對角懲罰值等於 2 的等高線。尺度為 1 時，兩個向量的歐氏長度相同，完整懲罰卻相差七倍。即使對角元素完全正確，對角近似仍會遺失方向資訊。這是人工曲率示例，並非 Fisher 實測矩陣，也不代表經驗 Fisher 必然等於精確 Hessian。

*原創教學動畫與靜態回退，CC BY-SA 4.0。*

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

### 綜述與教科書

- De Lange, M. et al. (2021). A continual learning survey: Defying forgetting in classification tasks. IEEE TPAMI. https://doi.org/10.1109/TPAMI.2021.3057446 (arXiv:1909.08383, https://arxiv.org/abs/1909.08383) — 在常見基準上比較正則化、重播與架構方法。
- Parisi, G. I. et al. (2019). Continual Lifelong Learning with Neural Networks: A Review. arXiv:1802.07569. https://arxiv.org/abs/1802.07569 — 回顧減少災難性遺忘的持續學習方法，以及它們與生物學習的關聯。
