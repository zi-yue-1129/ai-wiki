---
translation_reviewed: 2026-11-12
related:
  - theory/paradigms/unsupervised/density-and-generative-models/flow/flow-matching
  - theory/paradigms/unsupervised/density-and-generative-models/flow
  - theory/paradigms/unsupervised/density-and-generative-models/diffusion/ddpm.md
---

# 條件流匹配（Conditional Flow Matching）

條件流匹配（CFM）是 Lipman 等人（2023）為連續正規化流提出的訓練目標。它把神經速度場回歸到一條簡單條件路徑的速度上，該路徑連接一個雜訊樣本與一個資料點，而且訓練時不需要模擬 ODE。家族總覽見[流匹配](index.md)頁，上層比較見[流模型](../index.md)頁。

## 概述

連續正規化流（Chen 等人，2018）透過 ODE 定義生成模型。以最大似然訓練它們時，每個梯度步驟都要解一次 ODE，成本很高。流匹配以單純的回歸來訓練速度場，避開了這個成本。論文指出，一個簡單的逐樣本目標，其梯度與一個難以計算的邊際目標的梯度相等，因此便宜的目標能訓練出同一個模型。論文也說明擴散路徑是其中一個特例，而最優傳輸路徑能給出較直的軌跡。

## 關鍵概念

- **條件路徑** \(p_t(x\mid x_1)\)：給定資料點 \(x_1\) 時，時間 \(t\) 的 \(x\) 之分布。在 \(t=0\) 時為雜訊，在 \(t=1\) 時集中於 \(x_1\)。
- **條件向量場** \(u_t(x\mid x_1)\)：產生條件路徑的速度。
- **邊際路徑與場**：條件路徑與場在 \(x_1\) 上的混合。邊際場在 \(t=1\) 時產生資料分布。
- **高斯條件路徑**：選擇易於計算的平均與尺度函數，形成

    $$
    p_t(x\mid x_1) = \mathcal N\big(x \mid \mu_t(x_1), \sigma_t(x_1)^2 I\big)
    $$

## 運作方式

流匹配損失為

$$
\mathcal L_{\text{FM}}(\theta) = \mathbb E_{t, x\sim p_t}\lVert v_\theta(t,x) - u_t(x)\rVert^2
$$

它使用邊際速度場 \(u_t(x)\)，這是對所有資料點積分、通常難以直接計算的量。Lipman 等人以條件損失取代它：

\[
\mathcal L_{\text{CFM}}(\theta) = \mathbb E_{t\sim\mathcal U[0,1],\; x_1\sim q(x_1),\; x\sim p_t(x\mid x_1)}\big\lVert v_\theta(t, x) - u_t(x\mid x_1)\big\rVert^2
\]

論文的定理 2 指出 \(\mathcal L_{\text{FM}}\) 與 \(\mathcal L_{\text{CFM}}\) 只相差一個與 \(\theta\) 無關的常數，因此梯度相同。最小化可計算的損失，就等於訓練同一個模型。抽樣時取 \(x_0\sim\mathcal N(0,I)\)，並以標準 ODE 解法從 \(t=0\) 積分 \(\mathrm{d}x/\mathrm{d}t = v_\theta(t,x)\) 到 \(t=1\)。


## 動態圖解：條件內插與速度目標

<div role="group" tabindex="0" style="max-width:100%;overflow-x:auto" aria-label="流匹配教學動畫；聚焦後可用方向鍵水平捲動">
<div style="width:760px">
<img data-source-asset-urls src="../../../../../../assets/concept-animations/cfm-conditional-bridge-still.svg" data-motion-src="../../../../../../assets/concept-animations/cfm-conditional-bridge-motion.svg" data-still-src="../../../../../../assets/concept-animations/cfm-conditional-bridge-still.svg" width="760" height="410" style="width:760px;min-width:760px;max-width:none;height:auto" alt="三條人工設定的雜訊至資料條件路徑隨時間連續移動，右側以箭頭顯示每對樣本的速度方向。">
</div>
</div>

