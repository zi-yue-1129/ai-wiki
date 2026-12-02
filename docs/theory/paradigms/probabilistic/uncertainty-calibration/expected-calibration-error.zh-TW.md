---
translation_reviewed: 2026-11-12
---

# 期望校準誤差

期望校準誤差（ECE）是校準偏差的摘要指標。它依信心把預測分入各個箱中，並以每箱預測數為權重，平均每箱信心與準確率之間的差距。本頁是[不確定性量化與校準](index.md)的一部分。

## 概述

要檢驗校準，需要一個數字。可靠度圖（reliability diagram）會顯示每箱的信心與準確率，而 ECE 把這張圖濃縮為單一數值。它廣泛用於分類器的校準研究，Guo 等人（2017）即以它比較校準方法。這個指標簡單，但其數值取決於分箱的方式。

## 關鍵概念

- **信心**：某預測的最高預測機率，即模型對其所預測標籤的聲明信心。
- **準確率**：某箱中預測標籤正確的比例。
- **箱**：一段信心值範圍，通常寬度相等，預測依此分組。
- **可靠度圖**：每箱準確率對信心的圖。校準良好的模型會落在對角線上。

## 運作方式

設共有 \(n\) 個預測，分為 \(B\) 個箱 \(B_b\)，每箱有 \(n_b\) 個預測。則

\[
\mathrm{ECE}=\sum_{b=1}^{B}\frac{n_b}{n}\,\big|\mathrm{acc}(B_b)-\mathrm{conf}(B_b)\big|,
\]

其中 \(\mathrm{acc}(B_b)\) 為該箱的準確率，\(\mathrm{conf}(B_b)\) 為平均信心。數值為零表示每箱的準確率都等於其平均信心。Guo 等人（2017）在實驗中使用 15 個等寬的箱。


<div style="max-width:100%;overflow-x:auto" tabindex="0" role="group" aria-label="期望校準誤差分箱加權動畫">
<div style="width:720px">
<img data-source-asset-urls src="../../../../assets/concept-animations/ece-binned-calibration-still.svg" data-motion-src="../../../../assets/concept-animations/ece-binned-calibration-motion.svg" data-still-src="../../../../assets/concept-animations/ece-binned-calibration-still.svg" alt="三個信心區間依序反白平均信心與實際準確率的差距，按樣本數加權後貢獻 0.0125、0.0750、0.0625，最後 ECE 為 0.1500。" width="720" height="400">
</div>
</div>

*原創教學動畫（CC BY-SA 4.0）。* 本圖為**人工示意資料，並非模型實測**。40 筆預測分為 10、20、10 筆三箱，各有 2、8、6 筆正確；平均信心為 0.25、0.55、0.85，實際準確率為 0.20、0.40、0.60。紅色括號依序指出各箱的絕對校準差距（0.05、0.15、0.25），再按照樣本數佔比得到 0.0125 + 0.0750 + 0.0625 = **ECE 0.1500**。動畫演示的是分箱摘要的加權計算，而非個別樣本的時間軌跡。MkDocs 網站可使用 Play／Pause；[GitHub 靜態預覽](../../../../assets/concept-animations/ece-binned-calibration-still.svg)呈現完整計算，窄螢幕可水平捲動。依據 References 中的 Guo 等人（2017）。

此例為多類別的最高類別信心；0.25 不是二元分類的最高類別信心。移動的小點只連接箱差距與其加權項，不表示新樣本或校準訓練。聚焦圖框後可用左右方向鍵捲動。

### 依預測類別進行條件校準

即使信心值完全相同，合併不同預測類別仍可能掩蓋校準偏差。考慮 20 筆人工設定的二元分類預測，最高類別信心均為 0.8。預測為 A 的十筆全對；預測為 B 的十筆有六筆正確。合併後的準確率為 16/20 = 0.8，因此實證最高類別 ECE 為零。若依預測類別分組，準確率減信心的帶符號差距分別為 +0.2 與 −0.2；先取絕對值再對兩個等大小群組平均，得到 0.2。

<div class="reviewed-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="group" aria-label="依預測類別進行條件校準">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/ece-predicted-class-cancellation-still.svg" data-motion-src="../../../../assets/concept-animations/ece-predicted-class-cancellation-motion.svg" data-still-src="../../../../assets/concept-animations/ece-predicted-class-cancellation-still.svg" alt="20 筆信心均為 0.80 的預測，A 類預測十筆正確，B 類預測六筆正確；兩組帶符號差距分別為正負 0.20，合併後為零。" width="640" height="360">
</div>
</div>

[GitHub 靜態預覽](../../../../assets/concept-animations/ece-predicted-class-cancellation-still.svg).

