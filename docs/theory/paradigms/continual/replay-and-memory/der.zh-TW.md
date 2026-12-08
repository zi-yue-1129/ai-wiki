---
status: draft
tags:
  - continual learning
  - experience replay
---

# Dark Experience Replay（DER，歷史輸出重播）

Dark Experience Replay（DER）保存先前輸入及當時模型的 logits，並讓目前模型輸出接近保存的歷史目標。不需要明確任務邊界來為每個任務選擇獨立教師。[^der]

## 歷史目標

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/der-historical-targets-still.svg" data-motion-src="../../../../assets/concept-animations/der-historical-targets-motion.svg" data-still-src="../../../../assets/concept-animations/der-historical-targets-still.svg" width="640" height="360" alt="樣本 A 在 t1 記錄 logits (1,0)，B 在 t2 記錄 (0,2)。於 t3 重播時，目前 logits 移至 (3,1) 與 (1,4)，保存目標維持不變。" />
</div></div>

[GitHub 與減少動態效果的靜態預覽](../../../../assets/concept-animations/der-historical-targets-still.svg). 在 MkDocs 網站使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；人工示意數值，非模型實測結果。

令 $h_\theta(x)$ 為目前 logit 向量，$M$ 為重播記憶。每組保存資料包含輸入及觀測該輸入時模型產生的 logits。DER 結合新資料分類與平方歐氏 logit 距離：[^der]

$$
L_{\mathrm{DER}}=L_{\mathrm{new}}+\alpha\,\mathbb E_{(x,z)\sim M}\|h_\theta(x)-z\|_2^2.
$$

動畫在時間 1 記錄 A、時間 2 記錄 B，並在時間 3 顯示重播比較。藍色標記維持保存值，綠色標記示意目前 logits 變為 A=(3,1)、B=(1,4)。大、小圓點分別對應第一、第二個 logit，採相同的 0–4 刻度。終點平方距離均為 5。這是人工輸出空間插值，而非最佳化軌跡，也不表示重播開始時目前 logits 必須等於保存目標。不同於 [LwF](../regularisation-based/lwf.md)，DER 可以在不同參數狀態下對保存的舊輸入收集目標，而非以單一固定的前任務教師處理新輸入。

## 共同 logit 位移

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/der-common-logit-shift-still.svg" data-motion-src="../../../../assets/concept-animations/der-common-logit-shift-motion.svg" data-still-src="../../../../assets/concept-animations/der-common-logit-shift-still.svg" width="640" height="360" alt="保存 logits 為 (1,3)，目前 logits 移到 (3,5)。Softmax 保持 (0.119,0.881)，平方 logit 距離從零增至八。" />
</div></div>

[GitHub 與減少動態效果的靜態預覽](../../../../assets/concept-animations/der-common-logit-shift-still.svg). 在 MkDocs 網站使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；人工示意數值，非模型實測結果。

原始 logit 配對不等於機率分布配對。考慮二類別人工向量 $z=(1,3)$，對兩個座標加上相同純量位移 $c$：

$$
\operatorname{softmax}(z+c\mathbf 1)=\operatorname{softmax}(z),\qquad \|(z+c\mathbf 1)-z\|_2^2=2c^2.
$$

位移為 2 時，目前 logits 為 (3,5)，平方距離為 8（若採座標平均 MSE 則為 4），兩個機率向量均約為 (0.119,0.881)。損失長條在二次函數的精確取樣值之間採分段線性插值，最後返回起點只是循環重設，並非最佳化。此例說明原始 logit 配對施加的額外限制，而非實測準確率損失。

## DER++

歷史預測可能不正確，尤其在分布變化附近。DER++ 加入保存資料真實標籤的監督式重播：[^der]

$$
L_{\mathrm{DER++}}=L_{\mathrm{DER}}+\beta\,\mathbb E_{(x,y,z)\sim M}\operatorname{CE}(y,\operatorname{softmax}(h_\theta(x))).
$$

Logit 項與標籤項可分別使用不同的重播小批次估計。額外權重設為零即退化為 DER。新增損失可以修正舊預測錯誤，但兩種目標都不保證完全不遺忘。


### 歷史 logits 與真實標籤衝突

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/der-label-gradient-balance-still.svg" data-motion-src="../../../../assets/concept-animations/der-label-gradient-balance-motion.svg" data-still-src="../../../../assets/concept-animations/der-label-gradient-balance-still.svg" width="640" height="360" alt="固定學生 logit 為零；加權歷史 logit 梯度維持 +0.5，當 beta 從零增至二時，正類別標籤梯度從零變為 -1，總重播梯度在 beta 為一時跨越零點。" />
</div></div>

