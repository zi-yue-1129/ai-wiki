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

## 共享參數的梯度衝突

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/lwf-shared-gradient-conflict-still.svg" data-motion-src="../../../../assets/concept-animations/lwf-shared-gradient-conflict-motion.svg" data-still-src="../../../../assets/concept-animations/lwf-shared-gradient-conflict-still.svg" width="640" height="360" alt="對單一共享參數座標，新任務梯度為負 0.9、舊任務梯度為正 0.6；舊損失權重由零增至二，梯度總和在 1.5 時通過零。" />
</div></div>

[GitHub 靜態與減少動態效果預覽](../../../../assets/concept-animations/lwf-shared-gradient-conflict-still.svg). 網站上使用播放／暫停（Tab 聚焦，再按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；數值為人工算例，非模型實測值。

固定模型與輸入，令單一共享參數的新舊任務損失梯度（已經過各輸出頭的 Jacobian）分別為 $g_{\rm new}=-0.9$ 與 $g_{\rm old}=0.6$。總梯度為

$$
g(\lambda)=g_{\rm new}+\lambda g_{\rm old}=-0.9+0.6\lambda.
$$

藍色線段隨 $\lambda$ 增長；綠色總和由 $-0.9$ 經過 $\lambda=1.5$ 的零點，至 $\lambda=2$ 時成為 $+0.3$。一般梯度下降的更新方向與梯度相反。這是在固定梯度下掃描權重，不是訓練軌跡，也不是建議權重。單一座標的抵銷不代表整體梯度抵銷，零梯度也不代表兩項損失均已最小化。此例說明 LwF 目標可能出現的穩定性與可塑性衝突，並非原始演算法的額外步驟。[^lwf]

## 舊類別正規化與全類別競爭

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/lwf-old-class-mass-still.svg" data-motion-src="../../../../assets/concept-animations/lwf-old-class-mass-motion.svg" data-still-src="../../../../assets/concept-animations/lwf-old-class-mass-still.svg" width="640" height="360" alt="舊類別的條件機率始終為 75% 與 25%，全類別機率由 60%、20%、20% 變成 15%、5%、80%，最高機率類別由 A 變為 C。" />
</div></div>

[GitHub 靜態與減少動態效果預覽](../../../../assets/concept-animations/lwf-old-class-mass-still.svg). 網站上使用播放／暫停（Tab 聚焦，再按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；數值為人工算例，非模型實測值。

假設某個類別增量變體使用涵蓋舊類別 A、B 與新類別 C 的聯合 softmax。只在舊類別內正規化的蒸餾目標可限制 A、B 的相對比例，但不能限制其總機率質量。令 $m=p_A+p_B>0$，$q=(0.75,0.25)$，任意分布

$$
p=(0.75m,0.25m,1-m)
$$

均具有相同的舊類別條件分布 $p(A,B\mid\{A,B\})=q$，故舊類別條件 KL 為零。動畫將 $m$ 由 $0.8$ 降至 $0.2$，全類別機率由 $(0.6,0.2,0.2)$ 變為 $(0.15,0.05,0.8)$；最高機率類別由 A 變為 C，兩者在 $m=4/7$ 時平手。這是正規化的人工反例，不是實驗結果，起始的聯合分布已包含 C。此例不將原始多頭 LwF 描述為聯合 softmax 演算法，亦不可直接套用於獨立 sigmoid 目標或全類別聯合機率蒸餾。未知任務身分的類別增量推論需要跨類別競爭，任務增量推論則可使用已知的任務輸出頭。[^scenarios]

## 溫度與梯度尺度

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/lwf-temperature-gradient-still.svg" data-motion-src="../../../../assets/concept-animations/lwf-temperature-gradient-motion.svg" data-still-src="../../../../assets/concept-animations/lwf-temperature-gradient-still.svg" width="640" height="360" alt="固定教師與學生 logit 為 2 與 0，溫度由一增至四時，目標機率差及原始梯度幅度下降；損失乘上溫度平方後，梯度幅度接近二分之一。" />
</div></div>

