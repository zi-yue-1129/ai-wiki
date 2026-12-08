# 持續學習

## 概念

從**一連串任務或非平穩的資料流**中學習，同時保留過去學到的東西。也稱終身學習或增量學習。標準神經網路會出現**災難性遺忘**（McCloskey & Cohen, 1989）：訓練任務 B 會覆寫解決任務 A 的權重。

## 穩定性—可塑性兩難

學習者必須夠**可塑**才能學新知識，又要夠**穩定**才不會失去舊知識。大腦處理得非常好；人工網路預設則不行。

## 情境

| 情境 | 測試時模型必須…… |
|---|---|
| 任務增量 | 在給定任務身份下解決每個任務 |
| 領域增量 | 在輸入分布改變下解決同一任務 |
| 類別增量 | 不知道任務身份，區分目前為止看過的所有類別（最難） |

（van de Ven, Tuytelaars & Tolias, 2022）

### 任務身分改變候選類別

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可左右捲動的教學動畫">
  <img data-source-asset-urls src="../../../assets/concept-animations/continual-task-mask-still.svg" data-motion-src="../../../assets/concept-animations/continual-task-mask-motion.svg" data-still-src="../../../assets/concept-animations/continual-task-mask-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="固定 logits 為 A=2、B=3、C=4、D=1。已知任務包含 A 與 B 時預測 B；四個類別共同競爭時預測 C，但真實類別為 B。">
</div>

假設兩個任務的類別互不重疊，分別為 {A, B} 與 {C, D}。真實類別為 B 的查詢樣本，其四個 logits 固定為 (2, 3, 4, 1)。已知第一個任務身分時，任務增量評估可將 argmax 限制於 A 與 B，因此預測 B。類別增量評估不能利用真實任務身分選出該子集，四個已見類別共同競爭，因此預測 C。灰色且標有 × 的長條代表排除候選，而不是將 logit 設為零。觀察其他候選類別揭露後，預測如何改變。這是固定分數的示意，不表示分別訓練的任務增量與類別增量模型必定有相同分數。領域增量學習則是在輸入分布改變下維持相同的預測問題。[^continual-scenarios]

*原創教學動畫，CC BY-SA 4.0。網站可使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。數值為人工算例，不是模型實測結果。[GitHub 靜態預覽](../../../assets/concept-animations/continual-task-mask-still.svg)。*

### 每個訓練階段後重新評估早期任務

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可左右捲動的教學動畫">
  <img data-source-asset-urls src="../../../assets/concept-animations/continual-accuracy-matrix-still.svg" data-motion-src="../../../assets/concept-animations/continual-accuracy-matrix-motion.svg" data-still-src="../../../assets/concept-animations/continual-accuracy-matrix-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="準確率矩陣：學完 A 為 90%；學完 B 為 80%、85%；學完 C 為 70%、90%、80%。最終平均 80%，反向遷移為負 7.5 個百分點。">
</div>

令 $R_{i,j}$ 為學完任務 $i$ 後，在任務 $j$ 測試集上的準確率。依 Lopez-Paz 與 Ranzato 定義的平均準確率與反向遷移：[^continual-gem]

$$
\mathrm{ACC}=\frac{1}{T}\sum_{j=1}^{T}R_{T,j},\qquad
\mathrm{BWT}=\frac{1}{T-1}\sum_{j=1}^{T-1}(R_{T,j}-R_{j,j}),\quad T>1.
$$

動畫逐步揭露評估檢查點。學完 A 後準確率為 90%；學完 B 後 A、B 分別為 80%、85%；學完 C 後 A、B、C 為 70%、90%、80%。最終任務等權平均為 80%。相對於各任務剛學完時的對角線數值，A 下降 20 個百分點、B 上升 5 個百分點，因此 BWT 為負 7.5 個百分點。某任務的正向反向遷移可能抵銷另一任務的遺忘。BWT 比較的是剛學完時的準確率，而非歷史最佳準確率。破折號表示尚未量測的未來任務，不是零準確率；此部分矩陣無法估計前向遷移。各檢查點應採用相同的評估協定與保留測試集。

*原創教學動畫，CC BY-SA 4.0。網站可使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。數值為人工算例，不是模型實測結果。[GitHub 靜態預覽](../../../assets/concept-animations/continual-accuracy-matrix-still.svg)。*