*原創教學圖，CC BY-SA 4.0。* [GitHub 可讀的靜態回退圖](../../../../../../assets/concept-animations/cfm-conditional-bridge-still.svg)。在 MkDocs 網站可使用**播放／暫停**按鈕；按鈕聚焦後可用 Enter／空白鍵操作，偏好減少動態效果時顯示靜態圖。

橫軸是時間，縱軸是**人工示意的一維狀態**。每對樣本的移動點依 \(x_t=(1-t)x_0+t x_1\) 內插，此處設定 \(\sigma_{\min}=0\)，條件速度目標 \(u_t=x_1-x_0\) 沿單一路徑保持不變。右側箭頭只顯示速度**正負方向**，不表示大小。條件路徑可能交叉；圖中的直線不是單一已學得 ODE 速度場的軌跡。當不同條件樣本落在同一個 \((t,x)\)，邊際回歸目標會依條件機率平均速度。圖中數值與路徑均為人工設定，**不是模型預測、實際傳輸路徑或實測結果**。研究來源見參考文獻的 Lipman 等人（2023）。


狀態值向上增加。取任意單位 $x=(350-y_{\mathrm{SVG}})/100$，三對樣本為 A：$2.05\to2.30$、B：$1.29\to0.72$、C：$0.33\to1.59$，所以速度為 $+0.25,-0.57,+1.26$。三個移動點與垂直時間游標使用同一個線性時間參數；靜態圖為 $t=0.575$。

## 動態圖解：非零終端高斯尺度

<div role="group" tabindex="0" style="max-width:100%;overflow-x:auto" aria-label="流匹配教學動畫；聚焦後可用方向鍵水平捲動">
<div style="width:640px">
<img data-source-asset-urls src="../../../../../../assets/concept-animations/cfm-gaussian-contraction-still.svg" data-motion-src="../../../../../../assets/concept-animations/cfm-gaussian-contraction-motion.svg" data-still-src="../../../../../../assets/concept-animations/cfm-gaussian-contraction-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto" alt="三個固定潛在變數沿仿射路徑移動，條件標準差長條同步由 1 縮至 0.25。">
</div>
</div>

*原創教學圖，CC BY-SA 4.0。* [GitHub 可讀的靜態回退圖](../../../../../../assets/concept-animations/cfm-gaussian-contraction-still.svg)。在 MkDocs 網站可使用**播放／暫停**（按鈕聚焦後可用 Enter／空白鍵），偏好減少動態效果時顯示靜態圖。

固定資料值 $x_1=2$，並選用刻意較大的示意終端尺度 $\sigma_{\min}=0.25$。若 $z\sim\mathcal N(0,1)$，條件仿射路徑為

$$
x_t=2t+(1-0.75t)z.
$$

藍線是條件平均值；綠色虛線對應固定潛在變數 $z=-1,1$（平均值上下各一個條件標準差）。三個移動點與尺度長條共用時間參數。靜態圖取 $t=0.5$，此時尺度為 0.625；當 $t=1$，尺度為 0.25，終端條件分布仍為平均值 2、變異數 0.0625 的高斯分布，而非點質量。固定潛在路徑的速度為 $2-0.75z$。這是 Lipman 等人（2023）的仿射高斯條件路徑，不是學得的邊際 ODE；參數是示意值而非模型實測。

## 關鍵方法

### Flow Matching for Generative Modeling（Lipman 等人，2023）