[GitHub 靜態與減少動態效果預覽](../../../../assets/concept-animations/lwf-temperature-gradient-still.svg). 網站上使用播放／暫停（Tab 聚焦，再按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；數值為人工算例，非模型實測值。

固定教師 logit $b$ 與學生 logit $a$，對兩者使用相同溫度 $T>0$，令 $q_T=\sigma(b/T)$ 與 $p_T=\sigma(a/T)$。教師不參與梯度回傳時，

$$
g_T=\partial_a\operatorname{CE}(q_T,p_T)=\frac{p_T-q_T}{T},
\qquad
\partial_a[T^2\operatorname{CE}(q_T,p_T)]=T(p_T-q_T).
$$

此二元算例中 $b=2$、$a=0$，故 $p_T=0.5$。當 $T=1$，機率差及兩種梯度幅度皆約為 0.381；當 $T=4$，機率差為 0.122，未縮放梯度幅度為 0.031，縮放後為 0.490。三條曲線以固定 logit 的 13 個溫度取樣點進行分段線性插值。在固定 logit 且 $T$ 很大時，sigmoid 展開得到 $g_T\approx(a-b)/(4T^2)$，這是一般知識蒸餾使用 $T^2$ 縮放慣例的動機。[^lwf-temperature] 此慣例在有限溫度下不會精確保持梯度，也不是原始 LwF 的必要條件。應明確指定損失加權方式；單獨改變溫度亦會改變蒸餾目標。這並非訓練軌跡。

## 固定教師與即時複製目標

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/lwf-frozen-target-drift-still.svg" data-motion-src="../../../../assets/concept-animations/lwf-frozen-target-drift-motion.svg" data-still-src="../../../../assets/concept-animations/lwf-frozen-target-drift-still.svg" width="640" height="360" alt="相同的指定學生機率路徑由 0.8 降至 0.2，固定教師仍為 0.8，使舊損失梯度降至負 0.6；即時複製且停止梯度的目標在每個探測點的梯度皆為零。" />
</div></div>

[GitHub 靜態與減少動態效果預覽](../../../../assets/concept-animations/lwf-frozen-target-drift-still.svg). 網站上使用播放／暫停（Tab 聚焦，再按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；數值為人工算例，非模型實測值。

原始 LwF 在適應學生前記錄舊模型的輸出。[^lwf] 為說明其重要性，考慮固定輸入、溫度一，以及預先指定的學生機率序列 $(0.8,0.65,0.5,0.35,0.2)$。若固定教師 $q=0.8$，舊損失的 logit 梯度為 $p-q$，依序為 $(0,-0.15,-0.30,-0.45,-0.60)$。反之，若每次計算梯度前直接從相同輸入、當前學生複製目標並停止梯度，則 $q=p$，舊損失的 logit 梯度恆為零。藍色梯度可抵抗使舊機率降低的新任務更新方向；複製目標沒有此回復訊號。

圖中兩種設定都探測相同的外部指定機率，並非模擬兩條最佳化軌跡。退化情形要求同一輸入與同一模型狀態的精確複製。延遲教師、指數移動平均、不同資料增強或隨機前向運算不一定產生零梯度；它們也不同於原始 LwF 的固定教師。兩個分布相等時，交叉熵本身不一定為零。

## 暖身訓練與聯合適應

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/lwf-warmup-joint-still.svg" data-motion-src="../../../../assets/concept-animations/lwf-warmup-joint-motion.svg" data-still-src="../../../../assets/concept-animations/lwf-warmup-joint-still.svg" width="640" height="360" alt="暖身階段只有新任務損失的梯度更新新輸出頭；聯合適應階段兩項損失分別經學生的對應輸出頭傳向共享參數。" />
</div></div>

[GitHub 靜態與減少動態效果預覽](../../../../assets/concept-animations/lwf-warmup-joint-still.svg). 網站上使用播放／暫停（Tab 聚焦，再按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；示意流程與人工算例，非模型實測值。