另見[評估與情境](evaluation-and-scenarios/index.md)，了解使用不同參考檢查點的前向遷移與歷史峰值遺忘。

## 方法家族

| 家族 | 想法 | 例子 |
|---|---|---|
| 正規化 | 懲罰對舊任務重要的權重改變 | EWC（Kirkpatrick et al., 2017）、[突觸智慧（SI）](regularisation-based/synaptic-intelligence.md)、MAS |
| 重播（複習） | 把儲存或生成的舊樣本混入新資料 | 經驗重播、iCaRL、生成式重播、[DER](replay-and-memory/der.md) |
| 參數隔離／架構式 | 不同任務用不同參數 | [Progressive networks](architecture-based/progressive-networks.md)、[PackNet](architecture-based/packnet.md)、[DEN](architecture-based/dynamically-expandable-networks.md)、每任務一個 adapter/LoRA |
| 知識蒸餾 | 讓新模型輸出接近舊模型 | [LwF（無遺忘學習）](regularisation-based/lwf.md) |
| 預訓練模型＋提示 | 凍結強大的骨幹，只學小提示或輸出頭 | L2P、CODA-Prompt |

**彈性權重鞏固（EWC）**加入以 Fisher 資訊 \(F_i\) 加權的二次懲罰：

\[
L(\theta) = L_B(\theta) + \sum_i \frac{\lambda}{2} F_i\,(\theta_i - \theta^*_{A,i})^2
\]

——明確受到大腦突觸鞏固的啟發。

### 梯度約束與梯度混合

在[重播與記憶](replay-and-memory/index.md)中，舊樣本可以用來限制更新方向，也可以直接納入訓練目標。

#### GEM：投影衝突梯度

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可左右捲動的教學動畫">
  <img data-source-asset-urls src="../../../assets/concept-animations/continual-gem-projection-still.svg" data-motion-src="../../../assets/concept-animations/continual-gem-projection-motion.svg" data-still-src="../../../assets/concept-animations/continual-gem-projection-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="舊任務記憶梯度為 (1, 0)，目前梯度 (-2, 1) 水平投影至可行右半平面的最近點 (0, 1)，與舊梯度的內積從負 2 變成 0。">
</div>

令 $g$ 為當前損失梯度，$m$ 為相同參數位置的舊任務記憶損失梯度。若以 $\theta'=\theta-\eta v$ 更新參數，記憶損失的一階變化為 $-\eta m^\top v$。理想化的單一約束 GEM 投影會找出距離 $g$ 最近且滿足 $m^\top v\geq 0$ 的向量。[^continual-gem]

$$
\tilde g=g-\frac{\min(0,m^\top g)}{\|m\|^2}m,\quad m\ne 0.
$$

本算例中 $g=(-2,1)$、$m=(1,0)$，因此原內積為負 2，最近的可行向量為 $(0,1)$。移動端點表示幾何投影，並非最佳化器的連續更新；最終內積為零。若有多個舊任務，GEM 同時限制每個記憶梯度，而非僅對其平均值投影一次。此條件只描述記憶樣本的一階變化，不能保證有限步長或保留測試集的準確率不會變差。

*原創教學動畫，CC BY-SA 4.0。網站可使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。數值為人工算例，不是模型實測結果。[GitHub 靜態預覽](../../../assets/concept-animations/continual-gem-projection-still.svg)。*

#### 經驗重播：改變梯度混合權重

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可左右捲動的教學動畫">
  <img data-source-asset-urls src="../../../assets/concept-animations/continual-replay-mixture-still.svg" data-motion-src="../../../assets/concept-animations/continual-replay-mixture-motion.svg" data-still-src="../../../assets/concept-animations/continual-replay-mixture-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="記憶損失權重從零增加至一，上方長條顯示混合權重，曲線上的標記由梯度負 2 移至正 1，並在三分之二處穿越零。">
</div>

經驗重播可以共同使用目前樣本與記憶樣本訓練。[^continual-tiny-replay] 為單獨觀察損失加權的影響，固定模型參數，令 $r$ 為記憶平均損失的係數：

$$
L_r=(1-r)L_{\mathrm{new}}+rL_{\mathrm{mem}},\qquad
g_r=(1-r)g_{\mathrm{new}}+rg_{\mathrm{mem}}.
$$

