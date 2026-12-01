---
translation_reviewed: 2026-10-28
related:
  - theory/paradigms/unsupervised/density-and-generative-models/flow/flow-matching
  - theory/paradigms/unsupervised/density-and-generative-models/diffusion
---

# 隨機插值（Stochastic Interpolants）

隨機插值是 Albergo 與 Vanden-Eijnden（2023）提出的框架，用來在兩個分布之間建立時間相依的路徑，並沿此路徑學習速度場。此框架把流匹配與擴散模型涵蓋為同一家族中的兩個成員。Albergo、Boffi 與 Vanden-Eijnden 的後續工作在插值中加入雜訊項，並使此構造與擴散模型更緊密地連結。家族總覽見[流匹配](index.md)頁。

## 概述

早期的流與擴散方法各自固定一種連接雜訊與資料的方式。隨機插值是一般函數 \(I(t, x_0, x_1)\)，輸入為雜訊樣本 \(x_0\) 與資料樣本 \(x_1\)，並滿足邊界條件使 \(x_0\) 位於 \(t=0\)、\(x_1\) 位於 \(t=1\)。任何插值的選擇都會給出一條機率路徑，並可為它學習速度場。如此便把路徑的選擇與訓練方法分開。

## 關鍵概念

- **插值** \(I(t, x_0, x_1)\)：滿足 \(I(0, x_0, x_1) = x_0\) 與 \(I(1, x_0, x_1) = x_1\)，並且 \(|\partial_t I| \le C_1 |x_0 - x_1|\)。論文的例子是三角插值 

    $$
    \begin{aligned}
    I(t,x_0,x_1)&=\cos(\tfrac\pi2t)x_0\\
    &\quad+\sin(\tfrac\pi2t)x_1.
    \end{aligned}
    $$
- **機率路徑**：當 \(x_0\) 與 \(x_1\) 分別獨立取自邊際分布 \(\rho_0\) 與 \(\rho_1\) 時，\(I_t = I(t, x_0, x_1)\) 的分布。
- **速度**：時間導數 \(\partial_t I_t\)。其在 \(I_t = x\) 條件下的期望即為邊際速度場 \(v(t, x)\)。

## 運作方式

論文藉由最小化以下目標來學習速度估計 \(\hat v_t\)：

$$
\begin{aligned}
V&=\hat v_t(I_t),\\
D&=\partial_t I_t,\\
G(\hat v)&=\mathbb E[\|V\|^2-2D\cdot V].
\end{aligned}
$$

在平方可積且模型表達能力不受限的理想情況下，其最小值點（幾乎處處）為邊際速度：

$$
v(t,x)=\mathbb E[D\mid I_t=x]
$$

平方誤差形式 $\mathbb E\|V-D\|^2$ 與 $G$ 僅相差不依賴估計器的常數 $\mathbb E\|D\|^2$，因此具有相同的最小值點與一階變分；平方誤差在最佳點一般並不為零。抽樣時，從 $t=0$ 到 $t=1$ 積分學得的 ODE。

## 視覺導覽：端點固定的雜訊插值

<div role="group" tabindex="0" style="max-width:100%;overflow-x:auto" aria-label="教學動畫；聚焦後使用方向鍵水平捲動">
<div style="width:640px">
<img data-source-asset-urls src="../../../../../../assets/concept-animations/interpolant-noise-bridge-still.svg" data-motion-src="../../../../../../assets/concept-animations/interpolant-noise-bridge-motion.svg" data-still-src="../../../../../../assets/concept-animations/interpolant-noise-bridge-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto" alt="三條固定雜訊的插值曲線與移動的垂直切片，呈現條件標準差在中間擴張並於端點消失。">
</div>
</div>

*原創教學視覺，CC BY-SA 4.0。* [GitHub 靜態預覽](../../../../../../assets/concept-animations/interpolant-noise-bridge-still.svg)。MkDocs 的播放／暫停控制支援鍵盤操作；減少動態效果偏好會顯示靜態圖。

