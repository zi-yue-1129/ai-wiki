---
status: draft
translation_reviewed: 2026-12-05
tags:
  - continual learning
  - catastrophic forgetting
  - knowledge distillation
---

# LwF：無遺忘學習

無遺忘學習（Learning without Forgetting，LwF）使用新任務的帶標籤樣本訓練，同時嘗試保留先前模型的預測行為。不同於資料重播，它使用新任務輸入，而非保存舊任務訓練樣本。[^lwf] 另見[正則化式持續學習](index.md)。

## 運作原理

原始多頭架構在適應前先以舊模型對新資料集推論，記錄舊任務輸出機率。加入新輸出頭後，先固定共享及舊輸出頭參數，暖身訓練新參數；接著使用新任務標籤與記錄的舊輸出，共同最佳化學生模型共享及各任務參數。[^lwf] 適應期間教師目標固定，但學生舊輸出頭不一定凍結。

單一舊輸出頭與單一新輸出頭的簡化目標為

$$
\mathcal L(\theta)=\mathbb E_{(x,y)\sim D_{\rm new}}
  [\operatorname{CE}(y,p_{\theta,\rm new}(x))+
  \lambda\operatorname{CE}(q_{\rm old}(x),p_{\theta,\rm old}(x))].
$$

教師分布 $q_{\rm old}$ 不參與梯度回傳，$\lambda$ 控制舊任務損失權重。原始論文軟化舊任務輸出；以下二元算例採用溫度 1。固定教師下的交叉熵等於教師熵加上 KL 散度，兩者對學生產生相同梯度。後續變體不一定採用獨立輸出頭或相同溫度慣例。

## 同一輸入的兩種監督訊號

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/lwf-dual-supervision-still.svg" data-motion-src="../../../../assets/concept-animations/lwf-dual-supervision-motion.svg" data-still-src="../../../../assets/concept-animations/lwf-dual-supervision-still.svg" width="640" height="360" alt="凍結的舊教師目標 0.8 與學生舊輸出機率 0.50 得到 logit 梯度負 0.30；新任務真實標籤 1 與新輸出機率 0.25 得到負 0.75。" />
</div></div>

[GitHub 靜態與減少動態效果預覽](../../../../assets/concept-animations/lwf-dual-supervision-still.svg). 網站上使用播放／暫停（Tab 聚焦，再按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；數值為人工算例，非模型實測值。

對 Bernoulli 學生機率 $p=\sigma(a)$ 與固定目標 $q$，有 $\partial_a\operatorname{CE}(q,p)=p-q$。人工算例中，舊教師預測 0.8，學生舊輸出頭預測 0.50，因此梯度為 −0.30；新輸出頭接收真實標籤 1，預測 0.25，因此梯度為 −0.75。動畫呈現目標比較及梯度計算，並非最佳化迭代。取 $\lambda=1$ 時，兩者為未加權的 logit 梯度；共享參數接收兩項經 Jacobian 加權的梯度總和，不一定等於純量直接相加。不需要此輸入的舊任務真實標籤。

## 為何輸入分布的支撐集很重要

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/lwf-input-support-still.svg" data-motion-src="../../../../assets/concept-animations/lwf-input-support-motion.svg" data-still-src="../../../../assets/concept-animations/lwf-input-support-still.svg" width="640" height="360" alt="教師與學生在新輸入零皆預測 0.5；在僅屬於舊領域的測試點一分別預測 0.9 與 0.1，KL 約為 1.758 nats。" />
</div></div>

[GitHub 靜態與減少動態效果預覽](../../../../assets/concept-animations/lwf-input-support-still.svg). 網站上使用播放／暫停（Tab 聚焦，再按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；數值為人工算例，非模型實測值。

考慮 $x\in[0,1]$ 上的兩個固定 Bernoulli 預測器 $q(x)=\sigma(x\log 9)$ 與 $p(x)=\sigma(-x\log 9)$。假設所有新輸入皆為 $x=0$，但舊領域包含 $x=1$。在零點兩者皆為 Bernoulli(0.5)，故舊輸出頭在新分布上的蒸餾 KL 為零；在僅屬於舊領域的測試點，

$$
D_{\rm KL}(\operatorname{Bern}(0.9)\Vert\operatorname{Bern}(0.1))
=0.8\log 9\approx1.758\ {\rm nats}.
$$

曲線與標記呈現固定函數在 11 個取樣輸入上的掃描，取樣點間採線性插值。舊領域測試點是評估反例，不是可取得的訓練樣本，也不是模擬 SGD 軌跡。觀測輸入上的額外蒸餾交叉熵為零，並不能保證舊領域預測一致；即使完全匹配，交叉熵本身也不一定為零。原始作者亦討論新任務影像無法充分涵蓋舊任務輸入的風險。[^lwf]

## 關聯與限制

- [EWC](ewc.md) 使用 Fisher 加權二次懲罰限制參數移動；LwF 限制可取得輸入上的輸出行為。兩者都可能限制可塑性。
- 若允許保存舊資料，[重播與記憶](../replay-and-memory/index.md)可提供舊領域樣本。
- 原始視覺任務實驗顯示相較一般微調可降低舊任務效能衰退，但未保證準確率完全不變。獨立輸出頭本身亦無法解決未知任務身分的類別增量推論問題。

## References

- Li, Z. & Hoiem, D. (2016). Learning without Forgetting. ECCV. https://arxiv.org/abs/1606.09282 — 原始方法；擴充預印本包含演算法、損失函數及領域涵蓋問題。
- Hinton, G., Vinyals, O. & Dean, J. (2015). Distilling the Knowledge in a Neural Network. https://arxiv.org/abs/1503.02531 — 軟教師目標與溫度蒸餾。
- Kirkpatrick, J. et al. (2017). Overcoming catastrophic forgetting in neural networks. PNAS. https://arxiv.org/abs/1612.00796 — 參數重要性方法。
- De Lange, M. et al. (2021). A continual learning survey: Defying forgetting in classification tasks. IEEE TPAMI. https://arxiv.org/abs/1909.08383 — 任務增量學習比較研究。
- Parisi, G. I. et al. (2019). Continual Lifelong Learning with Neural Networks: A Review. Neural Networks. https://arxiv.org/abs/1802.07569 — 遺忘、重播與持續學習機制綜述。

[^lwf]: Li, Z. & Hoiem, D. (2016). Learning without Forgetting. https://arxiv.org/abs/1606.09282 — 擴充預印本第 3–4 節說明訓練演算法、軟化機率及領域差異。