人工純量算例設定 $g_{\mathrm{new}}=-2$、$g_{\mathrm{mem}}=1$，因此 $g_r=-2+3r$。標記掃描從 0 到 1 的 $r$；上方長條顯示兩個損失係數，而非實際樣本數。混合梯度在 $r=2/3$ 時穿越零。此算例中，執行下降更新時，舊損失的一階變化符號與 $g_r$ 相反；在零點兩個梯度互相抵銷。這不是訓練軌跡，也不代表最佳重播比例。實際小批次具有抽樣雜訊，有效權重也取決於損失聚合與縮放。不同於 GEM，固定混合權重並未對每個舊任務分別施加內積非負的約束。

*原創教學動畫，CC BY-SA 4.0。網站可使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。數值為人工算例，不是模型實測結果。[GitHub 靜態預覽](../../../assets/concept-animations/continual-replay-mixture-still.svg)。*

#### A-GEM：單一合併約束與逐任務約束

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可左右捲動的教學動畫">
  <img data-source-asset-urls src="../../../assets/concept-animations/continual-agem-constraints-still.svg" data-motion-src="../../../assets/concept-animations/continual-agem-constraints-motion.svg" data-still-src="../../../assets/concept-animations/continual-agem-constraints-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="兩個梯度空間使用相同目前向量 (1, -2)。GEM 投影至 (1, 0)，滿足兩項約束；A-GEM 投影至 (1.5, -1.5)，滿足合併約束但違反第二項約束。">
</div>

A-GEM 將 GEM 的逐任務梯度約束替換為單一參考梯度，該梯度由合併記憶中隨機抽取的小批次計算。[^continual-agem] 固定參數位置，設定兩個舊任務的記憶梯度 $m_1=(1,0)$、$m_2=(0,1)$，當前梯度 $g=(1,-2)$。左圖陰影為 $v_1\geq 0,\ v_2\geq 0$，距離 $g$ 最近的點是 $(1,0)$。右圖刻意設定參考批次中兩任務的貢獻相同，因此 $m=(m_1+m_2)/2=(0.5,0.5)$，合併可行區域為 $v_1+v_2\geq 0$。套用上面的單一約束投影得到 $(1.5,-1.5)$，其合併內積為零，但 $m_2^\top v=-1.5$。執行下降更新時，第二個記憶損失的一階變化為 $+1.5\eta$，即使合併損失的一階變化為零。移動端點表示幾何投影，而非參數更新軌跡。實際 A-GEM 批次不一定對各任務等權；兩種約束都不保證有限步長後的損失或保留測試集準確率。

*原創教學動畫，CC BY-SA 4.0。網站可使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。數值為人工算例，不是模型實測結果。[GitHub 靜態預覽](../../../assets/concept-animations/continual-agem-constraints-still.svg)。*

#### 蓄水池抽樣：資料流中的固定容量記憶

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可左右捲動的教學動畫">
  <img data-source-asset-urls src="../../../assets/concept-animations/continual-reservoir-sampling-still.svg" data-motion-src="../../../assets/concept-animations/continual-reservoir-sampling-motion.svg" data-still-src="../../../assets/concept-animations/continual-reservoir-sampling-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="容量為三的緩衝區先存入樣本 1、2、3。樣本 4、5、6 的抽籤結果分別為 2、5、1，因此替換第二槽、略過、替換第一槽。完成第 t 次到達後，每個已處理樣本的納入機率為 3/t。">
</div>

蓄水池抽樣（reservoir sampling）不必預知資料流最終長度，即可維持均勻抽取的子集。[^continual-reservoir] 容量為 $K$ 時，先儲存前 $K$ 個到達樣本。第 $t>K$ 個樣本到達時，從 $1,\ldots,t$ 均勻抽取整數 $j$；若 $j\leq K$，便將第 $j$ 槽替換成樣本 $t$，否則略過該到達樣本。人工算例中 $K=3$：樣本 4 抽到 2，替換樣本 2；樣本 5 抽到 5，故略過；樣本 6 抽到 1，替換樣本 1。動畫先揭露抽籤與舊槽內容，再執行替換。左側較小的數字是槽索引，較大的數字是到達樣本編號。

