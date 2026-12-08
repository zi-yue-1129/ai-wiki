---
status: draft
tags:
  - continual learning
  - network expansion
  - parameter isolation
---

# Dynamically Expandable Networks（動態擴張網路，DEN）

動態擴張網路會隨新任務到達，調整網路容量與共享結構。不同於為每個任務加入完整的新網路欄並凍結舊欄，DEN 先嘗試重用既有特徵，必要時增加容量，並複製傳入權重變化過大的單元。[^den]

## 選擇性重新訓練與條件式擴張

DEN 先以既有最上層特徵建立至新輸出的稀疏連線，再沿非零連線反向追蹤稀疏網路，重新訓練選出的子網路。若重新訓練後的損失大於設定門檻，則加入候選單元，利用群組稀疏正規化移除不必要的新增容量。[^den]

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/den-loss-gate-still.svg" data-motion-src="../../../../assets/concept-animations/den-loss-gate-motion.svg" data-still-src="../../../../assets/concept-animations/den-loss-gate-still.svg" width="640" height="360" alt="兩個獨立人工算例完成選擇性重新訓練後的損失為 0.3 與 0.6，門檻為 0.4。只有 B 擴張；其中一個候選群組縮至零，另一個保留。" />
</div></div>

[GitHub 與減少動態效果的靜態預覽](../../../../assets/concept-animations/den-loss-gate-still.svg). 在 MkDocs 網站使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；人工示意，非模型實測結果。

以選擇性重新訓練後的損失判斷是否擴張：

$$
L_t>\tau\ \Longrightarrow\ \text{expand capacity}.
$$

A、B 為兩個獨立算例，而非依序到達的任務。兩者初始損失皆為 0.8；A 最後為 0.3，B 為 0.6。設定門檻 0.4 時，僅 B 擴張。兩個候選群組的範數隨後下降，C2 達到零而移除，C1 則保留。長條是人工示意值之間的插值，不是實測最佳化軌跡。左側長條顯示擴張前損失，不代表擴張後結果。群組範數為零代表未使用的候選單元；實作時須一致地移除該單元及相關權重。低訓練損失並不保證泛化能力。

## 依漂移複製單元與時間戳記推論

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/den-drift-timestamp-still.svg" data-motion-src="../../../../assets/concept-animations/den-drift-timestamp-motion.svg" data-still-src="../../../../assets/concept-animations/den-drift-timestamp-still.svg" width="640" height="360" alt="重新訓練後，兩個既有單元的傳入權重距離為 0.2 與 0.8，門檻為 0.5。只有 U2 被複製；新單元標記為任務 2，任務 1 不可使用。" />
</div></div>

[GitHub 與減少動態效果的靜態預覽](../../../../assets/concept-animations/den-drift-timestamp-still.svg). 在 MkDocs 網站使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；人工示意，非模型實測結果。

經過漂移正規化的重新訓練後，DEN 比較隱藏單元 i 目前與先前的傳入權重。原始論文採用歐氏距離：[^den]

$$
\rho_i^t=\|w_i^t-w_i^{t-1}\|_2,\qquad \rho_i^t>\sigma\ \Longrightarrow\ \text{duplicate unit }i.
$$

人工算例中，兩個距離分別為 0.2 與 0.8，門檻為 0.5，因此只有 U2 被複製。原始方法新增複製單元與相關連線後會再次訓練。橘色移動標記表示複製流程，不代表梯度或參數值。每個新增單元記錄其加入時的任務階段。右側表格表示**使用資格**，而非必然存在的連線：任務 1 不可使用在任務 2 才加入的單元；若有對應連線，任務 2 可以使用既有及新增單元。具有使用資格的舊單元仍可能被更新，因此僅靠時間戳記並不保證舊任務函數完全不變。

