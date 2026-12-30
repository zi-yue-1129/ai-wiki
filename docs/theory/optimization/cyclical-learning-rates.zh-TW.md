---
translation_reviewed: 2026-12-30
---

# 循環學習率

循環學習率（CLR）讓學習率在較低與較高的上下界之間反覆變動，而不是單調下降。Smith（2017）提出此方法，並以一段學習率線性增加的短測試找出上下界。上層總覽為[學習率排程與預熱](learning-rate-schedules.zh-TW.md)。

## 概述

多數排程都假設學習率應隨時間只降不升。Smith 認為，較大的學習率能讓最佳化器更快越過鞍點附近的平坦區域，而較小的學習率則讓它穩定落在極小值。在兩者之間循環，可以同時兼顧，且不必事先決定何時降低學習率。

## 問題

論文稱學習率是深度網路「最重要的超參數」。要找到好的固定學習率或衰減排程，通常需要許多次訓練。Smith 想知道，能否用一個簡單又便宜的規則找出可用的學習率範圍，然後在範圍內循環。

## 核心概念

以學習率範圍測試估計兩個上下界 \(\eta_{\min}\) 與 \(\eta_{\max}\)：在數個 epoch 中讓學習率線性增加，並觀察準確率。接著，在其餘的訓練中讓學習率在這兩個界限之間循環。

### 動態排程示意：triangular 與 triangular2

<div style="max-width:100%;overflow-x:auto" tabindex="0" role="group" aria-label="學習率排程動畫">
<div style="width:640px">
<img data-source-asset-urls src="../../assets/concept-animations/clr-triangular2-sweep-still.svg" data-motion-src="../../assets/concept-animations/clr-triangular2-sweep-motion.svg" data-still-src="../../assets/concept-animations/clr-triangular2-sweep-still.svg" style="display:block;width:640px;height:auto" alt="Triangular 與 triangular2 共用時間游標：前者峰值固定，後者相對下界的振幅逐輪減半。">
</div>
</div>

*AI Wiki 原創動畫，CC BY-SA 4.0。*

同一條時間游標對照三個等長週期的 **triangular**（青綠色，峰值固定）與 **triangular2**（橘色，振幅逐輪減半）。人工設定下界 \(\eta_{\min}=0.10\)、上界 \(\eta_{\max}=1.00\)、半週期長度 \(s=2\)；triangular 每輪峰值都是 1.00，triangular2 的峰值則依序為 **1.00、0.55、0.325**。兩個標記追蹤相同的排程時間；第一輪曲線相同，因此標記會重疊。這些是預先指定的學習率，**不是模型權重、準確率或實測訓練結果**。

從圖中的三個峰值可直接看出 triangular2 的振幅包絡：相對於固定下界的增量，在第 1–3 輪依序為 \(1,\;1/2,\;1/4\)。一般而言，若循環索引 \(k\) 從零開始，峰值為 \(\eta_{\min}+(\eta_{\max}-\eta_{\min})/2^k\)。這是排程示意，不是實際訓練紀錄。

MkDocs 提供**播放／暫停**（Tab、Enter 或 Space），減少動態效果模式會顯示靜態對照圖。窄螢幕可聚焦圖形後以方向鍵水平捲動。先前的單一策略圖仍可透過 [triangular2 動畫](../../assets/concept-animations/clr-triangular2-motion.svg)與[靜態圖](../../assets/concept-animations/clr-triangular2-still.svg)閱讀。

比較圖：[靜態預覽](../../assets/concept-animations/clr-triangular2-sweep-still.svg) · [完整動畫](../../assets/concept-animations/clr-triangular2-sweep-motion.svg)。

## 演算法

**範圍測試。** 訓練數個 epoch，同時讓學習率從很小的值線性增加到很大的值，並繪製準確率與學習率的關係。下界是準確率開始上升之處；上界是準確率增長趨緩、變得不穩定，或開始下降之處。論文建議將下界設為上界的三分之一或四分之一。論文中，CIFAR-10 的測試為 8 個 epoch，GoogLeNet 為 4 個 epoch。

