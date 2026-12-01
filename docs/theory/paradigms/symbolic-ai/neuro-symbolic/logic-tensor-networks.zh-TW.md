---
translation_reviewed: 2026-11-04
---

# 邏輯張量網路

邏輯張量網路（LTN）是一種神經符號框架，其中一階公式獲得 [0, 1] 中的實數真值，使知識庫能與神經網路一起訓練。本頁是[神經符號 AI](index.md)的一部分。

## 概述

邏輯能精確地陳述規則，神經網路則從資料中學習模式。LTN 要問的是：學習者能否被訓練成既滿足邏輯公理，又能擬合有標籤的範例。Serafini 與 d'Avila Garcez（2016）提出了這個方法，其一階語言的符號以向量與神經網路來落地（ground）。Badreddine 等人（2022）給出完整的框架與語意。

## 關鍵概念

- **落地（grounding）**：每個常數映射為一個向量，每個述詞映射為一個神經網路，對其論元回傳 [0, 1] 中的真值。
- **模糊連接詞**：合取、析取、否定與蘊涵以模糊運算子計算。運算子的選擇會影響模型學到的內容。
- **量詞**：全稱與存在量詞以有限組落地上的真值聚合來近似，例如使用廣義平均。
- **滿足度**：在目前的落地下，公式成立的程度。訓練的目標是最大化知識庫的滿足度。

## 運作方式

訓練結合兩個項。資料損失是有標籤落地上的一般監督式損失。滿足損失則懲罰真值偏低的公理。最小化兩者之和會同時調整述詞網路與向量落地。

假設知識庫包含述詞 Smokes(x) 與 Friends(x, y)，以及公理「對所有 x 與 y，若 x 與 y 是朋友且 x 抽菸，則 y 抽菸」。每個物件是一個向量，公理在每一對物件上求值，真值再對所有配對聚合。梯度回傳到述詞網路，使模型朝向符合公理的數值調整。此例為示意；確切的運算子與聚合方式請見原論文。

### 使用 p-mean error 近似全稱量詞

<div role="region" tabindex="0" aria-label="可水平捲動的概念圖" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/ltn-pmean-error-still.svg" data-still-src="../../../../assets/concept-animations/ltn-pmean-error-still.svg" data-motion-src="../../../../assets/concept-animations/ltn-pmean-error-motion.svg" alt="三個真值及其平方誤差依序聚合成約 0.524 的全稱真值。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

在 MkDocs 使用 **播放／暫停**（滑鼠或鍵盤）；窄螢幕可聚焦圖表並水平捲動。減少動態效果模式與 GitHub 使用完整靜態圖。[靜態預覽](../../../../assets/concept-animations/ltn-pmean-error-still.svg)。原創圖，**CC BY-SA 4.0**。

給定三個基底化公式的真值 $u=(1,0.8,0.2)$，全稱量詞可以使用 p-mean error 聚合（Badreddine 等人，2022）：

$
A_{\forall,p}(u)=1-\left(\frac{1}{3}\sum_{j=1}^3(1-u_j)^p\right)^{1/p}.
$

當 $p=2$，平方誤差為 $0,0.04,0.64$，平均約為 $0.227$，開根號約為 $0.476$，聚合真值約為 $0.524$。相對地，真值的算術平均為 $0.667$。從 1 提高 $p$ 會讓聚合對較低真值更敏感；其極限為最小真值。長條呈現逐步算術運算，並非最佳化軌跡或模型實測結果。

### 全稱聚合器如何分配梯度

<div role="region" tabindex="0" aria-label="可水平捲動的概念圖" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/ltn-universal-gradient-still.svg" data-still-src="../../../../assets/concept-animations/ltn-universal-gradient-still.svg" data-motion-src="../../../../assets/concept-animations/ltn-universal-gradient-motion.svg" alt="真值 1、0.8、0.2 對應誤差 0、0.2、0.8，滿足度偏導數為 0、0.140、0.560。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

在 MkDocs 使用 **播放／暫停**（滑鼠或鍵盤）；窄螢幕可聚焦圖表並水平捲動。減少動態效果模式與 GitHub 使用完整靜態圖。 [靜態預覽](../../../../assets/concept-animations/ltn-universal-gradient-still.svg). 原創圖，**CC BY-SA 4.0**.

沿用前一個 $p=2$ 的示意算例，令 $E=\sqrt{\frac{1}{3}\sum_j(1-u_j)^2}$、$A=1-E$。當 $E>0$ 時，由鏈鎖律得到

$
\frac{\partial A}{\partial u_j}=\frac{1-u_j}{3E}.
$

在 $u=(1,0.8,0.2)$ 時，$E\approx0.476$，三個偏導數約為 $0$、$0.140$、$0.560$。第三個基底化實例的局部滿足度梯度是第二個的四倍。動畫依序展開真值、誤差及偏導數長條（梯度長條採共同尺度）。這是真值的偏導數而非網路參數梯度；實際參數梯度還取決於述詞的 Jacobian 及其他損失項。最小化 $1-A$ 時偏導數符號相反。當誤差為零，此未穩定化的 RMS 表達式在無約束空間不可微，實作可能加入數值穩定化。這是示意梯度計算，而非模型實測。