## 追蹤選中的稀疏子網路

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/den-sparse-trace-still.svg" data-motion-src="../../../../assets/concept-animations/den-sparse-trace-motion.svg" data-still-src="../../../../assets/concept-animations/den-sparse-trace-still.svg" width="640" height="360" alt="從輸出 O 反向追蹤至 B1、B3，再至 A1、A2，最後到達 X1、X2；B2、A3 與 X3 未被選中。" />
</div></div>

[GitHub 與減少動態效果的靜態預覽](../../../../assets/concept-animations/den-sparse-trace-still.svg). 在 MkDocs 網站使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；人工示意，非模型實測結果。

DEN 建立稀疏輸出連線後，沿非零傳入連線反向追蹤，收集可通往新輸出的單元，再重新訓練選中的權重。[^den] 人工圖例中，O 連至 B1、B3；其前驅為 A1、A2（A2 由兩者共享），可達輸入為 X1、X2。B2、A3、X3 不在選擇範圍內。綠線代表結構依賴而非反向傳播的梯度幅度；未標記節點的交叉線不相連。共享這些權重的舊任務仍可能受到影響。

## 群組稀疏為何能移除整個候選單元

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/den-group-shrink-still.svg" data-motion-src="../../../../assets/concept-animations/den-group-shrink-motion.svg" data-still-src="../../../../assets/concept-animations/den-group-shrink-still.svg" width="640" height="360" alt="門檻從零增加至三，向量 A 從 (3,4) 移至 (1.2,1.6)，B 從 (0,2) 在門檻達二時縮至零。虛線為原始向量。" />
</div></div>

[GitHub 與減少動態效果的靜態預覽](../../../../assets/concept-animations/den-group-shrink-still.svg). 在 MkDocs 網站使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；人工示意，非模型實測結果。

DEN 利用群組稀疏正規化移除不必要的擴張候選單元。[^den] 為單獨解釋此機制，考慮歐氏群組懲罰的近端算子：最小化更新向量與固定向量 v 的平方距離之一半，加上非負係數乘以更新向量的範數。此群組門檻與擴張損失門檻不同，其解為

$$
P_\kappa(v)=\begin{cases}(1-\kappa/\|v\|_2)v,&\|v\|_2>\kappa,\\0,&\|v\|_2\le\kappa.\end{cases}
$$

兩個獨立人工群組 A = (3, 4)、B = (0, 2) 的範數分別為 5 與 2。門檻從 0 掃描至 3，得到 A = (1.2, 1.6)、B = (0, 0)。B 在門檻達 2 時縮至零，且在門檻繼續上升時保持為零；A 保持原方向。虛線顯示原始向量，數字標籤為初始及最終端點。此為獨立近端計算，不是完整 DEN 訓練演算法或實測最佳化軌跡；實際移除須配合權重群組及相關單元的連線。

## 權重漂移為何只是代理指標

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/den-rescale-proxy-still.svg" data-motion-src="../../../../assets/concept-animations/den-rescale-proxy-motion.svg" data-still-src="../../../../assets/concept-animations/den-rescale-proxy-still.svg" width="640" height="360" alt="傳入權重從 1 增至 2，傳出權重依倒數縮放從 2 降至 1；輸入為 1 時 ReLU 單元輸出保持 2。虛線標示初始值。" />
</div></div>

[GitHub 與減少動態效果的靜態預覽](../../../../assets/concept-animations/den-rescale-proxy-still.svg). 在 MkDocs 網站使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；人工示意，非模型實測結果。

DEN 以傳入權重距離決定是否複製單元。[^den] 此距離不具函數保持式重新參數化的不變性。考慮無偏移的純量 ReLU 單元，輸出為 $y=v\operatorname{ReLU}(wx)$，初始權重 $(w,v)=(1,2)$，正尺度為 $c$。由於 ReLU 的正齊次性，將權重改為 $(c,2/c)$ 後，對所有輸入的函數 $y=2\operatorname{ReLU}(x)$ 皆不變。當 $c=2$ 時，傳入權重距離為 1；若門檻為 0.5，即使預測完全相同也會觸發判定。長條將尺度從 1 掃描至 2，倒數值以 0.05 的間距取樣並在線性插值下顯示；輸出長條呈現精確的數學不變量。這是人工建構的反例，不是實測 DEN 最佳化軌跡。

