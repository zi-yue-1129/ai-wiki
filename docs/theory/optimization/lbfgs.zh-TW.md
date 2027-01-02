---
translation_reviewed: 2027-01-02
---

# L-BFGS

L-BFGS 是一種有限記憶的擬牛頓法。它由最近幾對參數差與梯度差近似 Hessian 的逆，且從不儲存完整的矩陣。Nocedal（1980）發展了有限儲存的 BFGS 更新；Liu 與 Nocedal（1989）其後研究其大型問題上的效能與縮放。[^limited][^liu]上層概述見[二階與擬牛頓方法](second-order.md)。

## 概述

BFGS 方法依據觀察到的梯度變化，建構 Hessian 逆的近似。完整的 BFGS 需要儲存 $d\times d$ 的矩陣，每步需要 $O(d^2)$ 的記憶體與時間，當 $d$ 達到數百萬時就太大了。L-BFGS 只保留最近 $m$ 對 $(s_k, y_k)$，其中 $s_k = \theta_{k+1} - \theta_k$，$y_k = \nabla L_{k+1} - \nabla L_k$。近似逆與梯度的乘積，可以用兩迴圈遞迴在 $O(md)$ 時間內算出。

## 問題

梯度下降在病態問題上很慢，因為不同方向的曲率差異很大。牛頓法能處理這個問題，但需要 Hessian。Liu 與 Nocedal 想知道：一段短的梯度歷史所含的曲率資訊，是否足以獲得 BFGS 的大部分好處，而且記憶體成本只隨變數數量線性成長。

## 核心想法

保留一段短的 $(s_k, y_k)$ 歷史，並用它定義隱含的 Hessian 逆近似。這個近似從不以矩陣的形式算出。每一步的搜尋方向，是把遞迴套用到目前的梯度上而得到；接著以線搜尋選擇步長。

## 演算法

1. 在目前點計算梯度 $g_k$。
2. 使用儲存的各對，以兩迴圈遞迴算出方向 $d_k = -H_k g_k$，其中 $H_k$ 為隱含的 Hessian 逆近似。
3. 以滿足 Wolfe 條件的線搜尋，選擇步長 $\alpha_k$。
4. 令 $\theta_{k+1} = \theta_k + \alpha_k d_k$，計算 $s_k$ 與 $y_k$，保留前先檢查下述曲率條件。最多儲存 $m$ 組有效曲率對。

記憶參數 $m$ 通常很小，它在近似品質與儲存空間之間做取捨。

![L-BFGS 雙迴圈遞迴動畫：保存近期曲率對、由新到舊反向掃描、以 H-zero 縮放，再由舊到新正向掃描。](../../assets/concept-animations/lbfgs-two-loop-motion.svg)

*原創四階段教學動畫，CC BY-SA 4.0。* 三組 \((s_i,y_i)\) 卡片是**有限記憶歷史的示意**，不是最佳化過程的實測數值。第一個迴圈由新到舊使用曲率對轉換 \(q\)，接著以初始逆 Hessian 縮放 \(H_0\) 取得 \(r\)，第二個迴圈再由舊到新掃描，最後得到供線搜尋使用的下降方向 \(d=-r\)。圖中刻意省略實際遞迴必需的係數 \(a_i,b_i\)；這是運算順序示意，**不是**完整數值演算法。MkDocs 支援播放／暫停及減少動態效果回退；GitHub 可檢視[四階段靜態概覽](../../assets/concept-animations/lbfgs-two-loop-still.svg)。


### 兩迴圈遞迴

將儲存的 $\ell \le m$ 對曲率資訊依舊到新，以局部索引 $i=0,\ldots,\ell-1$ 表示，並令 $\rho_i=1/(y_i^\top s_i)$。從 $q=g_k$ 開始，第一個迴圈**由新到舊**執行，保存每個純量 $a_i$：[^limited]

$$
a_i=\rho_i s_i^\top q,\qquad q\leftarrow q-a_i y_i.
$$