完成每個 $t\geq K$ 的步驟後，各已處理樣本的邊際納入機率均為 $K/t$。新樣本以 $K/t$ 的機率納入；已於 $t-1$ 時刻納入的舊樣本在下次抽籤後保留的條件機率為 $1-1/t$，故 $(K/(t-1))(1-1/t)=K/t$。這是跨隨機抽籤結果的機率分布，不是固定動畫路徑的實測頻率；樣本等機率也不保證類別或任務均衡。

*原創教學動畫，CC BY-SA 4.0。網站可使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。數值為人工算例，不是模型實測結果。[GitHub 靜態預覽](../../../assets/concept-animations/continual-reservoir-sampling-still.svg)。*

### iCaRL：固定容量範例與知識蒸餾

#### 新類別到達時保留排序前綴

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學動畫">
  <img data-source-asset-urls src="../../../assets/concept-animations/icarl-exemplar-budget-still.svg" data-motion-src="../../../assets/concept-animations/icarl-exemplar-budget-motion.svg" data-still-src="../../../assets/concept-animations/icarl-exemplar-budget-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="容量 12，A 與 B 各存六個範例。依序刪除兩類的第六與第五個範例，再加入 C 類四個範例。總量由 12 降至 8 再回到 12。">
</div>

iCaRL 為每個已見類別維護依優先順序排列的範例影像串列，而非無序蓄水池。總預算 $K$、類別數 $t$ 時，保守的整數分配為每類 $m=\lfloor K/t\rfloor$。Herding 依累積前綴挑選下一個範例，使其特徵平均逼近完整類別的平均特徵；預算縮減時，演算法 5 只保留前 $m$ 個範例，不必重新取得已捨棄的完整資料。[^continual-icarl]

動畫中 $K=12$，A、B 原先各有六張影像。C 到達後，依序刪除兩個舊類別的第 6、5 個範例，剩八張，再逐一加入四個 C 類範例。三個面板是同一記憶的不同時間狀態，並非同時存在的三個緩衝區。動畫將容量管理與表徵更新分開呈現；原始演算法 2 先更新表徵，再縮減舊串列及建立新串列。序號表示選擇順序，不是信心分數。若 $K$ 無法整除 $t$，向下取整可能留下未使用容量；此例假設每類至少有一個範例。保留前綴不保證特徵擷取器變動後的原型或準確率不變。

*原創教學動畫，CC BY-SA 4.0。網站可使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。數值為人工示例，非模型實測。[GitHub 可讀靜態圖](../../../assets/concept-animations/icarl-exemplar-budget-still.svg)。*

#### 舊類別蒸餾分數與新類別監督

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學動畫">
  <img data-source-asset-urls src="../../../assets/concept-animations/icarl-distillation-targets-still.svg" data-motion-src="../../../assets/concept-animations/icarl-distillation-targets-motion.svg" data-still-src="../../../assets/concept-animations/icarl-distillation-targets-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="C 類影像的 A、B、C 目前 sigmoid 機率為 0.4、0.6、0.3。舊類別固定目標為 0.8、0.2，新類別目標為 1，logit 梯度為負 0.4、正 0.4、負 0.7。">
</div>

iCaRL 表徵更新的舊類別目標為預先儲存的舊模型 sigmoid 分數，新類別則使用類別指示值（演算法 3）。[^continual-icarl] 以人工建構的 C 類影像為例，目前機率 $p=(0.4,0.6,0.3)$、目標 $q=(0.8,0.2,1)$。對獨立 logits $z_i$ 使用加總的二元交叉熵，

$$
L=-\sum_i[q_i\log p_i+(1-q_i)\log(1-p_i)],\qquad p_i=\sigma(z_i),\qquad \frac{\partial L}{\partial z_i}=p_i-q_i.
$$

動畫先揭露舊分數，再揭露新類別指示值，最後逐項呈現有號 logit 導數 $(-0.4,+0.4,-0.7)$。箭頭表示導數方向而非梯度下降方向（兩者相反），也不是共享網路權重的更新軌跡。舊分數於此更新期間固定，不會因影像標為 C 就強制歸零。這是獨立 sigmoid 監督，不是單一 softmax 機率分布。iCaRL 推論使用最近範例平均分類，而非必然使用訓練時的輸出頭。

