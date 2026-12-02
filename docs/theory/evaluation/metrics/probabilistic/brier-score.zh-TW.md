---
related:
  - engineering/evaluation
tags:
  - evaluation
  - metrics
  - calibration
translation_reviewed: 2026-11-12
---

# Brier 分數

Brier 分數是每個預測機率與觀察到的結果之間的平均平方差。它是均方誤差在機率上的對應版本，而且有上界，因此單一錯誤預測不會像[對數損失](log-loss.md)那樣主導結果。

## 定義

對於二元結果 $y \in \{0, 1\}$ 與預測機率 $p$，在 $n$ 個樣本上取平均：

$$\text{Brier} = \frac{1}{n} \sum_{i=1}^{n} (p_i - y_i)^2$$

數值越低越好。對每個樣本都預測 $p = 0.5$，得分為 0.25，這是一個簡單的基準。只有當每個預測都正確且完全確定時，分數才為 0。

## 動態解說：Brier 期望風險

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="Brier 分數動畫；窄螢幕可聚焦此區域並水平捲動">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/brier-expected-risk-still.svg" data-motion-src="../../../../assets/concept-animations/brier-expected-risk-motion.svg" data-still-src="../../../../assets/concept-animations/brier-expected-risk-still.svg" alt="二元事件的三條 Brier 損失曲線：正例、負例，以及加權的期望損失。預測機率游標沿曲線移動，期望風險在 0.70 最低。">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。MkDocs 網站可播放／暫停；窄螢幕可將圖像區域設為鍵盤焦點並水平捲動。GitHub 顯示完整靜態圖。* [查看完整 SVG 動畫](../../../../assets/concept-animations/brier-expected-risk-motion.svg)。

以真實事件機率 $q=0.70$ 的**人工伯努利示例**而言，正例與負例的平方損失分別是 $(1-p)^2$ 和 $p^2$。紫色曲線按照**結果機率**加權，而非從資料集量測：

$$
\begin{aligned}
\mathbb E[L(p,Y)]
  &= 0.7(1-p)^2+0.3p^2 \\
  &= (p-0.7)^2+0.21.
\end{aligned}
$$

預測機率 $p$ 移動時，兩種可能結果的損失同步改變。期望值在 $p=q=0.70$ 時最小，為 **0.21**，而不是零；剩餘的 $q(1-q)$ 是二元結果本身無法消除的變異。這些數字並非模型訓練或實測結果。

## 動態解說：可靠度、解析度與不確定性

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="Brier 分數分解動畫；可聚焦並水平捲動">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/brier-murphy-decomposition-still.svg" data-motion-src="../../../../assets/concept-animations/brier-murphy-decomposition-motion.svg" data-still-src="../../../../assets/concept-animations/brier-murphy-decomposition-still.svg" alt="兩組人工預測的 Brier 分數：不確定性 0.25、可靠度懲罰 0.04、解析度減分 0.01，得到 0.28。動畫逐項標示組成。">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。MkDocs 可播放／暫停；手機版可聚焦圖像並水平捲動。GitHub 保留靜態回退預覽。* [開啟完整 SVG 動畫](../../../../assets/concept-animations/brier-murphy-decomposition-motion.svg).

使用十筆**人工二元案例**：五筆預測機率為 $p=0.2$，該組實際正例比例為 $0.4$；另五筆預測為 $p=0.8$，實際正例比例為 $0.6$。整體共有五筆正例。因為同組預測機率完全相同，可以使用 Murphy 分解的**有限樣本精確恆等式**：

$$
\mathrm{BS}=\mathrm{UNC}+\mathrm{REL}-\mathrm{RES}
$$

$$
=0.25+0.04-0.01=0.28.
$$