### 量詞順序改變聚合結果

<div role="region" tabindex="0" aria-label="可水平捲動的概念圖" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/ltn-quantifier-order-still.svg" data-still-src="../../../../assets/concept-animations/ltn-quantifier-order-still.svg" data-motion-src="../../../../assets/concept-animations/ltn-quantifier-order-motion.svg" alt="二乘二單位真值矩陣先逐列聚合存在量詞再聚合全稱量詞，得到 0.707；先逐欄聚合全稱量詞再聚合存在量詞，得到 0.293。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

在 MkDocs 使用 **播放／暫停**（滑鼠或鍵盤）；窄螢幕可聚焦圖表並水平捲動。減少動態效果模式與 GitHub 使用完整靜態圖。[靜態預覽](../../../../assets/concept-animations/ltn-quantifier-order-still.svg)。原創圖，**CC BY-SA 4.0**。

令 $R(x,y)$ 的真值矩陣為 $\begin{pmatrix}1&0\\0&1\end{pmatrix}$，橫列對應 $x$，直欄對應 $y$。使用存在量詞 p-mean $A_{\exists,2}(u)=\sqrt{\operatorname{mean}(u^2)}$ 與前述全稱量詞 p-mean error，兩者皆不加入數值穩定化（Badreddine 等人，2022）。

對 $\forall x\exists y\,R(x,y)$，先將各橫列聚合為 $\sqrt{1/2}\approx0.707$，再對兩個相同真值做全稱聚合，結果仍為 $0.707$。對 $\exists y\forall x\,R(x,y)$，先將各直欄聚合為 $1-\sqrt{1/2}\approx0.293$，再對兩個相同真值做存在聚合，結果仍為 $0.293$。動畫先展開內層聚合，再展開外層聚合。

兩種順序的語意不同：前者允許每個橫列各自選擇見證物，後者要求共同的見證物。有限 $p$ 的結果是近似真值，並非機率或模型實測值；在 min/max 極限下，兩者分別為 1 與 0。

## 主要方法

- [馬可夫邏輯網路](markov-logic-networks.md)：為給定公式附上權重，定義可能世界上的機率分布。MLN 保留機率語意，而 LTN 使用實數真值。
- [可微分歸納邏輯程式設計](differentiable-ilp.md)：從範例學習規則，而非滿足事先給定的公理。

## 與其他頁面的連結

- [知識圖譜](../knowledge-graphs/index.md)提供 LTN 可以訓練的關係與公理。
- [神經符號 AI](index.md)把 LTN 放在把邏輯當作訓練約束的方法之中。
- Lake 等人（2017）主張學習系統需要這類結構化知識，這也是以公理為基礎的方法的動機。

## 應用

- **帶背景知識的學習**：在標籤稀少、但已知類別之間公理的情況下訓練分類器。
- **關係資料**：把學得的述詞與關係公理結合，例如用於知識補全。
- **檢查模型**：找出訓練後的模型違反了哪些公理，提供可解釋的行為測試。

## 開放問題

- 模糊語意與量詞聚合的選擇會改變結果，而哪些選擇是合理的，理論上尚不完整。
- 為所有物件配對落地的成本隨物件數平方增長，因此擴展到大型領域很困難。
- 滿足度是否真正反映邏輯蘊涵，而非僅是有用的近似，仍有爭議。

## 參考文獻

### 奠基性論文

- Serafini, L. & d'Avila Garcez, A. (2016). Logic tensor networks: deep learning and logical reasoning from data and knowledge. arXiv:1606.04422. https://arxiv.org/abs/1606.04422 — 提出 Real Logic，並在資料之外訓練神經落地以滿足一階公理。
- Badreddine, S., d'Avila Garcez, A., Serafini, L. & Spranger, M. (2022). Logic tensor networks. *Artificial Intelligence* 303, 103649. https://doi.org/10.1016/j.artint.2021.103649 — 完整的框架、語意與訓練方法。
- Lake, B. M., Ullman, T. D., Tenenbaum, J. B. & Gershman, S. J. (2017). *Building machines that learn and think like people*. *Behavioral and Brain Sciences* 40, e253. https://doi.org/10.1017/S0140525X16001837 — 主張類人學習需要結構化知識，例如因果與組合式模型。

### 綜述與教科書

- Garcez, A. d'A. & Lamb, L. C. (2023). Neurosymbolic AI: the 3rd wave. *Artificial Intelligence Review* 56(11), 12387–12406. https://doi.org/10.1007/s10462-023-10448-w — 神經符號領域的綜述，包括實數值邏輯。
- Besold, T. R., d'Avila Garcez, A. S. & Bader, S. (2017). *Neural-Symbolic Learning and Reasoning: A Survey and Interpretation*. arXiv:1711.03902. https://arxiv.org/abs/1711.03902 — 綜述神經與符號方法如何結合於學習與推理。
