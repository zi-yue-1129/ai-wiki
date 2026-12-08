# 評估與情境

持續學習的結果高度依賴評估設定。同一方法可能在某個情境表現良好，卻在另一情境失效，因此應清楚說明情境與指標。本章介紹主要情境、衡量遺忘與新任務學習困難的指標，以及常見基準測試實務。

## 概覽

常見三種情境：任務增量學習在測試時已知任務身分；領域增量學習改變輸入分布而不改變標籤集合；類別增量學習逐步引入新類別，模型必須在所有已見類別中進行辨識。

### 領域增量學習：固定標籤不代表決策規則不變

領域增量學習維持相同的預測空間，測試時不提供情境身分。[^domain-shift] 考慮一維的二元分類算例，分類器為 $\hat y=\mathbf{1}[x\ge h]$。領域 A 的特徵為 $(1,2,4,5)$，標籤為 $(0,0,1,1)$；領域 B 的特徵為 $(4,5,7,8)$，對應標籤相同。

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可左右捲動的教學動畫">
  <img data-source-asset-urls src="../../../../assets/concept-animations/continual-domain-shift-still.svg" data-motion-src="../../../../assets/concept-animations/continual-domain-shift-motion.svg" data-still-src="../../../../assets/concept-animations/continual-domain-shift-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="領域 B 的特徵平移三個單位，標籤不變。門檻 3 時 A、B 分別正確 4/4、2/4；門檻 6 時分別為 2/4、4/4。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站可使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。數值為人工算例，非模型實測。 [GitHub 靜態預覽](../../../../assets/concept-animations/continual-domain-shift-still.svg).*

B 的資料點移動僅示意人工建構的分布變化，不是實測軌跡。門檻為 3 時，A 的四個樣本全數正確，B 只有兩個正確；門檻改為 6 時結果反轉。特徵值 4 與 5 在兩個領域中對應相反標籤，因此只使用此純量的確定性分類器不可能在兩者皆完全正確；這不是條件標籤分布不變的純共變量偏移假設。模型可能利用其他情境線索，但直接提供真實領域身分會改變評估協定。應使用相同預測規則報告新舊領域準確率。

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

### 新任務學習困難使用聯合訓練基準

RWalk 在完成任務 $k$ 訓練後，將增量模型與使用截至 $k$ 的所有訓練資料聯合訓練的基準模型比較。兩者須使用任務 $k$ 的同一保留測試集及相同預測協定。[^intransigence]

$$
I_k=a_k^*-R_{k,k}.
$$

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可左右捲動的教學動畫">
  <img data-source-asset-urls src="../../../../assets/concept-animations/continual-intransigence-still.svg" data-motion-src="../../../../assets/concept-animations/continual-intransigence-motion.svg" data-still-src="../../../../assets/concept-animations/continual-intransigence-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="任務 B 的聯合訓練基準與增量準確率為 80% 和 60%，差距正 20 個百分點；任務 C 為 75% 和 80%，差距負 5 個百分點。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站可使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。數值為人工算例，非模型實測。 [GitHub 靜態預覽](../../../../assets/concept-animations/continual-intransigence-still.svg).*

任務 B 的差距為正 20 個百分點；任務 C 則為負 5 個百分點。動畫依序呈現兩組分數與帶符號差值。新任務學習困難指標愈低，代表相對於所選基準的落差愈小。基準並非理論上限，差值本身也無法判定成因。不同於遺忘，此指標比較兩個模型在目前任務的表現，而不是同一模型跨時間的表現；也不同於 GEM 前向遷移，它在目前任務訓練後量測。聯合訓練可能昂貴或不可行，應明確交代採用的近似基準，且不得以測試標籤訓練。

### 任務等權平均與樣本合併準確率

GEM 的最終平均準確率賦予每個任務相同權重。[^fwt] 若任務 $j$ 有 $n_j$ 個保留測試樣本，最終檢查點正確預測 $c_j$ 個，則任務平均與樣本合併準確率分別為

