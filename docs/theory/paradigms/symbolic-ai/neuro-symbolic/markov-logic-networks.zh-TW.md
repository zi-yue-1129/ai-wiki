---
translation_reviewed: 2026-11-04
---

# 馬可夫邏輯網路

馬可夫邏輯網路（MLN）是一組一階邏輯公式，每個公式附有一個實數權重。加上有限的物件集合後，它定義出所有可能世界上的一個馬可夫網路。一個世界滿足的公式（依權重加權）越多，它就越可能。本頁是[神經符號 AI](index.md)的一部分。

## 概述

古典邏輯把公式當成真或假，一個反例就會使規則失效。真實資料含有例外與不確定性。MLN 保留邏輯規則，但允許它們被違反，而違反的代價取決於權重。權重大的規則幾乎像硬約束，權重小的規則則是軟性偏好。Richardson 與 Domingos（2006）提出了一階邏輯與馬可夫網路的這種結合。

## 關鍵概念

- **公式與權重**：一階公式 \(F_i\) 配上權重 \(w_i\)。正權重偏好使公式成立的世界。
- **基底化（grounding）**：把物件的每種組合代入公式，得到命題公式。MLN 在基底化的原子上定義一個馬可夫網路。
- **可能世界**：對所有基底化原子的真值指派。
- **硬約束與軟約束**：權重為無限大的公式，必須在任何機率非零的世界中成立；有限權重則為軟約束。
- **基底馬可夫網路**：對所有物件基底化全部公式所得到的馬可夫網路。其節點是基底原子，每個基底化的公式對其原子貢獻一個因子。

## 運作方式

對世界 \(x\)，令 \(n_i(x)\) 為公式 \(i\) 為真的基底化實例數。MLN 定義

\[
P(X=x)=\frac{1}{Z}\exp\!\Big(\sum_i w_i\, n_i(x)\Big),
\]

其中 \(Z\) 為正規化的分割函數。從資料學習權重即最大化概似，而 \(w_i\) 的梯度是觀測到的計數 \(n_i\) 與模型下期望值之差。推論（例如計算查詢原子的機率）需要近似方法，通常是在基底化網路上做馬可夫鏈蒙地卡羅或信念傳播。基底化網路可能非常大，這是主要的實務問題。

### 以觀測證據進行條件化

<div role="region" tabindex="0" aria-label="可水平捲動的概念圖" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/mln-evidence-conditioning-still.svg" data-still-src="../../../../assets/concept-animations/mln-evidence-conditioning-still.svg" data-motion-src="../../../../assets/concept-animations/mln-evidence-conditioning-motion.svg" alt="四個世界的未正規化質量為 3、3、1、3；以 A 為真條件化後排除前兩個世界，剩餘機率為 0.25 和 0.75。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

在 MkDocs 使用 **播放／暫停**（滑鼠或鍵盤）；窄螢幕可聚焦圖表並水平捲動。減少動態效果模式與 GitHub 使用完整靜態圖。[靜態預覽](../../../../assets/concept-animations/mln-evidence-conditioning-still.svg)。原創圖，**CC BY-SA 4.0**。

考慮兩個布林基底原子 $A,B$，以及一條權重 $w=\ln 3$ 的基底蘊涵 $A\Rightarrow B$。世界 $(0,0),(0,1),(1,0),(1,1)$ 的成立計數為 $1,1,0,1$，未正規化質量為 $3,3,1,3$。未條件化時的分割函數為 $Z=10$。

觀測到 $A=1$ 後，前兩個世界被排除，正規化常數改為 $Z_{A=1}=1+3=4$。因此

$
P(B=1\mid A=1)=\frac{3}{1+3}=0.75.
$

違反規則的世界 $(1,0)$ 仍具有條件機率 $0.25$：有限權重規則是軟約束。淡出的列表示條件化而非刪除規則；右側長條呈現正規化機率。這是精確枚舉的示意算例，並非模型實測；較大的網路通常需要近似推論。

### 條件式權重學習：觀測計數減去期望計數

<div role="region" tabindex="0" aria-label="可水平捲動的概念圖" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/mln-conditional-gradient-still.svg" data-still-src="../../../../assets/concept-animations/mln-conditional-gradient-still.svg" data-motion-src="../../../../assets/concept-animations/mln-conditional-gradient-motion.svg" alt="在 A 為真時，成立計數的期望值為 0.75；觀測 B 為真得到正梯度 0.25，觀測 B 為假得到負梯度 −0.75。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

在 MkDocs 使用 **播放／暫停**（滑鼠或鍵盤）；窄螢幕可聚焦圖表並水平捲動。減少動態效果模式與 GitHub 使用完整靜態圖。 [靜態預覽](../../../../assets/concept-animations/mln-conditional-gradient-still.svg). 原創圖，**CC BY-SA 4.0**.

沿用單一規則 $A\Rightarrow B$ 的算例，並以 $A=1$ 為條件。對標籤 $b\in\{0,1\}$，成立計數即為 $b$。條件對數概似為 $\ell(w)=bw-\log(1+e^w)$，因此

$
\frac{\partial\ell}{\partial w}=b-\frac{e^w}{1+e^w}.
$