動畫先標示整體基準率的不確定性 $\bar y(1-\bar y)=0.25$，接著加上預測與分組觀察比例的平方差懲罰 $0.04$，最後扣除分組事件比例相對整體比例的解析度 $0.01$。逐筆計算十筆平方誤差的平均，也等於 $0.28$。**可靠度誤差愈小、解析度愈高，Brier 分數愈低**；解析度前面的負號具有實際意義。數字皆為人工示意，不是模型實測。此處每組預測機率完全相同；若任意合併不同機率，粗分箱分解可能出現近似誤差。

## 動態解說：粗分箱可能改變 Brier 分數

上述 Murphy 精確分解要求每組內的預測機率相同。若粗分箱包含不同機率，以分箱平均機率取代每筆預測，實際評估的是**不同的預測器**。所得分數不一定是原始分數的上界或下界。

考慮兩筆人工示意預測（0.1、0.9）。若觀測結果為（0、1），原始 Brier 分數為 0.01；若結果反轉為（1、0），分數為 0.81。將兩筆預測皆取代為 0.5，兩種情況都得到 0.25。粗分箱保留相同的平均預測機率與事件頻率，卻失去原始預測機率與結果之間的對應資訊。

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="粗分箱改變 Brier 分數">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/brier-coarse-grouping-still.svg" data-motion-src="../../../../assets/concept-animations/brier-coarse-grouping-motion.svg" data-still-src="../../../../assets/concept-animations/brier-coarse-grouping-still.svg" alt="兩筆預測從 0.1 與 0.9 移向共同平均 0.5；順向結果的分數由 0.01 上升至 0.25，反向結果的分數則由 0.81 降至 0.25。" width="640" height="360">
</div>
</div>

*原創教學動畫（CC BY-SA 4.0）。* MkDocs 網站可播放／暫停；窄螢幕可聚焦圖像區域並水平捲動。 [GitHub 靜態預覽](../../../../assets/concept-animations/brier-coarse-grouping-still.svg).

移動標記示意預測機率連續向分箱平均靠攏，兩條分數長條共用零至一的尺度。虛線標示分組後的分數，原始分數則保留供比較。中間影格為精確算術取樣點之間的視覺插值，並非實際校準演算法的擬合過程。數值皆為人工示意，非模型實測。若以分組後的分數取代原始逐筆 Brier 分數，必須明確說明分組近似。

## 動態解說：機率聚合與成員分歧

對於**相同**二元結果的多個機率預測，平方損失具有精確的平均恆等式。令等權重成員預測為 $p_m$，平均為 $\bar p$，將各平方誤差以 $\bar p$ 為中心展開：

$$
\frac{1}{M}\sum_m(p_m-y)^2
=(\bar p-y)^2+\frac{1}{M}\sum_m(p_m-\bar p)^2.
$$

由於各偏差的總和為零，交叉項消失。平均成員損失等於聚合後的損失加上成員預測的母體變異數（分母為 $M$，而非 $M-1$）。此恆等式逐筆成立，因此對評估樣本取平均後仍成立。

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="Brier 機率聚合與成員分歧">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/brier-pooling-gap-still.svg" data-motion-src="../../../../assets/concept-animations/brier-pooling-gap-motion.svg" data-still-src="../../../../assets/concept-animations/brier-pooling-gap-still.svg" alt="兩個成員預測由共同平均 0.5 向兩側分離至 0.1 與 0.9；聚合損失固定為 0.25，平均成員損失因分歧變異數增加至 0.41。" width="640" height="360">
</div>
</div>

*原創教學動畫（CC BY-SA 4.0）。* MkDocs 網站可播放／暫停；窄螢幕可聚焦圖像區域並水平捲動。 [GitHub 靜態預覽](../../../../assets/concept-animations/brier-pooling-gap-still.svg).

設定人工示意結果為 1，動畫讓兩個預測以 0.5 為中心對稱分離。藍綠色區段是聚合 Brier 損失（固定為 0.25）；橘色區段是成員變異數，逐步增加至 0.16。平均成員損失最終為 0.41，而非聚合損失 0.25。長條共用零至一尺度，精確取樣點之間使用視覺插值。這是算術示例，而非模型實測。相同樣本下，機率聚合的 Brier 損失不會高於平均成員損失，但可能高於最佳成員，且不保證校準良好。