$$
A_{\mathrm{task}}=\frac1T\sum_j\frac{c_j}{n_j},\qquad
A_{\mathrm{pool}}=\frac{\sum_j c_j}{\sum_j n_j}.
$$

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可左右捲動的教學動畫">
  <img data-source-asset-urls src="../../../../assets/concept-animations/continual-task-pooling-still.svg" data-motion-src="../../../../assets/concept-animations/continual-task-pooling-motion.svg" data-still-src="../../../../assets/concept-animations/continual-task-pooling-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="兩個模型在含 20 與 80 個樣本的任務上評估。A 正確 18 與 40 個，B 正確 10 與 64 個。任務等權平均 A 為 70%、B 為 65%；合併準確率 A 為 58%、B 為 74%。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站可使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。數值為人工算例，非模型實測。 [GitHub 靜態預覽](../../../../assets/concept-animations/continual-task-pooling-still.svg).*

兩任務分別含 20 與 80 個樣本，模型 A 準確率為 90% 與 50%，模型 B 為 50% 與 80%。任務等權平均下 A 勝過 B（70% 相對於 65%），合併正確預測數後則 B 勝過 A（74% 相對於 58%）。彩色長條各段代表任務對加權總和的貢獻，而非直接表示樣本數；淺色剩餘部分為加權錯誤比例。動畫先以 0.5、0.5 為權重累加，再以 0.2、0.8 累加。模型預測完全不變，僅改變聚合方式。各任務樣本數相等時兩指標一致，沒有普遍適用的最佳加權方式。應明確報告評估單位，並使用互不重疊的測試分割（若有重複樣本則明定計數方式）。

### 線上前序評估：先預測再更新

對預測後立即取得監督回饋的資料流，前序評估（Prequential Evaluation）使用尚未以當前樣本更新的模型狀態，計算每筆新樣本的預測表現。[^prequential-order] 令 $\theta_{t-1}$ 為處理樣本 $t$ 之前的模型狀態，累積準確率為

$$
A_n=\frac1n\sum_{t=1}^n\mathbf{1}[f_{\theta_{t-1}}(x_t)=y_t].
$$

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可左右捲動的教學動畫">
  <img data-source-asset-urls src="../../../../assets/concept-animations/continual-prequential-order-still.svg" data-motion-src="../../../../assets/concept-animations/continual-prequential-order-motion.svg" data-still-src="../../../../assets/concept-animations/continual-prequential-order-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="四個未見識別碼在更新前皆預測 0，依序揭露真實標籤 1、0、1、0 並記憶。前序準確率為 2/4，更新後在相同樣本評估則為 4/4。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站可使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。數值為人工算例，非模型實測。 [GitHub 靜態預覽](../../../../assets/concept-animations/continual-prequential-order-still.svg).*

簡化的查表學習器對未見識別碼預測 0，計分後記憶各標籤。四個不同識別碼的真實標籤依序為 1、0、1、0，更新前皆預測 0。動畫先呈現預測，再揭露標籤及正誤，最後顯示更新後預測。有效的前序準確率為 2/4；將標籤儲存後以相同樣本評估得到 4/4，這是訓練樣本內的分數，而非對未見資料的預測品質證據。這是人工反例，不是基準測試結果。若標籤延遲到達，應保留原始預測直到取得回饋。累積分數描述整個資料流，滑動視窗或衰減權重估計則反映不同時間範圍的近期表現。

### 延遲標籤：保留樣本到達時的預測

驗證回饋存在延遲時，某筆樣本的真實標籤可能在其他模型更新之後才抵達。若評估的是樣本到達當下的一次性預測，應保留樣本識別碼與原始預測，待標籤抵達後才計分。若允許持續修正預測並重新評估，則屬於不同的協定，應說明允許的預測時點與延遲。[^delayed-feedback]

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可左右捲動的教學動畫">
  <img data-source-asset-urls src="../../../../assets/concept-animations/continual-delayed-feedback-still.svg" data-motion-src="../../../../assets/concept-animations/continual-delayed-feedback-motion.svg" data-still-src="../../../../assets/concept-animations/continual-delayed-feedback-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="時間 1 預測 A 為 0，標籤尚未到達。時間 2 的 B 標籤為 1，更新固定輸出模型為 1。時間 3 的 A 標籤為 1，原始預測 0 錯誤，即使目前模型會預測 1。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站可使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。數值為人工算例，非模型實測。 [GitHub 靜態預覽](../../../../assets/concept-animations/continual-delayed-feedback-still.svg).*

