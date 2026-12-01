---
translation_reviewed: 2026-11-04
---

# TransE

TransE 是一種知識圖譜嵌入模型，把每個關係表示為一個平移向量。當主體嵌入加上關係嵌入後接近客體嵌入時，三元組 (h, r, t) 就被視為合理。本頁是[知識圖譜與知識表示](index.md)的一部分。

## 概述

知識圖譜是不完整的，缺少的事實要從圖的其餘部分來預測。TransE 把這件事視為學習向量。每個實體與關係在向量空間中都有一個點，一個三元組的分數取決於關係能否把主體平移到客體附近。這個模型簡單、參數少，且能擴展到大型圖（Bordes 等人，2013）。

## 關鍵概念

- **嵌入**：每個實體與每個關係學得的向量。
- **平移**：關係把主體向量移到客體向量的想法，即 \(\mathbf{h}+\mathbf{r}\approx\mathbf{t}\)。
- **損壞的三元組**：把真實三元組的主體或客體替換為隨機實體所產生的負例。
- **連結預測**：給定主體與關係，為候選客體排序（反向亦然），並衡量真實實體的排名。

## 運作方式

對三元組 \((h,r,t)\)，分數為距離 \(d(\mathbf{h}+\mathbf{r},\mathbf{t})\)，通常使用 L1 或 L2 範數。訓練時最小化基於間隔的排序損失，