## 動態解說：技能分數取決於參考預測

在稀有事件中，原始 Brier 分數低可能具有誤導性。應在相同案例上將模型與指定的參考預測比較：

$$
\mathrm{BSS}=1-\frac{\mathrm{BS}}{\mathrm{BS}_{\mathrm{ref}}}.
$$

若固定預測機率等於評估案例的實證事件比例 $q$，參考分數恰為 $q(1-q)$。動畫將模型分數固定在 0.04，事件比例從 0.05 變為 0.50。

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="事件比例由 0.05 增至 0.50，參考分數由 0.0475 增至 0.25，模型分數固定 0.04，技能分數由 0.158 增至 0.840。">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/brier-skill-prevalence-still.svg" data-motion-src="../../../../assets/concept-animations/brier-skill-prevalence-motion.svg" data-still-src="../../../../assets/concept-animations/brier-skill-prevalence-still.svg" alt="事件比例由 0.05 增至 0.50，參考分數由 0.0475 增至 0.25，模型分數固定 0.04，技能分數由 0.158 增至 0.840。" width="640" height="360">
</div>
</div>

*原創教學動畫（CC BY-SA 4.0）。* MkDocs 網站可播放／暫停；窄螢幕可聚焦圖像區域並水平捲動。 [GitHub 靜態預覽](../../../../assets/concept-animations/brier-skill-prevalence-still.svg).

觀察事件比例標記、變動的參考分數長條與技能分數長條；虛線保留起始值。當 $q=0.05$ 時，技能分數為 $3/19$（約 0.158）；當 $q=0.50$ 時則為 0.84。這是指定模型損失的人工比較，而非同一模型在分布偏移下的實測結果。中間影格使用算術取樣點之間的插值。技能分數為零代表與參考相同，負值代表較差；參考損失為零時此分數無定義。圖中只顯示本例的正值範圍。部署基準應避免使用測試標籤擬合；若參考預測不等於評估資料的事件比例，應直接計算其逐筆分數，不能代入 $q(1-q)$。不同參考基準的技能分數不能直接互換。

## 動態解說：多類別機率重新分配

對 $K$ 個類別中的單一觀測類別 $y$，採用不縮放、對各類別加總的多類別定義：

$$
\mathrm{BS}_{K}=\sum_{k=1}^{K}(p_k-\mathbf{1}[y=k])^2.
$$

其值域為 [0, 2]；二元分類時等於前述單一座標二元分數的兩倍。其他慣例可能除以二或類別數，比較時應明確交代正規化方式。

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="真實類別為 A，其機率固定 0.6。機率由 B 移向 C，從（0.6、0.4、0）變為（0.6、0.2、0.2）；加總 Brier 損失由 0.32 降至 0.24，對數損失不變。">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/brier-multiclass-redistribution-still.svg" data-motion-src="../../../../assets/concept-animations/brier-multiclass-redistribution-motion.svg" data-still-src="../../../../assets/concept-animations/brier-multiclass-redistribution-still.svg" alt="真實類別為 A，其機率固定 0.6。機率由 B 移向 C，從（0.6、0.4、0）變為（0.6、0.2、0.2）；加總 Brier 損失由 0.32 降至 0.24，對數損失不變。" width="640" height="360">
</div>
</div>

*原創教學動畫（CC BY-SA 4.0）。* MkDocs 網站可播放／暫停；窄螢幕可聚焦圖像區域並水平捲動。 [GitHub 靜態預覽](../../../../assets/concept-animations/brier-multiclass-redistribution-still.svg).

