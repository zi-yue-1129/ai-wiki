---
translation_reviewed: 2026-10-29
---

# 信念傳播

信念傳播（BP）透過在相鄰節點之間傳遞訊息，計算圖模型中的邊際分布。在樹上，結果是精確的。在有迴路的圖上，同樣的更新式被當作近似使用，稱為迴路信念傳播。本頁是[機率圖模型](index.md)的一部分。

## 概述

以對其他所有變數求和的方式計算邊際分布 \(p(x_i)\)，成本隨變數數量呈指數成長。BP 利用圖的結構避開這個問題：每個因子把它對某變數所知的摘要送給該變數，每個變數再把綜合後的資訊送回去。這些摘要就是訊息。

## 關鍵概念

- **訊息**：關於變數的函數，摘要了透過某條邊看到的圖其餘部分的資訊。
- **信念**：節點上所有傳入訊息的乘積，經正規化後的結果。在樹上收斂時，它就是精確的邊際分布。
- **和積規則**：從因子 \(f\) 送往變數 \(x\) 的訊息，先乘上來自其他變數的傳入訊息，再把 \(f\) 中除 \(x\) 以外的變數全部加總掉。
- **最大積規則**：把和換成最大值的同一套方案。它求的是最可能的組態，而非邊際分布。

## 運作方式

在因子圖上，令 \(\mu_{f\to x}\) 表示從因子 \(f\) 到變數 \(x\) 的訊息，\(\mu_{x\to f}\) 表示反方向的訊息。和積更新式為

\[
\mu_{f\to x}(x) = \sum_{\mathbf{x}_f\setminus x} f(\mathbf{x}_f)\prod_{y\in \mathrm{ne}(f)\setminus x}\mu_{y\to f}(y),
\qquad
\mu_{x\to f}(x)=\prod_{g\in \mathrm{ne}(x)\setminus f}\mu_{g\to x}(x),
\]

其中 \(\mathrm{ne}(\cdot)\) 表示在因子圖中的鄰居。在樹上，由葉節點到根、再由根回到葉節點的兩次掃描，就能算出每個訊息一次，使每個信念都精確（Kschischang 等人，2001）。成本與邊數成線性關係，遠低於直接對聯合分布求和。

在有迴路的圖上，訊息會不斷變動，BP 不再保證停止。把同樣的更新式執行到穩定為止，稱為迴路 BP。其不動點對應於 Bethe 自由能的駐點，這是模型真實自由能的一種近似。Yedidia 等人（2005）說明了這個連結，並提出以較大變數群為單位傳遞訊息的廣義 BP。

### 教學動畫：樹狀圖上的精確訊息傳遞

![四階段因子樹訊息傳遞：局部證據、向內收集、向外分發與邊際信念](../../../../assets/concept-animations/tree-belief-propagation-motion.svg)

*原創教學動畫，CC BY-SA 4.0。* [GitHub 靜態預覽](../../../../assets/concept-animations/tree-belief-propagation-still.svg)。MkDocs 網站的**播放／暫停**按鈕支援 Tab 與 Enter 鍵盤操作；啟用減少動態效果時改顯示靜態邊際分布圖。

範例是二元變數的因子樹 \(X_1-f_{12}-X_2-f_{23}-X_3\)。**可精確計算的教學示意**中，狀態 (0,1) 的單點權重分別為 \(\phi_1=(0.9,0.1)\)、\(\phi_2=(0.5,0.5)\)、\(\phi_3=(0.2,0.8)\)；兩個成對因子對相同狀態給予權重 2、不同狀態給予權重 1。首先輸入葉節點證據，再沿因子節點向內將訊息收集至根節點 \(X_2\)，最後向外分發。**傳給某個鄰居的訊息，不能再乘入來自該鄰居的訊息**，以避免在樹上重複計算。正規化傳入訊息的乘積後，可得 \(P(X_1=0)\approx0.887\)、\(P(X_2=0)\approx0.535\)、\(P(X_3=0)\approx0.230\)，與直接枚舉一致。長條圖依示意勢函數計算，**並非實測資料**。精確性適用於樹狀圖，不能直接推廣至有迴路的信念傳播（Kschischang 等人，2001）。

### 教學動畫：迴路信念傳播收斂不代表精確

<div class="concept-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="教學動畫；使用左右方向鍵捲動">
<div style="width:640px;min-width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/bp-loopy-triangle-still.svg" data-motion-src="../../../../assets/concept-animations/bp-loopy-triangle-motion.svg" data-still-src="../../../../assets/concept-animations/bp-loopy-triangle-still.svg" alt="二元三角圖的對稱訊息勝算；逐步更新的邊際信念超過精確枚舉的機率" style="width:640px;min-width:640px;max-width:none;height:auto">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。* [GitHub 靜態預覽](../../../../assets/concept-animations/bp-loopy-triangle-still.svg). MkDocs 網站可使用 Tab 與 Enter 操作播放／暫停；窄螢幕可聚焦後使用方向鍵或觸控水平捲動，減少動態效果模式則提供靜態圖。