方塊表示預測正確或錯誤；準確率長條逐步增長至觀察值，並與虛線信心基準比較。合併同一批樣本會使正負差距互相抵消。本例是依**預測**類別而非真實標籤分組，不等同使用所有類別預測機率的一般類別別 ECE 估計量。校準變體可參考 References 的 Nixon 等人（2019）。這與[合併信心分箱](../../../evaluation/metrics/probabilistic/calibration-error.md)不同：此處信心不變，分組變數是預測類別。

### 母體完美校準時的有限樣本誤差

對於兩類機率相等的二元分類器，固定平手時的決策規則，並假設各筆預測的正確指標相互獨立，正確機率為二分之一。四筆觀測落在同一個非空信心箱時，正確筆數 $K$ 服從二項分布；實證 ECE 為 $|K/4-1/2|$，即使母體校準差距為零。

$$
\begin{aligned}
\mathbb E[\widehat{\mathrm{ECE}}]
&=\sum_{k=0}^4\frac{\binom{4}{k}}{16}
  \left|\frac{k}{4}-\frac12\right|\\
&=\frac{3}{16}=0.1875.
\end{aligned}
$$

<div class="reviewed-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="group" aria-label="有限樣本校準誤差">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/ece-finite-sample-bias-still.svg" data-motion-src="../../../../assets/concept-animations/ece-finite-sample-bias-motion.svg" data-still-src="../../../../assets/concept-animations/ece-finite-sample-bias-still.svg" alt="正確筆數零至四的五種情形，二項機率分別為 1、4、6、4、1 除以 16，機率加權絕對差距總和為 0.1875，即使母體差距為零。" width="640" height="360">
</div>
</div>

[GitHub 靜態預覽](../../../../assets/concept-animations/ece-finite-sample-bias-still.svg).

藍色長條表示精確二項機率質量；橘色長條逐步增長至機率乘以絕對差距。實證差距為零的機率是 6/16，但實證誤差的期望值為正。圖中列舉的是可能的樣本結果，不是訓練過程或模型實測。這說明此固定分箱在完美校準下的向上抽樣偏差，並非任意分箱的一般偏差修正。

*兩項原創動畫與靜態預覽：CC BY-SA 4.0。* 數值均為人工解析算例，非模型實測。MkDocs 可用 Play／Pause（Tab、Enter）；窄螢幕可聚焦圖框並用方向鍵水平捲動。

### 非最高機率類別也可能校準不良

十筆人工設定的三類預測，對 A、B、C 的機率皆為 (0.6, 0.3, 0.1)，實際觀測次數為 (6, 1, 3)。最高機率預測皆為 A，因此合併與依預測類別分組的最高類別校準差距均為零。但 B、C 的一對其餘類別事件頻率，各與預測機率相差 0.2。若類別別 ECE 對每個類別等權重平均，並對該類別的所有機率分箱，本例每個類別只有一個非空箱；三個絕對差距的平均為 (0 + 0.2 + 0.2)/3 = 2/15。

<div class="reviewed-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="group" aria-label="非最高機率類別的校準">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/ece-non-top-classwise-still.svg" data-motion-src="../../../../assets/concept-animations/ece-non-top-classwise-motion.svg" data-still-src="../../../../assets/concept-animations/ece-non-top-classwise-still.svg" alt="三個預測機率長條 0.6、0.3、0.1 與實際頻率 0.6、0.1、0.3 比較。最高類別 ECE 為零，等權重類別別 ECE 約為 0.133。" width="640" height="360">
</div>
</div>

[GitHub 靜態預覽](../../../../assets/concept-animations/ece-non-top-classwise-still.svg).

頻率長條以與預測機率相同的尺度增長，再顯示絕對差距。本例延伸前面的預測類別條件校準：即使依 A 類分組，仍無法發現另外兩個類別的機率誤差。類別別指標可參考參考文獻中的 Nixon 等人（2019）；若採用不同類別權重或機率閾值，則是不同的估計量。

### 校準不等於區分能力

考慮同一批八筆人工設定的二元結果：五筆正類、三筆負類。常數預測器對每筆資料給定正類機率 5/8 = 0.625。另一預測器對四筆資料給定 0.75（其中三筆正類），其餘四筆給定 0.50（其中兩筆正類）。在 0.5 平手時固定預測正類，無論兩個信心群組分開或合併，兩者的實證最高類別 ECE 均為零，但排序能力不同。在 5 × 3 = 15 組正負樣本配對中，常數預測器全部平手；第二個預測器正確排序六組、平手七組、反向排序兩組。平手給半分時，ROC-AUC 分別為 0.5 及 (6 + 7/2)/15 = 19/30。

<div class="reviewed-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="group" aria-label="校準與區分能力">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/ece-calibration-discrimination-still.svg" data-motion-src="../../../../assets/concept-animations/ece-calibration-discrimination-motion.svg" data-still-src="../../../../assets/concept-animations/ece-calibration-discrimination-still.svg" alt="同一批五筆正類與三筆負類由常數預測器或兩個校準群組評分。兩者實證 ECE 都為零，但 ROC-AUC 分別是 0.500 和 0.633。" width="640" height="360">
</div>
</div>