原始 LwF 先初始化並暖身訓練新輸出頭，保持共享與舊輸出頭參數固定，接著聯合適應學生模型。[^lwf] 移動標記呈現各階段作用中的反向傳播路徑。暖身階段僅更新新輸出頭參數，虛線路徑不參與參數更新；聯合適應時兩個輸出頭均可訓練，共享參數接收 $\nabla_{\theta_s}L_{\rm new}+\lambda\nabla_{\theta_s}L_{\rm old}$，示意圖省略其他正則化項。兩階段的教師輸出皆維持固定。凍結參數代表不更新該參數，不一定完全禁止中間導數計算；若要維持輸出不變，批次正規化等具狀態的層也可能需要明確控制其移動統計量。動畫呈現原始方法的訓練流程，並非所有 LwF 變體的必要條件。

## 快取教師目標與輸入配對

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/lwf-cache-alignment-still.svg" data-motion-src="../../../../assets/concept-animations/lwf-cache-alignment-motion.svg" data-still-src="../../../../assets/concept-animations/lwf-cache-alignment-still.svg" width="640" height="360" alt="快取教師目標 A 0.8、B 0.5、C 0.2 依樣本身分配對至重新排序的 C A B；若依目前列位置查詢，三筆目標皆配對錯誤。" />
</div></div>

[GitHub 靜態與減少動態效果預覽](../../../../assets/concept-animations/lwf-cache-alignment-still.svg). 網站上使用播放／暫停（Tab 聚焦，再按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；示意流程與人工算例，非模型實測值。

原始 LwF 記錄的舊任務輸出對應至特定新輸入，[^lwf] 因此打亂資料順序時必須保留各輸入與教師目標的配對關係。人工算例固定樣本 A、B、C 的教師機率為 0.8、0.5、0.2；打亂為 C、A、B 後，依樣本身分查詢得到 $(0.2,0.8,0.5)$，若直接以新列位置索引未重新排序的快取，則錯誤得到 $(0.8,0.5,0.2)$。

取溫度一，若 Bernoulli 學生對三筆樣本均預測 0.5，依打亂後順序，正確的舊損失 logit 梯度為 $(+0.3,-0.3,0)$，配對錯誤則得到 $(-0.3,0,+0.3)$。即使批次包含相同的目標多重集合，且純量平均損失恰好相同，逐樣本梯度仍可能不同。共享參數梯度亦取決於各輸入的 logit Jacobian。應將快取輸出與樣本一同保存，或使用穩定的樣本識別碼查詢，而非批次位置。若資料增強改變輸入，應明確指定原始視角的快取輸出是否刻意作為跨視角目標，或使用固定教師對相同增強視角重新推論；兩種目標不一定相同。此為人工建構的資料配對錯誤，非論文實驗結果。

## 凍結權重與凍結正規化狀態

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/lwf-bn-state-drift-still.svg" data-motion-src="../../../../assets/concept-animations/lwf-bn-state-drift-motion.svg" data-still-src="../../../../assets/concept-animations/lwf-bn-state-drift-still.svg" width="640" height="360" alt="三個批次使訓練模式的移動平均由零變為 0.875，固定評估探測值由一變為 0.125；評估模式的移動統計量及探測值保持不變。" />
</div></div>

[GitHub 靜態與減少動態效果預覽](../../../../assets/concept-animations/lwf-bn-state-drift-still.svg). 網站上使用播放／暫停（Tab 聚焦，再按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；數值為人工算例，非模型實測值。

對啟用移動統計量的批次正規化層，關閉參數梯度不會停止訓練模式下緩衝區的更新。[^lwf-bn] 在使用固定教師或只暖身新輸出頭的具狀態正規化架構中，這是重要的實作差異；此例不表示原始 LwF 實驗使用了批次正規化。

初始移動平均 $\mu_0=0$，每批次平均皆為一，動量 $m=0.5$（PyTorch 定義），固定仿射縮放為一、偏移為零；初始移動變異數及每批次的不偏變異數皆為一。移動平均依下式更新：

$
\mu_{k+1}=(1-m)\mu_k+m,
\qquad
\mu_k=1-2^{-k}.
$