考慮三角圖上的三個二元變數，單點權重皆為 $(2,1)$，成對勢函數在狀態相同時為 3、不同時為 1。從均勻訊息初始化時，由對稱性可知六個有向成對 BP 訊息具有相同勝算 $r_n=m_n(0)/m_n(1)$。每次同步更新及正規化後的節點信念滿足

$$
r_{n+1}=\frac{6r_n+1}{2r_n+3},\quad r_0=1,
$$

$$
b_n(0)=\frac{2r_n^2}{1+2r_n^2}.
$$

移動標記呈現前五次更新；左下角長條顯示 $r_n/2$。線段是離散更新之間的視覺內插。直接枚舉八個狀態，未正規化總權重為 297，任一指定變數為零的權重為 246，因此 $P(X_i=0)=246/297\approx0.8283$。正的不動點為 $r_*=(3+\sqrt{17})/4$，對應信念約 0.864，並非精確邊際機率。這是有迴路的圖上收斂不代表精確的明確反例（參見參考文獻 Yedidia 等人，2005）。所有數值皆由教學勢函數算出，並非模型實測結果。

### 教學動畫：和積與最大積消去

<div class="concept-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="教學動畫；使用左右方向鍵捲動">
<div style="width:640px;min-width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/bp-sum-max-elimination-still.svg" data-motion-src="../../../../assets/concept-animations/bp-sum-max-elimination-motion.svg" data-still-src="../../../../assets/concept-animations/bp-sum-max-elimination-still.svg" alt="二乘二聯合權重表；求和偏好 X 等於零，取最大值則偏好 X 等於一" style="width:640px;min-width:640px;max-width:none;height:auto">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。* [GitHub 靜態預覽](../../../../assets/concept-animations/bp-sum-max-elimination-still.svg). MkDocs 網站可使用 Tab 與 Enter 操作播放／暫停；窄螢幕可聚焦後使用方向鍵或觸控水平捲動，減少動態效果模式則提供靜態圖。

考慮二元變數 $X,Y$ 的未正規化聯合權重（列為 $X$、欄為 $Y$）：

$$
W=\begin{bmatrix}4&3\\0.5&5\end{bmatrix}.
$$

和積藉由將每列元素相加消去 $Y$，得到權重 $(7,5.5)$，除以 12.5 正規化後為機率 $(0.56,0.44)$。最大積則保留每列最佳相容元素，得到 $(4,5)$。因此 $X$ 的邊際眾數為 0，但唯一的聯合最大後驗（MAP）組態為 $(X,Y)=(1,1)$。動畫先累加兩種顏色的求和長條，再以橘色長條呈現較大的元素；外框標示勝出的列。中間長度為視覺內插，而非額外的機率狀態。權重為合成教學數值。在較大的樹上，最大積透過回溯相容的最大化組態求出聯合最佳解，而非將最大值分數解讀為正規化的邊際機率（參見參考文獻 Kschischang 等人，2001）。

### 教學動畫：阻尼抑制訊息震盪

<div class="concept-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="教學動畫；使用左右方向鍵捲動">
<div style="width:640px;min-width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/bp-damped-oscillation-still.svg" data-motion-src="../../../../assets/concept-animations/bp-damped-oscillation-motion.svg" data-still-src="../../../../assets/concept-animations/bp-damped-oscillation-still.svg" alt="比較有無阻尼的正規化二元訊息機率；無阻尼時在二分之一上下震盪，有阻尼時則單調逼近" style="width:640px;min-width:640px;max-width:none;height:auto">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。* [GitHub 靜態預覽](../../../../assets/concept-animations/bp-damped-oscillation-still.svg). MkDocs 網站可使用 Tab 與 Enter 操作播放／暫停；窄螢幕可聚焦後使用方向鍵或觸控水平捲動，減少動態效果模式則提供靜態圖。

考慮對稱二元三角圖，單點勢函數皆為 1，成對權重在狀態相同時為 1、不同時為 3。六個有向訊息均初始化為相同的正規化向量 $(p_0,1-p_0)=(0.9,0.1)$。無阻尼的同步更新為 $F(p)=(p+3(1-p))/4=0.75-0.5p$。若將舊的正規化訊息與新的正規化訊息各取一半，則得到 $G(p)=0.5p+0.5F(p)=0.375+0.25p$。兩者的不動點均為 $p_*=0.5$，但無阻尼的誤差乘數為 $-0.5$，有阻尼時則為 $0.25$。

藍色實線在不動點上下交替震盪；青綠色虛線由上方單調逼近。移動標記呈現六次同步更新，離散更新之間以線性內插呈現。縱軸是**訊息的分量**，而非節點邊際機率。這個解析教學算例說明阻尼可抑制震盪，並非實測數據，也不保證一般迴路 BP 收斂或改善邊際精確度。訊息正規化方式與在機率空間施加阻尼的選擇都很重要。

### 教學動畫：最大積的回溯

