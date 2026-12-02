---
translation_reviewed: 2026-12-02
---

# RetinaNet 與焦點損失（Focal Loss）

RetinaNet 是準確率可達兩階段偵測器水準的單階段物件偵測器。它的主要貢獻是**焦點損失**：改變分類損失，避免大量容易分類的背景樣本主導訓練（Lin 等人，2017）。[^focal]

本頁屬於[物件偵測](index.md)章節。

## 概述

YOLO 與 SSD 等單階段偵測器速度快，但曾有數年在準確率上落後於兩階段偵測器。論文將前景與背景極度不平衡視為主要障礙。密集單階段偵測器每張影像會評估數萬個候選位置，其中幾乎全是容易分類的背景。它們各自的小損失累積後，可能淹沒有用的樣本。[^focal]

先前的處理方式，例如困難樣本探勘與類別平衡交叉熵，或是捨棄樣本，或是沒有區分容易與困難的樣本。焦點損失依模型目前的預測信心，重新調整每個樣本的權重。

## 關鍵概念

- **交叉熵損失**：分類損失 $-\log(p_t)$，其中 $p_t$ 是模型賦予真實類別的機率。
- **調節因子**：$(1-p_t)^\gamma$；當模型已對真實類別給出高機率時，此值很小。
- **聚焦參數 $\gamma$**：控制容易樣本被降低權重的程度。
- **類別權重 $\alpha$**：平衡正類與負類。

## 運作方式

焦點損失為

$$
\operatorname{FL}(p_t)=-\alpha_t(1-p_t)^\gamma\log(p_t),
$$

其中 $p_t$ 是模型對真實二元標籤的機率；正類標籤使用 $\alpha_t=\alpha$，負類則使用 $1-\alpha$。當 $\gamma=0$ 時，它退化為加權交叉熵。論文在消融實驗中發現，**γ = 2、α = 0.25** 的表現最佳：使用 ResNet-50-FPN 骨幹與 600 像素尺度時，在 minival 切分上達到 34.0 AP。同一消融實驗的 α 平衡交叉熵基線為 31.1 AP，因此焦點損失提高了 2.9 AP。比較時，作者為每個 $\gamma$ 分別調整 $\alpha$。[^focal]

架構採用 ResNet 骨幹與特徵金字塔網路（FPN；Lin 等人，2017a），產生 P3 到 P7 五個層級的特徵。每個位置有**九個錨框**：三種長寬比（1:2、1:1、2:1）搭配三種尺度。每層都有兩個小型子網路：一個預測每個錨框、每個類別的分數；另一個預測每個錨框的四個框偏移量。兩個子網路彼此不共享參數，但各自在金字塔的不同層級間共享自己的權重。分類對每個類別使用獨立的 sigmoid 預測與二元焦點損失。分類輸出的初始前景先驗機率設為 0.01。在作者的標準交叉熵基線中，加入此初始化之前，訓練會發散。[^focal]

### 先辨認二元目標，再解讀分數

對一組錨框與類別，令目標為 $y\in\{0,1\}$，sigmoid 分數為 $p=\sigma(z)$，其中 $z$ 是 logit（sigmoid 之前的數值）。本頁使用 0/1 標籤；論文使用 $-1/+1$。相同定義可寫成[^focal-binary]

$$
\begin{aligned}
p_t&=yp+(1-y)(1-p),\\
\alpha_t&=y\alpha+(1-y)(1-\alpha).
\end{aligned}
$$

因此，負類目標在 $p=0.1$ 時有 $p_t=0.9$，表示它已被有信心地正確分類。當 $\gamma>0$ 時，調節因子會降低兩種二元標籤中、有信心且正確預測的損失。$\alpha_t$ 設定正類與負類的權重，而 $(1-p_t)^\gamma$ 取決於當前預測。

### 損失與梯度的計算範例

使用人工設定的 $\alpha=0.25$ 與 $\gamma=2$。正類目標的權重是 $0.25$，負類是 $0.75$。採用自然對數，分別計算每一組錨框與類別的項，尚未進行彙總或正規化：

| 二元情況 | $p$ | $p_t$ | 加權交叉熵 | 焦點損失 |
| --- | --- | --- | --- | --- |
| 容易的正類，$y=1$ | 0.9 | 0.9 | 0.026340 | 0.000263 |
| 容易的負類，$y=0$ | 0.1 | 0.9 | 0.079020 | 0.000790 |
| 困難的負類，$y=0$ | 0.9 | 0.1 | 1.726939 | 1.398820 |

數值四捨五入至小數點後六位。兩個容易樣本的損失倍率同為 $0.01$；困難負類的倍率為 $0.81$。這些是解析的示例損失，不是 COCO 實測，也不代表這些情況在訓練批次中的出現頻率。

倍率本身也依賴 logit，因此會貢獻導數。對上述損失微分，在 $0<p_t<1$ 時得到

