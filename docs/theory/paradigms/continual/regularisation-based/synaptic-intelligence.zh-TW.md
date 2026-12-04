---
status: draft
translation_reviewed: 2026-12-04
---

# SI：突觸智慧（Synaptic Intelligence）

突觸智慧（SI）由學習路徑估計參數重要性。訓練期間累積各參數對損失下降的貢獻；在任務邊界將貢獻正規化，供後續學習使用。[^si] 另見[正則化式持續學習](index.md)。

## 運作方式

對任務 $\nu$，令 $g_k=\partial L_\nu/\partial\theta_k$，$\delta\theta_k$ 表示實際參數更新。線上近似為

$$
\omega_k^\nu=-\sum_t g_k(t)\,\delta\theta_k(t).
$$

對固定可微損失，在無窮小步長極限下，各參數貢獻之和等於沿路徑的損失下降量；個別貢獻卻未必只由起終點決定。離散近似受到步長、梯度雜訊與最佳化器影響；實際更新不必然等於原始梯度取負。

## 相同起終點，不同參數貢獻

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學動畫">
  <img data-source-asset-urls src="../../../../assets/concept-animations/si-path-credit-still.svg" data-motion-src="../../../../assets/concept-animations/si-path-credit-motion.svg" data-still-src="../../../../assets/concept-animations/si-path-credit-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="兩條座標路徑由 (1,1) 移至 (0,0)。先更新 x 時 x 貢獻 1.5、y 貢獻 0.5；先更新 y 時則相反。兩者損失均下降 2。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站可使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。數值為人工算例，非模型實測。 [GitHub 靜態預覽](../../../../assets/concept-animations/si-path-credit-still.svg).*

設定 $L(x,y)=(x+y)^2/2$，由 $(1,1)$ 移至 $(0,0)$。兩個偏導數皆為 $x+y$。左圖先固定 $y=1$ 改變 $x$，再固定 $x=0$ 改變 $y$：

$$
\omega_x=-\int_1^0(x+1)\,dx=1.5,\qquad
\omega_y=-\int_1^0 y\,dy=0.5.
$$

顛倒座標更新順序，兩項貢獻亦互換。兩條路徑都將損失從 2 降至 0。移動標記為預設的座標路徑，並非 SGD 軌跡。長條關鍵影格採每半個座標區間的精確中點積分；影格間插值為示意。總損失下降量無法唯一決定逐參數貢獻。

## 在任務邊界鞏固重要性

SI 使用各任務的參數淨位移 $\Delta_k^\nu$ 與正阻尼常數 $\xi$ 正規化貢獻：

$$
\Omega_k^\mu=\sum_{\nu<\mu}\frac{\omega_k^\nu}{(\Delta_k^\nu)^2+\xi}.
$$

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學動畫">
  <img data-source-asset-urls src="../../../../assets/concept-animations/si-task-importance-still.svg" data-motion-src="../../../../assets/concept-animations/si-task-importance-motion.svg" data-still-src="../../../../assets/concept-animations/si-task-importance-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="任務 A 將參數由 0 移至 1，B 由 1 移至 1.5。兩者貢獻均為 1，重要性增量為 0.8 與 2.0，累積重要性為 2.8。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站可使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。數值為人工算例，非模型實測。 [GitHub 靜態預覽](../../../../assets/concept-animations/si-task-importance-still.svg).*

設定人工貢獻 $\omega^A=\omega^B=1$、位移 $\Delta^A=1$、$\Delta^B=0.5$ 及 $\xi=0.25$。兩次增量為 $1/(1+0.25)=0.8$、$1/(0.25+0.25)=2$。第二個邊界的累積重要性為 $2.8$。橘色長條只在任務邊界改變，參數標記則在任務期間移動。這些是預設的更新與貢獻，不是量測的軌跡。

每個任務結束後，將參考參數更新至當前位置，並將累積貢獻歸零。最終錨點 $\tilde\theta=1.5$，故純量算例的後續任務懲罰為 $c\,2.8(\theta-1.5)^2$，沿用原論文不乘二分之一的慣例。一般情形為

$$
\tilde L_\mu=L_\mu+c\sum_k\Omega_k^\mu(\theta_k-\tilde\theta_k)^2.
$$

阻尼限制淨位移很小時的放大程度，但不會讓含雜訊的貢獻估計變成精確值。

## 有限步長的貢獻不等於精確損失下降

原論文公式 1 是局部近似。[^si] 對純量二次損失 $L(\theta)=\theta^2/2$，令 $\theta=1$，步長 $\eta$ 的梯度更新為 $\delta\theta=-\eta$。使用更新前梯度的貢獻與精確損失下降量不同：