## 共享權重可能傳遞任務干擾

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/den-shared-update-still.svg" data-motion-src="../../../../assets/concept-animations/den-shared-update-motion.svg" data-still-src="../../../../assets/concept-animations/den-shared-update-still.svg" width="640" height="360" alt="共享權重及兩個任務輸出皆從 1 增至 2。舊任務目標三角形維持在 1，新任務目標維持在 2；新任務誤差下降而舊任務誤差增加。" />
</div></div>

[GitHub 與減少動態效果的靜態預覽](../../../../assets/concept-animations/den-shared-update-still.svg). 在 MkDocs 網站使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；人工示意，非模型實測結果。

選擇性重新訓練限制更新的參數範圍，但不一定能隔離共享這些參數的任務函數。[^den] 此刻意簡化的算例將兩個任務輸出頭固定為恆等映射，輸入為 1，兩個輸出皆等於共享權重 $w$。舊任務目標為 1，新任務目標為 2。使用平方誤差的一半作為損失，將 $w$ 從 1 更新至 2，會讓新任務損失從 0.5 降至 0，而舊任務損失從 0 增至 0.5。三角形標示固定目標，虛線標示初始值。動畫在兩端點之間掃描參數，並非實測訓練。容量擴張或複製單元可讓任務具有不同函數；此反例不表示 DEN 必然遺忘，也不表示只要擴張就能保證保留舊知識。

## 結果與限制

原始研究在序列分類資料集上評估前饋及卷積網路，並與固定成長及其他持續學習基準比較，分析選擇性重新訓練、自適應擴張與時間戳記推論。[^den] 結果取決於特定架構、任務順序與評估設定。網路容量仍可能成長，擴張與複製門檻控制重用與隔離之間的取捨。傳入權重漂移是代理指標，不直接衡量舊任務預測變化。此方法假設可識別任務階段。可對照凍結舊欄的 [Progressive Neural Networks](progressive-networks.md)，以及透過剪枝釋出共享網路容量的 [PackNet](packnet.md)。

## References

- Yoon, J., Yang, E., Lee, J. & Hwang, S. J. (2018). *Lifelong Learning with Dynamically Expandable Networks*. ICLR. https://arxiv.org/abs/1708.01547 — 定義序列學習中的選擇性重新訓練、損失門控擴張、單元複製與時間戳記推論。
- Rusu, A. A. et al. (2016). *Progressive Neural Networks*. https://arxiv.org/abs/1606.04671 — 提出以凍結舊欄及側向特徵遷移處理序列增強式學習任務。
- Mallya, A. & Lazebnik, S. (2018). *PackNet: Adding Multiple Tasks to a Single Network by Iterative Pruning*. CVPR. https://arxiv.org/abs/1711.05769 — 透過反覆幅度剪枝及重新訓練，釋出共享網路容量供後續任務使用。
- Parisi, G. I. et al. (2019). *Continual Lifelong Learning with Neural Networks: A Review*. Neural Networks. https://arxiv.org/abs/1802.07569 — 綜述結構可塑性、重播及遷移學習等終身學習機制。
- De Lange, M. et al. (2021). *A continual learning survey: Defying forgetting in classification tasks*. IEEE TPAMI. https://arxiv.org/abs/1909.08383 — 比較任務增量分類方法及其穩定性與可塑性的取捨。

[^den]: Yoon, J. et al. (2018). *Lifelong Learning with Dynamically Expandable Networks*. https://arxiv.org/abs/1708.01547 — 第 3 節及演算法 1–4 說明選擇性重新訓練、擴張、複製與時間戳記。