人工查表式算例使用一個固定輸出預測器，輸出最近一次觀測的標籤，初始為 0。時間 1 的 A 到達，預測為 0；時間 2 的 B 到達，先預測 0，取得標籤 1 並計分後更新模型為 1；時間 3 才取得 A 的標籤 1。保存的 A 預測仍是 0，因此判定錯誤；重新執行目前模型則會得到 1。移動的藍色標記表示保存的預測紀錄，不是隨模型更新的輸出。先對 A 計分再用 A 更新模型，不應用後續預測覆蓋原紀錄。實務資料流應明定缺少或無法配對標籤的處理方式，並報告實際評估的子集。

### 累積準確率與近期滑動視窗準確率

令 $z_t\in\{0,1\}$ 表示第 $t$ 步原始更新前預測的正誤，此處假設立即取得回饋。累積與滑動視窗估計分別為

$$
A_t=\frac{\sum_{i=1}^{t}z_i}{t},\qquad
W_t=\frac{\sum_{i=\max(1,t-w+1)}^t z_i}{\min(w,t)}.
$$

滑動視窗著重近期觀測；衰減因子則對較早的分數給予逐漸降低的權重。[^prequential-order]

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可左右捲動的教學動畫">
  <img data-source-asset-urls src="../../../../assets/concept-animations/continual-window-accuracy-still.svg" data-motion-src="../../../../assets/concept-animations/continual-window-accuracy-motion.svg" data-still-src="../../../../assets/concept-animations/continual-window-accuracy-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="八次更新前預測正誤為 1、1、1、1、0、0、0、0。長度三的視窗沿已觀測分數移動，累積準確率則使用所有已觀測分數。第八步的分數分別為 50% 與 0%。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站可使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。數值為人工算例，非模型實測。 [GitHub 靜態預覽](../../../../assets/concept-animations/continual-window-accuracy-still.svg).*

八次人工預測正誤為 $(1,1,1,1,0,0,0,0)$。虛線框保留最新三筆觀測（第三步前使用所有可用觀測）。第 5、6、7、8 步的累積分數依序為 $4/5,4/6,4/7,4/8$，近期分數則為 $2/3,1/3,0/3,0/3$。圖形僅在分數抵達時改變；水平線保留前一次估計，而非插值量測。短視窗反應較快，但可能有較大波動；累積分數保有較長歷史。效能下降本身不足以證明概念漂移。應報告視窗長度、初期不足一窗的處理方式；若標籤延遲，亦應說明以預測時間或回饋時間排序。

### 衰減因子保留逐漸降低權重的歷史資訊

正規化的衰減因子估計器賦予較早的正誤觀測幾何遞減的權重，這是前序誤差衰減估計器對應的準確率形式。[^prequential-order] 當 $0<\lambda\le 1$ 時，初始化 $S_0=Z_0=0$，再更新

$$
S_t=\lambda S_{t-1}+z_t,\quad Z_t=\lambda Z_{t-1}+1,\quad
A_t^{(\lambda)}=\frac{S_t}{Z_t}
=\frac{\sum_{i=1}^t \lambda^{t-i}z_i}{\sum_{i=1}^t \lambda^{t-i}}.
$$

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可左右捲動的教學動畫">
  <img data-source-asset-urls src="../../../../assets/concept-animations/continual-fading-accuracy-still.svg" data-motion-src="../../../../assets/concept-animations/continual-fading-accuracy-motion.svg" data-still-src="../../../../assets/concept-animations/continual-fading-accuracy-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="五次預測正誤為 1、1、1、0、0。每筆新觀測讓先前權重減半，並加入權重為 1 的新觀測。最終累積準確率為 60%，正規化衰減準確率為 7/31（22.6%）。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站可使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。數值為人工算例，非模型實測。 [GitHub 靜態預覽](../../../../assets/concept-animations/continual-fading-accuracy-still.svg).*

各觀測上方長條代表未正規化權重而非準確率；藍色與橘色分別表示正確（1）與錯誤（0）。在第 5 步且 $\lambda=0.5$ 時，權重為 $1/16,1/8,1/4,1/2,1$，故 $S_5=7/16$、$Z_5=31/16$。衰減估計為 $7/31$（約 22.6%），累積準確率則為 $3/5$（60%）。不同於滑動視窗，只要 $\lambda>0$，先前觀測的數學權重便不會恰為零。兩個純量累積值即可更新估計，且 $\lambda=1$ 時退化為累積平均。啟動初期必須以 $Z_t$ 正規化；若改用穩態分母，初期估計會有偏差。較小的衰減因子更重視近期回饋，但無法單獨判斷效能變化成因。此例時間索引為已計分觀測，而非實際經過時間。