- **問題：** 連續正規化流能給出精確似然，但每個訓練步驟都需要解 ODE。擴散模型訓練便宜，但受限於固定的隨機過程。
- **核心想法：** 把速度場回歸到所選機率路徑的條件速度上。逐樣本的目標對邊際場是無偏的，而且訓練時不需要模擬 ODE。
- **方程式或演算法：** 最佳傳輸路徑使用小常數 \(\sigma_{\min}\)：

    $$
    \begin{aligned}
    \mu_t(x_1)&=t\,x_1,\\
    \sigma_t&=1-(1-\sigma_{\min})t,\\
    \psi_t(x)&=(1-(1-\sigma_{\min})t)\,x+t\,x_1,\\
    u_t(x\mid x_1)&=\frac{x_1-(1-\sigma_{\min})x}{1-(1-\sigma_{\min})t}.
    \end{aligned}
    $$

    當 \(\sigma_{\min}\to 0\) 時，路徑是從雜訊到資料的等速直線。每一步訓練抽取 \(t\)、資料點 \(x_1\) 與雜訊點 \(x_0\sim\mathcal N(0,I)\)，形成 \(x_t=\psi_t(x_0)\)，並把 \(v_\theta(t, x_t)\) 回歸到 \(u_t(x_t\mid x_1)\)。當 \(\sigma_{\min}=0\) 時，目標即為 \(x_1 - x_0\)。
- **結果：** 論文表 1 報告無條件 ImageNet 的結果。在 32×32，最優傳輸路徑為 3.53 bits/dim、FID 5.02、122 次函數評估；擴散路徑為 3.54、FID 6.37、193 次。在 64×64，最優傳輸路徑為 3.31 bits/dim、FID 14.45；擴散路徑為 3.33、FID 16.88。在 128×128，論文只報告最優傳輸模型，為 2.90 bits/dim、FID 20.9。論文也指出，在 ImageNet 32×32 上，最優傳輸取樣器達到相同誤差門檻所需的函數評估約為擴散路徑的 60%。
- **限制：** 生成需要多次 ODE 評估（表 1 中為 122 到 193 次），因此取樣比單次網路前向傳遞慢。精確似然還需要再積分一次 ODE。論文以實證比較路徑，並未證明最優傳輸路徑在一般情況下最好。

## 關聯

- [修正流](rectified-flow.md)使用相同的直線目標，並以修正（reflow）程序讓軌跡更直。
- [小批次最優傳輸流匹配](minibatch-ot-flow-matching.md)保留此目標，但改變雜訊與資料點的配對方式。
- [隨機插值](stochastic-interpolants.md)把此目標中的內插選擇加以推廣。
- 擴散路徑是其特例，見 [DDPM](../../diffusion/ddpm.md)。
- 大型系統中的去噪器常為 Transformer，見 [DiT](../../../../../models/transformer/dit/index.md)。

## 開放問題

- 對於特定資料類型，哪一種條件路徑能在樣本品質與 ODE 步數之間取得最佳權衡。
- 回歸目標是否應使用比獨立抽樣更有資訊的雜訊與資料配對。

## 參考文獻

### 開創性論文

- Lipman, Y., Chen, R. T. Q., Ben-Hamu, H., Nickel, M. & Le, M. (2023). *Flow Matching for Generative Modeling*. ICLR. https://arxiv.org/abs/2210.02747 — 提出條件流匹配與本頁使用的最優傳輸條件路徑。
- Chen, R. T. Q., Rubanova, Y., Bettencourt, J. & Duvenaud, D. (2018). *Neural Ordinary Differential Equations*. arXiv. https://arxiv.org/abs/1806.07366 — 提出訓練時需要解 ODE 的連續深度模型，流匹配避開了這一步。
- Liu, X., Gong, C. & Liu, Q. (2022). *Flow Straight and Fast: Learning to Generate and Transfer Data with Rectified Flow*. arXiv. https://arxiv.org/abs/2209.03003 — 回歸到相同的直線方向，並加入修正程序。
- Albergo, M. S. & Vanden-Eijnden, E. (2022). *Building Normalizing Flows with Stochastic Interpolants*. arXiv. https://arxiv.org/abs/2209.15571 — 給出通用的內插框架與速度的回歸目標。
- Ho, J., Jain, A. & Abbeel, P. (2020). *Denoising Diffusion Probabilistic Models*. NeurIPS. https://arxiv.org/abs/2006.11239 — 擴散模型，其路徑為條件路徑家族的特例。

### 綜述與教科書

- Papamakarios, G., et al. (2019). *Normalizing Flows for Probabilistic Modeling and Inference*. arXiv. https://arxiv.org/abs/1912.02762 — 連續與離散流及其似然的背景。