固定端點 $x_0=-1$、$x_1=1$，選擇線性平均 $I(t)=-1+2t$ 與 $\gamma(t)=2.4t(1-t)$，每條路徑只抽取一次 $z\sim\mathcal N(0,1)$。圖中 $z=-1,0,1$ 的示意路徑 $x_t=I(t)+\gamma(t)z$ 共用兩端點。在 $t=0.5$ 時條件平均為零、條件標準差為 $0.6$；陰影代表平均值加減一個條件標準差，並非完整支撐集或無條件邊際分布。垂直切片隨時間移動，靜態圖取 $t=0.5$。每條曲線保留相同的 $z$，而不是在每個時間步重新抽樣。這些是條件插值路徑，並非學得的機率流 ODE 或 SDE 軌跡；數值僅為示意。參見參考文獻 Albergo、Boffi 與 Vanden-Eijnden（2023）。

**讀圖延伸：速度與分數並非同一個場。** 在圖中的固定端點算例，對內部時間 $0<t<1$，令 $\mu=-1+2t$、$\sigma=\gamma(t)>0$，則固定端點的條件高斯密度分數為 $s=-(x-\mu)/\sigma^2$；條件平均速度為 $b=2+\dot\gamma(t)(x-\mu)/\sigma$。例如 $t=0.5$ 時 $\dot\gamma=0$，所有位置的速度皆為 2，但分數仍隨位置改變。這些是圖中條件高斯的解析場，不是一般隨機端點的無條件邊際場，也不是模型實測。


## 動畫解讀：空間分數場與速度場

<div role="group" tabindex="0" style="max-width:100%;overflow-x:auto" aria-label="教學動畫；聚焦後使用方向鍵捲動">
<div style="width:640px">
<img data-source-asset-urls src="../../../../../../assets/concept-animations/interpolant-score-velocity-still.svg" data-motion-src="../../../../../../assets/concept-animations/interpolant-score-velocity-motion.svg" data-still-src="../../../../../../assets/concept-animations/interpolant-score-velocity-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto" alt="空間游標掃過時間中點的高斯分布；速度箭頭始終等長向右，分數箭頭在平均值縮至零，隨後反向。">
</div>
</div>

*原創教學視覺，CC BY-SA 4.0。* [GitHub 靜態預覽](../../../../../../assets/concept-animations/interpolant-score-velocity-still.svg)。MkDocs 的播放／暫停控制支援鍵盤操作，減少動態效果偏好使用靜態圖。

沿用前一個固定端點算例，將插值時間固定於 $t=0.5$，此時條件密度為 $\mathcal N(0,0.36)$。藍色密度曲線的高度為顯示而重新縮放。移動虛線游標探測 −1 至 1 的空間位置，而非推進時間。兩橫列比較

$$
b(0.5,x)=2,\qquad s(0.5,x)=-x/0.36.
$$

兩種箭頭採相同示意尺度，每單位場值對應 28 像素；分數箭頭在零附近淡出，以避免零長度時仍顯示箭頭尖端。即使位於平均值，速度仍為正；分數則指向平均值，在零點改變符號。靜態圖探測 $x=0.6$，分數約為 −1.667。這是兩個不同的解析條件場，並非粒子軌跡、隨機端點的無條件邊際場、SDE 漂移項或模型實測輸出。見參考文獻 Albergo、Boffi 與 Vanden-Eijnden（2023）。

## 動畫解讀：漂移與擴散的機率通量平衡

<div role="group" tabindex="0" style="max-width:100%;overflow-x:auto" aria-label="教學動畫；聚焦後使用方向鍵水平捲動">
<div style="width:640px">
<img data-source-asset-urls src="../../../../../../assets/concept-animations/interpolant-current-balance-still.svg" data-motion-src="../../../../../../assets/concept-animations/interpolant-current-balance-motion.svg" data-still-src="../../../../../../assets/concept-animations/interpolant-current-balance-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto" alt="空間游標掃過中點高斯分布，前向漂移與帶正負號的單位密度擴散通量隨位置改變，但兩者之和固定為 2。">
</div>
</div>

