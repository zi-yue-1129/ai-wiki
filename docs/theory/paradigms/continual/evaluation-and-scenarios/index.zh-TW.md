# 評估與情境

持續學習的結果高度依賴評估設定。同一方法可能在某個情境表現良好，卻在另一情境失效，因此應清楚說明情境與指標。本章介紹主要情境、衡量遺忘與新任務學習困難的指標，以及常見基準測試實務。

## 概覽

常見三種情境：任務增量學習在測試時已知任務身分；領域增量學習改變輸入分布而不改變標籤集合；類別增量學習逐步引入新類別，模型必須在所有已見類別中進行辨識。

## 指標

- **遺忘（Forgetting）**：後續訓練導致先前任務的準確率下降。
- **新任務學習困難（Intransigence）**：先前任務的限制使模型難以學好新任務。
- **前向與反向遷移**：學習某任務如何影響未來與過去任務的表現。
- **平均準確率**：完成整個任務序列後的任務平均準確率，單一數值可能掩蓋上述取捨。

### 前向遷移需要在任務訓練前評估

令 $R_{i,j}$ 為學完任務 $i$ 後在任務 $j$ 測試集上的準確率，$b_j$ 為隨機初始化時的測試準確率。GEM 將對角線正上方的分數減去對應初始分數，再取平均，定義前向遷移（FWT）：[^fwt]

$$
\mathrm{FWT}=\frac{1}{T-1}\sum_{j=2}^{T}(R_{j-1,j}-b_j),\qquad T>1.
$$

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可左右捲動的教學動畫">
  <img data-source-asset-urls src="../../../../assets/concept-animations/continual-forward-transfer-still.svg" data-motion-src="../../../../assets/concept-animations/continual-forward-transfer-motion.svg" data-still-src="../../../../assets/concept-animations/continual-forward-transfer-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="任務 B 初始化時為 40%，學完 A 但尚未訓練 B 時為 55%；任務 C 初始化時為 50%，學完 B 但尚未訓練 C 時為 45%。前向遷移為正 5 個百分點。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站可使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。數值為人工算例，非模型實測。[GitHub 靜態預覽](../../../../assets/concept-animations/continual-forward-transfer-still.svg)。*

三任務人工算例中，評估者先記錄 B 與 C 的初始分數。學完 A 後、開始訓練 B 前評估 B（55% 相對於 40%）；學完 B 後、開始訓練 C 前評估 C（45% 相對於 50%）。差值為正 15 與負 5 個百分點，因此 FWT 為正 5 個百分點。長條依序揭露離散評估及差值，並不插值訓練準確率。A 沒有先前訓練任務，因此排除。平均為正不代表每個未來任務皆改善。此定義要求訓練前即可評估輸出空間（必要時提供任務描述）；不得用未來測試標籤進行訓練或調參。[上層頁面](../index.md)的下三角矩陣示例沒有未來任務分數，無法估計此指標。

### 歷史峰值遺忘不同於反向遷移

GEM 比較最終分數與剛學完任務時的分數；RWalk 則比較先前記錄的最佳分數。[^fwt][^peak] 對舊任務 $j<T$，BWT 的帶符號貢獻為 $R_{T,j}-R_{j,j}$，歷史峰值遺忘定義為

$$
f_j^T=\max_{1\le i<T} R_{i,j}-R_{T,j},\qquad F_T=\frac{1}{T-1}\sum_{j=1}^{T-1}f_j^T.
$$

最大值取自先前已量測的檢查點（此處任務 A 的圖中每個檢查點均可評估）。依 RWalk 慣例，不包含目前檢查點，也不截斷至零；若目前準確率超過所有先前分數，遺忘值可為負。

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可左右捲動的教學動畫">
  <img data-source-asset-urls src="../../../../assets/concept-animations/continual-peak-forgetting-still.svg" data-motion-src="../../../../assets/concept-animations/continual-peak-forgetting-motion.svg" data-still-src="../../../../assets/concept-animations/continual-peak-forgetting-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="學完 A、B、C、D 後，任務 A 準確率依序為 70%、90%、80%、75%。最終比剛學完 A 時高 5 個百分點，但比先前峰值低 15 個百分點。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站可使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。數值為人工算例，非模型實測。[GitHub 靜態預覽](../../../../assets/concept-animations/continual-peak-forgetting-still.svg)。*

任務 A 學完 A、B、C、D 後的分數依序為 70%、90%、80%、75%。它對 BWT 的貢獻為正 5 個百分點，卻比先前峰值下降 15 個百分點。這是單一任務的量，不是三個舊任務的平均。動畫連接已量測的檢查點方便閱讀，中間的準確率未知。應使用可比較的評估協定並說明檢查點頻率，較頻繁的評估可能發現更高的峰值。

## 實務議題

基準測試常使用排列或切分後的標準資料集，評估協定的微小差異可能改變方法排名。應報告情境、記憶容量與任務數，並與簡單的基準方法（如含重播緩衝區的微調）比較。

## 相關概念

這些指標延伸自[監督式學習評估](../../supervised/evaluation-and-validation/index.md)，用於任務序列。輸入分布變動的情境則與[領域適應](../../transfer/domain-adaptation/index.md)相關。

## 應用

部署前比較持續學習方法、選擇正式環境的記憶容量，以及為醫療影像或機器人等新領域設計基準測試。

## 開放問題

標準基準不一定反映實務資料流，實務上可能沒有任務標籤或明確任務邊界。衡量可塑性（持續學習新知識的能力）的指標相較遺忘指標仍有發展空間。

## 參考文獻

- Van de Ven & Tolias (2019). Three scenarios for continual learning. https://arxiv.org/abs/1904.07734 — 定義任務、領域與類別增量情境並比較方法。
- Kemker et al. (2018). Measuring catastrophic forgetting in neural networks. AAAI. https://arxiv.org/abs/1708.02072 — 提出跨架構與方法的系統化遺忘量測。
- Chaudhry et al. (2018). Riemannian walk for incremental learning: understanding forgetting and intransigence. ECCV. https://arxiv.org/abs/1801.10112 — 定義遺忘與新任務學習困難並研究兩者的取捨。
- Lopez-Paz & Ranzato (2017). Gradient episodic memory for continual learning. NeurIPS. https://arxiv.org/abs/1706.08840 — 定義任務序列的前向與反向遷移指標。
- De Lange et al. (2021). A continual learning survey: defying forgetting in classification tasks. IEEE TPAMI. https://arxiv.org/abs/1909.08383 — 綜述持續分類方法與共同評估協定。

## 延伸閱讀

- Hsu et al. (2018). Re-evaluating continual learning scenarios: a categorization and case for strong baselines. https://arxiv.org/abs/1810.12488 — 分類持續學習情境並探討具競爭力的基準方法。

[^fwt]: Lopez-Paz 與 Ranzato（2017），[Gradient Episodic Memory for Continual Learning](https://arxiv.org/abs/1706.08840)，公式 2–4。 — 定義準確率矩陣與隨機初始化基準下的遷移指標。
[^peak]: Chaudhry 等人（2018），[Riemannian Walk for Incremental Learning](https://arxiv.org/abs/1801.10112)，公式 3。 — 定義歷史峰值遺忘並區分以對角線為基準的反向遷移。