\[
\mathcal{L}=\sum_{(h,r,t)\in S}\sum_{(h',r,t')\in S'}\big[\gamma+d(\mathbf{h}+\mathbf{r},\mathbf{t})-d(\mathbf{h}'+\mathbf{r},\mathbf{t}')\big]_+,
\]

其中 \(S\) 為真實三元組，\(S'\) 為損壞的三元組，\(\gamma\) 為間隔，\([x]_+=\max(0,x)\)。訓練過程中會正規化實體嵌入，損失則促使真實三元組的分數比損壞的三元組至少近 \(\gamma\)。實務上，訓練以小批次的隨機梯度下降進行。每個真實三元組都配對一個損壞的三元組，並在每次迭代時把實體向量重新正規化為單位長度。

### 動態解說：平移與間隔排序

<div class="kg-source-scroll" role="region" tabindex="0" aria-label="可水平捲動的概念動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/transe-translation-margin-still.svg" data-still-src="../../../../assets/concept-animations/transe-translation-margin-still.svg" data-motion-src="../../../../assets/concept-animations/transe-translation-margin-motion.svg" alt="向量由主體 h 平移至 h 加 r，虛線標出與正例客體距離 1、與負例客體距離根號 8；間隔為 1 時損失為零。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

從 $h=(0,0)$ 與 $r=(3,1)$ 開始。藍色箭頭由主體延伸至平移後的查詢位置 $h+r=(3,1)$；綠色正例客體 $t^+=(3,2)$ 與紅色負例客體 $t^-=(1,3)$ 保持固定，再依序顯示其歐氏距離。在相同主體與關係下，$d^+=1$、$d^-=\sqrt{8}$。若間隔為 1，這對正負例的 hinge 損失為

$
[1+d^+-d^-]_+=[2-\sqrt{8}]_+=0.
$

距離較短的正例排名較高；損失為零代表已滿足間隔，而非正例殘差等於零。座標刻意省略實體正規化，以便觀察幾何關係；這些是示意向量，並非學得的嵌入、SGD 更新軌跡或基準實測值。此為下方 Bordes 等人（2013）平移與排序目標的原創示意。

在 MkDocs 使用 **播放／暫停（Play/Pause）**，支援滑鼠及鍵盤；窄螢幕可聚焦後水平捲動圖表。減少動態效果模式與 GitHub 使用完整靜態圖。 [靜態預覽](../../../../assets/concept-animations/transe-translation-margin-still.svg)。原創圖，**CC BY-SA 4.0**。

## 變體

- **關係專屬投影**：讓每個關係擁有自己的空間，使同一實體在不同關係下可以有不同的表示。
- **複數值關係**：可更靈活地同時表示對稱與非對稱關係，見 [ComplEx](complex-embeddings.md)（Trouillon 等人，2016）。

## 結果與限制

- TransE 在標準連結預測基準上具競爭力，且訓練快速（Bordes 等人，2013）。
- 它不能很好地表示對稱關係，因為 \(\mathbf{h}+\mathbf{r}\approx\mathbf{t}\) 與 \(\mathbf{t}+\mathbf{r}\approx\mathbf{h}\) 同時成立，會迫使 \(\mathbf{r}\approx\mathbf{0}\)。
- 對一對多與多對多的關係，同一主體與關係的不同客體會被拉向同一點，這不利於排序。2013 年的論文分析了這些關係類型。
- 模型只有單一平移，若不加以擴充，就無法捕捉組合或層級結構。

### 動態解說：一對多關係的幾何限制

<div class="kg-source-scroll" role="region" tabindex="0" aria-label="可水平捲動的概念動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/transe-one-to-many-still.svg" data-still-src="../../../../assets/concept-animations/transe-one-to-many-still.svg" data-motion-src="../../../../assets/concept-animations/transe-one-to-many-motion.svg" alt="兩個尾實體固定於負一與正一；平移後的查詢位置移動時，兩個殘差此消彼長，在中點兩個距離皆為一。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

對固定的頭實體與關係，令 $q=h+r$。此一維算例將兩個真實尾實體 $t_1=-1$、$t_2=1$ 固定。藍色查詢標記移動時，兩條紅色殘差長度 $d_j=|q-t_j|$ 連續變化。由三角不等式可得 $d_1+d_2\geq |t_1-t_2|=2$，因此 $\max(d_1,d_2)\geq1$；中點 $q=0$ 達到該下界。任一殘差為零時，另一個必為二。這是固定且分離的尾實體所造成的幾何限制，並不表示 TransE 無法將兩個真三元組皆排在負例之前：訓練時尾實體嵌入也可移動或聚集，且排名目標不要求殘差為零。座標僅供示意，並非訓練軌跡或基準測試結果；參見下方 Bordes 等人（2013）的關係類型分析。

在 MkDocs 使用 **播放／暫停**（滑鼠或鍵盤）；窄螢幕可聚焦並水平捲動。減少動態效果模式及 GitHub 使用完整靜態圖。[靜態預覽](../../../../assets/concept-animations/transe-one-to-many-still.svg)。原創圖，**CC BY-SA 4.0**。

## 評估

TransE 以連結預測來評估。對每個測試三元組，把主體（或客體）替換為每一個候選實體，並記錄真實實體在候選中的排名。常用兩個摘要指標：真實實體的平均排名，以及 Hits@10，即真實實體排在前十名的測試三元組比例。Bordes 等人（2013）引入了*過濾*（filtered）設定：排序前，把資料集中任何會與其他真實事實構成三元組的候選實體移除，使正確但不同的答案不被計為錯誤。論文中的實驗使用 FB15k（Freebase 知識庫的子集）以及以 WordNet 為基礎的資料集。

由於分數取決於基準與評估協定，結果只在固定設定下比較。後續研究指出，某些基準含有反向關係，使任務比表面上容易（Dettmers 等人，2018），這也是下文開放問題的重點。

### 動態解說：過濾式候選排名

<div class="kg-source-scroll" role="region" tabindex="0" aria-label="可水平捲動的概念圖" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/transe-filtered-ranking-still.svg" data-still-src="../../../../assets/concept-animations/transe-filtered-ranking-still.svg" data-motion-src="../../../../assets/concept-animations/transe-filtered-ranking-motion.svg" alt="四個尾實體依距離排序；移除已知正例 A 後，目標 C 從第三名升至第二名，分數保持不變。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

固定查詢 $(h,r,?)$，令 C 為目標尾實體，A 為另一個已知正例。A、B、C、D 的距離依序為 0.2、0.4、0.6、0.9，C 的原始排名為第 3 名。標準過濾式評估移除其他已知真三元組（依資料集訓練、驗證與測試事實），但保留目標三元組。動畫中 A 淡出，其餘候選上移，C 成為第 2 名，分數完全不變。尚未觀測到的真實事實仍可能被當作負例。此無平手數值為示意，非基準實測；評估協定見下方 Bordes 等人（2013）。

在 MkDocs 使用 **播放／暫停**（滑鼠或鍵盤）；窄螢幕可聚焦並水平捲動。減少動態效果模式及 GitHub 使用完整靜態圖。 [靜態預覽](../../../../assets/concept-animations/transe-filtered-ranking-still.svg). 原創圖像, **CC BY-SA 4.0**.

## 應用

- **補全知識圖譜**：為大型公開與企業圖譜預測缺少的事實。
- **問答**：以向量運算檢索符合查詢的實體。
- **推薦**：在包含關係類型的圖中為使用者與項目的連結打分。

## 開放問題

- 平移是否為多數關係類型的正確歸納偏置，目前尚無定論；更豐富的模型也未必一致地勝過它。
- 評估依賴的基準切分可能洩漏反向關係，因此報告的進展需要仔細檢驗（Dettmers 等人，2018）。

## 參考文獻

### 奠基性論文

- Bordes, A., Usunier, N., Garcia-Duran, A., Weston, J. & Yakhnenko, O. (2013). Translating embeddings for modeling multi-relational data. In *Advances in Neural Information Processing Systems* 26. https://proceedings.neurips.cc/paper/2013/hash/1cecc7a77928ca8133fa24680a88d2f9-Abstract.html — 提出 TransE、基於間隔的訓練、關係類型分析以及過濾式評估協定。
- Trouillon, T., Welbl, J., Riedel, S., Gaussier, É. & Bouchard, G. (2016). Complex embeddings for simple link prediction. In *Proceedings of the 33rd International Conference on Machine Learning*, PMLR 48. https://proceedings.mlr.press/v48/trouillon16.html — 使用複數評分函數建模對稱與非對稱關係。

### 綜述與教科書

- Nickel, M., Murphy, K., Tresp, V. & Gabrilovich, E. (2016). A review of relational machine learning for knowledge graphs. *Proceedings of the IEEE* 104(1), 11–33. https://doi.org/10.1109/JPROC.2015.2483592 — 回顧平移與其他關係嵌入模型。
- Wang, Q., Mao, Z., Wang, B. & Guo, L. (2017). Knowledge graph embedding: a survey of approaches and applications. *IEEE Transactions on Knowledge and Data Engineering* 29(12), 2724–2743. https://doi.org/10.1109/TKDE.2017.2754499 — 綜述 TransE 及其延伸。
- Dettmers, T., Minervini, P., Stenetorp, P. & Riedel, S. (2018). Convolutional 2D knowledge graph embeddings. In *Proceedings of the AAAI Conference on Artificial Intelligence* 32. https://arxiv.org/abs/1707.01476 — 指出常用基準含有反向關係，使訓練與測試之間的三元組互相洩漏，從而抬高連結預測分數。
- Hogan, A. et al. (2021). Knowledge graphs. *ACM Computing Surveys* 54(4), 1–37. https://doi.org/10.1145/3447772 — 把嵌入模型置於知識圖譜研究的脈絡中。
