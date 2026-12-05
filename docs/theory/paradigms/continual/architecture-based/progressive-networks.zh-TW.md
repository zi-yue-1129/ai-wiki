---
status: draft
tags:
  - continual learning
  - progressive networks
  - parameter isolation
---

# Progressive Neural Networks（漸進式神經網路）

漸進式神經網路（PNN）為每個新任務新增可訓練網路欄（column），透過可學習的側向連線取得先前凍結網路欄的特徵。[^pnn] 若舊任務的輸入、路徑與其他狀態不變，即可保留其函數。

## 側向特徵遷移

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/pnn-lateral-transfer-still.svg" data-motion-src="../../../../assets/concept-animations/pnn-lateral-transfer-motion.svg" data-still-src="../../../../assets/concept-animations/pnn-lateral-transfer-still.svg" width="640" height="360" alt="凍結的 A 將第一層特徵送到自己的下一層與 B 的可訓練第二層；B 的特徵也向前傳遞。" />
</div></div>

[GitHub 與減少動態效果的靜態預覽](../../../../assets/concept-animations/pnn-lateral-transfer-still.svg). 在 MkDocs 網站使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；人工示意，非模型實測結果。

對網路欄 $k$ 的第 $i$ 層，基本架構如下（省略偏移及選用的側向轉接器）：[^pnn]

$$
h_i^{(k)}=f\left(W_i^{(k)}h_{i-1}^{(k)}+\sum_{j<k}U_i^{(k:j)}h_{i-1}^{(j)}\right).
$$

新網路欄的欄內權重區塊 $W$ 與傳入側向區塊 $U$ 可訓練，先前網路欄只提供活化值而不更新參數。藍色移動標記代表源自 A 的特徵；綠色箭頭代表 B 的可訓練連線，包含側向投影。舊輸出僅用於對照，不表示每次新任務前向傳遞都要運算舊輸出頭。原始架構亦支援側向轉接器以轉換舊特徵。這允許前向遷移，但不保證正向效果，後續任務也不會自動改善舊任務。

## 容量成長

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/pnn-column-growth-still.svg" data-motion-src="../../../../assets/concept-animations/pnn-column-growth-motion.svg" data-still-src="../../../../assets/concept-animations/pnn-column-growth-still.svg" width="640" height="360" alt="下三角區塊矩陣隨任務新增一個橫列；藍色對角區塊為欄內，綠色為側向。累積總數為 1、3、6、10。" />
</div></div>

[GitHub 與減少動態效果的靜態預覽](../../../../assets/concept-animations/pnn-column-growth-still.svg). 在 MkDocs 網站使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；人工示意，非模型實測結果。

對人工密集網路欄設計，在某次層間轉換中每欄有一個欄內權重區塊，並從每個先前網路欄接收一個側向區塊。當有 $K$ 個任務時，

$$
N_{\mathrm{own}}=K,\qquad N_{\mathrm{lateral}}=\sum_{k=1}^K(k-1)=\frac{K(K-1)}2,\qquad N_{\mathrm{total}}=\frac{K(K+1)}2.
$$

矩陣橫列（row）代表目標網路欄，直行（column）代表來源網路欄。新列加入對角區塊及來自舊欄的區塊，先前各列保持不變。橘框追蹤目前累積總數。這是人工區塊計數，不是純量參數數或實測記憶體。若密集區塊大小相同，側向參數成本呈二次成長，欄內成本呈線性成長；欄寬、轉接器或稀疏連線會改變實際成本。

## 側向權重的學習

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/pnn-lateral-gradient-still.svg" data-motion-src="../../../../assets/concept-animations/pnn-lateral-gradient-motion.svg" data-still-src="../../../../assets/concept-animations/pnn-lateral-gradient-still.svg" width="640" height="360" alt="固定特徵 h 等於 2，傳給可訓練的側向權重 U；梯度標記使 U 從 0.5 更新為 1.5，輸出從 1 變為 3，舊特徵不變。" />
</div></div>