### 標籤覆蓋率不足會改變評估分母

固定一批 $N>0$ 筆一次性預測，假設截至評估截止時間有 $m$ 筆不同預測已配對標籤，其中 $c$ 筆正確。當 $m>0$ 時，已觀測準確率為 $c/m$，標籤覆蓋率為 $m/N$。不對缺少的標籤作任何假設，整批預測的實際準確率必定落在

$$
\frac{c}{N}\le A_{\mathrm{all}}\le\frac{c+N-m}{N}.
$$

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可左右捲動的教學動畫">
  <img data-source-asset-urls src="../../../../assets/concept-animations/continual-label-coverage-still.svg" data-motion-src="../../../../assets/concept-animations/continual-label-coverage-motion.svg" data-still-src="../../../../assets/concept-animations/continual-label-coverage-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="固定六筆預測；依序取得 x1、x2、x5、x3 的標籤，正誤為 1、1、1、0。覆蓋率為 4/6，已觀測準確率為 3/4；整批準確率介於 3/6 至 5/6，人工算例真值為 3/6。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站可使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。數值為人工算例，非模型實測。 [GitHub 靜態預覽](../../../../assets/concept-animations/continual-label-coverage-still.svg).*

圖中的方塊在配對標籤到達後才顯示預測正誤，而非類別標籤本身。六筆預測中有四筆已取得標籤，三筆正確；此時已觀測子集準確率為 75%，但覆蓋率僅 66.7%。其餘兩筆待回饋的結果使整批準確率介於 50% 與 83.3%。本人工算例特別設定兩筆待回饋預測均為錯誤，因此隱藏的整批準確率為 50%；在截止當下無法觀測此真值，僅用來示範選擇性回饋的風險。此區間是確定性的識別界限，不是信賴區間，也不保證未來預測效能。報告覆蓋率與共同截止時間有助於比較；若回饋抵達與預測難度有關，已觀測子集未必具代表性。延遲驗證協定也須明確定義計分的是哪次預測。[^delayed-feedback]

### 依預測時間與依回饋時間的視窗可能不同

在延遲驗證下，預測產生的順序不一定等於計分順序，因此滑動視窗估計與延遲標籤協定必須明確指定排序規則。[^prequential-order][^delayed-feedback] 考慮四筆固定預測 A、B、C、D，最終正誤為 $(1,1,0,0)$，回饋依序為 B、D、A、C。

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可左右捲動的教學動畫">
  <img data-source-asset-urls src="../../../../assets/concept-animations/continual-feedback-window-order-still.svg" data-motion-src="../../../../assets/concept-animations/continual-feedback-window-order-motion.svg" data-still-src="../../../../assets/concept-animations/continual-feedback-window-order-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="預測順序為 A、B、C、D，回饋依 B、D、A、C 抵達。最後兩筆預測 C、D 均錯誤；最後兩次回饋 A、C 則有一筆正確。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站可使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。數值為人工算例，非模型實測。 [GitHub 靜態預覽](../../../../assets/concept-animations/continual-feedback-window-order-still.svg).*

在四筆標籤皆已抵達的截止點，依預測時間排序的最後兩筆為 C、D，準確率為 $0/2=0\%$；依回饋抵達順序的最後兩筆為 A、C，準確率為 $1/2=50\%$。兩種計算皆使用相同的原始預測，只有排序不同。移動標記代表回饋抵達及配對，外框選取各排序最後兩個位置。這是事件順序示意，不是實際經過時間的量測。在所有標籤抵達前，依預測時間的視窗可能含未計分項目，須指定覆蓋率、分母與遲到標籤是否回溯修正早期估計。依回饋時間的視窗則描述近期取得的證據，可能對應較早的預測。

### 模型比較應配對共同已計分樣本

