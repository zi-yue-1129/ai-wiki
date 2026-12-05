---
status: draft
tags:
  - continual learning
  - parameter isolation
  - pruning
---

# PackNet（逐步剪枝的參數隔離）

PackNet 以固定大小的共享骨幹容納依序到達的多個任務：剪除幅度較小的權重、凍結保留參數，再以釋出的容量訓練後續任務。推論時需要相應的任務遮罩。[^packnet]

## 剪枝、凍結與重用

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/packnet-prune-reuse-still.svg" data-motion-src="../../../../assets/concept-animations/packnet-prune-reuse-motion.svg" data-still-src="../../../../assets/concept-animations/packnet-prune-reuse-still.svg" width="640" height="360" alt="八個權重槽位。任務 A 剪去四個較小的權重；任務 B 在釋出的槽位訓練四個新權重，再剪去其中兩個；任務 C 使用剩餘兩個槽位。先前保留的權重幅度不變。" />
</div></div>

[GitHub 與減少動態效果的靜態預覽](../../../../assets/concept-animations/packnet-prune-reuse-still.svg). 在 MkDocs 網站使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；人工示意數值，非模型實測結果。

第一個任務訓練完成後，依絕對值大小剪去一定比例的權重，並重新訓練保留的子網路以恢復準確率。重新訓練後凍結保留的權重。下一個任務保持先前的參數啟用但固定，訓練釋出的槽位，只剪除本任務可更新的權重，重新訓練後再凍結。[^packnet]

八槽位人工算例中，任務 A 移除四個權重，B 訓練四個空槽位後再移除其中兩個，C 使用剩餘兩個而不再剪枝。三列分別呈現四、六、八個啟用槽位的子網路。長條高度代表權重絕對值；平滑縮放用於解釋過程，不代表最佳化迭代、漸進剪枝或實測權重軌跡。圖中省略保留權重的重新訓練，僅在該任務剪枝及重新訓練完成後固定其幅度。容量有限，剪枝比例會影響後續任務的可用空間。

## 推論時還原任務專屬遮罩

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/packnet-inference-mask-still.svg" data-motion-src="../../../../assets/concept-animations/packnet-inference-mask-motion.svg" data-still-src="../../../../assets/concept-animations/packnet-inference-mask-still.svg" width="640" height="360" alt="四個保存權重分屬 A、A、B、C，數值為 2、負 1、3、4。任務選擇由 A 切換至 B、C，再回到 A；啟用遮罩及輸出總和在 1、4、8 之間切換。" />
</div></div>

[GitHub 與減少動態效果的靜態預覽](../../../../assets/concept-animations/packnet-inference-mask-still.svg). 在 MkDocs 網站使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；人工示意數值，非模型實測結果。

整數配置標籤 $a_i$ 記錄權重 $w_i$ 首次被保留的任務（零表示空槽位）；A、B、C 分別對應任務 1、2、3。某任務可使用先前任務及自己的權重，但不能啟用後續任務才配置的權重。對無偏移的人工線性單元，

$$
m_i^{(t)}=\mathbf 1[1\le a_i\le t],\qquad y_t=\sum_i m_i^{(t)}w_i x_i.
$$

若輸入均為一、權重為 (2, -1, 3, 4)，配置標籤為 (1, 1, 2, 3)。切換遮罩會改變啟用的貢獻值，而不會修改保存的權重：

$$
y_A=2-1=1,\qquad y_B=2-1+3=4,\qquad y_C=2-1+3+4=8.
$$

彩色移動標記代表啟用的通道；ON/OFF 遮罩與輸出在任務選擇時離散切換。三個任務在此共用人工純量輸出以便比較，並非真實分類輸出頭。若用最終全部啟用的遮罩評估 A，即使原本的權重未改動，仍會得到 8 而非 1。因此正確的任務路由與遮罩不可或缺。保留能力是相對於各任務完成剪枝與重新訓練後的模型，而且要求其他影響該任務的狀態（包括輸出頭、偏移及正規化統計量）維持相容。

## 跨任務的有限容量

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/packnet-capacity-budget-still.svg" data-motion-src="../../../../assets/concept-animations/packnet-capacity-budget-motion.svg" data-still-src="../../../../assets/concept-animations/packnet-capacity-budget-still.svg" width="640" height="360" alt="十六個槽位起初全部可用。每輪剪枝後，可用區段縮為八、四、二、一個槽位，游標沿各離散數值移動。" />
</div></div>

[GitHub 與減少動態效果的靜態預覽](../../../../assets/concept-animations/packnet-capacity-budget-still.svg). 在 MkDocs 網站使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；人工示意數值，非模型實測結果。

假設每輪從目前任務可更新的權重剪去比例 $p$，將剩餘權重重新訓練後永久保留。令 $F_t$ 為任務 $t$ 完成後的空槽位數量，忽略整數取整並假設人工單層網路使用固定剪枝比例，則

$$
F_t=pF_{t-1}=F_0p^t.
$$