當 $w=\ln 3$ 時，條件期望計數為 $0.75$。正標籤 $b=1$ 的梯度為 $+0.25$，負標籤 $b=0$ 的梯度為 $-0.75$。帶符號的長條從零往相反方向延伸，因此梯度上升會對第一種觀測增加規則權重，對第二種觀測減少權重。這是相同權重下的兩種獨立假設觀測，而不是連續訓練步驟。最小化負對數概似時，梯度符號反轉。一般 MLN 的期望計數須對條件世界分布求期望，精確枚舉通常不可行。所有數值皆為示意而非模型實測。

### 利用局部因子進行 Gibbs 更新

<div role="region" tabindex="0" aria-label="可水平捲動的概念圖" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/mln-gibbs-conditional-still.svg" data-still-src="../../../../assets/concept-animations/mln-gibbs-conditional-still.svg" data-motion-src="../../../../assets/concept-animations/mln-gibbs-conditional-motion.svg" alt="兩個蘊涵因子在 A 為真、C 為假時，對 B 的兩個狀態產生質量 3 和 2，正規化為 0.6 和 0.4；抽樣值 0.4 選擇 B 為真。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

在 MkDocs 使用 **播放／暫停**（滑鼠或鍵盤）；窄螢幕可聚焦圖表並水平捲動。減少動態效果模式與 GitHub 使用完整靜態圖。[靜態預覽](../../../../assets/concept-animations/mln-gibbs-conditional-still.svg)。原創圖，**CC BY-SA 4.0**。

考慮兩條基底規則 $A\Rightarrow B$ 與 $B\Rightarrow C$，權重分別為 $\ln3$ 與 $\ln2$。固定 $A=1,C=0$。當 $B=1$ 時只有第一條規則成立，質量為 3；當 $B=0$ 時只有第二條規則成立，質量為 2。因此單一位置的完整條件機率為 $P(B=1\mid A=1,C=0)=3/5=0.6$。

Gibbs 更新從 $[0,1)$ 均勻抽取 $u$；若 $u<0.6$，設定 $B=1$，否則設定 $B=0$。動畫將兩個質量正規化，並展示示意抽樣值 $u=0.4$，因此新狀態為 $B=1$。不包含待更新原子的因子會在條件機率比值中消去。這是一次條件更新，而非完整 MCMC 推論；在較大的網路中，其他非證據原子也需更新，且須評估混合情形。所有數值皆為示意。

## 變體

- **判別式與生成式的權重學習**：分別為根據其他原子預測某些原子而擬合權重，或為建模完整的聯合分布而擬合權重。
- **利用對稱性的推論**：針對行為相似的物件群組進行推論，避免基底化每一條公式，在大型領域中降低成本。
- **學習公式本身**：同時在公式與權重上搜尋，比只學權重昂貴得多。

## 結果與限制

- MLN 在同一模型中結合邏輯知識與不確定性，因此專家的規則可以保留，並由資料加以調整。
- 基底化網路隨物件數與公式的元數增長，因此大型領域中的推論與學習都很昂貴。
- 近似推論可能不準確，而機率值依賴所選的權重，其解釋也不一定容易。
- 從資料學習公式而非手工撰寫，本身很困難，在許多應用中這是瓶頸。

## 應用

- **實體解析**：利用屬性與關係的規則，判斷不同紀錄是否指向同一實體（Richardson 與 Domingos，2006）。
- **關係分類**：預測物件的標籤，而該標籤取決於相關物件的標籤。
- **資訊抽取**：結合關於文字的規則與雜訊信號的學得權重。

## 開放問題

- 把推論擴展到非常大的領域是主要的研究問題，而只有在模型具有對稱性時，利用對稱性的方法才有幫助。
- 把 MLN 與深度神經特徵結合，使權重由網路產生，可以將其與 Garcez 與 Lamb（2023）所述的神經符號研究方向連結起來。
- 從雜訊資料同時學習結構與權重，並對學得規則的品質提供保證，仍是未解問題。

## 參考文獻

### 奠基性論文

- Richardson, M. & Domingos, P. (2006). Markov logic networks. *Machine Learning* 62(1–2), 107–136. https://doi.org/10.1007/s10994-006-5833-1 — 定義 MLN、其作為馬可夫網路的語意，以及在關係學習中的應用。
- Evans, R. & Grefenstette, E. (2018). Learning explanatory rules from noisy data. *Journal of Artificial Intelligence Research* 61, 1–64. https://doi.org/10.1613/jair.5714 — 從雜訊資料學習邏輯規則，是加權公式的相關方法。
- Serafini, L. & Garcez, A. d'A. (2016). Logic tensor networks: deep learning and logical reasoning from data and knowledge. arXiv:1606.04422. https://arxiv.org/abs/1606.04422 — 說明如何把實數值邏輯與神經網路結合，是混合公式與學習的另一種方式。

### 綜述與教科書

- Garcez, A. d'A. & Lamb, L. C. (2023). Neurosymbolic AI: the 3rd wave. *Artificial Intelligence Review* 56(11), 12387–12406. https://doi.org/10.1007/s10462-023-10448-w — 把馬可夫邏輯網路置於神經符號研究的脈絡中。
- Domingos, P. & Lowd, D. (2009). *Markov Logic: An Interface Layer for Artificial Intelligence*. Synthesis Lectures on Artificial Intelligence and Machine Learning. https://doi.org/10.2200/S00206ED1V01Y200907AIM007 — 馬可夫邏輯的短篇專著，涵蓋其語意、推論與權重學習。
