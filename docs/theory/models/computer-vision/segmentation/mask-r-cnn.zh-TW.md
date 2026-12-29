---
translation_reviewed: 2026-12-11
related:
  - theory/models/computer-vision/object-detection
---

# Mask R-CNN

Mask R-CNN 是一個實例分割框架：它偵測影像中的每個物件，並為每個物件預測一張獨立的像素遮罩。He、Gkioxari、Dollár 與 Girshick（2017）在偵測器 Faster R-CNN 上增加第三個輸出分支，與類別與框的輸出平行預測遮罩。它成為實例分割的標準基準，並在同一框架中延伸到關鍵點估計。

本頁是[影像分割](index.md)的一部分。

## 問題

[FCN](fcn.md) 等語意分割方法以類別標記每個像素，因此兩個相鄰的同類人物會合併為同一區域。實例分割除了要勾勒輪廓，還必須把物件分開。兩階段偵測器已能把每個物件找成一個框，當時的開放問題是：如何在不付出過高成本、也不犧牲框輸出準確度的前提下，為每個偵測結果加上精確的遮罩。

## 核心想法

Mask R-CNN 保留 Faster R-CNN 的兩階段結構。區域提議網路先提出候選區域，對每個區域再擷取特徵，並預測類別與修正後的框。新增的步驟是一個小型全卷積分支，為每個感興趣區域（RoI）預測二元遮罩。訓練時，遮罩分支與框分支平行執行。推論時，論文在框預測與非極大值抑制（NMS）之後，才對偵測框執行遮罩分支。[^mask-supervision]論文報告，此方法只為 Faster R-CNN 增加少量負擔，並以每秒 5 幀運行。

有兩個設計選擇最為重要。

- **每類別一張二元遮罩。** 遮罩頭為每個類別輸出一張二元遮罩，損失只使用 RoI 真實類別的遮罩。每個類別有自己的 sigmoid，因此遮罩之間不像 FCN 的逐像素 softmax 那樣相互競爭。分類由獨立的類別分支負責。
- **RoIAlign。** Faster R-CNN 以 RoIPool 擷取每個 RoI 的特徵，它會把 RoI 的邊界與分格取整到特徵圖的網格上。論文主張，這種錯位會對像素級精確的遮罩產生很大的負面影響。RoIAlign 去除了取整：它在每個分格內以規則間隔取樣特徵圖，並以雙線性插值合併。

## 動態示範：取整取樣與對齊取樣

<div class="concept-motion-scroll" style="max-width:100%;overflow-x:auto" role="region" tabindex="0" aria-label="RoIAlign 與 RoIPool 取樣差異的教學圖，可水平捲動">
<div class="seg-motion-inner" style="width:800px">
<img data-source-asset-urls src="../../../../assets/concept-animations/roi-align-sampling-still.svg" data-motion-src="../../../../assets/concept-animations/roi-align-sampling-motion.svg" data-still-src="../../../../assets/concept-animations/roi-align-sampling-still.svg" width="800" height="460" alt="左右並列兩張特徵網格：橘色分數取樣位置連續移動；RoIPool 的取整位置和示意取樣值跳變，RoIAlign 依雙線性插值平滑改變。">
</div>
</div>

圖中只取一列兩個格點中心，值分別為 68/137 與 118/137；長條每單位為 137 像素，最近格點在中點切換。動畫單向掃描後重設，不代表反向運算。