$
\omega_{\rm step}=\eta,\qquad L(1)-L(1-\eta)=\eta-\frac{\eta^2}{2}.
$

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學動畫">
  <img data-source-asset-urls src="../../../../assets/concept-animations/si-finite-step-bias-still.svg" data-motion-src="../../../../assets/concept-animations/si-finite-step-bias-motion.svg" data-still-src="../../../../assets/concept-animations/si-finite-step-bias-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="兩條曲線比較步長 eta：局部貢獻線性增加至 3；實際損失下降量於 eta 2 為零，eta 3 時為負 1.5。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站可使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。數值為人工算例，非模型實測。 [GitHub 靜態預覽](../../../../assets/concept-animations/si-finite-step-bias-still.svg).*

游標比較各自從 1 出發的獨立單步實驗，不是訓練軌跡。$\eta=1$ 時貢獻為 1，損失下降量為 0.5；$\eta=2$ 時損失不變；$\eta=3$ 時儘管貢獻為正，損失卻由 0.5 增至 2。兩者差值恰為 $\eta^2/2$。移動標記在解析曲線的密集取樣位置之間插值。這是有限步長數值積分誤差的示例，不建議採用不穩定的學習率。

## 動量與帶符號的單步貢獻

貢獻取決於實際更新，而非原始梯度取負。對相同純量損失，設定人工 heavy-ball 動量算例：$v_0=0$、$\theta_0=4$、$\beta=0.75$、$\eta=0.5$：

$
v_t=\beta v_{t-1}+\theta_{t-1},\quad
\delta\theta_t=-\eta v_t,\quad
\theta_t=\theta_{t-1}+\delta\theta_t.
$

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學動畫">
  <img data-source-asset-urls src="../../../../assets/concept-animations/si-momentum-credit-still.svg" data-motion-src="../../../../assets/concept-animations/si-momentum-credit-motion.svg" data-still-src="../../../../assets/concept-animations/si-momentum-credit-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="三步動量更新將參數由 4 移至 2、負 0.5、負 2.125；貢獻分別為 8、5、負 0.8125，最後長條往零點左側延伸。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站可使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。數值為人工算例，非模型實測。 [GitHub 靜態預覽](../../../../assets/concept-animations/si-momentum-credit-still.svg).*

| 步驟 | 更新前梯度 | 動量速度 | 更新量 | 單步貢獻 |
| --- | ---: | ---: | ---: | ---: |
| 1 | 4 | 4 | -2 | 8 |
| 2 | 2 | 5 | -2.5 | 5 |
| 3 | -0.5 | 3.25 | -1.625 | -0.8125 |

第三步梯度為負，但動量仍使參數向左移動，因此帶符號的貢獻為負。動畫先畫出實際更新線段，再揭露對應貢獻。三次離散貢獻總和為 12.1875，並非精確淨損失下降量。此處僅為局部帶符號貢獻，不代表最終鞏固的重要性必然為負，也未假設任何截斷規則。

## 關聯與限制

[EWC](ewc.md) 以 Fisher 資訊估計重要性，SI 則線上累積損失下降貢獻；MAS 使用輸出敏感度。SI 儲存逐參數統計量與錨點，而非舊範例。對角二次近似未保留所有參數交互作用，正則化需在保留與適應間取捨。高貢獻不保證測試準確率保持。原論文實驗評估序列分類，不代表對無任務邊界或類別增量資料流的普遍保證。

## 參考文獻

- Zenke, F., Poole, B. & Ganguli, S. (2017). Continual Learning Through Synaptic Intelligence. ICML. https://proceedings.mlr.press/v70/zenke17a.html — 提出路徑貢獻、阻尼與累積重要性。
- Kirkpatrick, J. et al. (2017). Overcoming catastrophic forgetting in neural networks. PNAS. https://arxiv.org/abs/1612.00796 — 提出 Fisher 加權參數鞏固。
- Aljundi, R. et al. (2018). Memory Aware Synapses: Learning what (not) to forget. ECCV. https://arxiv.org/abs/1711.09601 — 使用輸出敏感度作為另一種重要性訊號。
- De Lange, M. et al. (2021). A continual learning survey: Defying forgetting in classification tasks. IEEE TPAMI. https://arxiv.org/abs/1909.08383 — 比較方法及穩定性與可塑性取捨。
- Parisi, G. I. et al. (2019). Continual Lifelong Learning with Neural Networks: A Review. Neural Networks. https://arxiv.org/abs/1802.07569 — 綜述持續學習與生物學啟發。

[^si]: Zenke、Poole 與 Ganguli（2017），[Continual Learning Through Synaptic Intelligence](https://proceedings.mlr.press/v70/zenke17a.html)，公式 1–5。 — 定義本文使用的路徑積分、阻尼與累積參數重要性。