*原創教學動畫，CC BY-SA 4.0。網站可使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。數值為人工示例，非模型實測。[GitHub 可讀靜態圖](../../../assets/concept-animations/icarl-distillation-targets-still.svg)。*

#### Herding：選出有代表性的排序前綴

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學動畫">
  <img data-source-asset-urls src="../../../assets/concept-animations/icarl-herding-prefix-still.svg" data-motion-src="../../../assets/concept-animations/icarl-herding-prefix-motion.svg" data-still-src="../../../assets/concept-animations/icarl-herding-prefix-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="五個單位特徵向量 A 至 E 的完整類別正規化平均方向為 11.845 度。每步比較候選平均誤差，依序選擇 C、B、D 並更新正規化前綴方向。">
</div>

iCaRL 演算法 4 以貪婪方式選擇下一個尚未納入的範例，最小化擴充後的前綴平均與完整類別平均的距離。原論文使用單位特徵向量，平均後也再正規化。[^continual-icarl] 對非零向量定義 $N(v)=v/\|v\|_2$，令 $\mu=N(\sum_{x\in X}\varphi(x))$、$S_{k-1}=\sum_{j<k}\varphi(p_j)$。本算例的正規化候選比較為

$$
p_k=\arg\min_{x\in X\setminus P_{k-1}}\|\mu-N(S_{k-1}+\varphi(x))\|_2.
$$

人工單位向量 A 至 E 的方向分別為 −60°、−20°、10°、50°、75°，完整類別平均方向約為 11.845°。動畫先顯示各候選誤差，再標出最小值，納入新範例並更新前綴平均方向。第一步選 C（誤差 0.032）；第二步選 B（0.293，小於 D 的 0.316）；第三步選 D（0.022）。最終排序前綴為 C、B、D。前綴誤差不一定單調下降，此例第二步反而增加。貪婪選擇不保證找到指定大小的全域最佳子集，也不保證編碼器更新後平均不變。圖中所有平均均經正規化，此例沒有零向量總和。

*原創教學動畫，CC BY-SA 4.0。網站可使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。數值為人工算例，非模型實測。[GitHub 靜態預覽](../../../assets/concept-animations/icarl-herding-prefix-still.svg)。*

#### 表徵更新後重新計算範例原型

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可水平捲動的教學動畫">
  <img data-source-asset-urls src="../../../assets/concept-animations/icarl-refresh-prototypes-still.svg" data-motion-src="../../../assets/concept-animations/icarl-refresh-prototypes-motion.svg" data-still-src="../../../assets/concept-animations/icarl-refresh-prototypes-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="兩個面板都將查詢由 20 度轉至 100 度。左圖沿用 0 與 90 度的舊原型而預測 B；右圖更新原型至 80 與 170 度而預測 A。底部顯示最終餘弦分數。">
</div>

iCaRL 儲存範例影像，而非僅儲存舊嵌入，因此可使用目前的特徵擷取器重新計算類別原型，進行最近範例平均分類（演算法 1 與第 2.2 節）。[^continual-icarl] 對單位正規化原型 $\mu_y$ 與查詢 $q$，最小化 $\|q-\mu_y\|_2$ 等價於最大化 $q^\top\mu_y$。

建立二維人工算例：舊 A、B 類平均分別指向 0°、90°，A 類查詢指向 20°。假設編碼器變更使全部特徵旋轉 80°，查詢因而指向 100°。若錯誤沿用快取的舊平均，A、B 的餘弦分數約為 −0.174、0.985，故預測 B。若在目前特徵空間重新計算平均（80°、170°），分數變成 0.940、0.342，故預測 A。右圖同步旋轉原型與查詢；左圖僅旋轉查詢。旋轉只是表徵變更的示意，不是訓練軌跡或準確率必然維持的保證。實際表徵變更可能改變類別內與類別間的幾何關係，而非等距變換。

*原創教學動畫，CC BY-SA 4.0。網站可使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。數值為人工算例，非模型實測。[GitHub 靜態預覽](../../../assets/concept-animations/icarl-refresh-prototypes-still.svg)。*

## LLM 的持續學習

- 在新領域或較新資料上持續預訓練，並混入一般資料重播以避免遺忘
- 知識編輯（ROME、MEMIT）針對性更新事實——大規模時很脆弱
- 以檢索與外部記憶「學習」而不改權重
- 微調可能侵蝕安全行為或一般能力——一種實務上的遺忘