*原創教學視覺，CC BY-SA 4.0。* [GitHub 可讀的靜態預覽](../../../../../../assets/concept-animations/interpolant-current-balance-still.svg)。MkDocs 的播放／暫停控制支援鍵盤操作；減少動態效果偏好會顯示靜態圖。

對於雜訊振幅為 $\sqrt{2\varepsilon}$ 的前向 SDE，其前向漂移為 $b+\varepsilon s$。將 Fokker–Planck 方程寫為連續性方程，可得機率通量：

$$
\begin{aligned}
J&=(b+\varepsilon s)\rho-\varepsilon\partial_x\rho\\
&=b\rho.
\end{aligned}
$$

此處 $\varepsilon$ 只依賴時間，且 $s=\partial_x\log\rho$。因此漂移中的分數修正與擴散通量互相抵消；在使用精確向量場及相同初始分布時，SDE 與機率流 ODE 具有相同的密度演化。

在固定端點算例的中點，取 $\varepsilon=0.36$，此時 $b=2$ 且 $s=-x/0.36$。三條帶正負號的長條分別顯示前向漂移 $2-x$、單位密度擴散通量 $x$ 與單位密度總通量 2。游標探測固定時間的空間位置，而非樣本軌跡；密度曲線經垂直縮放。靜態圖選取 $x=0.5$，此時 1.5 + 0.5 = 2。這是解析條件算例，而非已訓練模型或數值 SDE 模擬。參見參考文獻 Albergo、Boffi 與 Vanden-Eijnden（2023）。

## 關鍵方法

### Building Normalizing Flows with Stochastic Interpolants（Albergo 與 Vanden-Eijnden，2023）

- **問題：** 流模型與擴散模型通常以各自獨立的構造來介紹，難以比較它們的路徑，也難以為新問題選擇其中之一。
- **核心想法：** 以兩個分布樣本之間的插值來定義路徑，並沿此路徑以回歸學習速度。只要滿足邊界條件，任何插值都可使用。
- **公式或演算法：** 上述回歸目標 \(G(\hat v)\)，插值由設計者選擇。每一步抽取 \(t\)、\(x_0\) 與 \(x_1\)，形成 \(I_t\)，並依目標更新 \(\hat v\)。抽樣使用機率流 ODE。
- **結果：** 論文報告的是密度估計與影像生成實驗，而非單一基準。在其表格中的五個表格式資料集上，此方法在四個上勝過 FFJORD，而在 BSDS300 上 FFJORD 略勝。在 CIFAR-10 與 ImageNet 32×32 上，FID 數值依論文的說法「接近擴散模型，但略遜於最佳結果」。論文也報告了 128×128 的影像實驗。
- **限制：** 論文指出，對應 SDE 的漂移項與擴散係數在 \(t=0\) 與 \(t=1\) 處為奇異，因此實務上以 ODE 為抽樣器。插值的選擇留給設計者。

### Stochastic Interpolants: A Unifying Framework for Flows and Diffusions（Albergo、Boffi 與 Vanden-Eijnden，2023）

