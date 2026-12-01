---
translation_reviewed: 2026-12-01
---

# 自適應銳度感知最小化（ASAM）

ASAM 是 [SAM](sharpness-aware-minimisation.md) 的變體，其鄰域依每個權重的大小縮放。由於這種縮放，當網路的權重在不改變所計算函數的情況下被重新縮放時，它的銳度度量不會改變。Kwon 等人（2021）在 ICML 2021 提出此方法。

## 概述

與 SAM 相同，ASAM 包在基礎最佳化器之外，每一步需要兩次梯度評估。改變的是擾動可以到達的鄰域形狀，而不是外層的訓練迴圈。

## 問題

SAM 在權重空間中使用固定半徑 $\rho$ 的球。許多網路的層（例如 ReLU 網路後接批次正規化）允許權重被重新縮放，而函數保持不變。在這種重新縮放下，固定半徑的銳度會改變，因此量測到的銳度可能無法很好地指示泛化。論文指出，SAM 適當的 $\rho$ 取決於訓練軌跡上權重的尺度。

## 核心想法

以權重來定義鄰域：權重大的地方允許較大的擾動，權重小的地方則允許較小的擾動。如此，銳度就以尺度不變的方式量測，而訓練目標也遵循同一個鄰域。

## 演算法

ASAM 以正規化運算子 $T_w$ 定義自適應銳度。論文採用的逐元素選擇為

$$
T_w = \mathrm{diag}(|w_1|, \ldots, |w_k|).
$$

自適應銳度為

$$
\max_{\|T_w^{-1}\varepsilon\|_p \le \rho} L_S(w + \varepsilon) - L_S(w),
$$

其中 $1 \le p \le \infty$。在 $p = 2$ 時，其一階近似給出的擾動為

$$
\hat\varepsilon(w) = \rho\,\frac{T_w^2 \nabla_w L_S(w)}{\|T_w \nabla_w L_S(w)\|_2}.
$$

訓練步驟接著在擾動後的點上取梯度，與 SAM 完全相同：

$$
g = \nabla_w L_B\big(w + \hat\varepsilon(w)\big).
$$

論文也為卷積層提供逐濾波器的 $T_w$ 選擇：某個濾波器的對角元素使用該濾波器的 $\ell_2$ 範數，其餘權重則使用絕對值。


### 為何擾動包含兩次權重縮放

在 $p=2$ 時，將 $T_w$ 固定在目前權重，令 $g_0=\nabla L_B(w)$。改用座標 $u=T_w^{-1}\varepsilon$ 後，線性化的內層問題是在 $\|u\|_2\le\rho$ 中最大化 $(T_w g_0)^\top u$。當 $T_w g_0\ne0$ 時，Cauchy–Schwarz 不等式給出

$$u^\star=\rho\,\frac{T_w g_0}{\|T_w g_0\|_2},\qquad \hat\varepsilon=T_w u^\star.$$

第一次縮放將梯度轉入正規化座標，第二次則將位移轉回權重座標，因此分子出現 $T_w^2$。若改用 $T_w^2g_0$ 自身的歐幾里得範數正規化，就會定義另一種擾動。

### 一次包含兩個梯度的更新

演算法 1 對兩個梯度使用同一個小批次 $B$，並從原始權重更新：[^asam-step]

1. 保存 $w$，在該處計算 $g_0$，再形成 $T_w$ 與 $\hat\varepsilon$。
2. 在暫時位置 $q=w+\hat\varepsilon$ 計算 $g_1=\nabla L_B(q)$。計算此梯度時，將已算出的擾動視為常數；若繼續對擾動的建構過程微分，就會實作不同的更新。
3. 還原原始 $w$，再執行一次基礎更新。論文的 SGD 形式為 $w_{\mathrm{next}}=w-\alpha(g_1+\lambda w)$。

其中 $\alpha$ 是學習率，$\lambda$ 是權重衰減係數。暫時的上升位移只用來探測，不應成為儲存參數更新的一部分。

### 自行構造的二次函數範例

使用 $L_B(w)=\tfrac12(w_1^2+w_2^2)$、$w=(2,1)$、$\rho=0.1$，以及 $\alpha=0.1$ 的普通 SGD，不使用動量，並令 $\lambda=0$。所有權重皆非零，此例省略穩定項。此時 $g_0=(2,1)$、$T_w=\operatorname{diag}(2,1)$，且 $\|T_wg_0\|_2=\sqrt{17}$，因此

$$\hat\varepsilon=\frac{0.1}{\sqrt{17}}(8,1)\approx(0.194029,0.024254).$$

加權範數 $\|T_w^{-1}\hat\varepsilon\|_2$ 恰為 $0.1$。對此二次函數，$g_1=q$：

| 數量 | 座標，四捨五入至小數點後六位 |
| --- | --- |
| 暫時探測位置 $q$ | $(2.194029,\ 1.024254)$ |
| 正確更新 $w-0.1g_1$ | $(1.780597,\ 0.897575)$ |
| 改從 $q$ 更新：$q-0.1g_1$ | $(1.974626,\ 0.921828)$ |

四捨五入前，最後一列與正確更新的差值恰為 $\hat\varepsilon$。這是人工輸入的解析計算，不是 ASAM 基準測試，也不代表線性化擾動精確解出了非線性的內層最大化問題。

### 自適應擾動鄰域的動態比較

<div role="region" tabindex="0" aria-label="可水平捲動的動畫圖表" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img src="../../assets/concept-animations/asam-neighborhood-still.svg" data-motion-src="../../assets/concept-animations/asam-neighborhood-motion.svg" data-still-src="../../assets/concept-animations/asam-neighborhood-still.svg" data-source-asset-urls="true" style="width:640px;min-width:640px;max-width:none;height:auto" alt="梯度方向連續旋轉時，SAM 的固定半徑圓形擾動與 ASAM 的權重縮放橢圓擾動，對應不同的最大一階損失增加方向與位移。" width="640" height="360" />
</div>
</div>