**觀察重點：** 橘色標記在兩張人工構造的特徵網格上連續移動。左側青綠色取樣位置在格點間跳變，使下方輸出長條突然改變；右側則以連續座標取得插值，輸出長條平滑變化。此圖刻意將 RoIPool 式座標量化簡化成**單一格點取樣**，並非完整的 RoIPool 最大池化計算。實際 RoIAlign 在每個 RoI 分格內對多個位置進行**雙線性插值**並聚合特徵。畫面是教學用的一維截面示意，並非真實影像的特徵圖或 [Mask R-CNN 論文](https://arxiv.org/abs/1703.06870)的實驗數值。

GitHub 直接顯示已檢查的**靜態回退圖**；MkDocs 則提供播放／暫停按鈕（Tab、Enter 或空白鍵），並支援減少動態效果偏好。手機可聚焦圖面區域，水平捲動以保留清楚的英文標籤。

*原創教學動畫及靜態回退圖，CC BY-SA 4.0。*

## 互動實驗：二維雙線性插值

<div data-seg-lab="roi" data-lang="zh"></div>
<noscript>停用 JavaScript 時仍可閱讀上方經過檢查的靜態 SVG。</noscript>

調整連續取樣座標 **x、y**；透過上一步／下一步、進度滑桿、播放／暫停、速度調整與重設，觀察取樣定位、四個鄰居、權重總和為一的雙線性插值，以及與最近格點讀值的比較。改變座標會實際重新計算數值，不是切換裝飾性畫格；支援鍵盤操作及減少動態效果。

此**人工 4 × 4 特徵圖**只實作 RoIAlign 使用的**二維雙線性插值運算**，不包含完整的 RoI 分格取樣聚合或 RoIPool 最大池化。最近格點讀取僅用來類比座標量化；圖中數值不是 Mask R-CNN 模型實測活化。

## 方程式與流程

每個訓練時取樣的 RoI 帶有多任務損失

$$
\mathcal{L} = \mathcal{L}_{\text{cls}} + \mathcal{L}_{\text{box}} + \mathcal{L}_{\text{mask}},
$$

其中 $\mathcal{L}_{\text{cls}}$ 與 $\mathcal{L}_{\text{box}}$ 與 Fast R-CNN 中的分類與框回歸損失相同。遮罩損失是在逐像素 sigmoid 之後，對真實類別 $k$ 的 $m \times m$ 遮罩取平均二元交叉熵：

$$
\mathcal{L}_{\text{mask}} = -\frac{1}{m^2}\sum_{i,j}\Big[\,y_{ij}\log \hat{y}^{k}_{ij} + (1-y_{ij})\log\big(1-\hat{y}^{k}_{ij}\big)\Big],
$$

其中 $y_{ij}$ 為真實遮罩的值，$\hat{y}^{k}_{ij}$ 為類別 $k$ 的預測機率。此遮罩公式只適用於正樣本 RoI。[^mask-supervision]

### 哪些 RoI 與遮罩通道接受監督？

論文只對**訓練中的正樣本 RoI**定義遮罩損失（在其設定中，與真實框的框 IoU 至少為 0.5）。負樣本 RoI 不貢獻遮罩損失；它並非以全零遮罩作為訓練目標。[^mask-supervision]

| 階段 | 使用的遮罩通道 | 遮罩監督 |
|---|---|---|
| 訓練中的正樣本 RoI | 真實類別 $k$ | 配對實例的二元目標 |
| 訓練中的負樣本 RoI | 無 | 不計遮罩損失 |
| 推論 | 分類器預測的類別 | 無訓練損失 |

對正樣本 RoI 而言，其他類別通道不納入此 RoI 的遮罩損失。[^mask-supervision] 這指的是**那些輸出通道上的直接遮罩損失梯度**；共用特徵仍可透過被選取的通道及其他損失改變。

考慮一個**自訂的正樣本 RoI**，其 $2\times2$ 目標為 $Y$，預測機率為 $\hat Y^k$：

$$
\begin{aligned}
Y &= \begin{bmatrix}1&1\\0&0\end{bmatrix},\\
\hat Y^k &= \begin{bmatrix}0.9&0.8\\0.1&0.2\end{bmatrix}.
\end{aligned}
$$

使用自然對數，其平均遮罩損失為

$$
\begin{aligned}
\mathcal L_{\text{mask}}
&=-\frac{2\log(0.9)+2\log(0.8)}{4}\\
&\approx 0.16425.
\end{aligned}
$$

對每個被選取通道的 logit（sigmoid 的輸入）而言，導數為 $(\hat y^k_{ij}-y_{ij})/4$。依逐列順序，四個導數為

$$
(-0.025,\;-0.05,\;0.025,\;0.05).
$$

改變未選取通道的機率，不會改變此範例的遮罩損失。若該 RoI 是負樣本，便會略過此遮罩計算，而非把 $Y$ 換成全零。這些數值用來說明損失的選取方式，並非模型實測表現或完整小批次的損失正規化。

[^mask-supervision]: He 等人，*Mask R-CNN*（2017），見參考文獻；依據[完整論文](https://arxiv.org/pdf/1703.06870)第 3 節的遮罩損失，以及第 3.1 節的訓練與推論說明。

區分訓練與推論後，單張影像的流程如下：

1. 主幹網路計算特徵圖。
2. 區域提議網路提出候選框。
3. RoIAlign 為每個提議擷取固定尺寸的特徵網格。
4. 訓練時，類別、框與遮罩分支平行處理 RoI。
5. 推論時，先執行框分支與 NMS，再對保留的偵測框執行遮罩分支。保留預測類別的遮罩，把機率縮放到框的大小，再以 0.5 為閾值二值化。[^mask-supervision]

## 結果

以下結果為論文在 COCO 基準上報告的數字。

- **實例分割。** 以 ResNet-101 與特徵金字塔網路為主幹，論文報告在 COCO test-dev 上遮罩平均精確率（mask AP）為 35.7，AP50 為 58.0，AP75 為 37.8。
- **框偵測。** 同一模型在 test-dev 上的框 AP 為 38.2，因此遮罩分支並未降低偵測準確度。
- **RoIAlign 的效果。** 在論文以 ResNet-50 C4 為主幹的消融實驗中，遮罩 AP 從 RoIPool 的 26.9 提升到 RoIAlign 的 30.3。
- **速度。** 摘要報告，主要配置以每秒 5 幀運行。

摘要也指出，同一框架在 COCO 的框偵測與人體關鍵點偵測兩個項目中也取得頂尖結果，作者以此說明該設計不限於遮罩任務。

## 限制

- **未針對速度最佳化。** 作者表示，此設計並未針對速度最佳化，可能存在更好的速度與準確度取捨。兩階段偵測比單階段設計慢。
- **較昂貴的變體。** 論文不建議在實務上使用其 ResNet-101 C4 變體，因為每張影像約需 400 毫秒。
- **失敗案例。** 作者指出，某些類別的訓練資料稀少是主要挑戰，例如 Cityscapes 資料集中的卡車、公車與火車，並在論文圖中展示了一個失敗的預測。
- **遮罩解析度。** 遮罩以每個 RoI 固定的小解析度預測，再縮放到框的大小。因此物件的細結構與細長部位只能以粗略的方式表示。

## 關聯

- Mask R-CNN 所延伸的偵測階段，見[物件偵測](../object-detection/index.md)，其中 Faster R-CNN 是兩階段家族之一。
- 作為實例方法對照點的語意分割，即全卷積網路，見 [FCN](fcn.md) 頁面。
- 不需要偵測器的可提示分割，見 [Segment Anything](segment-anything.md) 頁面。

## 參考文獻

### 開創性論文

- He, K., Gkioxari, G., Dollár, P. & Girshick, R. (2017). *Mask R-CNN*. ICCV, pp. 2980–2988. doi:[10.1109/ICCV.2017.322](https://doi.org/10.1109/ICCV.2017.322)。另見 [arXiv:1703.06870](https://arxiv.org/abs/1703.06870)。 — 在 Faster R-CNN 上加入遮罩分支，為每個 RoI 預測每類別的二元遮罩，並提出 RoIAlign。
- Ren, S., He, K., Girshick, R. & Sun, J. (2015). *Faster R-CNN: Towards Real-Time Object Detection with Region Proposal Networks*. arXiv. https://arxiv.org/abs/1506.01497 — Mask R-CNN 所延伸的兩階段偵測器。
- Lin, T.-Y., Maire, M., Belongie, S. et al. (2014). *Microsoft COCO: Common Objects in Context*. ECCV, pp. 740–755. doi:[10.1007/978-3-319-10602-1_48](https://doi.org/10.1007/978-3-319-10602-1_48)。另見 [arXiv:1405.0312](https://arxiv.org/abs/1405.0312)。 — 含實例遮罩的基準，論文的結果即在此報告。
- Lin, T.-Y. et al. (2017). *Feature Pyramid Networks for Object Detection*. CVPR, pp. 936–944. doi:[10.1109/CVPR.2017.106](https://doi.org/10.1109/CVPR.2017.106)。 — 論文主要 ResNet-101-FPN 配置所用的特徵金字塔。
- He, K., Zhang, X., Ren, S. & Sun, J. (2016). *Deep Residual Learning for Image Recognition*. CVPR, pp. 770–778. doi:[10.1109/CVPR.2016.90](https://doi.org/10.1109/CVPR.2016.90)。 — 論文評估其主幹的殘差網路（ResNet-50 與 ResNet-101）。

### 綜述與教科書

- Minaee, S., Boykov, Y., Porikli, F. et al. (2021). Image Segmentation Using Deep Learning: A Survey. *IEEE Transactions on Pattern Analysis and Machine Intelligence*. doi:[10.1109/TPAMI.2021.3059968](https://doi.org/10.1109/TPAMI.2021.3059968)。 — 深度學習影像分割方法的綜述，適合想了解更完整脈絡的讀者。