[GitHub 與減少動態效果的靜態預覽](../../../../assets/concept-animations/der-label-gradient-balance-still.svg). 在 MkDocs 網站使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；人工示意數值，非模型實測結果。

考慮 logits 為 $(a,0)$ 的二類別分類器，保存的歷史向量為 $(z,0)$，真實標籤為第一類。使用平方歐氏距離（非座標平均 MSE），只考慮此樣本的兩項重播損失，暫不計新資料梯度。固定學生 logit 為零、歷史 logit 為負一、logit 損失權重為四分之一，對 $a$ 的導數為：

$$
g_{\mathrm{replay}}=2\alpha(a-z)+\beta(\sigma(a)-1)=\tfrac12-\tfrac{\beta}{2},\quad a=0,\ z=-1,\ \alpha=\tfrac14.
$$

藍色長條維持 +0.5，橘色標籤項從 0 變為 -1，綠色總和從 +0.5 變為 -0.5。權重為一時兩項重播梯度抵銷；大於一時，普通梯度下降反而使第一類 logit 增加，而非減少。這是固定模型狀態下的損失權重掃描，並非訓練軌跡。抵銷權重取決於樣本及損失聚合方式，不代表整個 DER++ 目標已達最佳解，也不是通用的建議權重。

## 類別座標對齊

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/der-coordinate-alignment-still.svg" data-motion-src="../../../../assets/concept-animations/der-coordinate-alignment-motion.svg" data-still-src="../../../../assets/concept-animations/der-coordinate-alignment-still.svg" width="640" height="360" alt="保存向量為 A=2、B=-1；目前向量只將儲存順序由 A、B 交換成 B、A，不改變各類別分數。按位置計算的平方距離變為 18，按類別 ID 對齊則為零。" />
</div></div>

[GitHub 與減少動態效果的靜態預覽](../../../../assets/concept-animations/der-coordinate-alignment-still.svg). 在 MkDocs 網站使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；人工示意數值，非模型實測結果。

歷史 logit 向量以類別識別碼為索引。若系統改變輸出座標順序，計算 logit 損失前必須使保存向量與目前向量對應相同的類別 ID。例如保存 A=2、B=-1，目前 B=-1、A=2，其實包含相同類別分數；直接依儲存位置比較卻會產生虛假的懲罰：

$$
L_{\mathrm{position}}=(2-(-1))^2+(-1-2)^2=18,\qquad L_{\mathrm{class\ ID}}=(2-2)^2+(-1-(-1))^2=0.
$$

動畫交換目前向量的兩個儲存槽位，但不改變各類別分數。只有順序穩定時才顯示損失值，返回起點僅是循環重設。此例是實作反例，並非聲稱原始 DER 會重新排列分類器。若採固定全域類別映射，就沒有這個特定的排列問題。若輸出頭擴張，歷史目標中不存在的座標需另訂明確策略；補零不等於曾觀測到歷史 logit 為零。

## 結果與限制

原始研究在依任務區分的基準及無明確任務邊界的 MNIST-360 情境中比較 DER、DER++，作者報告相對於比較基準的良好結果。[^der] 結果取決於記憶容量、資料流、網路與評估協定。保存輸入仍有記憶體及隱私成本；保存 logits 也需要相容的類別座標，且可能保留有偏差的歷史預測。水庫抽樣與類別覆蓋率請見[重播與記憶](index.md)。

## References

- Buzzega, P. et al. (2020). *Dark Experience for General Continual Learning: a Strong, Simple Baseline*. NeurIPS. https://arxiv.org/abs/2004.07211 — 提出歷史 logit 重播及其真實標籤監督擴充。
- Chaudhry, A. et al. (2019). *On Tiny Episodic Memories in Continual Learning*. https://arxiv.org/abs/1902.10486 — 研究小型情節記憶與新資料的聯合訓練。
- Li, Z. & Hoiem, D. (2016). *Learning without Forgetting*. ECCV. https://arxiv.org/abs/1606.09282 — 利用新任務輸入保留既有任務能力。
- Hinton, G., Vinyals, O. & Dean, J. (2015). *Distilling the Knowledge in a Neural Network*. https://arxiv.org/abs/1503.02531 — 說明以軟化教師預測進行知識蒸餾。
- De Lange, M. et al. (2021). *A continual learning survey: Defying forgetting in classification tasks*. IEEE TPAMI. https://arxiv.org/abs/1909.08383 — 比較持續分類方法及其記憶體取捨。

[^der]: Buzzega, P. et al. (2020). *Dark Experience for General Continual Learning: a Strong, Simple Baseline*. NeurIPS. https://arxiv.org/abs/2004.07211 — 第 3 節、公式 5 與 6 定義兩種訓練目標。
