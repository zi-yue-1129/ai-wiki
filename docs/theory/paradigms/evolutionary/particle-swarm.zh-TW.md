---
status: draft
last_reviewed: 2026-10-28
translation_reviewed: 2026-12-07
related:
  - theory/paradigms/evolutionary
  - theory/optimization
tags:
  - swarm
  - population-based
  - optimisation
aliases:
  - 粒子群最佳化
  - PSO
---

# 粒子群最佳化

粒子群最佳化（PSO）以一群粒子搜尋連續空間。每個粒子在空間中移動，同時被拉向它自己找到的最佳位置，以及其鄰居找到的最佳位置。它不使用梯度。

## 概觀

本頁是[演化計算與群體智慧](index.zh-TW.md)的子頁面。上層概述會把 PSO 與遺傳演算法、演化策略及螞蟻演算法比較。

## 問題

許多連續目標可以評估但無法微分，或是有雜訊且多峰。我們需要一個只用函數值探索空間的方法，而且不需要族群收斂到一點。

## 核心想法

Kennedy 與 Eberhart（1995）將每個粒子視為具有位置 \(x_i\) 與速度 \(v_i\)。每一步中，速度會被拉向兩個吸引子：該粒子曾經到達的最佳位置 \(p_i\)，以及整群或其鄰域所找到的最佳位置 \(g\)。由於速度會保留上一步的動量，粒子會衝過吸引子，並在其周圍搜尋，而不會停在上面。

## 演算法

在每一步從 \([0,1]\) 均勻抽取隨機數 \(r_1, r_2\)，標準形式為

\[
\begin{aligned}
v_i &\leftarrow \omega\,v_i + c_1r_1(p_i-x_i)
\\ &\quad + c_2r_2(g-x_i),
\\ x_i &\leftarrow x_i+v_i.
\end{aligned}
\]

其中 \(\omega\) 是慣性權重，\(c_1\) 與 \(c_2\) 分別權衡朝個體最佳與鄰域最佳移動的拉力。每次移動後，若新位置更好，就更新 \(p_i\) 與 \(g\)。此方法一般不保證收斂；實務上，群體會停留在搜尋到的最佳區域附近。慣性項由 Shi 與 Eberhart（1998）後來加入；1995 年的原始形式沒有這一項。

### 邊界處理：位置與速度是分開的選擇

上方的更新可能使粒子離開有界搜尋空間。只限制速度大小，並不能保證位置仍在盒狀邊界內。[^bounds] 對座標界限 $l_j\leq x_j\leq u_j$，應先區分提議位置 $y$ 與實際要評估的位置。其中一種位置修復方式是逐座標截斷：

$$
\begin{aligned}
y_j&=x_j+v_j^{\mathrm{new}},\\
x_j^{\mathrm{new}}&=\min(u_j,\max(l_j,y_j)).
\end{aligned}
$$

這個公式沒有規定下一次迭代要保留什麼速度。保留原速度、將越界分量歸零，或改變其符號，都會產生不同的後續動態。邊界處理可能影響搜尋偏差與效能，因此必須納入演算法的規格。[^bounds]

考慮以下**人工一維範例**：區間為 $[0,1]$，目前位置 $x=0.9$，提議速度 $v^{\mathrm{new}}=0.4$。未修正的位置為 $y=1.3$。三種明確定義的處理方式如下：

| 此例的處理方式 | 新位置 | 保留的速度 |
|---|---|---|
| 截斷位置，保留速度 | 1 | 0.4 |
| 截斷位置，速度歸零 | 1 | 0 |
| 反射位置，速度反向 | 0.7 | −0.4 |

反射那一列使用 $x^{\mathrm{new}}=2u-y$，並在穿越上界一次後將速度反向。若越界幅度很大，可能穿越多個邊界；此時反射一次並不足夠，必須重複處理，或使用能處理所有穿越的等價規則。表格定義的是這些教學範例的處理方式，並非通用命名慣例，也不表示推薦某個預設方法。

若盒狀限制的實作會修復每個提議位置，評估順序為：

1. 依目前群體狀態計算提議速度與位置。
2. 套用指定的位置修復與速度規則。
3. 在修復後的可行位置評估目標函數。
4. 將該評估與個體最佳、鄰域最佳紀錄比較，並把每個位置與對應分數一起儲存。

例如，最小化 $f(x)=x^2$，初始個體最佳位置 $p=0.9$ 的分數為 $0.81$。截斷至 1 時分數為 1，因此保留原個體最佳；反射至 $0.7$ 時分數為 $0.49$，則更新個體最佳為 $0.7$。若記錄尚未評估的提議，或把修復後的位置與提議位置的分數配在一起，就會破壞這份記憶。

此處所有數值都是精確的人工算例，並非基準測試結果。僅做盒狀邊界修復，並不能滿足額外限制，例如將多個座標耦合的非線性不等式。