兩個非真實類別的機率反向變動，真實類別機率保持固定；各類別平方誤差及加總分數同步改變。當人工預測分布為 $(0.6,0.4,0)$ 與 $(0.6,0.2,0.2)$ 且觀測類別為 A 時，加總損失由 0.32 降至 0.24；對數損失維持 $-\log(0.6)$。更一般而言，固定真實類別的機率時，將剩餘機率均分於其他類別會使其平方和最小。這是逐筆算例，不代表應將訓練後模型的非真實類別機率攤平；在通常定義下，Brier 分數與對數損失皆為期望意義下的嚴格恰當評分規則。中間影格使用算術取樣點之間的插值，數字並非模型訓練或評估結果。

## 解讀

由於平方誤差有上界，一次自信的錯誤至多只讓該樣本的損失為 1，而對數損失則沒有上限。Brier 分數是一個恰當的評分規則，因此回報真實機率時它會最小化。

## 何時使用

當機率被直接使用、需要一個有界的單一指標，或預測中的離群值不應主導結果時，使用 Brier 分數。

## 範例

沿用同樣的預測，平方誤差分別為 $0.01$、$0.64$、$0.09$ 與 $0.16$。Brier 分數為其平均，即 $0.225$。與對數損失不同，平方誤差有上界，因此單一自信的錯誤對每個案例的貢獻最多為 1。

## 性質與變體

- **適當評分規則。** Brier 分數是預測機率與 0/1 結果之間的平均平方差。其期望值在預測等於真實機率時最小，因此與對數損失一樣獎勵誠實的機率。
- **有上界。** 二元結果中，每個案例的貢獻介於 0 與 1 之間，因此單一極端錯誤不會像在對數損失中那樣主導總和。
- **技能分數。** 與永遠輸出盛行率 $\pi$ 的預測相比，可得 Brier 技能分數 $1 - \mathrm{BS} / \mathrm{BS}_{\mathrm{ref}}$，其中 $\mathrm{BS}_{\mathrm{ref}} = \pi(1 - \pi)$。正值表示模型優於固定基準。
- **限制。** 懲罰是二次的，因此對稀有且自信的錯誤反應較弱，在安全關鍵的場合可能不夠。

## 常見陷阱

- **稀有事件。** 對於稀有結果，一個總是預測小常數機率的模型，Brier 分數也會很低，但並不具備真正的預測能力。應以基礎比率 $p_{\text{base}}(1 - p_{\text{base}})$ 作為基準比較。
- **只看排序。** 此分數衡量的是機率的品質。模型即使能很好地排序案例，若機率失準，分數仍會很差。

## 相關指標

[對數損失](log-loss.md)對自信錯誤的懲罰更重。[校準誤差](calibration-error.md)則單獨分離出校準的部分。家族概述見[機率指標](index.md)。

## 參考文獻

### 開創性論文

- Murphy, A. H. (1973). *A New Vector Partition of the Probability Score*. *Journal of Applied Meteorology*, 12(4), 595–600. https://doi.org/10.1175/1520-0450(1973)012%3C0595:ANVPOT%3E2.0.CO;2 — 提出 Brier 分數的可靠度、解析度及不確定性分解。

### 文章與文件

- scikit-learn contributors. *brier_score_loss*. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.brier_score_loss.html — API 參考，將此分數描述為預測機率與實際結果之間的平均平方差。
- scikit-learn contributors. *Metrics and scoring: quantifying the quality of predictions*. https://scikit-learn.org/stable/modules/model_evaluation.html — 使用預測機率的評分器概述。

### 補充來源

- Murphy, K. P. *Probabilistic Machine Learning: An Introduction*. MIT Press, 2022. https://probml.github.io/pml-book/book1.html — 提供免費線上草稿的機率機器學習教科書。
- Niculescu-Mizil, A. & Caruana, R. (2005). Predicting good probabilities with supervised learning. ICML. https://doi.org/10.1145/1102351.1102430 — 比較常見分類器的機率校準，以及校準方法的效果。
- *The Elements of Statistical Learning: Data Mining, Inference, and Prediction*, 2nd edition. https://hastie.su.domains/ElemStatLearn/ — 統計學習的標準教科書，涵蓋其評估方法。