[GitHub 與減少動態效果的靜態預覽](../../../../assets/concept-animations/pnn-lateral-gradient-still.svg). 在 MkDocs 網站使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；人工示意，非模型實測結果。

凍結來源網路欄並不妨礙新的側向投影學習。考慮純量線性算例，固定來源特徵 $h=2$、可訓練權重 $U$、目標 $y=3$，使用平方誤差的一半：

$$
L=\tfrac12(Uh-y)^2,\qquad \frac{\partial L}{\partial U}=(Uh-y)h.
$$

當 $U=0.5$ 時，輸出為 1，梯度為 −4。以學習率 0.25 執行一般 SGD，下一步權重為 1.5，輸出為 3。來源特徵保持不變。橘色移動標記代表初始梯度，長條在兩個離散輸出間插值，並非中間的最佳化步驟。此梯度是對新投影求導；凍結舊參數不代表對其活化值的數學導數必須為零。本算例省略新網路欄的其他貢獻與非線性。[^pnn]

## 推論依賴閉包

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/pnn-inference-closure-still.svg" data-motion-src="../../../../assets/concept-animations/pnn-inference-closure-motion.svg" data-still-src="../../../../assets/concept-animations/pnn-inference-closure-still.svg" width="640" height="360" alt="計算 C3 時，訊號依序經過 A1、B1、C1，再經過 A2、B2、C2，最後到達 C3；A3 與 B3 不啟用。" />
</div></div>

[GitHub 與減少動態效果的靜態預覽](../../../../assets/concept-animations/pnn-inference-closure-still.svg). 在 MkDocs 網站使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；人工示意，非模型實測結果。

選擇較晚任務的輸出，不代表只需運算該網路欄。此人工三欄三層網路在相鄰層之間具有密集側向連線；C3 需要 A2、B2、C2，而這些節點遞迴地需要 A1、B1、C1。橘框追蹤已運算的節點，綠色標記沿必要連線移動。A3 與 B3 並非 C3 的祖先節點，因此可以略過。需運算七個層活化值而非全部九個；這是圖依賴計數，不是 FLOPs、延遲或記憶體實測值。實際閉包取決於連線、深度、共享特徵與轉接器。[^pnn]

## 結果與限制

Rusu 等人評估依序到達的 Atari 與 3D 迷宮增強式學習任務，報告優於常見預訓練及微調基準，並在不同特徵層級觀察到遷移。[^pnn] 選擇適當輸出需要任務識別或路由。較晚網路欄可能需要運算先前特徵路徑；凍結也必須保留相容狀態。對照固定容量的 [PackNet](packnet.md) 與[架構式持續學習概覽](index.md)。

## References

- Rusu, A. A. et al. (2016). *Progressive Neural Networks*. https://arxiv.org/abs/1606.04671 — 提出側向連線與序列增強式學習實驗。
- Mallya, A. & Lazebnik, S. (2018). *PackNet: Adding Multiple Tasks to a Single Network by Iterative Pruning*. CVPR. https://arxiv.org/abs/1711.05769 — 透過反覆幅度剪枝及重新訓練，釋出既有網路容量供後續任務使用。
- Yoon, J. et al. (2018). *Lifelong Learning with Dynamically Expandable Networks*. ICLR. https://arxiv.org/abs/1708.01547 — 結合選擇性重新訓練，並在既有容量不足以學習新任務時動態擴張網路。
- Parisi, G. I. et al. (2019). *Continual Lifelong Learning with Neural Networks: A Review*. Neural Networks. https://arxiv.org/abs/1802.07569 — 綜述結構可塑性、重播及知識遷移等持續學習機制。
- De Lange, M. et al. (2021). *A continual learning survey: Defying forgetting in classification tasks*. IEEE TPAMI. https://arxiv.org/abs/1909.08383 — 比較任務增量情境下的持續分類方法，包括穩定性與可塑性之間的取捨。

[^pnn]: Rusu, A. A. et al. (2016). *Progressive Neural Networks*. https://arxiv.org/abs/1606.04671 — 第 2 節定義網路欄及側向連線。