[^bounds]: Bonyadi 與 Michalewicz（2017）第 3.1.1 節說明為何僅限制速度無法限制位置；見[作者提供的全文](https://cs.adelaide.edu.au/~zbyszek/PapersRB/PSOreview.pdf)。參考文獻中的 Helwig、Branke 與 Mostaghim（2013）報告邊界處理對偏差與效能的影響；其大學典藏提供摘要與書目資料。

## 動態圖解：個體最佳與全域最佳記憶

<div style="max-width:100%;overflow-x:auto" role="group" aria-label="粒子群個體最佳與全域最佳記憶動畫" tabindex="0">
<div style="width:640px">
<img data-source-asset-urls src="../../../assets/concept-animations/particle-swarm-best-still.svg" data-motion-src="../../../assets/concept-animations/particle-swarm-best-motion.svg" data-still-src="../../../assets/concept-animations/particle-swarm-best-still.svg" alt="三個粒子在二維二次目標函數上移動，虛線圓環保留各粒子的個體最佳位置，青綠色光環標示全域最佳位置，旁邊的最佳目標值隨迭代降低。" width="640" height="360">
</div>
</div>

*原創 CC BY-SA 4.0 教學動畫。* [GitHub 與減少動態效果模式的靜態預覽](../../../assets/concept-animations/particle-swarm-best-still.svg)。MkDocs 網站提供**播放動畫／暫停動畫**（鍵盤 Enter 或 Space）；窄螢幕可水平捲動圖片。

圖中的**實心粒子**為目前位置 $x_i$，**虛線圓環**保留個體歷史最佳位置 $p_i$，**青綠色圓環**標示群體全域最佳 $g$。背景橢圓是教學目標函數 $f(x,y)=(x-4)^2+(y-3)^2$ 的等高線，並非實測反應曲面。此例固定 $\omega=0.6$ 與兩項**有效吸引係數** $c_1r_1=c_2r_2=0.7$，以產生可重現的軌跡；一般 PSO 會重新抽樣隨機乘數。初始全域最佳目標值為 $5.20$，後續示意值包含 $1.27$ 與 $0.51$（四捨五入）。只有迭代邊界的離散位置才是 PSO 更新；中間的連續移動只是視覺內插。**所有粒子位置及數值均為人工示意，非實際最佳化基準測試。**原始方法見參考文獻中的 Kennedy 與 Eberhart（1995）、Shi 與 Eberhart（1998）。

初始條件依圖中的顏色為：

- 藍色：位置 $(1.2,5.2)$，速度 $(0.6,-0.1)$。
- 金色：位置 $(5.4,4.8)$，速度 $(-0.4,-0.2)$。
- 紫色：位置 $(2.3,1.2)$，速度 $(0.2,0.4)$。

初始個體最佳位置等於各自的位置；群體最佳為金色粒子。每輪先以同一輪更新前的位置、速度、個體最佳與群體最佳，計算全部新速度，再移動並評估新位置以更新最佳紀錄。

細虛線是預先計算的完整示意軌跡，不表示目前已評估過的歷史。

## 關鍵結果

本頁不引用 Kennedy 與 Eberhart（1995）的結果，因為尚未對照全文查核。

## 限制

- 一般而言沒有收斂保證。結果取決於慣性與吸引參數，需要調校。
- 在高維問題中表現下降，因為固定數量的粒子只能覆蓋很小一部分空間。
- 限制條件與離散變數需要額外處理；基本方法假設是連續且有盒狀邊界的空間。

## 關聯

- [演化計算與群體智慧](index.zh-TW.md)把 PSO 放在族群方法之中。
- [螞蟻演算法](ant-colony.zh-TW.md)是處理離散路徑問題的群體方法。
- [零階與演化最佳化](../../optimization/zeroth-order-and-evolutionary.zh-TW.md)涵蓋以函數值估計搜尋方向的無梯度方法。

## 應用

- 無法取得梯度時的超參數與參數調校。
- 以模擬器為唯一目標的工程設計。

## 未解問題

- 慣性與吸引參數應如何設定，或在執行中如何調整？
- 與基於梯度的方法相比，PSO 在高維深度學習問題上的擴展性如何？

## 參考文獻

### 開創性論文

- Kennedy, J. & Eberhart, R. (1995). *Particle swarm optimization*. Proceedings of ICNN'95 - International Conference on Neural Networks, 4, 1942–1948. https://doi.org/10.1109/ICNN.1995.488968 — 提出 PSO，每個粒子朝向自身最佳位置與群體最佳位置移動。
- Eberhart, R. C. & Shi, Y. (2001). *Particle swarm optimization: developments, applications and resources*. Proceedings of the IEEE Congress on Evolutionary Computation. https://doi.org/10.1109/cec.2001.934374 — 回顧 PSO 的早期發展與應用。
- Shi, Y. & Eberhart, R. (1998). *A modified particle swarm optimizer*. Proceedings of the 1998 IEEE International Conference on Evolutionary Computation, 69–73. https://doi.org/10.1109/ICEC.1998.699146 — 在速度更新中加入慣性權重，即上方方程式所用的形式。
- Clerc, M. & Kennedy, J. (2002). *The particle swarm: explosion, stability, and convergence in a multidimensional complex space*. IEEE Transactions on Evolutionary Computation, 6, 58–73. https://doi.org/10.1109/4235.985692 — 分析粒子動態，並為速度更新引入收縮係數。
- Poli, R. (2008). *Analysis of the publications on the applications of particle swarm optimisation*. Journal of Artificial Evolution and Applications. https://doi.org/10.1155/2008/685175 — 綜述已發表的 PSO 應用。
- Bonyadi, M. R. & Michalewicz, Z. (2017). *Particle swarm optimization for single objective continuous space problems: a review*. Evolutionary Computation, 25, 1–54. https://doi.org/10.1162/evco_r_00180 — 綜述針對單目標連續問題的 PSO 變體。

- Helwig, S., Branke, J. & Mostaghim, S. (2013). *Experimental analysis of bound handling techniques in particle swarm optimization*. IEEE Transactions on Evolutionary Computation, 17(2), 259–271. https://wrap.warwick.ac.uk/id/eprint/49962/ — 比較邊界處理方式對搜尋偏差與效能的影響；大學典藏紀錄提供摘要與出版資料。

## 延伸學習

- [維基百科的粒子群最佳化條目](https://en.wikipedia.org/wiki/Particle_swarm_optimization)對各種變體有淺顯的概述。