接著令 $r=H_k^{(0)}q$。常見的初始縮放採用最新的有效曲率對：[^liu]

$$
H_k^{(0)}=\gamma_k I,\qquad
\gamma_k=\frac{s_{\ell-1}^\top y_{\ell-1}}
{y_{\ell-1}^\top y_{\ell-1}}.
$$

若尚未儲存曲率對，則另選正的初始縮放。第二個迴圈**由舊到新**執行，重用先前保存的 $a_i$：[^limited]

$$
b_i=\rho_i y_i^\top r,\qquad
r\leftarrow r+s_i(a_i-b_i),\qquad d_k=-r
\ \text{after the loop}.
$$

純量 $a_i,b_i$ 是遞迴係數，與線搜尋的步長 $\alpha_k$ 不同。結果為 $r=H_k g_k$，過程不必建構 $H_k$。

### 曲率與線搜尋

當起始矩陣為正定，且每組保留的曲率對滿足 $s_i^\top y_i>0$ 時，逆 BFGS 更新會維持正定性。因此，對 $g_k\ne0$，有 $g_k^\top d_k=-g_k^\top H_k g_k<0$，算出的方向是下降方向。[^limited] 沿此方向取正步長時，Wolfe 曲率條件給出：[^liu]

$$
g_{k+1}^\top d_k\ge c_2 g_k^\top d_k,\qquad 0<c_2<1,
$$

代入 $s_k=\alpha_k d_k$，可得：

$$
s_k^\top y_k
=\alpha_k(g_{k+1}-g_k)^\top d_k
\ge \alpha_k(c_2-1)g_k^\top d_k>0.
$$

這說明曲率條件的作用不只在於降低損失；僅要求充分下降並沒有此保證。內積為零會使 $\rho_i$ 無定義，內積為負則失去正定性保證。不要將這種曲率對插入未修改的遞迴。略過它可保留既有的有效歷史；阻尼則會改變曲率對，必須指定規則。帶有雜訊的梯度差也需審慎處理；隨機擬牛頓變體需要額外機制，不能直接改用來自不同小批次的梯度。[^stochastic]

### 計算範例

以下為算術示例，並非效能測量。採用一組已儲存的曲率對 $s=(1,0)^\top$、$y=(2,1)^\top$，目前梯度為 $g=(3,4)^\top$。此時 $\rho=1/2$、$\gamma=2/5$。

| 階段 | 數值 |
|---|---|
| 第一個迴圈 | $a=3/2$，$q=g-a y=(0,5/2)^\top$ |
| 初始縮放 | $r_0=\gamma q=(0,1)^\top$ |
| 第二個迴圈 | $b=\rho y^\top r_0=1/2$，$r=r_0+s(a-b)=(1,1)^\top$ |
| 方向 | $d=-r=(-1,-1)^\top$，$g^\top d=-7<0$ |

另一種核對方式是直接計算一次逆 BFGS 更新：[^limited]

$$
H=(I-\rho s y^\top)(\gamma I)(I-\rho y s^\top)+\rho ss^\top
=\begin{pmatrix}3/5&-1/5\\-1/5&2/5\end{pmatrix}.
$$

因此 $Hg=(1,1)^\top$ 與遞迴結果一致，且 $Hy=s$ 可核對割線方程式。此處只為驗算範例才建構 $2\times2$ 矩陣；L-BFGS 本身使用儲存的曲率對。

## 結果

Liu 與 Nocedal 報告了大型測試問題上的數值實驗。其演算法與縮放章節支持上述說明；計時比較取決於測試問題與實作。本頁未重現這些實驗，也未引用效能數字。[^liu]

## 限制

- 傳統 L-BFGS 使用固定目標函數的梯度。來自不同小批次的梯度相減，可能將曲率與抽樣雜訊混在一起。隨機變體可在兩端使用相同樣本，或以 Hessian 向量乘積建構曲率，並搭配保護機制；小批次本身並非與有限記憶更新不相容。[^stochastic]
- 每一步都需要線搜尋，每個試探點都需要一次梯度計算。
- 記憶體 $m$ 限制了保留的曲率歷史。曲率變化快速的問題可能需要較大的 $m$，或需要重新啟動。