**循環策略。** 令步長 \(s\)（以迭代次數計），\(t\) 為目前的迭代次數。*三角*策略為

\[
\mathrm{cycle} = \left\lfloor 1 + \frac{t}{2s} \right\rfloor,\qquad x = \left|\frac{t}{s} - 2\,\mathrm{cycle} + 1\right|,\qquad \eta_t = \eta_{\min} + (\eta_{\max} - \eta_{\min})\max(0,\, 1 - x)
\]

學習率因此每 \(2s\) 次迭代線性上升並下降一次。*三角2*策略在每個循環後將振幅減半。*exp_range* 策略則讓上下界隨時間指數式縮小。論文指出，視窗形狀的選擇影響不大，因此採用最簡單的三角視窗。

**步長。** 論文發現結果對循環長度「相當穩健」，並建議步長為每個 epoch 迭代次數的 2 至 10 倍。對於每個 epoch 有 500 次迭代的 CIFAR-10，步長設為 2,000（即 4,000 次迭代的循環）。對於 ImageNet 上的 AlexNet 與 GoogLeNet，步長則為 30,000 次迭代。

## PyTorch 的週期長度與動量

PyTorch 2.16 的 `CyclicLR` 分別設定上升長度 $u$（`step_size_up`）與下降長度 $d$（`step_size_down`）。省略 $d$ 時，會令它等於 $u$；完整週期包含 $u+d$ 次排程推進。[^runtime]

對正的 $u,d$，三角週期的正規化斜坡為

$$
a=t\bmod(u+d),\qquad
q(a)=
\begin{cases}
a/u,&0\le a\le u,\\
(u+d-a)/d,&u<a<u+d,
\end{cases}
\qquad
\eta_t=\eta_{\min}+(\eta_{\max}-\eta_{\min})q(a).
$$

取**人工構造的數值** $u=2$、$d=4$、$\eta_{\min}=0.1$、$\eta_{\max}=1.0$。動量欄使用 SGD、triangular 模式、`cycle_momentum=True`、`base_momentum=0.8`、`max_momentum=0.9`：[^runtime]

| 排程推進次數 $t$ | 斜坡 $q$ | 學習率 | SGD 動量係數 |
|---|---|---|---|
| 0 | 0 | 0.100 | 0.900 |
| 1 | 0.5 | 0.550 | 0.850 |
| 2 | 1 | 1.000 | 0.800 |
| 3 | 0.75 | 0.775 | 0.825 |
| 4 | 0.5 | 0.550 | 0.850 |
| 6 | 0 | 0.100 | 0.900 |
| 8 | 1 | 1.000 | 0.800 |

上升持續兩次推進，下降則持續四次。這些是排程輸出，不是參數變化或訓練量測。

`cycle_momentum` 預設為 True，因此這個設定會**同時改變學習率與動量**。若只想比較學習率的影響，應設定 `cycle_momentum=False`。[^runtime]

PyTorch 要求每個訓練批次在 `optimizer.step()` 之後呼叫 `scheduler.step()`。[^runtime] 此處 $t=0$ 表示初始化；後續各列顯示排程推進 $t$ 次後的學習率。設定週期長度時，應把呼叫次數與 epoch 數區分。

[^runtime]: 參考文獻中的 PyTorch 2.16《`CyclicLR`》參數說明與 step 呼叫順序；核對日期為 2026-12-30。

## 結果

- **CIFAR-10，Caffe。** 固定學習率在 70,000 次迭代時達到 81.4% 準確率。三角2策略在 25,000 次迭代時即達到 81.4%。
- **五次執行的平均。** 以 ResNet、Stochastic Depth 與 DenseNet 網路，在 CIFAR-10 與 CIFAR-100 上使用 CLR 的準確率分別為 93.6/72.5、94.5/75.4 與 94.9/75.9。固定學習率的基準在 CIFAR-10 上為 91.8 至 94.6，在 CIFAR-100 上為 71.2 至 75.3。
- **ImageNet。** AlexNet 以固定學習率在 400,000 次迭代時達 58.0%，三角2策略在相同次數時達 58.4%。GoogLeNet 以固定學習率在 420,000 次迭代時達 63.0%，三角2策略在相同次數時達 64.4%。