固定探測輸入 $x=1$，每次批次處理後暫時切換至評估模式，正規化輸出為 $(1-\mu_k)/\sqrt{1+\epsilon}$；圖中為簡化算術取 $\epsilon=0$。藍線代表三次訓練模式的前向運算，移動平均增至 0.875，探測值降至 0.125；綠色虛線代表正規化層以評估模式處理相同批次，移動平均仍為零，探測值維持一。移動標記在整數批次狀態之間插值以方便閱讀，緩衝區實際更新為離散事件。兩條路徑皆固定仿射參數，探測時的評估不更新緩衝區。固定教師參數之外，應明確管理其模組模式（包括 dropout 與 BatchNorm）；獨立教師快照或預先記錄輸出也可避免學生狀態變動影響教師。僅設定評估模式並不會關閉參數梯度。

## 舊任務損失的加總與平均

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/lwf-old-head-reduction-still.svg" data-motion-src="../../../../assets/concept-animations/lwf-old-head-reduction-motion.svg" data-still-src="../../../../assets/concept-animations/lwf-old-head-reduction-still.svg" width="640" height="360" alt="單一共享座標中，每個舊輸出頭的梯度為正 0.4，新任務梯度為負 0.6；加總時總梯度由負 0.2 增至正 0.6，平均時總梯度保持負 0.2。" />
</div></div>

[GitHub 靜態與減少動態效果預覽](../../../../assets/concept-animations/lwf-old-head-reduction-still.svg). 網站上使用播放／暫停（Tab 聚焦，再按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；數值為人工算例，非模型實測值。

原始 LwF 對多個舊任務的損失採加總。[^lwf] 若變體改用舊輸出頭平均，舊任務的有效權重會隨輸出頭數量改變。令 $K\geq1$ 為舊輸出頭數，每個任務的損失 $L_i$ 已完成其內部聚合，並固定相同的 $\lambda$：

$
L_{\rm sum}=L_{\rm new}+\lambda\sum_{i=1}^{K}L_i,
\qquad
L_{\rm mean}=L_{\rm new}+\frac{\lambda}{K}\sum_{i=1}^{K}L_i.
$

固定模型與輸入，對單一共享參數座標取 $\lambda=1$、$g_{\rm new}=-0.6$，且每個舊輸出頭的梯度 $g_i=+0.4$。增加舊輸出頭使加總方式的總梯度由 $-0.2$ 變為 $+0.2$ 及 $+0.6$，平均方式則維持 $-0.2$。移動標記比較整數輸出頭數量（連線僅為顯示插值），並非最佳化迭代或分數個輸出頭。固定 $K$ 時，將平均方式的權重設為加總方式的 $K$ 倍，即可使兩個目標相同；若 $K$ 隨任務變動，單一固定權重通常無法維持此等價關係。這是人工座標算例，不代表所有舊任務梯度皆同向；跨輸出頭聚合也不同於跨樣本或類別聚合。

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

- van de Ven, G. M., Tuytelaars, T. & Tolias, A. S. (2022). Three types of incremental learning. Nature Machine Intelligence. https://www.nature.com/articles/s42256-022-00568-3 — 定義任務、領域與類別增量情境，說明測試時任務身分的差異。

- PyTorch. BatchNorm1d 文件。https://docs.pytorch.org/docs/stable/generated/torch.nn.BatchNorm1d.html — 說明移動平均、變異數更新、動量及評估模式的正規化行為。

[^lwf]: Li, Z. & Hoiem, D. (2016). Learning without Forgetting. https://arxiv.org/abs/1606.09282 — 擴充預印本第 3–4 節說明訓練演算法、軟化機率及領域差異。

[^scenarios]: van de Ven et al. (2022). Three types of incremental learning. https://www.nature.com/articles/s42256-022-00568-3 — 定義三種增量學習情境。

[^lwf-temperature]: Hinton, G., Vinyals, O. & Dean, J. (2015). Distilling the Knowledge in a Neural Network. https://arxiv.org/abs/1503.02531 — 第 2 與 2.1 節說明軟化輸出、溫度縮放與高溫梯度近似。

[^lwf-bn]: PyTorch. BatchNorm1d 文件。https://docs.pytorch.org/docs/stable/generated/torch.nn.BatchNorm1d.html — 說明移動統計量與訓練、評估模式的行為。