$$
\begin{aligned}
r(p_t)&=(1-p_t)^{\gamma-1}\\
&\quad{}\cdot[(1-p_t)-\gamma p_t\log(p_t)],\\
\frac{\partial\operatorname{FL}}{\partial z}
&=\alpha_t(p-y)r(p_t).
\end{aligned}
$$

對上述容易的正類，加權交叉熵對 logit 的梯度為 $-0.025$，焦點損失的梯度則約為 $-0.000724$。兩者比值約 $0.028965$，並非損失倍率 $0.01$。若在微分時將倍率視為常數，反而會得到 $-0.000250$，實作出不同的梯度。當 $\gamma=0$ 時，$r(p_t)=1$，導數如預期退化為加權交叉熵。

## 關鍵方法

本頁詳述[物件偵測](index.md)總覽中的一個代表性方法。最接近的相關方法包括：

- **YOLO 與 SSD**：較早的單階段設計。原始 [YOLO](yolo.md) 使用平方誤差總和；SSD 則使用 softmax 信心損失與困難負樣本探勘。
- **Faster R-CNN**：RetinaNet 在準確率上追上的兩階段方法（見 [Faster R-CNN](faster-r-cnn.md)）。
- **DETR**：不使用錨框或非極大值抑制的單階段設計（見 [DETR](detr.md)）。

## 結果

在 COCO test-dev 上，論文報告 RetinaNet-101 使用 500 像素尺度時達到 **34.4 AP**，每張影像約 90 毫秒；使用 800 像素尺度時達到 **37.8 AP**，約 198 毫秒。其 ResNet-101-FPN 模型搭配尺度抖動與 1.5 倍訓練時長後，達到 **39.1 AP**，比比較表中最好的兩階段項目（36.8 AP 的 Faster R-CNN 變體）高 2.3 點。作者指出，800 像素模型超過其比較中的所有兩階段方法，而 500 像素模型仍低於最強的兩階段項目。表 2 也報告，改用 ResNeXt-101-FPN 骨幹時可達 40.8 AP。這些比較使用論文特定的模型與訓練排程，不能據此認定單階段偵測器總是更準確。[^focal]

## 限制

論文本身指出下列限制：[^focal]

- 作者認為，要改善高影格率的範圍，很可能需要專門的網路設計，並將其視為本文範圍之外的工作。
- $\alpha$ 與 $\gamma$ 兩個超參數互相影響；消融實驗為每個 $\gamma$ 分別選擇 $\alpha$。
- 作者報告，早期實驗中的另一種 hinge 形式損失不穩定。
- 作者指出，後來的 Faster R-CNN 變體比 RetinaNet 所比較的模型更快、更準確。

## 關聯

RetinaNet 重用特徵金字塔設計（Lin 等人，2016），以及[物件偵測](index.md)總覽中單階段偵測器的錨框機制。焦點損失是一種分類損失，因此其想法比偵測器本身更通用：它也可能適用於其他由容易負樣本主導的情境，但仍須針對任務評估效益。

[^focal-binary]: Lin 等人（下方參考文獻）的 §3、式 (2)–(5) 定義目標機率與類別權重；附錄 B 以帶正負號的標籤給出 logit 導數。https://arxiv.org/pdf/1708.02002

## 參考文獻

### 開創性論文

[^focal]: Lin, T.-Y., Goyal, P., Girshick, R., He, K. & Dollár, P.（2017）。*Focal Loss for Dense Object Detection*。arXiv。https://arxiv.org/abs/1708.02002 — 提出焦點損失與 RetinaNet 偵測器，包含上文使用的 γ、α 消融實驗與 COCO 結果。

- Lin, T.-Y., Dollár, P., Girshick, R., He, K., Hariharan, B. & Belongie, S.（2016）。*Feature Pyramid Networks for Object Detection*。arXiv。https://arxiv.org/abs/1612.03144 — RetinaNet 用於 P3 到 P7 層級的特徵金字塔。
- Ren, S., He, K., Girshick, R. & Sun, J.（2015）。*Faster R-CNN: Towards Real-Time Object Detection with Region Proposal Networks*。arXiv。https://arxiv.org/abs/1506.01497 — 論文準確率比較中的兩階段偵測器。
- Liu, W., Anguelov, D., Erhan, D., Szegedy, C., Reed, S., Fu, C.-Y. & Berg, A. C.（2015）。*SSD: Single Shot MultiBox Detector*。arXiv。https://arxiv.org/abs/1512.02325 — 採用一般分類損失的單階段偵測器，是焦點損失的對照。

### 綜述與基準

- Lin, T.-Y., Maire, M., Belongie, S., Bourdev, L., Girshick, R., Hays, J., Perona, P., Ramanan, D., Zitnick, C. L. & Dollár, P.（2014）。*Microsoft COCO: Common Objects in Context*。arXiv。https://arxiv.org/abs/1405.0312 — COCO 基準與用來報告 RetinaNet 全部結果的 AP 指標。