[GitHub 靜態預覽](../../../../assets/concept-animations/ece-calibration-discrimination-still.svg).

正負號代表真實二元標籤，而非預測結果。右圖依序揭露同一批結果的兩個預測群組；AUC 長條再累積正確排序（綠色）與半分平手（藍色）的貢獻，分母為全部十五組配對。這是人工建構的評估算例，而非利用測試集標籤擬合預測機率的程序。校準與精細度的討論可參考既有文獻 DeGroot 與 Fienberg（1983）。低 ECE 無法單獨證明區分能力，應視需求同時報告排序與適當評分指標。

*以上兩項原創動畫及靜態預覽：CC BY-SA 4.0。* 數值均為人工示意，非模型實測。MkDocs 可用 Play／Pause（Tab、Enter）；窄螢幕可聚焦圖框並用方向鍵水平捲動。

## 變體

- **最大校準誤差**取最大的箱差距，而非加權平均，因此強調最差的箱。
- **自適應分箱**選擇每箱預測數相等的分箱，減少稀疏箱中的變異（Nixon 等人，2019）。
- **類別別 ECE**分別計算每個類別的差距，可以發現稀有類別上的校準偏差（Nixon 等人，2019）。

## 結果與限制

- ECE 容易計算也容易解釋，而且直接量化校準所要消除的差距。
- 其數值取決於箱的數量與位置，因此跨論文比較時需要相同的分箱方式。Naeini 等人（2015）以貝氏方式處理同樣的分箱問題。
- 在小樣本中有偏差，預測很少的箱也很嘈雜。
- 它不衡量銳利度與區分能力。一個永遠預測基礎比率的模型，ECE 可能很低，但毫無用處。結合校準與精細度的 Brier 分數可避免這個問題（Brier，1950；DeGroot 與 Fienberg，1983）。

## 應用

- **比較校準方法**：在影像分類器上，比較[溫度縮放](temperature-scaling.md)前後的 ECE（Guo 等人，2017）。
- **監控已部署的模型**：隨輸入分布改變，追蹤校準隨時間的變化。
- **報告**：以單一數字放在模型卡或論文中，並搭配可靠度圖一起解讀。

## 開放問題

- 一種不依賴分箱、在小樣本中穩定且無偏的校準衡量方式，仍是研究問題。
- ECE 是為分類定義的。把可比較的度量延伸到結構化預測與生成模型，仍無定論。

## 參考文獻

### 奠基性論文

- Guo, C., Pleiss, G., Sun, Y. & Weinberger, K. Q. (2017). On calibration of modern neural networks. In *Proceedings of the 34th International Conference on Machine Learning*, PMLR 70. https://proceedings.mlr.press/v70/guo17a.html — 以 ECE 與可靠度圖顯示現代網路的校準偏差。
- DeGroot, M. H. & Fienberg, S. E. (1983). The comparison and evaluation of forecasters. *The Statistician* 32(1/2), 12–22. https://doi.org/10.2307/2987588 — 定義校準，並把預測分數分解為校準與精細度。
- Naeini, M. P., Cooper, G. F. & Hauskrecht, M. (2015). Obtaining well calibrated probabilities using Bayesian binning. In *Proceedings of the 29th AAAI Conference on Artificial Intelligence*. https://doi.org/10.1609/aaai.v29i1.9602 — 介紹貝氏分箱以取得校準後的機率，並討論分箱誤差。
- Brier, G. W. (1950). Verification of forecasts expressed in terms of probability. *Monthly Weather Review* 78(1), 1–3. https://doi.org/10.1175/1520-0493(1950)078<0001:VOFEIT>2.0.CO;2 — 提出 Brier 分數，是不依賴分箱的替代度量。
- Niculescu-Mizil, A. & Caruana, R. (2005). Predicting good probabilities with supervised learning. In *Proceedings of the 22nd International Conference on Machine Learning*, 625–632. https://doi.org/10.1145/1102351.1102430 — 以校準度量評估分類器的機率。

### 綜述與教科書
- Nixon, J., Dusenberry, M. W., Jerfel, G. & Nguyen, T. (2019). Measuring calibration in deep learning. arXiv:1904.01685. https://arxiv.org/abs/1904.01685 — 為 ECE 提出自適應分箱與類別別校準誤差的變體。

- Murphy, K. P. (2022). *Probabilistic Machine Learning: An Introduction*. MIT Press. https://github.com/probml/pml-book — Murphy 教科書系列的儲存庫；涵蓋校準與適當評分規則。
- Angelopoulos, A. N. & Bates, S. (2023). Conformal prediction: a gentle introduction. *Foundations and Trends in Machine Learning* 16(4), 494–591. https://doi.org/10.1561/2200000101 — 把校準度量與以覆蓋率為基礎的不確定性方法並列說明。