- **問題：** 2022 年的框架使用確定性插值，因此無法在同一構造中涵蓋隨機取樣器的家族，也無法與流統一。
- **核心想法：** 在插值中加入雜訊項。一般隨機插值為 \(x_t = I(t, x_0, x_1) + \gamma(t)\,z\)，其中 \(z\sim\mathcal N(0, I)\) 與 \((x_0, x_1)\) 獨立，\(\gamma(0)=\gamma(1)=0\)，且在 \((0,1)\) 上 \(\gamma(t)>0\)。\(x_t\) 的分布在 \(t=0\) 與 \(t=1\) 精確符合目標分布，這正是論文所說在有限時間內連接兩個分布的意思。
- **公式或演算法：** 令速度與分數估計器沿隨機插值路徑的輸出為：

    $$
    \begin{aligned}
    B_t&=\hat b(t,x_t),\\
    S_t&=\hat s(t,x_t),\\
    \dot x_t&=\partial_t I+\dot\gamma(t)z.
    \end{aligned}
    $$

    對每個時間與路徑樣本，兩個二次目標的被積項為：

    $$
    \begin{aligned}
    \ell_b&=\tfrac12\|B_t\|^2-\dot x_t\cdot B_t,\\
    \ell_s&=\tfrac12\|S_t\|^2+\gamma(t)^{-1}z\cdot S_t.
    \end{aligned}
    $$

    對時間與隨機樣本取期望後得到訓練目標：

    $$
    \begin{aligned}
    \mathcal L_b[\hat b]&=\int_0^1\mathbb E[\ell_b]\,\mathrm dt,\\
    \mathcal L_s[\hat s]&=\int_0^1\mathbb E[\ell_s]\,\mathrm dt.
    \end{aligned}
    $$

    在內部時間點且滿足論文的正則性條件時，其最小值點為：

    $$
    \begin{aligned}
    b(t,x)&=\mathbb E[\dot x_t\mid x_t=x],\\
    \eta_z(t,x)&=\mathbb E[z\mid x_t=x],\\
    s(t,x)&=-\gamma(t)^{-1}\eta_z(t,x).
    \end{aligned}
    $$

    擴散係數為 $\varepsilon(t)$ 的前向與後向 SDE 具有相同的邊際分布；論文並指出，分數擴散模型可在時間重新參數化後改寫為單邊插值。
- **結果：** 論文主要是框架與證明性的工作。其實驗部分涵蓋二維與 128 維的高斯混合，以及影像生成。本頁未完整核對數值結果，因此不引用數字。
- **限制：** 與 2022 年的論文相同，SDE 的係數在端點為奇異。論文也指出，對插值做最佳化可恢復薛丁格橋，但它表示實務上不需要此最佳化，因為任何固定插值都能給出無偏差的模型。

## 關聯

- [條件流匹配](conditional-flow-matching.md)是此框架中的一個插值，即高斯最優傳輸路徑。
- [修正流](rectified-flow.md)使用線性插值 \(t\,x_1 + (1-t)\,x_0\)。
- [DDPM](../../diffusion/ddpm.md) 與[擴散模型](../../diffusion/index.md)頁涵蓋此框架的擴散面向。

## 開放問題

- 對於特定資料類型，哪一種插值能給出最佳的取樣效率。
- 考慮到 SDE 係數在端點為奇異，SDE 與 ODE 取樣器在品質與速度上如何比較。

## 參考文獻

### 開創性論文

- Albergo, M. S. & Vanden-Eijnden, E. (2023). *Building Normalizing Flows with Stochastic Interpolants*. ICLR. https://arxiv.org/abs/2209.15571 — 提出插值框架、回歸目標 \(G(\hat v)\)，以及本頁所述的表格式與影像實驗。
- Albergo, M. S., Boffi, N. M. & Vanden-Eijnden, E. (2023). *Stochastic Interpolants: A Unifying Framework for Flows and Diffusions*. arXiv. https://arxiv.org/abs/2303.08797 — 加入雜訊項 \(\gamma(t) z\)、前向與後向 SDE，以及本頁所述的二次漂移與分數目標。
- Lipman, Y., Chen, R. T. Q., Ben-Hamu, H., Nickel, M. & Le, M. (2023). *Flow Matching for Generative Modeling*. ICLR. https://arxiv.org/abs/2210.02747 — 條件流匹配目標，是插值框架的一個特例。

### 擴散背景

- Song, Y., Sohl-Dickstein, J., Kingma, D. P., Kumar, A., Ermon, S. & Poole, B. (2021). *Score-Based Generative Modeling through Stochastic Differential Equations*. ICLR. https://arxiv.org/abs/2011.13456 — 擴散模型的 SDE 觀點，隨機插值的 SDE 是它的推廣。
- Sohl-Dickstein, J., Weiss, E. A., Maheswaranathan, N. & Ganguli, S. (2015). *Deep Unsupervised Learning using Nonequilibrium Thermodynamics*. ICML. https://arxiv.org/abs/1503.03585 — 插值框架所推廣的早期擴散模型。