*原創連續教學動畫（CC BY-SA 4.0）。* 灰色虛線代表梯度方向，橘色箭頭是各自擾動鄰域內，使一階損失增量最大的位移。使用**人工解析示例** $w=(2,1)$、$\rho=0.8$、$T_w=\operatorname{diag}(2,1)$，SAM 的圓形半徑為 $0.8$，ASAM 橢圓的半軸長為 $1.6$ 與 $0.8$。當梯度 $g=(1,1)$ 時，SAM 位移約 $(0.566,0.566)$，ASAM 位移約 $(1.431,0.358)$。梯度角度在 $0^\circ$ 與 $90^\circ$ 間來回變化；每個取樣角度的端點依一階公式計算，角度之間以插值呈現移動。**這不是實際訓練軌跡或泛化效能實測。** MkDocs 網站提供可用鍵盤操作的播放／暫停與偏好減少動態效果時的靜態回退；GitHub 可直接查看[靜態比較圖](../../assets/concept-animations/asam-neighborhood-still.svg)。

窄螢幕可左右滑動；鍵盤聚焦外框後可按左右方向鍵。 此圖使用非零權重且省略穩定項。零權重會使原始對角矩陣不可逆；論文採用 $T_w+\eta I$、$\eta>0$ 改善穩定性。若加權梯度為零，正規化公式仍須明確的零梯度處理，不能直接除以零。

## 主要結果

論文以最高測試準確率回報多次執行的平均值與標準差：

- **CIFAR-10，DenseNet-121**：SAM 92.00 ± 0.17；ASAM 93.33 ± 0.04（5 次執行）。
- **CIFAR-10，WideResNet-28-10**：SAM 96.98 ± 0.04；ASAM 97.28 ± 0.07（5 次執行）。
- **ImageNet，ResNet-50**，top-1 準確率：SAM 76.39 ± 0.03；ASAM 76.63 ± 0.18（3 次執行）。

論文指出 ASAM「整體上優於 SGD 與 SAM」。這些表中相對 SAM 的進步很小，多半只有零點幾個百分點。

## 限制

- 在論文自己的表中，相對 SAM 的進步很小。在 ImageNet 上，差異落在執行結果的幾個標準差之內。
- $T_w$ 的選擇是設計決定。逐元素與逐濾波器兩種版本定義了不同的鄰域，論文並未宣稱其中任一種為最佳。
- 論文指出，ASAM 適當的 $\rho$ 不像 SAM 那樣依權重尺度而定，但並未給出共通的預設值。因此 SAM 與 ASAM 的 $\rho$ 數值不能直接比較。
- 論文沒有明確給出 ASAM 每步的計算成本。由於其更新與 SAM 具有相同的兩次梯度結構，依此推論成本與 SAM 相同，再加上套用 $T_w$ 的成本。

## 關聯

- [SAM](sharpness-aware-minimisation.md)是 ASAM 所修改的固定半徑方法，請先閱讀。
- [收斂、損失地形與銳度](theory-and-landscapes.md)是上層概述，將這兩種方法置於地形研究的結果之中。
- [尖銳極小值](sharp-minima.md)是尺度不變性論證所精煉的平坦性假說。
- [自適應方法](adaptive/index.md)同樣以與權重相關的量來縮放更新，不過 Adam 等方法使用的是梯度統計量，而非權重本身。

## 應用

- 在 CIFAR-10 與 ImageNet 上訓練卷積影像分類器，即論文回報的基準。

## 開放問題

- 尺度不變性能否解釋泛化的增益，還是增益來自有效鄰域大小的改變？
- 對於論文未測試的架構，應如何選擇 $T_w$？

[^asam-step]: Kwon et al.（2021，下方參考文獻），§4 與演算法 1 說明 $p=2$ 的擾動及以原始權重為起點的更新；§3 說明穩定用的 $T_w+\eta I$。https://arxiv.org/pdf/2102.11600

## 參考文獻

### 開創性論文

- Kwon, J., Kim, J., Park, H. & Choi, I. K.（2021）。*ASAM: Adaptive Sharpness-Aware Minimization for Scale-Invariant Learning of Deep Neural Networks*。ICML 2021，PMLR 139。https://arxiv.org/abs/2102.11600 — 定義尺度不變的自適應銳度與 ASAM 目標，並在 CIFAR-10 與 ImageNet 上回報相對 SAM 的小幅增益。
- Foret, P., Kleiner, A., Mobahi, H. & Neyshabur, B.（2021）。*Sharpness-Aware Minimization for Efficiently Improving Generalization*。ICLR 2021。https://arxiv.org/abs/2010.01412 — ASAM 所修改的固定半徑方法。
- Keskar, N. S., 等人（2017）。*On Large-Batch Training for Deep Learning: Generalization Gap and Sharp Minima*。ICLR 2017。https://arxiv.org/abs/1609.04836 — 自適應度量所要檢驗的尖銳極小值假說。
- Dinh, L., Pascanu, R., Bengio, S. & Bengio, Y.（2017）。*Sharp Minima Can Generalize For Deep Nets*。ICML 2017，PMLR 70。https://proceedings.mlr.press/v70/dinh17b.html — 顯示重新參數化會改變銳度而不改變函數，這正是 ASAM 所處理的問題。

### 綜述與教科書

- Bottou, L., Curtis, F. E. & Nocedal, J.（2018）。*Optimization Methods for Large-Scale Machine Learning*。SIAM Review。https://arxiv.org/abs/1606.04838 — SAM 與 ASAM 所包裝的隨機梯度方法綜述。