## 關聯

- [二階與擬牛頓方法](second-order.md)是上層概述，L-BFGS 與 K-FAC、Shampoo 並列於其中。
- [附克羅內克分解的曲率（K-FAC）](kfac/index.md)是針對神經網路、隨機設定的替代方法。
- [SGD 與動量](sgd-and-momentum/index.md)是 L-BFGS 通常比較的一階方法。
- [數學](../math/index.md)涵蓋推導中使用的 Wolfe 條件與 Hessian。

## 應用

- 以邏輯迴歸、條件隨機場等損失平滑且確定性的模型做擬合。
- 梯度精確且負擔得起的科學與工程最佳化問題。

## 開放問題

- 在梯度有雜訊時，應如何建構曲率對，才能讓 L-BFGS 用於隨機訓練？
- 對某一類問題，$m$ 的最佳選擇是什麼？

## 參考文獻

### 開創性論文

- Nocedal, J. (1980). *Updating Quasi-Newton Matrices with Limited Storage*. Mathematics of Computation, 35(151), 773–782. https://courses.grainger.illinois.edu/ece544na/fa2014/nocedal80.pdf — 發展有限儲存更新與遞迴逆 Hessian 乘積；第 2、4 節說明矩陣性質與遞迴。
- Liu, D. C. & Nocedal, J. (1989). *On the Limited Memory BFGS Method for Large Scale Optimization*. Mathematical Programming, 45, 503–528. https://doi.org/10.1007/BF01589116 — 研究 L-BFGS 的縮放，並報告其在大型問題上的數值表現。
- Martens, J. & Grosse, R. (2015). *Optimizing Neural Networks with Kronecker-factored Approximate Curvature*. ICML. https://arxiv.org/abs/1503.05671 — 針對神經網路的隨機曲率方法，與全批次的擬牛頓法形成對比。
- Amari, S. (1998). *Natural Gradient Works Efficiently in Learning*. Neural Computation, 10(2), 251–276. https://doi.org/10.1162/089976698300017746 — 自然梯度的想法，擬牛頓法以另一種方式近似它。

### 綜述與教科書

- Nocedal, J. & Wright, S. J. (2006). *Numerical Optimization*. 第 2 版. Springer. https://doi.org/10.1007/978-0-387-40065-5 — 擬牛頓法的教科書式介紹，包括有限記憶更新與 Wolfe 線搜尋。
- Nocedal, J. & Wright, S. J. (2006). *Numerical Optimization*，第 7 章：Large-Scale Unconstrained Optimization。Springer. https://doi.org/10.1007/978-0-387-40065-5_7 — 教科書中關於大型無約束最佳化的章節，有限記憶方法通常是在此情境下介紹的。
- Bottou, L., Curtis, F. E. & Nocedal, J. (2018). *Optimization Methods for Large-Scale Machine Learning*. arXiv:1606.04838. https://arxiv.org/abs/1606.04838 — 綜述擬牛頓法及其在隨機梯度下的使用。

[^limited]: Nocedal（1980），第 2、4 節，[*Updating Quasi-Newton Matrices with Limited Storage*](https://courses.grainger.illinois.edu/ece544na/fa2014/nocedal80.pdf)。
[^liu]: Liu 與 Nocedal（1989），演算法 2.1 與第 4 節，[作者提供的論文](https://users.iems.northwestern.edu/~nocedal/PDFfiles/limited-memory.pdf)。本頁使用其 Wolfe 不等式與逆 Hessian 縮放；數值範例為原創算術示例。
[^stochastic]: Bottou、Curtis 與 Nocedal（2018），第 6.2 節，[*Optimization Methods for Large-Scale Machine Learning*](https://arxiv.org/abs/1606.04838)，特別是曲率建構與正定性保護機制。