若初始有十六個空槽位且 $p=1/2$，完成零至四個任務後的空槽位依序為 16、8、4、2、1。藍色區段代表累積配置量，而非目前任務新增的權重。長條與游標僅在精確離散數值之間插值，以呈現狀態轉換；並不會實際配置分數個槽位。原始方法逐層剪除可更新的權重，因此整數取整、個別層的容量瓶頸與任務相依的剪枝比例都可能改變容量分配。[^packnet] 此算例只計算容量，不預測任務準確率，也不意味著能容納任意多個任務：後續任務所需的可用容量可能大於剩餘容量。

## 零梯度與精確參數隔離的差異

<div role="region" tabindex="0" aria-label="可水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/packnet-optimizer-drift-still.svg" data-motion-src="../../../../assets/concept-animations/packnet-optimizer-drift-motion.svg" data-still-src="../../../../assets/concept-animations/packnet-optimizer-drift-still.svg" width="640" height="360" alt="兩條軌跡從權重一開始。精確凍結保持一；僅將資料梯度歸零而仍使用 SGD 耦合式權重衰減時，權重依序為 0.8、0.64、0.512。" />
</div></div>

[GitHub 與減少動態效果的靜態預覽](../../../../assets/concept-animations/packnet-optimizer-drift-still.svg). 在 MkDocs 網站使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。原創教學動畫，CC BY-SA 4.0；人工示意數值，非模型實測結果。

實作時必須保護先前配置的參數座標，而不只是遮蔽其資料損失梯度。例如最佳化器若仍對遮蔽座標施加耦合式權重衰減，該座標依然會改變。對不含動量的普通 SGD，學習率為 $\eta$、衰減係數為 $\lambda$ 時，零資料梯度得到[^packnet-sgd]

$$
w_{s+1}=w_s-\eta(0+\lambda w_s)=(1-\eta\lambda)w_s.
$$

人工算例設定 $w_0=1$、$\eta=0.2$ 與 $\lambda=1$。三步後橘色軌跡依序為 0.8、0.64、0.512，精確凍結則維持一。圖中的連線僅用於離散最佳化步驟間的視覺插值。這些超參數刻意放大漂移，不是建議訓練設定，也不是 PackNet 的實測數值。

動量或解耦式權重衰減也可能使零資料梯度不足以達成凍結。可使用將受保護座標排除於完整參數更新之外的更新規則，或於每步更新後還原該座標，並明確處理其最佳化器狀態。若最佳化器會跳過沒有梯度的參數，仍須注意：較大梯度張量內的一個零元素不等同於該張量沒有梯度。應測試受保護權重與相關任務專屬狀態的不變性。這是一般實作反例，並非聲稱原始 PackNet 實作有此錯誤。

## 結果與限制

Mallya 與 Lazebnik 報告在 ImageNet 預訓練的 VGG-16 骨幹中加入數個細粒度影像分類任務，表現接近各自獨立訓練的模型。[^packnet] 結果取決於架構、任務順序與可用容量。PackNet 假設可取得任務識別資訊，以選擇正確遮罩及輸出頭。固定共享參數容量可能耗盡，剪枝後重新訓練前的準確率可能下降。遮罩及任務專屬輸出頭需要額外儲存；非結構化稀疏在一般密集運算硬體上不必然加速推論。模型擴張方法請見[架構式持續學習概覽](index.md)。

## References

- Mallya, A. & Lazebnik, S. (2018). *PackNet: Adding Multiple Tasks to a Single Network by Iterative Pruning*. CVPR. https://arxiv.org/abs/1711.05769 — 定義權重幅度剪枝、凍結及任務專屬遮罩。
- Rusu, A. A. et al. (2016). *Progressive Neural Networks*. https://arxiv.org/abs/1606.04671 — 提供新增任務專屬網路欄的容量擴張對照。
- Yoon, J. et al. (2018). *Lifelong Learning with Dynamically Expandable Networks*. ICLR. https://arxiv.org/abs/1708.01547 — 研究選擇性重新訓練及自適應容量擴張。
- Parisi, G. I. et al. (2019). *Continual Lifelong Learning with Neural Networks: A Review*. Neural Networks. https://arxiv.org/abs/1802.07569 — 綜述持續學習與結構可塑性。
- De Lange, M. et al. (2021). *A continual learning survey: Defying forgetting in classification tasks*. IEEE TPAMI. https://arxiv.org/abs/1909.08383 — 比較任務增量學習與資源取捨。

- PyTorch. *SGD*. https://docs.pytorch.org/docs/stable/generated/torch.optim.SGD — 說明權重衰減、動量與零梯度的更新語意。

[^packnet]: Mallya, A. & Lazebnik, S. (2018). *PackNet: Adding Multiple Tasks to a Single Network by Iterative Pruning*. CVPR. https://arxiv.org/abs/1711.05769 — 第 3 節說明剪枝、重新訓練及推論遮罩流程。

[^packnet-sgd]: PyTorch. *SGD*. https://docs.pytorch.org/docs/stable/generated/torch.optim.SGD — 說明權重衰減、動量與零梯度的更新語意。