<div class="concept-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="教學動畫；使用左右方向鍵捲動">
<div style="width:640px;min-width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/bp-max-traceback-still.svg" data-motion-src="../../../../assets/concept-animations/bp-max-traceback-motion.svg" data-still-src="../../../../assets/concept-animations/bp-max-traceback-still.svg" alt="兩組二元成對權重表向根節點 B 傳入最大值分數；選出根狀態後，回溯至相容的葉節點組態 A 為零、C 為一" style="width:640px;min-width:640px;max-width:none;height:auto">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。* [GitHub 靜態預覽](../../../../assets/concept-animations/bp-max-traceback-still.svg). MkDocs 網站可使用 Tab 與 Enter 操作播放／暫停；窄螢幕可聚焦後使用方向鍵或觸控水平捲動，減少動態效果模式則提供靜態圖。

考慮二元鏈 $A-B-C$，單點權重皆為 1。$AB$ 的成對權重表（列為 A、欄為 B）為 $((4,1),(2,3))$，$BC$ 的權重表（列為 B、欄為 C）為 $((1,5),(4,1))$。先對每個傳入因子的葉節點狀態取最大值，並儲存各個可能根狀態對應的最大化指派。傳入 B 的未正規化最大積訊息分別為 A 的 $(4,3)$ 與 C 的 $(5,4)$。逐分量相乘得到根分數 $(20,12)$，因此選擇 $B=0$。

回傳時依照選定的根狀態查詢先前儲存的指派：AB 表的 B0 欄勝出元素給出 $A=0$，BC 表的 B0 列勝出元素給出 $C=1$。唯一的聯合最佳組態為 $(0,0,1)$，未正規化權重為 20。色彩外框先標示條件最大值，再用橘色外框標出相容的回溯選擇；移動圓點呈現向內與向外的資訊流。根分數是最大值權重，而非邊際機率；平手時必須選擇相容的指派。所有數值皆為可精確計算的合成教學算例，並非模型實測結果。樹上的精確計算遵循參考文獻 Kschischang 等人（2001）的和積／最大積架構。

## 變體

- **最大積**及其對數空間版本**最小和**，在樹上計算最可能的組態，常用於解碼。
- **廣義信念傳播**在變數群之間而非單一變數之間傳遞訊息，在有短迴路的圖上可提高精確度（Yedidia 等人，2005）。
- **阻尼更新**把新訊息與舊訊息平均，使迴路 BP 更容易收斂。

## 結果與限制

- 在樹上，BP 是精確的，且執行時間與圖的大小成線性關係。這是它實用的主要原因。
- 在有迴路的圖上，BP 在實務中常能收斂到準確的近似，但也可能振盪，或收斂到不佳的不動點。沒有一般性保證。
- 圖很密或勢函數很強時，Bethe 近似可能不準確。
- 因子圖上的訊息傳遞，是錯誤更正碼迭代解碼的共同基礎（Kschischang 等人，2001）。

## 應用

- **錯誤更正碼**：迭代訊息傳遞用於解碼渦輪碼與低密度同位元檢查碼。
- **序列模型**：[隱馬可夫模型](hidden-markov-models.md)的前向–後向演算法，就是鏈上的 BP。

## 開放問題

- 迴路 BP 的收斂條件，目前只對受限的圖與勢函數類別已知。
- 廣義 BP 中如何選擇變數群，以在精確度與成本之間取捨，沒有通用方法。
- 在具有密集、異質因子的大型模型中，以 BP 做學習與推論仍是活躍的研究方向。

## 參考文獻

### 奠基性論文

- Kschischang, F. R., Frey, B. J. & Loeliger, H.-A. (2001). Factor graphs and the sum-product algorithm. *IEEE Transactions on Information Theory* 47(2), 498–519. https://doi.org/10.1109/18.910572 — 把信念傳播統一為因子圖上的和積演算法，並說明在樹上的精確性。
- Yedidia, J. S., Freeman, W. T. & Weiss, Y. (2005). Constructing free-energy approximations and generalized belief propagation algorithms. *IEEE Transactions on Information Theory* 51(7), 2282–2312. https://doi.org/10.1109/tit.2005.850085 — 說明迴路 BP 的不動點對應於 Bethe 自由能的駐點，並提出廣義 BP。

### 綜述與教科書

- Wainwright, M. J. & Jordan, M. I. (2008). Graphical models, exponential families, and variational inference. *Foundations and Trends in Machine Learning*. https://doi.org/10.1561/2200000001 — 把訊息傳遞與變分近似連結起來。
- Murphy, K. P. (2022). *Probabilistic Machine Learning: An Introduction*. MIT Press. https://github.com/probml/pml-book — Murphy 教科書系列的儲存庫；涵蓋樹與迴路圖上的信念傳播。
- Lauritzen, S. L. & Spiegelhalter, D. J. (1988). Local computations with probabilities on graphical structures and their application to expert systems. *Journal of the Royal Statistical Society, Series B* 50(2), 157–194. https://doi.org/10.1111/j.2517-6161.1988.tb01721.x — 在接合樹上的局部計算，是訊息傳遞精確推論的對應方法。