## 限制

- **上下界依架構而定。** 範圍測試需針對每種架構與資料集執行，因此新模型必須重新估計上下界。
- **停止時機。** 論文建議在循環結束時停止訓練，使學習率處於低點。若在峰值停止，模型可能仍帶有較大的雜訊。
- **取代既有排程。** 論文建議，將每個固定學習率階段替換為至少三個循環，四個或更多更好。因此循環的次數同時也是一項成本決策。
- **當時的基準。** 比較對象是 2015 至 2016 年的網路，採用固定學習率與階梯衰減的訓練。論文沒有測試 Transformer，也沒有測試之後普及的預熱排程。

## 變體與相關排程

- **三角、三角2與 exp_range** 是論文中的三種策略，差別在於振幅在各循環間如何變化。
- **[附暖重啟的餘弦退火](cosine-annealing-warm-restarts.zh-TW.md)**同樣會重啟學習率，但它在每一輪內沿餘弦曲線下降，且輪次長度會隨時間增加。

## 與其他頁面的連結

- [學習率排程與預熱](learning-rate-schedules.zh-TW.md)是將此方法與其他方法放在一起比較的總覽。
- [漸進式預熱](gradual-warm-up.zh-TW.md)同樣使用線性上升的學習率，而本方法中的範圍測試扮演類似的角色。
- [損失曲面](theory-and-landscapes.zh-TW.md)說明了為何較大的學習率可能幫助最佳化器通過平坦區域與鞍點。

## 開放問題

- 循環排程何時會優於調校良好的衰減排程，何時不會？
- 對於給定的預算，應如何選擇循環長度？
- 循環學習率是否對[Adam](adaptive/adam.zh-TW.md)等自適應方法也有幫助，而這些方法本來就會調整每個參數的步長？

## 參考文獻

### 開創性論文

- Smith, L. N. (2017). *Cyclical Learning Rates for Training Neural Networks*. WACV 2017, pp. 464–472. doi:[10.1109/WACV.2017.58](https://doi.org/10.1109/WACV.2017.58) — 提出在以線性範圍測試找到的上下界之間循環學習率。預印本：https://arxiv.org/abs/1506.01186
- Loshchilov, I. & Hutter, F. (2017). *SGDR: Stochastic Gradient Descent with Warm Restarts*. ICLR 2017. https://arxiv.org/abs/1608.03983 — 週期性重啟，每輪內為餘弦衰減，用於與循環學習率比較。
- Goyal, P., et al. (2017). *Accurate, Large Minibatch SGD: Training ImageNet in 1 Hour*. arXiv. https://arxiv.org/abs/1706.02677 — 漸進式預熱與線性縮放規則，是訓練開頭改變學習率的另一種方式。
- Vaswani, A., et al. (2017). *Attention Is All You Need*. NeurIPS 2017. https://arxiv.org/abs/1706.03762 — 線性預熱後接平方根倒數衰減，是循環學習率常被拿來比較的單調排程。

### 綜述與教科書

- Bottou, L., Curtis, F. E. & Nocedal, J. (2018). *Optimization Methods for Large-Scale Machine Learning*. SIAM Review, 60(2), 223–311. doi:[10.1137/16M1080173](https://doi.org/10.1137/16M1080173) — 隨機梯度方法的步長選擇綜述，是範圍測試的理論背景。

### 官方文件

- PyTorch。《CyclicLR》，2.16 版文件。https://docs.pytorch.org/docs/2.16/generated/torch.optim.lr_scheduler.CyclicLR.html — 說明獨立的上升與下降長度、動量循環，以及排程呼叫順序。