當模型有缺失的預測、未配對的紀錄或不同的評估可用性時，各自報告的準確率可能描述不同子集。在固定截止點，令 $S_A$、$S_B$ 為相同評估協定下各模型有有效分數的樣本識別碼集合，$z_{M,i}$ 為正誤。共同子集 $S=S_A\cap S_B$ 上的配對準確率差為

$$
\Delta_{B-A}=\frac{1}{|S|}\sum_{i\in S}(z_{B,i}-z_{A,i}),\qquad |S|>0.
$$

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="可左右捲動的教學動畫">
  <img data-source-asset-urls src="../../../../assets/concept-animations/continual-paired-cohort-still.svg" data-motion-src="../../../../assets/concept-animations/continual-paired-cohort-motion.svg" data-still-src="../../../../assets/concept-animations/continual-paired-cohort-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="A 在 x1 至 x4 的正誤為 1、1、1、0；B 在 x3 至 x5 為 1、1、0。各自準確率為 75% 與 66.7%；共同樣本 x3、x4 上則為 50% 與 100%。">
</div>

*原創教學動畫，CC BY-SA 4.0。網站可使用播放／暫停（Tab 聚焦後按 Enter 或空白鍵）。數值為人工算例，非模型實測。 [GitHub 靜態預覽](../../../../assets/concept-animations/continual-paired-cohort-still.svg).*

虛線欄位表示至少一個模型缺少分數；格內破折號代表不可用，不代表錯誤。A 的自身分數為 $3/4=75\%$，B 為 $2/3\approx66.7\%$。在兩筆共同樣本上，A 為 $1/2$，B 為 $2/2$，配對差為 +50 個百分點。不改變任何預測即可使排名反轉。這是人工比較算例，不是顯著性檢定，也不是完整五筆樣本群的估計。須報告各自的原始覆蓋率與共同子集大小；若可用性具有選擇性，取交集的比較仍可能偏誤。若 $S$ 為空，配對分數未定義。若拒答本身是任務的一部分，應依事先宣告的協定計分，而非默默排除。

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

- Van de Ven、Tuytelaars 與 Tolias（2022）。Three types of incremental learning. https://www.nature.com/articles/s42256-022-00568-3 — 形式化增量學習的預測映射及情境身分假設。
- Gama、Sebastião 與 Rodrigues（2013）。On evaluating stream learning algorithms. https://link.springer.com/article/10.1007/s10994-012-5320-9 — 研究串流模型的前序評估及時間敏感的誤差估計。

- Grzenda、Gomes 與 Bifet（2020）。Delayed labelling evaluation for data streams. https://link.springer.com/article/10.1007/s10618-019-00654-y — 探討標籤回饋延遲與持續重新評估協定。

## 延伸閱讀

- Hsu et al. (2018). Re-evaluating continual learning scenarios: a categorization and case for strong baselines. https://arxiv.org/abs/1810.12488 — 分類持續學習情境並探討具競爭力的基準方法。

[^fwt]: Lopez-Paz 與 Ranzato（2017），[Gradient Episodic Memory for Continual Learning](https://arxiv.org/abs/1706.08840)，公式 2–4。 — 定義準確率矩陣與隨機初始化基準下的遷移指標。
[^peak]: Chaudhry 等人（2018），[Riemannian Walk for Incremental Learning](https://arxiv.org/abs/1801.10112)，公式 3。 — 定義歷史峰值遺忘並區分以對角線為基準的反向遷移。
[^intransigence]: Chaudhry 等人（2018），[Riemannian Walk for Incremental Learning](https://arxiv.org/abs/1801.10112)，公式 4。 — 定義相對於聯合訓練基準的新任務學習落差。

[^domain-shift]: Van de Ven、Tuytelaars 與 Tolias（2022），[Three types of incremental learning](https://www.nature.com/articles/s42256-022-00568-3)，表 1。 — 區分預測映射及評估時的情境身分資訊。
[^prequential-order]: Gama、Sebastião 與 Rodrigues（2013），[On evaluating stream learning algorithms](https://link.springer.com/article/10.1007/s10994-012-5320-9)。 — 探討串流的前序評估及誤差估計的遺忘機制。

[^delayed-feedback]: Grzenda、Gomes 與 Bifet（2020），[Delayed labelling evaluation for data streams](https://link.springer.com/article/10.1007/s10618-019-00654-y)。 — 定義延遲驗證的資料流評估協定。