## 大腦如何避免災難性遺忘

- **互補學習系統**（McClelland, McNaughton & O'Reilly, 1995）：海馬迴快速、稀疏地學習；新皮質緩慢地學習，並透過海馬迴記憶的**交錯重播**（尤其在睡眠中）被訓練。這正是經驗重播的理論起源
- **突觸鞏固**：學習時形成的樹突棘可維持數月；被選擇性穩定的突觸就像 EWC 保護的權重
- **稀疏、依情境的編碼**減少干擾（類似參數隔離）；神經調節物質控制何時允許可塑性
- **後設可塑性**：突觸會依歷史改變自身的可塑程度（Benna & Fusi 的級聯模型）

見 [記憶與學習的神經機制](../../../brain-mind/memory-learning/index.md)。

## 延伸閱讀

- Parisi et al. (2019)，《Continual lifelong learning with neural networks: A review》。https://arxiv.org/abs/1802.07569
- Kudithipudi et al. (2022)，《Biological underpinnings for lifelong learning machines》，*Nature Machine Intelligence*。https://www.nature.com/articles/s42256-022-00452-0
- Wang et al. (2024)，《A Comprehensive Survey of Continual Learning》，*IEEE TPAMI*。https://arxiv.org/abs/2302.00487
- [Avalanche](https://avalanche.continualai.org/) 函式庫（ContinualAI）

## 參考文獻

- Lopez-Paz, D. & Ranzato, M. (2017). Gradient Episodic Memory for Continual Learning. NeurIPS. https://proceedings.neurips.cc/paper/2017/hash/f87522788a2be2d171666752f97ddebb-Abstract.html — 定義準確率矩陣以及前向與反向遷移指標。
- van de Ven, G. M., Tuytelaars, T. & Tolias, A. S. (2022). Three types of incremental learning. Nature Machine Intelligence. https://www.nature.com/articles/s42256-022-00568-3 — 定義任務、領域與類別增量評估情境。

- Chaudhry, A. et al. (2019). On Tiny Episodic Memories in Continual Learning. https://arxiv.org/abs/1902.10486 — 研究小型記憶緩衝區下共同訓練目前樣本與舊樣本的經驗重播方法。

- Chaudhry, A. et al. (2019). Efficient Lifelong Learning with A-GEM. ICLR. https://arxiv.org/abs/1812.00420 — 以抽樣合併記憶的梯度約束取代逐任務約束。
- Vitter, J. S. (1985). Random Sampling with a Reservoir. ACM Transactions on Mathematical Software 11(1), 37–57. https://ittc.ku.edu/~jsv/Papers/Vit85.Reservoir.pdf — 討論未知長度資料流的均勻抽樣與 Algorithm R。

[^continual-gem]: Lopez-Paz 與 Ranzato（2017），[Gradient Episodic Memory for Continual Learning](https://proceedings.neurips.cc/paper/2017/hash/f87522788a2be2d171666752f97ddebb-Abstract.html) — 定義各任務訓練檢查點的平均準確率與反向遷移。
[^continual-scenarios]: van de Ven 等人（2022），[Three types of incremental learning](https://www.nature.com/articles/s42256-022-00568-3) — 區分任務身分資訊與類別預測條件。
[^continual-tiny-replay]: Chaudhry 等人（2019），[On Tiny Episodic Memories in Continual Learning](https://arxiv.org/abs/1902.10486) — 研究目前樣本與記憶樣本的共同訓練。
[^continual-agem]: Chaudhry 等人（2019），[Efficient Lifelong Learning with A-GEM](https://arxiv.org/abs/1812.00420) — 以抽樣參考梯度替代逐任務約束。
[^continual-reservoir]: Vitter（1985），[Random Sampling with a Reservoir](https://ittc.ku.edu/~jsv/Papers/Vit85.Reservoir.pdf) — 說明固定容量記憶中的均勻資料流抽樣。

[^continual-icarl]: Rebuffi 等人（2017），[iCaRL: Incremental Classifier and Representation Learning](https://openaccess.thecvf.com/content_cvpr_2017/html/Rebuffi_iCaRL_Incremental_Classifier_CVPR_2017_paper.html) — 說明範例排序、容量縮減與舊類別蒸餾目標。
