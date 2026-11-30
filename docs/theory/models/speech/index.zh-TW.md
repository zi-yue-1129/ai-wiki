# 語音與音訊

## 任務

| 任務 | 說明 | 代表模型／工具 |
|---|---|---|
| 自動語音辨識 ASR | 語音 → 文字 | Whisper、wav2vec 2.0、Conformer、Paraformer |
| 語音合成 TTS | 文字 → 語音 | Tacotron、FastSpeech、VITS、神經編解碼器語言模型（VALL-E 類） |
| 語音轉換 / 聲音複製 | 改變說話者音色 | RVC、零樣本 TTS |
| 說話者辨識與分離 | 誰在說話、何時說 | pyannote |
| 語音增強 | 降噪、去迴響 | Demucs 等 |
| 音樂生成 | 文字或旋律 → 音樂 | MusicLM、MusicGen、Suno、Udio 等 |
| 音源分離 | 分離人聲、樂器 | Demucs |
| 聲音事件偵測 | 槍聲、玻璃破裂、鳥鳴 | PANNs、BirdNET |
| 語音對話模型 | 端到端即時語音對話 | GPT-4o 類全模態模型、Moshi |

## 技術要點

- **特徵**：梅爾頻譜、MFCC；或直接從波形學（wav2vec）
- **神經音訊編解碼器**：EnCodec、SoundStream 把音訊壓縮成離散 token，讓語言模型能「說話」與「作曲」
- **端到端語音 LLM**：不經過文字轉換，直接處理語音 token，保留語調與情緒，延遲更低
- **聲碼器**：WaveNet → HiFi-GAN → 編解碼器解碼

## 語音辨識中的影格對齊

連結式時間分類（Connectionist Temporal Classification，CTC）不需要逐一標註每個編碼器影格，就能計算轉錄序列的機率。路徑的符號集合包含標籤與特殊空白符號（∅）；折疊映射先合併連續重複的符號，再移除空白符號。[^ctc]

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/ctc-collapse-scan-still.svg" data-motion-src="../../../assets/concept-animations/ctc-collapse-scan-motion.svg" data-still-src="../../../assets/concept-animations/ctc-collapse-scan-still.svg" alt="依序掃描影格路徑 A、A、空白、A、B，僅第一、第四與第五個影格輸出標籤，得到 AAB。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/ctc-collapse-scan-still.svg)

移動的訊號代表輸出標籤送至轉錄序列。第二個影格重複 A，因此不輸出；第三個影格的空白隔開前後兩段 A。若先移除空白再合併重複標籤，會錯誤得到 AB。空白不是分詞符號，也不是實際輸出的字元。

### 為什麼貪婪解碼不一定得到最可能的轉錄序列

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/ctc-path-mass-still.svg" data-motion-src="../../../assets/concept-animations/ctc-path-mass-motion.svg" data-still-src="../../../assets/concept-animations/ctc-path-mass-still.svg" alt="四條雙影格路徑將機率質量匯入兩個折疊後的轉錄序列；貪婪選擇的雙空白路徑為 36%，三條對應 A 的路徑總和為 64%。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/ctc-path-mass-still.svg)

設定兩個影格各自對空白給予 0.6 的機率、對 A 給予 0.4 的機率。給定輸入，CTC 將路徑上的影格機率相乘，並加總所有折疊成相同轉錄序列的路徑機率。[^ctc] 四條路徑的機率分別為 0.36、0.24、0.24、0.16。逐影格貪婪解碼選擇雙空白，產生空轉錄序列；然而三條對應 A 的路徑機率相加為 0.64，高於空轉錄序列的 0.36。動畫在訊號抵達時累加精確的路徑機率；中途的累積值尚不是正規化的轉錄機率分布。實際 CTC 訓練採前向－後向動態規劃，而非列舉路徑；解碼則可採用前綴束搜尋（prefix beam search）。

兩圖皆為人工教學算例，**不是語音辨識模型實測值**。在 MkDocs 網站可使用既有播放／暫停控制；窄螢幕可聚焦圖示後水平捲動。GitHub 與減少動態效果的使用者可閱讀靜態回退圖。原創圖示，CC BY-SA 4.0。

### 前向遞迴：不列舉路徑即可加總相容對齊

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/ctc-forward-lattice-still.svg" data-motion-src="../../../assets/concept-animations/ctc-forward-lattice-motion.svg" data-still-src="../../../assets/concept-animations/ctc-forward-lattice-still.svg" alt="三欄前向格狀圖在前置空白、A、後置空白狀態間傳遞機率質量；最後兩個狀態的機率總和為 0.688。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/ctc-forward-lattice-still.svg)

以 A 為目標，將狀態序列擴充為（空白、A、空白）。每個影格的空白機率為 0.6、A 機率為 0.4，初始前向機率質量為（0.6、0.4、0）。此算例的轉移可停留於原狀態或前進一個狀態。採從零開始的狀態索引，每一個新機率質量為：[^ctc]

$
\alpha_t(s)=p_t(l'_s)\big(\alpha_{t-1}(s)+\alpha_{t-1}(s-1)\big).
$

超出索引範圍的狀態貢獻為零。例如第三個影格的 A 狀態接收 $(0.36+0.4)0.4=0.304$；後置空白接收 $(0.4+0.24)0.6=0.384$。前置空白代表尚未完成的對齊，因此不計入最後的目標機率：$P(A\mid x)=0.304+0.384=0.688$。移動圓點代表前驅狀態的貢獻，而非等權重路徑；訊號抵達後才更新數值。這些未剪枝的前綴機率質量不必加總為一，因為不相容的路徑已被排除。

### 重複標籤與跳躍轉移

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/ctc-repeat-skip-still.svg" data-motion-src="../../../assets/concept-animations/ctc-repeat-skip-motion.svg" data-still-src="../../../assets/concept-animations/ctc-repeat-skip-still.svg" alt="AB 允許由 A 跳過中間空白直接轉移至 B；AA 禁止此跳躍，因此至少需要第三個影格輸出第二個 A。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/ctc-repeat-skip-still.svg)

對較長的目標序列，若目的狀態非空白，且與前兩個狀態的標籤不同，前向遞迴也允許一次前進兩個狀態，額外加入前驅項 $\alpha_{t-1}(s-2)$。[^ctc] 圖示只呈現此局部轉移，省略自迴圈、前置與後置空白。AB 可以用兩個影格完成對齊；AA 至少需要三個影格（A、空白、A），否則兩個 A 會在折疊時合併。非空目標長度為 $U$ 時，最少可行影格數為 $U$ 加上相鄰相同標籤對的數量。這是對齊可行性的條件，而非解碼啟發式規則。

兩圖皆為人工算例而非模型實測值。使用網站的播放／暫停控制，窄螢幕可聚焦圖示後水平捲動；靜態預覽保留最終狀態。原創圖示，CC BY-SA 4.0。

### 前向－後向對齊後驗機率

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/ctc-alignment-posterior-still.svg" data-motion-src="../../../assets/concept-animations/ctc-alignment-posterior-motion.svg" data-still-src="../../../assets/concept-animations/ctc-alignment-posterior-still.svg" alt="第二個影格的三個前向機率質量各自乘上後綴機率；兩個空白狀態合計的後驗機率為 41.86%，A 為 58.14%。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/ctc-alignment-posterior-still.svg)

訓練需要與目標相容的對齊分布，而不只是逐影格的預測。令 $\beta^+_t(s)$ 為在狀態 $s$ 下第 $t$ 個影格之後的後綴機率（不含當前影格的輸出機率），則 $\alpha_t(s)\beta^+_t(s)$ 為通過該狀態的相容路徑聯合機率質量。此定義排除了原始論文後向變數中重複計入的當前影格輸出機率。[^ctc]

沿用前三個影格、目標 A 的算例，第二個影格的前向機率質量為 $(0.36,0.40,0.24)$，後綴機率為 $(0.4,1,0.6)$，相乘得到 $(0.144,0.400,0.144)$，總和為 $P(A\mid x)=0.688$。以總和正規化，並加總輸出相同符號的狀態：A 的後驗佔用機率為 $0.400/0.688\approx0.5814$，空白為 $0.288/0.688\approx0.4186$。原始影格機率分別為 0.4 與 0.6。對 softmax logits，負對數概似的梯度為影格機率減去後驗佔用機率，因此此處 A 的 logit 梯度約為 −0.1814。這是軟性對齊訊號，不是固定的影格標籤。

### 前綴解碼：重複輸出的兩種目的狀態

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/ctc-prefix-repeat-still.svg" data-motion-src="../../../assets/concept-animations/ctc-prefix-repeat-motion.svg" data-still-src="../../../assets/concept-animations/ctc-prefix-repeat-still.svg" alt="前綴 A 的空白結尾機率質量 0.24 在輸出 A 時向 AA 貢獻 0.096；非空白結尾的 0.40 則向不變的 A 貢獻 0.160。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/ctc-prefix-repeat-still.svg)

前綴搜尋依折疊後的前綴合併路徑，但必須區分以空白與非空白結尾的機率質量。雙影格前綴 A 的兩者分別為 0.24（A、空白）及 0.40（空白、A 或 A、A）。下一個影格以 0.4 的機率輸出 A 時，空白結尾路徑向前綴 AA 貢獻 0.096，而非空白結尾路徑向維持不變的前綴 A 貢獻 0.160。同一輸出標籤因此具有兩種目的狀態。圖示只呈現這兩項貢獻，而非完整的束搜尋更新：追加空白與延伸空前綴也會貢獻下一個影格的機率質量。未剪枝時，第三個影格的完整機率質量為空序列 0.216、A 為 0.688、AA 為 0.096。束搜尋先合併貢獻再排序與剪枝；有限的束寬不一定保留全部機率質量。[^ctc-prefix]

兩圖皆為人工算例，非模型實測值。MkDocs 網站可使用播放／暫停控制；窄螢幕可聚焦圖示後水平捲動。靜態回退圖保留最終狀態。原創圖示，CC BY-SA 4.0。

[^ctc-prefix]: Hannun, A. Y., Maas, A. L., Jurafsky, D. & Ng, A. Y. (2014). First-pass large vocabulary continuous speech recognition using bi-directional recurrent DNNs. https://arxiv.org/abs/1408.2873

[^ctc]: Graves, A., Fernández, S., Gomez, F. & Schmidhuber, J. (2006). Connectionist temporal classification. ICML，第 3.1 與 4.1 節。https://doi.org/10.1145/1143844.1143891

### 對數空間前向更新：避免機率下溢

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/ctc-logsumexp-step-still.svg" data-motion-src="../../../assets/concept-animations/ctc-logsumexp-step-motion.svg" data-still-src="../../../assets/concept-animations/ctc-logsumexp-step-still.svg" alt="前驅對數質量負 1000 與負 1002 平移為 0 與負 2；穩定加總及加上發射對數機率後得到負 1000.873。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/ctc-logsumexp-step-still.svg)

[PyTorch CPU CTC 實作](https://github.com/pytorch/pytorch/blob/main/aten/src/ATen/native/LossCTC.cpp) 在對數空間計算前向遞迴以提高數值穩定性。令兩個允許的前驅對數質量為 $a,b$，目前發射對數機率為 $q$，更新結果為 $q+m+\log(\exp(a-m)+\exp(b-m))$，其中 $m=\max(a,b)$。人工算例 $a=-1000,b=-1002,q=-1$ 中，直接取指數在 binary64 會下溢為零，但平移後的指數為 1 與約 0.1353；前驅的對數加總約為 $-999.8731$，加上發射項後約為 $-1000.8731$。動畫先揭露平移後的各項，再加回最大值並套用發射項。若所有允許的前驅對數質量皆為 $-\infty$，結果仍為 $-\infty$，須在減去最大值前處理此情況。此方法是相容路徑加總的數值實作，而非改變 CTC 目標，亦非唯一的穩定化方法。

### 前綴束搜尋剪枝：遭捨棄的機率質量不會回復

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/ctc-beam-pruning-still.svg" data-motion-src="../../../assets/concept-animations/ctc-beam-pruning-motion.svg" data-still-src="../../../assets/concept-animations/ctc-beam-pruning-still.svg" alt="束寬一在第一影格捨棄 A，第二影格空前綴與 A 的質量為 0.33 與 0.22；束寬二將 A 累加至 0.67，選出 A。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/ctc-beam-pruning-still.svg)

考慮只有 blank 與 A 的純聲學前綴搜尋，不使用語言模型或長度獎勵。[^ctc-prefix] 第一、二影格的 blank 機率分別為 0.55 與 0.60。束寬為一時，第一影格的 A 前綴（質量 0.45）被剪除；延伸空前綴得到質量 $0.55\times0.60=0.33$ 的空前綴及質量 $0.55\times0.40=0.22$ 的 A。第二次剪枝前的總質量為 0.55，因此空前綴勝出。束寬為二時，第一影格的兩個前綴皆保留；第二影格 A 的色條依序累加 0.22（blank、A）、0.27（A、blank）與 0.18（A、A）。因此 A 以 0.67 勝過空前綴的 0.33。圖中總質量是最後剪枝前的候選總和，並非重新正規化的分布。束寬二僅在此微型算例為精確結果；較大的束寬保留更多候選，但仍可能捨棄機率質量。前綴搜尋與貪婪解碼不同，先合併相容的延伸貢獻再剪枝。

兩圖皆為原創 CC BY-SA 4.0 教學動畫，數值為人工示意而非模型實測值。MkDocs 可使用播放／暫停控制，窄螢幕可聚焦圖示後水平捲動。靜態預覽保留完整計算與兩種束寬的結果。

### 不可行對齊：將無限損失歸零

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/ctc-zero-infinity-still.svg" data-motion-src="../../../assets/concept-animations/ctc-zero-infinity-motion.svg" data-still-src="../../../assets/concept-animations/ctc-zero-infinity-still.svg" alt="兩個影格中 AA 無相容路徑，機率質量為零且損失為無限大；A 的質量為 0.75。啟用無限損失歸零後，不可行樣本的損失與梯度皆為零。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/ctc-zero-infinity-still.svg)

假設兩個影格的 blank 與 A 機率皆為 0.5，目標 AA 無法對齊（至少需要三個影格，包含分隔用的 blank），因此機率為零，負對數概似為無限大。目標 A 有三條相容路徑，總質量為 0.75，損失為 $-\log(0.75)\approx0.288$。PyTorch 的 [CTCLoss](https://docs.pytorch.org/docs/stable/generated/torch.nn.modules.loss.CTCLoss.html) 啟用 `zero_infinity=True` 時，會將無限損失及其相關梯度歸零，有限損失樣本在歸約前不變。這並非修復對齊，也不會將無效樣本從批次平均值的分母移除。應檢查降採樣後的有效輸入長度與重複目標標籤，不能把零損失視為訓練成功。

### 批次損失歸約：先除以各自目標長度再平均

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/ctc-loss-reduction-still.svg" data-motion-src="../../../assets/concept-animations/ctc-loss-reduction-motion.svg" data-still-src="../../../assets/concept-animations/ctc-loss-reduction-still.svg" alt="兩個原始損失 2 與 6 分別除以目標長度 1 與 2，得到 2 與 3；批次平均值為 2.5，不同於總和 8 或全域比值 8/3。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/ctc-loss-reduction-still.svg)

對正目標長度 $U_b$ 與逐樣本負對數概似 $L_b$，PyTorch 預設 `reduction='mean'` 先將每筆損失除以各自目標長度，再取批次平均：$B^{-1}\sum_b L_b/U_b$。這不同於 `sum`（$\sum_b L_b$）、`none`（損失向量）及全域標記正規化比值 $\sum_b L_b/\sum_b U_b$。人工算例的損失為 2 與 6、長度為 1 與 2，正規化後得到 2 與 3，平均為 2.5，總和為 8，全域比值則為 $8/3$。在正長度情況下，平均歸約使每筆原始損失梯度乘上 $1/(BU_b)$。此算例不涵蓋空目標。參見 [PyTorch API 文件](https://docs.pytorch.org/docs/stable/generated/torch.nn.modules.loss.CTCLoss.html)。

兩圖皆為原創 CC BY-SA 4.0 教學動畫，使用人工機率或損失，而非模型實測值。MkDocs 可使用播放／暫停控制，窄螢幕可聚焦圖示後水平捲動；靜態預覽保留最終計算結果。

### 強制對齊：最大化單一路徑而非加總所有路徑

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/ctc-max-sum-alignment-still.svg" data-motion-src="../../../assets/concept-animations/ctc-max-sum-alignment-motion.svg" data-still-src="../../../assets/concept-animations/ctc-max-sum-alignment-still.svg" alt="目標 A 的六條相容路徑依序更新最大值與總和；blank、A、blank 的最大質量為 0.336，總質量為 0.832。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/ctc-max-sum-alignment-still.svg)

給定轉錄序列，最大機率的強制對齊選出一條相容影格路徑，而 CTC 訓練加總所有相容路徑的機率。[^ctc] 假設三個影格輸出 A 的機率依序為 0.2、0.7、0.4（剩餘機率為 blank），圖中六條相容路徑依序貢獻 0.036、0.084、0.056、0.096、0.336、0.224。最佳路徑為 blank、A、blank，質量 0.336；轉錄序列總機率為 0.832。即使最佳路徑也只占條件式對齊機率質量約 40.4%。左側長條使用共同的獨立比例尺，右側兩條長條則共享機率比例尺。每項貢獻揭露後長條增長，數字於增長結束時更新。列舉僅用於說明差異，並非有效率的實作；可在 CTC 狀態圖上以最大乘積動態規劃保留回溯指標，而非加總前驅，求得最佳路徑。參見 [TorchAudio 強制對齊教學](https://docs.pytorch.org/audio/2.7.0/tutorials/forced_alignment_tutorial.html) 的格狀圖與回溯算例。最佳路徑不同於訓練損失所使用的軟性後驗分布，且以已給定的轉錄為條件，不是無約束解碼。

### 有效輸入長度：從 CTC 目標排除填補影格

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/ctc-input-length-mask-still.svg" data-motion-src="../../../assets/concept-animations/ctc-input-length-mask-motion.svg" data-still-src="../../../assets/concept-animations/ctc-input-length-mask-still.svg" alt="兩筆批次樣本填補至三個影格，有效長度分別為二與三；CTC 損失為 0.4463、0.3740，第三影格 A logit 梯度為零與 −0.0419。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/ctc-input-length-mask-still.svg)

[PyTorch CTCLoss API](https://docs.pytorch.org/docs/stable/generated/torch.nn.CTCLoss.html) 接受逐樣本的 `input_lengths`，排除尾端填補影格。此長度為 CTC 輸入端的有效長度（經編碼器降採樣後），而非原始波形取樣點數。假設兩筆樣本皆儲存三個影格，目標為 A，每個影格的 blank/A 機率為 0.6/0.4。有效長度為二與三時，相容質量分別為 0.64 與 0.688，損失約為 0.4463 與 0.3740。綠色掃描線在各自的有效邊界停止。未歸約損失對第三影格 A logit 的直接梯度，在短樣本為零，在長樣本為 $0.4-0.304/0.688\approx-0.0419$。填補影格被排除，而非視為必須輸出 blank。此結論針對 CTC 輸入 logits，並不保證前端編碼器的填補位置無法透過其他運算影響有效影格。

兩圖皆為原創 CC BY-SA 4.0 教學動畫，使用人工機率而非模型實測值。MkDocs 可使用播放／暫停控制，窄螢幕可聚焦圖示後水平捲動；靜態預覽保留最終計算。

## 自監督語音表徵：wav2vec 2.0

### 遮罩上下文與未遮罩目標

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-mask-target-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-mask-target-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-mask-target-still.svg" alt="四個位置的潛在向量分成兩個分支。上下文輸入將第二、第三個位置換成相同的可學習遮罩向量，量化器則接收原始序列。第二個位置的上下文輸出 c2 與量化目標 q2 匯合比較。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/wav2vec-mask-target-still.svg)

卷積特徵編碼器產生潛在向量 $z_t$。預訓練時，將部分連續位置替換為共用的可學習遮罩向量，再送入 Transformer 上下文網路；量化器仍接收未遮罩的原始向量。圖中上下文輸入的第二、第三個位置被遮罩，但正例目標 $q_2$ 仍由 $z_2$ 產生。透過餘弦相似度與對比損失，訓練上下文表徵 $c_2$ 區分正例量化目標及干擾候選。原始論文從同一段語音中其他被遮罩的位置抽取干擾候選；圖中僅呈現正例比較，未畫出全部候選或多樣性損失。[^wav2vec]

分支發生於特徵編碼器的輸出端，而非原始波形的取樣點。遮罩不代表將目標替換成遮罩向量。兩個分支均參與自監督訓練目標；圖示並非指定停止梯度的策略。預訓練完成後，語音辨識微調使用上下文網路、任務專屬的輸出投影及 CTC 損失。[^wav2vec]

### 乘積量化：選取、串接、投影

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-product-quantization-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-product-quantization-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-product-quantization-still.svg" alt="兩個各含三筆向量的碼本分別選取第二筆與第三筆，得到 [1, 0] 及 [0, 2]；兩者串接為四個座標，再透過線性投影產生 q。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/wav2vec-product-quantization-still.svg)

量化器在 $G$ 個可學習碼本中各選一筆向量，每個碼本有 $V$ 個項目；預訓練使用硬式 Gumbel-softmax 搭配直通估計器（straight-through estimator）。將選取的向量串接，再經過可學習的線性投影得到 $q_t$。圖中兩個碼本各有三個項目，分別選取索引 2、3（從一開始），得到 $(1,0)$ 與 $(0,2)$，串接後為 $(1,0,0,2)$。因未指定投影權重，圖中不提供投影後的數值。[^wav2vec]

可能的索引組合數為 $V^G$（此算例為九種）。這是組合容量，不代表訓練必然產生相同數量的相異投影向量或實際觀察到的語音單元。不同組合經投影後可能相同；多樣性目標鼓勵使用各碼本，但不保證聯合組合的均勻使用。動畫呈現硬式選取及串接，不包含 Gumbel 取樣或替代反向梯度。

兩圖皆為人工算例，非模型實測值。MkDocs 網站可使用播放／暫停控制；窄螢幕可聚焦圖示後水平捲動。靜態回退圖呈現完成運算的狀態。原創圖示，CC BY-SA 4.0。

[^wav2vec]: Baevski, A., Zhou, H., Mohamed, A. & Auli, M. (2020). *wav2vec 2.0: A Framework for Self-Supervised Learning of Speech Representations*. NeurIPS，第 2 與第 3 節。https://arxiv.org/abs/2006.11477

### 對比損失：在候選集合內正規化

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-contrastive-normalization-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-contrastive-normalization-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-contrastive-normalization-still.svg" alt="三個候選 logit 2、1、0 經指數運算後除以共同總和，得到 66.5%、24.5%、9.0%；正例負對數機率為 0.408。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/wav2vec-contrastive-normalization-still.svg)

對被遮罩的位置，將上下文表徵與量化正例及抽樣的干擾候選比較。人工算例的餘弦相似度為 $(0.6,0.3,0)$，對比溫度 $\kappa=0.3$，因此 logits 為 $(2,1,0)$。取指數後除以共同總和，得到機率 $(0.6652,0.2447,0.0900)$（四捨五入）。正例損失為 $-\log(0.6652)\approx0.408$。分母包含正例及兩個負例。這是一個被遮罩位置的候選機率，而非碼本或詞彙表的機率分布。對比溫度與量化時的 Gumbel-softmax 溫度不同。[^wav2vec]

### 多樣性損失：平均分布的熵，而非熵的平均

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-diversity-mean-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-diversity-mean-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-diversity-mean-still.svg" alt="兩個批次的逐影格選取分布具有相同信心程度；兩筆 90/10 分布平均後的熵為 0.325，而 90/10 與 10/90 平均後的熵為 0.693。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/wav2vec-diversity-mean-still.svg)

多樣性目標藉由最大化各碼本的批次平均選取機率分布的熵，鼓勵使用各個項目。這些機率由一般 softmax 計算，不加入 Gumbel 雜訊或溫度縮放。以單一碼本、兩個項目為例，比較兩個影格皆為 $(0.9,0.1)$ 的批次，以及兩個影格分別為 $(0.9,0.1)$、$(0.1,0.9)$ 的批次。兩批次的逐影格熵相同，但平均分布分別為 $(0.9,0.1)$、$(0.5,0.5)$，熵分別為 0.325、0.693 nat。原始論文式（4）最小化平均分布的負熵，實作則採正規化的困惑度缺額（註 2）。兩者皆鼓勵均勻使用，但並非數值相同的目標函數。圖中呈現軟性邊際機率，而非硬式 Gumbel 選取次數或聯合碼本組合。[^wav2vec]

兩圖皆為人工數值算例，非模型實測值。移動圓點代表整列分布的運算貢獻，不是個別抽樣項目。MkDocs 可使用播放／暫停控制；窄螢幕可聚焦圖示後水平捲動。靜態回退圖保留完成運算的狀態。原創圖示，CC BY-SA 4.0。

### 特徵編碼器：感受野與影格間距

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-window-hop-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-window-hop-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-window-hop-still.svg" alt="三個各含 400 個取樣點的卷積視窗分別自第 0、320、640 個取樣點開始，相鄰視窗重疊 80 個取樣點，產生三個潛在影格。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/wav2vec-window-hop-still.svg)

原始七層卷積的步幅為 (5, 2, 2, 2, 2, 2, 2)，核寬為 (10, 3, 3, 3, 3, 2, 2)。累積步幅為 320 個取樣點，幾何卷積感受野為 400 個取樣點；在 16 kHz 下分別為 20 ms 與 25 ms。[^wav2vec] 在無填補、無膨脹的情況下，圖中 1,040 個取樣點產生三個輸出，半開支撐區間為 [0,400)、[320,720)、[640,1040)，相鄰視窗重疊 80 個取樣點。掃描呈現卷積支撐範圍，不代表循序執行、串流延遲或上下文表徵的完整依賴範圍；正規化也可能耦合不同位置。波形為人工示意。

### 區段遮罩：重疊位置僅計算一次

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-mask-overlap-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-mask-overlap-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-mask-overlap-still.svg" alt="兩個長度為四的遮罩區段分別涵蓋第 2 至 5 與第 4 至 7 個影格；第 4、5 個影格重疊且僅計算一次，因此八個影格中有六個被遮罩。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/wav2vec-mask-overlap-still.svg)

原始方法不放回地抽取不同的起始索引，並遮罩連續的潛在時間步；區段允許重疊。[^wav2vec] 在此八影格人工算例中，兩個長度為四的區段分別從第 2、4 個位置開始（索引從一開始）。交集為第 4、5 個位置，因此聯集只有六個影格，而非八個。上下文輸入的每個涵蓋位置只替換一次，共用同一個可學習遮罩向量；量化器輸入仍保持未遮罩。此例 75% 的覆蓋率並非原始模型實測遮罩比例；原始論文使用長度 10 及起始位置比例 0.065。逐步掃描為教學示意，並非實作限制。

兩圖皆為教學示意，非模型實測。MkDocs 可使用播放／暫停控制，聚焦圖形可水平捲動；靜態回退呈現完成狀態。原創圖形採 CC BY-SA 4.0 授權。

### Gumbel-softmax：硬選取與軟化溫度

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-gumbel-temperature-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-gumbel-temperature-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-gumbel-temperature-still.svg" alt="固定擾動分數 2、1、0 在兩個溫度下皆選取 A；軟權重由 50.6%、30.7%、18.6% 變為 86.7%、11.7%、1.6%。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/wav2vec-gumbel-temperature-still.svg)

預訓練時，[Fairseq 量化器](https://github.com/facebookresearch/fairseq/blob/main/fairseq/modules/gumbel_vector_quantizer.py)使用帶溫度與硬選取的 Gumbel-softmax。對單一群組，令 $z_i=\ell_i+g_i$ 為 logits 加上一組固定的 Gumbel 雜訊樣本。當 $\tau>0$ 時，軟化權重為 $p_i=\operatorname{softmax}(z/\tau)_i$，硬選取 $h$ 則為 argmax 的 one-hot 向量。直通估計形式 $h-\operatorname{stopgrad}(p)+p$ 在前向運算使用 $h$，但反向運算透過 $p$ 微分。[^wav2vec]

人工擾動分數 (2,1,0) 在溫度 2 時的軟權重約為 (0.5065,0.3072,0.1863)，溫度 0.5 時約為 (0.8668,0.1173,0.0159)。由於正溫度縮放不改變固定樣本的 argmax，硬輸出仍為 (1,0,0)。移動色條只在兩個已計算端點之間插值，不是連續溫度排程或實測訓練梯度。重新抽取雜訊可能改變選取項目。軟權重並非硬樣本的類別出現頻率，此溫度亦不同於對比學習的 logit 溫度。

### 對比候選：遮罩與正樣本完全相同的負樣本

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-negative-collision-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-negative-collision-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-negative-collision-still.svg" alt="正樣本與完全相同的負樣本初始機率均為 46.8%；遮罩重複向量後，三者機率成為 88.1%、0%、11.9%。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/wav2vec-negative-collision-still.svg)

不同取樣時間索引可能產生相同的量化目標向量。[Fairseq wav2vec 2.0 預測實作](https://github.com/facebookresearch/fairseq/blob/main/fairseq/models/wav2vec/wav2vec2.py)逐元素比較負樣本向量與正樣本。若所有座標完全相同，便遮罩該負樣本的 logit（一般路徑使用負無限大，XLA 路徑使用極大負值）。此操作不會遮罩所有語意相似或僅有高餘弦相似度的負樣本。

人工候選集合包含正樣本、一個完全相同的負樣本及另一個負樣本，假設溫度縮放後的 logits 為 (2,2,0)。未遮罩時正樣本機率為 $e^2/(2e^2+1)\approx0.4683$；遮罩相同向量後 logits 成為 $(2,-\infty,0)$，正樣本機率為 $e^2/(e^2+1)\approx0.8808$，重複項目機率為零，其餘負樣本約為 0.1192。色條移動是機率重新分配的視覺插值，不代表實作採用軟遮罩。Pos、Dup、Neg 分別表示正樣本、完全相同的負樣本及其他負樣本。本例為人工數值，並非實測碰撞頻率或模型表現。

兩圖皆為原創 CC BY-SA 4.0 教學圖示。MkDocs 可使用播放／暫停控制；窄螢幕可聚焦圖示後水平捲動。靜態預覽呈現最終狀態。

### 負樣本取樣：不需拒絕重抽即可跳過正樣本索引

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-negative-index-skip-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-negative-index-skip-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-negative-index-skip-still.svg" alt="四個原始抽樣值 0、1、2、3 分別映射至候選索引 0、1、3、4；正樣本索引 2 被排除。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/wav2vec-negative-index-skip-still.svg)

在 [Fairseq 同一語句內的負樣本取樣器](https://github.com/facebookresearch/fairseq/blob/main/fairseq/models/wav2vec/wav2vec2.py)中，考慮單一無填補的候選序列，包含 $N$ 個項目（$N>1$），正樣本的零起始索引為 $p$。從 $\{0,\ldots,N-2\}$ 均勻抽取 $u$，並令 $j=u+\mathbb{1}[u\ge p]$。此映射與正樣本以外的 $N-1$ 個索引形成雙射，因此每次抽樣取得各索引的機率皆為 $1/(N-1)$。當 $N=5$、$p=2$ 時，圖中依序揭露四種可能映射：$0\to0$、$1\to1$、$2\to3$、$3\to4$。動畫列舉可能性，而非實際依序抽樣四次；獨立抽樣可能重複取得相同索引。本例不涵蓋填補、跨語句取樣或其他候選配置。

排除正樣本索引不等於排除其他索引中完全相同的量化向量；後者另由上節的碰撞遮罩處理。候選數與索引均為人工示意，並非實測值。[^wav2vec]

### 特徵擷取器：縮放梯度而非特徵值

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-feature-gradient-scale-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-feature-gradient-scale-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-feature-gradient-scale-still.svg" alt="特徵值 3 從編碼器傳至損失端時保持不變；反向梯度 4 乘上 0.25 後以 1 傳回編碼器。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/wav2vec-feature-gradient-scale-still.svg)

當正值的特徵梯度乘數不等於 1 時，Fairseq 在卷積特徵擷取器之後套用 [GradMultiply](https://github.com/facebookresearch/fairseq/blob/main/fairseq/modules/grad_multiply.py)（參見[模型前向路徑](https://github.com/facebookresearch/fairseq/blob/main/fairseq/models/wav2vec/wav2vec2.py)）。其自訂自動微分規則在前向回傳相同特徵值 $y=x$，反向則回傳 $\bar x=\alpha\bar y$，其中 $\bar y$ 為傳入梯度、$\alpha$ 為乘數。以人工數值 $x=3$、$\bar y=4$、$\alpha=0.25$ 為例，前向仍得到 $y=3$，傳回編碼器端的梯度則為 1。這是自訂反向規則，不是恆等運算的普通導數。模型在乘數為零時，改以 no-grad 執行特徵擷取器；圖中只呈現正乘數的情形。

在此邊界縮放梯度不會縮放下游特徵或所有下游參數梯度。編碼器參數梯度仍涉及其自身的 Jacobian，最終最佳化器更新量也不一定與 $\alpha$ 成比例。圖中為純量教學算例，並非實測訓練軌跡或建議的乘數。

兩圖皆為原創 CC BY-SA 4.0 教學圖示。MkDocs 可使用播放／暫停控制；窄螢幕可聚焦圖示後水平捲動。靜態預覽呈現完整映射與前向／反向數值。

### 填補遮罩：沿特徵編碼器傳遞有效長度

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-padding-mask-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-padding-mask-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-padding-mask-still.svg" alt="填補至 15 個取樣點的序列含 9 個有效取樣點，第一層卷積的 7 個位置中有 4 個有效，第二層 3 個位置中有 2 個有效；最終填補遮罩為 0、0、1。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/wav2vec-padding-mask-still.svg)

[Fairseq 特徵長度實作](https://github.com/facebookresearch/fairseq/blob/main/fairseq/models/wav2vec/wav2vec2.py)從波形未填補的取樣點數計算有效輸出長度。對膨脹率為 1、無卷積填補且輸入長度足夠的卷積，輸出長度為 $L'=\lfloor(L-k)/s\rfloor+1$。應逐層套用公式，而非直接依總步幅縮放遮罩。人工兩層編碼器的批次張量長度為 15，但語句只有 9 個有效取樣點，右側為填補。依序使用 $(k,s)=(3,2)$ 與 $(2,2)$，張量長度為 $15\to7\to3$，有效長度為 $9\to4\to2$。橘色外框掃描視窗後逐一揭露輸出位置；藍色表示完整有效的卷積視窗，而非活化值大小。

Fairseq 在最後一個有效特徵位置設置標記，透過反向累積和建立布林填補遮罩：有效長度為 2、特徵長度為 3 時，標記為 $(0,1,0)$，反向累積和恢復原順序後為 $(1,1,0)$，取補集得到 $(0,0,1)$。此處 true 表示填補，不是自監督時間遮罩。灰色位置仍由批次卷積計算，數值不一定為零。圖中假設連續右側填補、正的輸出長度、沒有內部空洞且不考慮後續序列裁切；僅呈現長度計算，不代表正規化對特徵值的影響或實測波形。[^wav2vec]

### 位置卷積：裁切偶數卷積核產生的額外位置

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-position-samepad-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-position-samepad-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-position-samepad-still.svg" alt="長度為 4 的特徵序列左右各填補兩個零，寬度為 4 的卷積產生 5 個位置；SamePad 移除 p4，保留 p0 至 p3。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/wav2vec-position-samepad-still.svg)

標準單層 [Fairseq 位置卷積](https://github.com/facebookresearch/fairseq/blob/main/fairseq/models/wav2vec/wav2vec2.py)採用步幅 1、填補 $\lfloor k/2\rfloor$ 與群組通道混合。偶數卷積核 $k=2m$ 的原始時間長度為 $T+2m-k+1=T+1$；奇數卷積核 $k=2m+1$ 則為 $T$。非因果路徑的 [SamePad 模組](https://github.com/facebookresearch/fairseq/blob/main/fairseq/modules/same_pad.py)僅在偶數卷積核時移除最右側輸出。圖中 $T=4$、$k=4$、$m=2$，五個視窗產生 $p_0,\ldots,p_4$，再捨棄最右側輸出。剩餘四個位置經 GELU 後即可與原特徵序列逐元素相加。掃描呈現時間索引，不代表訓練後的位置嵌入或因果卷積；圖中省略通道維度、學習權重、GELU 與相加運算。

兩圖皆為原創 CC BY-SA 4.0 教學圖示，數值為人工示意而非實測值。MkDocs 可使用播放／暫停控制；窄螢幕可聚焦圖示後水平捲動。靜態預覽呈現完成的遮罩及裁切結果。

### 通道遮罩：將同一遮罩廣播至所有時間位置

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-channel-broadcast-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-channel-broadcast-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-channel-broadcast-still.svg" alt="四乘四的特徵矩陣使用通道旗標 0、1、0、1；四個時間位置的相同兩個欄位皆被設為零。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/wav2vec-channel-broadcast-still.svg)

在 [Fairseq wav2vec 2.0 實作](https://github.com/facebookresearch/fairseq/blob/main/fairseq/models/wav2vec/wav2vec2.py)中，通道遮罩沿批次與通道軸取樣，從 $(B,C)$ 經 $(B,1,C)$ 展開為 $(B,T,C)$。對固定語句，若通道旗標 $m_c=1$，則 $x'_{tc}=0$，否則 $x'_{tc}=x_{tc}$。人工遮罩 $(0,1,0,1)$ 使每個時間影格的第 1 與第 3 欄（從零開始編號）歸零。橘色標記逐列追蹤僅為了說明廣播；實作採用張量遮罩，而非逐時間位置重新取樣。不同於時間遮罩，此操作將選定通道設為零，而非用學習到的遮罩向量替換整個影格。模型可以在時間遮罩之前或之後執行通道遮罩；圖中僅呈現獨立的通道遮罩操作。

### 特徵懲罰：先平方再平均

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-feature-penalty-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-feature-penalty-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-feature-penalty-still.svg" alt="四個帶符號活化值 -2、-1、1、2 平方後得到 4、1、1、4，平均值為 2.5。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/wav2vec-feature-penalty-still.svg)

同一 [Fairseq 模型](https://github.com/facebookresearch/fairseq/blob/main/fairseq/models/wav2vec/wav2vec2.py)在轉置與 Layer Normalization 前，將卷積活化值轉成浮點數後計算平方平均：$L_f=N^{-1}\sum_i f_i^2$，其中 $N$ 為該張量的元素總數。人工算例 $(-2,-1,1,2)$ 的平方值為 $(4,1,1,4)$，平均為 $2.5$。先平方可避免正負活化值互相抵銷。局部梯度為 $2f_i/N$，尚未包含損失權重或自訂梯度縮放。此懲罰作用在活化值，而非參數權重衰減；程式將它作為額外損失回傳，其訓練貢獻取決於 criterion 設定。動畫的逐項揭露是為了說明歸約，而非向量化核心的實際執行順序。

兩圖皆為原創 CC BY-SA 4.0 教學圖示，數值為人工示意而非實測值。MkDocs 可使用播放／暫停控制；窄螢幕可聚焦圖示後水平捲動。靜態預覽呈現完成的通道歸零與平方平均結果。

### 統一遮罩數量：維持批次矩形結構

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-equal-mask-count-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-equal-mask-count-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-equal-mask-count-still.svg" alt="兩個六影格語句最初分別有四個與兩個遮罩位置；移除 A0 和 A3 後，擷取的特徵形成 A1、A4 與 B1、B2 兩列。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/wav2vec-equal-mask-count-still.svg)

[Fairseq 遮罩取樣器](https://github.com/facebookresearch/fairseq/blob/main/fairseq/data/data_utils.py) 的 `require_same_masks` 會以批次內最少的唯一遮罩位置數量為目標，對較大的集合不放回取樣。若原始集合為 $S_A=\{0,1,3,4\}$ 與 $S_B=\{1,2\}$，可能保留 $S'_A=\{1,4\}$ 與 $S'_B=S_B$，使每個語句皆有兩個遮罩影格。橘色外框代表取消遮罩的位置，而非刪除波形取樣點。下方兩列為擷取的上下文或目標特徵，省略特徵維度。在非 XLA 路徑中，[wav2vec 2.0 模型](https://github.com/facebookresearch/fairseq/blob/main/fairseq/models/wav2vec/wav2vec2.py) 擷取遮罩位置的上下文特徵，再重塑為 $(B,M,C)$。每個樣本的遮罩數量相同，才能使此重塑保留樣本邊界；僅有總數可整除並不足夠。此算例假設沒有額外的 mask dropout、外部遮罩或填補。子取樣後的遮罩位置不必連續。逐項揭露僅為教學示意，不代表固定取樣順序。

### LayerDrop：訓練時略過整個編碼器層

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-layerdrop-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-layerdrop-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-layerdrop-still.svg" alt="三個人工純量層分別加一、乘二、加四。訓練略過中間層得到 2、3、3、7；推論執行全部三層得到 2、3、6、10。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/wav2vec-layerdrop-still.svg)

[Fairseq wav2vec 2.0 編碼器](https://github.com/facebookresearch/fairseq/blob/main/fairseq/models/wav2vec/wav2vec2.py) 對每一層抽取亂數，訓練時若亂數大於設定的 LayerDrop 機率才執行該層，否則略過整個層並原樣傳遞輸入。一般完整深度的評估則執行所有層。以人工純量輸入 2 與層函數 $f_1(x)=x+1$、$f_2(x)=2x$、$f_3(x)=x+4$ 為例，略過 $f_2$ 的訓練路徑為 $2\to3\to3\to7$，評估路徑為 $2\to3\to6\to10$。這個迴圈中的層級決策由整個批次共用，而非逐 token 或通道的活化值遮罩。算例僅說明前向控制流程，不代表 Transformer 層的實際函數、推論延遲或保持期望值的重新縮放規則。

兩圖皆為原創 CC BY-SA 4.0 教學動畫，數值為人工示意而非模型實測值。MkDocs 可使用播放／暫停控制；窄螢幕可聚焦圖示後水平捲動。靜態預覽保留完成的擷取結果與兩條層級運算路徑。


### 對齊序列裁切：保留特徵與遮罩的對應關係

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-aligned-crop-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-aligned-crop-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-aligned-crop-still.svg" alt="七個特徵影格與填補遮罩共同保留前四個位置，位置 4、5、6 同步裁切。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/wav2vec-aligned-crop-still.svg)

[Fairseq wav2vec 2.0 前向運算](https://github.com/facebookresearch/fairseq/blob/main/fairseq/models/wav2vec/wav2vec2.py) 可在輸入投影與遮罩之前，將特徵長度裁切至 $m>0$ 的倍數。先計算 $r=T\bmod m$，只有 $r>0$ 時才同步移除特徵張量、未遮罩的特徵副本及存在時的填補遮罩最後 $r$ 個位置。新長度為 $T'=T-r$。人工算例 $T=7$、$m=4$，填補旗標為 $(0,0,0,0,0,1,1)$，保留位置 $(0,1,2,3)$ 與遮罩 $(0,0,0,0)$。索引 4 的最後一個有效影格也會被移除：此操作是對齊張量長度，而非僅移除填補。移動標記逐一揭露保留前綴，實際切片為單次張量操作。若 $r=0$，則不裁切。算例假設保留長度為正。

### 笛卡兒積碼本：列舉聯合負樣本候選

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-codebook-cartesian-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-codebook-cartesian-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-codebook-cartesian-still.svg" alt="兩組各有兩個項目，形成 A0 B0、A0 B1、A1 B0、A1 B1 四個有序組合，聯合索引為 0 至 3。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/wav2vec-codebook-cartesian-still.svg)

[Fairseq Gumbel 向量量化器](https://github.com/facebookresearch/fairseq/blob/main/fairseq/modules/gumbel_vector_quantizer.py) 在選用碼本負樣本時，列舉 $G$ 組、每組 $V$ 個項目的笛卡兒積。聯合組合 $(i_0,\dots,i_{G-1})$ 的索引為 $\sum_{g=0}^{G-1}i_g V^{G-1-g}$，候選數量為 $V^G$ 而非 $GV$。兩個獨立組別各有兩個項目時，四個有序串接組合為 $(A_0,B_0)$、$(A_0,B_1)$、$(A_1,B_0)$、$(A_1,B_1)$，索引 0 至 3。橘色外框標示選取的項目，再揭露相應組合。獨立組別的碼本表在擷取向量時，將組內索引加上 $gV$，這與聯合索引不同。動畫列舉候選集合，而非亂數抽取順序。選用的碼本負樣本路徑以均勻、放回方式抽取聯合列，投影後附加至其他負樣本；之後再遮罩與正樣本完全相同的向量。這不是編碼器學習到的指派分布，儲存的組內項目數也不必等於聯合組合數。

兩圖皆為原創 CC BY-SA 4.0 教學動畫，數值為人工示意而非模型實測值。MkDocs 可使用播放／暫停控制；窄螢幕可聚焦圖示後水平捲動。靜態預覽保留裁切後的前綴與四個聯合組合。

## Whisper：時間戳記條件式轉錄

### 交錯產生時間戳記與文字

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/whisper-timestamp-interleave-still.svg" data-motion-src="../../../assets/concept-animations/whisper-timestamp-interleave-motion.svg" data-still-src="../../../assets/concept-animations/whisper-timestamp-interleave-still.svg" alt="兩段字幕相對於當前音訊視窗的時間分別為 0.80–4.20 秒與 6.00–9.60 秒；解碼器依序產生各段的開始時間、文字與結束時間。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/whisper-timestamp-interleave-still.svg)

不同於 CTC 的影格折疊，Whisper 採用編碼器－解碼器 Transformer，根據編碼後的音訊與先前解碼 token 自回歸產生輸出。時間戳記模式的詞彙表包含以當前音訊視窗為基準、間隔 20 ms 的時間 token；每段完整字幕依序包含開始時間、文字 token 與結束時間。[^whisper-timing] 橘色為時間戳記，藍色為字幕文字（A、B 代表任意 token 子序列）。例如 0.80 秒與 4.20 秒對應時間網格索引 40、210，而非絕對詞彙表 ID。移動圓點呈現輸出順序，並非實測注意力對齊、聽到語音的時刻或實際輸出延遲。圖中省略語言／任務前綴與轉錄結束 token。

### 長音訊：依時間戳記移動視窗

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/whisper-window-seek-still.svg" data-motion-src="../../../assets/concept-animations/whisper-window-seek-motion.svg" data-still-src="../../../assets/concept-animations/whisper-window-seek-still.svg" alt="從第 0 秒開始的 30 秒視窗在字幕 B 中途結束；B 涵蓋錄音第 24 至 34 秒。下一個視窗為第 24 至 54 秒，B 的相對時間為 0 至 10 秒。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/whisper-window-seek-still.svg)

原始方法處理長音訊時，以預測的時間戳記決定下一個 30 秒視窗的位置。在時間戳記模式的訓練格式中，跨出視窗的字幕僅標示開始時間，不包含部分字幕文字。[^whisper-timing] 人工算例中，字幕 A 於錄音第 24 秒結束，B 涵蓋第 24–34 秒。第一個視窗為 [0,30)，無法完整涵蓋 B。將視窗起點向後移動 24 秒，得到 [24,54)，與第一個視窗重疊 6 秒。此時 B 已完整涵蓋；其相對時間 0、10 秒加上新視窗起點 24 秒，即得到絕對時間 24、34 秒。移動框呈現視窗重新定位，而非連續執行模型推論。實際解碼的時間戳記可能有誤，並會使用其他啟發式策略；移動量不固定為 24 秒，也不一定總有重疊。

兩圖皆為教學算例，非辨識模型實測值。MkDocs 可使用播放／暫停控制；窄螢幕可聚焦圖示後水平捲動。靜態回退呈現完成狀態。原創圖示採 CC BY-SA 4.0 授權。

[^whisper-timing]: Radford, A. et al. (2022). *Robust Speech Recognition via Large-Scale Weak Supervision*. https://arxiv.org/abs/2212.04356 — 正式出版版本第 2.2–2.3 節與附錄 A。

### 解碼時的時間戳記限制

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/whisper-timestamp-rules-still.svg" data-motion-src="../../../assets/concept-animations/whisper-timestamp-rules-motion.svg" data-still-src="../../../assets/concept-animations/whisper-timestamp-rules-still.svg" alt="三個連續的解碼前綴展示結構性遮罩。0.80 秒的開始時間後接文字 A，0.80 被遮罩，1.00 與 1.20 未被遮罩；選擇 1.00 為結束時間後，一般文字被遮罩，但可再次選擇 1.00 為開始時間；連續兩個時間戳記後，所有時間戳記被遮罩。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/whisper-timestamp-rules-still.svg)

參考實作中的 `ApplyTimestampRules` 在群組機率規則之前對 logits 套用結構性遮罩。[^whisper-decoding-rules] 人工算例中，0.80 秒的開始時間後接文字 A，結束時間不能為 0.80 秒，必須嚴格大於前一個開始時間。若選擇 1.00 秒為結束時間，下一步會遮罩一般文字 token，但允許選擇 1.00 秒（或更晚）作為新字幕的開始時間。當兩個時間戳記連續出現，下一個 token 不能是時間戳記。綠色勾號表示**未被圖中的結構性規則遮罩**，不代表一定會被選中，也不代表通過其他所有篩選條件。EOT（轉錄結束）不會被這些結構性規則遮罩，但仍可能被下方群組規則遮罩。圖中省略初始時間戳記限制、其他特殊 token 及 no-timestamps token。

### 群組機率可強制輸出時間戳記

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/whisper-timestamp-mass-still.svg" data-motion-src="../../../assets/concept-animations/whisper-timestamp-mass-motion.svg" data-still-src="../../../assets/concept-animations/whisper-timestamp-mass-still.svg" alt="先前遮罩完成後，三個時間戳記候選的機率為 19%、17%、14%，另兩個 token 為 30%、20%。時間戳記群組合計 50%，大於最佳單一非時間戳記的 30%。遮罩非時間戳記後，重新正規化得到 38%、34%、28%。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/whisper-timestamp-mass-still.svg)

同一篩選器會對剩餘時間戳記的對數機率計算 log-sum-exp，並與所有非時間戳記 token 的最大對數機率比較。[^whisper-decoding-rules] 等價地，當時間戳記機率**總和**嚴格大於單一非時間戳記的**最大機率**時，強制輸出時間戳記；兩者相等不觸發此規則。五個候選的人工算例中，0.19 + 0.17 + 0.14 = 0.50 > 0.30，儘管最大的單一時間戳記機率只有 0.19。此時將所有非時間戳記 logits 遮罩，將剩餘機率正規化（溫度為 1）得到 0.38、0.34、0.28。實際選取 token 仍取決於解碼策略與溫度。動畫的累積長條僅在每筆示意貢獻抵達後更新，所有長條使用相同尺度。此為參考實作的解碼啟發式規則，並非額外訓練目標或模型實測信心值。

兩圖均為人工教學算例，非模型實測輸出。MkDocs 可使用播放／暫停控制；窄螢幕可聚焦圖示後水平捲動。靜態回退呈現完成運算。原創圖示採 CC BY-SA 4.0 授權。

[^whisper-decoding-rules]: OpenAI，*Whisper 參考實作*，`whisper/decoding.py` 中的 `ApplyTimestampRules`。https://github.com/openai/whisper/blob/86098128c0b4f24f0e2aa2994de830614b474227/whisper/decoding.py#L441 — 固定版本的時間戳記遮罩與群組機率比較。

### 溫度回退：對同一音訊視窗重新解碼

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/whisper-temperature-fallback-still.svg" data-motion-src="../../../assets/concept-animations/whisper-temperature-fallback-motion.svg" data-still-src="../../../assets/concept-animations/whisper-temperature-fallback-still.svg" alt="溫度 0、0.2、0.4 的三次解碼，壓縮比分別為 3.0、1.8、1.5，平均對數機率為 −0.5、−1.2、−0.6；前兩次觸發重試，第三次停止回退。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/whisper-temperature-fallback-still.svg)

參考轉錄實作在 gzip 壓縮比超過 2.4（偵測重複文字的啟發式指標），或平均 token 對數機率低於 −1.0 時，使用下一個設定的溫度對**同一個**音訊視窗重新解碼。上述為預設門檻。溫度為零時停用 best-of 取樣；溫度為正時移除 beam size 與 patience 選項。人工算例的無語音機率固定為 0.10，低於門檻。第一次嘗試（壓縮比 3.0、平均對數機率 −0.5）未通過壓縮比檢查；第二次（1.8、−1.2）未通過對數機率檢查；第三次（1.5、−0.6）停止重試。若所有設定的溫度皆未通過檢查，仍回傳最後一次結果，而非保證正確。移動訊號呈現各次解碼結果的評估過程，不代表推論速度，也不是修改已解碼的 token 序列。[^whisper-fallback]

### 無語音判斷：高信心覆寫

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/whisper-silence-gate-still.svg" data-motion-src="../../../assets/concept-animations/whisper-silence-gate-motion.svg" data-still-src="../../../assets/concept-animations/whisper-silence-gate-still.svg" alt="無語音機率固定為 0.8，標記依序經過平均對數機率 −1.6、−1.0、−0.4；前兩者屬於略過區域，最後一者保留。垂直實線屬於略過區域，水平虛線屬於保留區域。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/whisper-silence-gate-still.svg)

回退迴圈與後續略過音訊區段的判斷是兩個不同步驟。兩個預設門檻均啟用時，若無語音機率 $p_{ns}>0.6$ 且平均對數機率 $\ell<-1.0$，即使壓縮比觸發重試，仍會取消重試。回退結束後，若 $p_{ns}>0.6$ 則略過視窗，除非 $\ell>-1.0$ 的高信心條件覆寫判斷。因此後續略過條件為 $p_{ns}>0.6$ 且 $\ell\leq-1.0$。垂直實線屬於略過區域，但 $p_{ns}=0.6$ 的水平虛線不包含在其中。當 $p_{ns}=0.8$ 時，標記由 −1.6（略過）移至 −1.0（仍略過，但不符合取消重試的嚴格低對數機率條件），再移至 −0.4（保留）。略過時，音訊定位向前移動當前區段的長度。此為啟發式規則，並非獨立訓練的語音活動偵測器或經校準的靜音保證。門檻可以停用，圖示假設兩者均已啟用。[^whisper-fallback]

兩圖皆為人工數值算例，非模型實測輸出；第二張圖的軌跡掃描假設的分數，而非實際語音的連續觀測。MkDocs 可使用播放／暫停控制；窄螢幕可聚焦圖示後水平捲動。靜態回退呈現完成的比較。原創圖示採 CC BY-SA 4.0 授權。

[^whisper-fallback]: OpenAI，*Whisper 參考實作*，固定版本的 `transcribe.py`。https://github.com/openai/whisper/blob/86098128c0b4f24f0e2aa2994de830614b474227/whisper/transcribe.py — 預設門檻、溫度回退與略過音訊區段。

### 梅爾濾波器組：加權功率聚合

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/whisper-mel-projection-still.svg" data-motion-src="../../../assets/concept-animations/whisper-mel-projection-motion.svg" data-still-src="../../../assets/concept-animations/whisper-mel-projection-still.svg" alt="三個功率頻率格的數值為 4、2、6，輸入兩個示意梅爾濾波器；中間頻率格在兩組的權重皆為 0.5，最後累積值為 5 與 7。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/whisper-mel-projection-still.svg)

固定版本的 Whisper 音訊前端先計算 Hann 視窗的短時傅立葉轉換（16 kHz 下視窗 400 個取樣點、步幅 160 個取樣點），取得振幅平方，再透過梅爾濾波器組投影頻率格，最後才取對數。[^whisper-frontend] 人工算例的功率為 $(4,2,6)$，兩個濾波器的權重列為 $(1,0.5,0)$ 與 $(0,0.5,1)$，得到梅爾能量 5 與 7。中間頻率格對兩個頻帶各貢獻 1；重疊濾波器不必將能量切成互斥的頻率格。移動圓點代表加權貢獻，抵達後更新累積值；此順序是教學示意，不代表矩陣乘法必須依序執行。這些權重並非 Whisper 實際濾波器係數。

### 對數梅爾頻譜：相對動態範圍下限

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/whisper-log-mel-floor-still.svg" data-motion-src="../../../assets/concept-animations/whisper-log-mel-floor-motion.svg" data-still-src="../../../assets/concept-animations/whisper-log-mel-floor-still.svg" alt="三個對數梅爾能量為 0、負 5、負 10，最大值為 0；下限負 8 僅將最弱項目提高至負 8。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/whisper-log-mel-floor-still.svg)

參考實作先將梅爾能量限制於至少 $10^{-10}$，計算 $z=\log_{10}(\max(E,10^{-10}))$，再以整個張量的最大值減 8 作為 $z$ 的下限（相對功率範圍 80 dB），最後進行 $(z_{\mathrm{clipped}}+4)/4$ 縮放。[^whisper-frontend] 人工能量算例 $(1,10^{-5},10^{-10})$ 的最大值為 1，取對數後為 $(0,-5,-10)$，限制下限後為 $(0,-5,-8)$，最終縮放值為 $(1,-0.25,-1)$。圖中只有第三項改變；移動標記代表數值截限，而非真實訊號逐漸變化。此相對下限不同於最初的絕對能量下限，也不是每個頻率格各自計算。

兩圖皆為人工教學算例，並非模型實測特徵。MkDocs 網站可使用播放／暫停控制，窄螢幕可聚焦圖示後水平捲動；靜態回退圖呈現完整運算。原創圖示，CC BY-SA 4.0。

[^whisper-frontend]: OpenAI. *Whisper 參考實作*，固定版本的 `whisper/audio.py`。https://github.com/openai/whisper/blob/86098128c0b4f24f0e2aa2994de830614b474227/whisper/audio.py — 短時傅立葉轉換、梅爾濾波器組投影、對數、動態範圍下限及縮放。

### 置中 STFT：為何移除最後一個時間影格

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/whisper-stft-centered-frames-still.svg" data-motion-src="../../../assets/concept-animations/whisper-stft-centered-frames-motion.svg" data-still-src="../../../assets/concept-animations/whisper-stft-centered-frames-still.svg" alt="八個輸入取樣點在兩端各反射填補兩個取樣點；長度四的視窗每次移動兩點，形成中心索引為 0、2、4、6、8 的五個影格，最後一個影格被移除。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/whisper-stft-centered-frames-still.svg)

參考前端使用 PyTorch 預設的置中 STFT 與反射填補，並在計算功率前取出 `stft[..., :-1]`。[^whisper-frontend][^whisper-stft] 對獨立的 30 秒音訊（16 kHz、480,000 個取樣點），400 點 FFT 與 160 點步幅會先產生 201 個單邊頻率格及 3,001 個時間影格；移除最後一個**時間**影格後保留 3,000 個。人工算例使用八個取樣點（索引 0–7）、FFT 長度 4、步幅 2，左側反射來源索引為 2、1，右側為 6、5。移動長條顯示各次涵蓋的四個連續填補後取樣位置，中心為 0、2、4、6、8。第五個影格 F4 先形成再被劃除，保留 F0–F3。格內數字為來源索引而非振幅；長條移動中的插值位置並非額外的 STFT 影格。此圖呈現分幀幾何，不是 Hann 權重或傅立葉係數，人工算例的參數比例亦不同於實際模型。

### 編碼器時間步幅：兩層卷積

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/whisper-encoder-temporal-stride-still.svg" data-motion-src="../../../assets/concept-animations/whisper-encoder-temporal-stride-motion.svg" data-still-src="../../../assets/concept-animations/whisper-encoder-temporal-stride-still.svg" alt="六個梅爾影格通過兩層核大小為三、步幅分別為一與二的卷積。移動圓點呈現經中間影格傳至三個輸出位置的有效連線；中間輸出的幾何輸入支撐範圍涵蓋五個影格。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/whisper-encoder-temporal-stride-still.svg)

參考音訊編碼器的兩層時間卷積皆使用核大小 3 與零填補 1，第一層步幅為 1、第二層為 2，各層之後使用 GELU。[^whisper-encoder] 若輸入為 3,000 個梅爾影格，兩層輸出長度分別為 3,000 與 1,500，名義上的位置間距由 10 ms 變為 20 ms。六影格人工算例的長度依序為 6、6、3。輸出 $z_j$ 使用有效中間位置 $h_{2j-1},h_{2j},h_{2j+1}$，超界位置使用零填補；每個有效中間位置又接收包含自身在內的三個鄰近輸入位置。因此內部輸出 $z_1$ 的幾何輸入支撐範圍包含 $m_0$ 至 $m_4$ 共五個影格，算例中首尾輸出的有效範圍因填補而較小。藍色圓點呈現輸入至中間層的相依關係，再由綠色圓點呈現中間層至輸出的相依關係；省略零填補的連線。此圖不代表實際學得的權重、序列執行順序、後續 Transformer 的感受野或串流延遲。

兩圖皆為人工教學算例，並非模型實測特徵。MkDocs 可使用播放／暫停控制，窄螢幕可聚焦圖示後水平捲動；靜態回退呈現完成的影格數或內部卷積的支撐範圍。原創圖示，CC BY-SA 4.0。

[^whisper-stft]: PyTorch. *torch.stft*. https://docs.pytorch.org/docs/stable/generated/torch.stft.html — 置中、反射填補、單邊輸出與影格數公式。
[^whisper-encoder]: OpenAI. *Whisper 參考實作*，固定版本 `whisper/model.py` 的 `AudioEncoder`。https://github.com/openai/whisper/blob/86098128c0b4f24f0e2aa2994de830614b474227/whisper/model.py — 卷積核大小、步幅與填補。

### 解碼器 KV 快取：自注意力增長、交叉注意力重用音訊

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/whisper-self-cross-cache-still.svg" data-motion-src="../../../assets/concept-animations/whisper-self-cross-cache-motion.svg" data-still-src="../../../assets/concept-animations/whisper-self-cross-cache-still.svg" alt="第一次解碼處理 P 與 A，接著逐次處理 B 和 C；自注意力快取長度由二增至三再增至四，四個交叉注意力音訊位置則維持不變。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/whisper-self-cross-cache-still.svg)

對固定的編碼音訊視窗，參考實作在各解碼器層分別快取自注意力與交叉注意力的鍵和值。[^whisper-cache] 第一次呼叫處理完整初始 Token 序列，此例為 P、A。後續呼叫僅傳入最後一個 Token（B，再到 C），將其投影後的自注意力 K、V 附加至既有歷史，長度由 2 增至 3 再增至 4。交叉注意力只需投影一次編碼器特徵（此例為四個示意位置），後續重用其 K、V。查詢仍需計算，注意力仍須讀取相關快取；快取並未消除注意力運算。每格代表一個位置的向量對，而非純量或實體記憶體區塊。移動標記表示新的自注意力貢獻，不代表推論延遲。

### 束搜尋：在下一個 Token 進入快取前重新索引

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/whisper-beam-cache-gather-still.svg" data-motion-src="../../../assets/concept-animations/whisper-beam-cache-gather-motion.svg" data-still-src="../../../assets/concept-animations/whisper-beam-cache-gather-still.svg" alt="原有三列自注意力快取為 P A、P B、P C；來源索引 2、0、0 取得 P C、P A、P A。虛線格 Z、X、Y 為已選出但尚未進入快取的下一個 Token。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/whisper-beam-cache-gather-still.svg)

參考束搜尋解碼器在候選評分並保留非 EOT 的延伸序列後，依據選定的來源索引，沿批次／束維度擷取各層自注意力 K、V。[^whisper-cache] 假設原有三列為 P A、P B、P C，選出 P C Z、P A X、P A Y 時，來源索引為 [2, 0, 0]，取得的快取前綴依序為 P C、P A、P A：B 列被淘汰，A 列被複製。虛線格是已選出的下一個 Token，其 K、V 要到下一次解碼器呼叫才會附加。動畫呈現索引擷取，不代表實際記憶體複製時序或實測束搜尋分數。此例所有列皆屬同一音訊視窗；固定版本實作僅重新索引自注意力投影的快取，不重新索引交叉注意力音訊快取。

兩圖皆為人工教學算例，並非模型實測特徵或記憶體用量。MkDocs 可使用播放／暫停控制，窄螢幕可聚焦圖示後水平捲動；靜態回退呈現完整比較。原創圖示，CC BY-SA 4.0。

[^whisper-cache]: OpenAI. *Whisper 參考實作*，固定版本的 [MultiHeadAttention 與快取 hooks](https://github.com/openai/whisper/blob/86098128c0b4f24f0e2aa2994de830614b474227/whisper/model.py) 以及 [PyTorchInference 與 BeamSearchDecoder](https://github.com/openai/whisper/blob/86098128c0b4f24f0e2aa2994de830614b474227/whisper/decoding.py) — 增量解碼與束搜尋快取索引。

### 束搜尋：將 EOT 候選與持續延伸候選分流

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/whisper-beam-eot-routing-still.svg" data-motion-src="../../../assets/concept-animations/whisper-beam-eot-routing-motion.svg" data-still-src="../../../assets/concept-animations/whisper-beam-eot-routing-still.svg" alt="前五名候選的累積分數為負 2.0 至負 2.8；A EOT 與 B EOT 進入完成集合，B X 與 A Y 填滿兩個活動束的位置，A Z 未被掃描。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/whisper-beam-eot-routing-still.svg)

固定版本的束搜尋解碼器將下一個 Token 的對數機率加到前綴累積分數，對 $B$ 個活動束各考慮最多 $B+1$ 個 Token，將不重複候選依累積分數由高到低掃描。[^whisper-cache] 此例為 $B=2$ 的前五名候選。A EOT（−2.0）與 B EOT（−2.4）進入本步新完成集合；B X（−2.2）與 A Y（−2.6）填滿兩個活動位置。儲存兩個非 EOT 候選後即停止掃描，故 A Z（−2.8）及排名更低的第六個候選不會被掃描。EOT 候選不占用活動束位置。解碼器再將本步完成候選加入持續保留的集合，容量為束大小乘上 patience 後取整數。整體解碼完成另有條件，須每筆音訊皆累積足夠的完成候選，或觸及其他迴圈終止條件。移動圓點呈現候選分流，並非實測執行順序或時間。

### 最終排序：長度正規化可能逆轉最佳候選

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/whisper-final-length-rank-still.svg" data-motion-src="../../../assets/concept-animations/whisper-final-length-rank-motion.svg" data-still-src="../../../assets/concept-animations/whisper-final-length-rank-still.svg" alt="A B 的累積對數機率為負 2、長度為 2；C D E F 的累積對數機率為負 3、長度為 4。相除後分別為負 1 與負 0.75，逆轉最佳候選。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/whisper-final-length-rank-still.svg)

束搜尋更新使用累積對數機率，但固定版本的預設最終排序器會將累積分數除以移除初始提示與 EOT 後的取樣序列長度。[^whisper-cache] 兩個人工完成候選的長度分別為 2 與 4，累積分數為 −2 與 −3，正規化分數分別為 −1 與 −0.75。最大化原始分數時選 A B；最大化正規化分數時選 C D E F。長條以相同尺度表示絕對值，帶符號分數較大（較接近零）者勝出。若指定長度懲罰指數 $\alpha$，實作改以 $((5+L)/6)^\alpha$ 為分母。正常計分的 EOT 雖不計入排序長度，仍貢獻至累積分數的分子；若最終化時為未完成束附加 EOT，則不額外加上 EOT 分數。回傳的平均對數機率另使用 $L+1$ 作分母。這是最終排序的啟發式方法，不保證字詞錯誤率更低。

兩圖皆為人工 Token 序列與分數，並非模型實測輸出。MkDocs 可使用播放／暫停控制，窄螢幕可聚焦圖示後水平捲動；靜態回退呈現完成的分流及排序。原創圖示，CC BY-SA 4.0。

## 神經音訊編解碼器的表徵

### 殘差向量量化：逐級修正剩餘誤差

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-residual-quantization-still.svg" data-motion-src="../../../assets/concept-animations/codec-residual-quantization-motion.svg" data-still-src="../../../assets/concept-animations/codec-residual-quantization-still.svg" alt="在二維潛在空間中，目標 (3.5, 2.5) 先由 (2, 2) 近似，再加上 (1, 0)。虛線表示殘差 (1.5, 0.5) 與 (0.5, 0.5)。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/codec-residual-quantization-still.svg)

神經音訊編解碼器可傳輸離散索引，而非連續的編碼器特徵。殘差向量量化（RVQ）令單一編碼器向量 $r_0=z$，第 $i$ 級以最近鄰搜尋選取碼本項目 $q_i=Q_i(r_{i-1})$，相減得到 $r_i=r_{i-1}-q_i$，最後以 $\hat z=\sum_{i=1}^{n_q}q_i=z-r_{n_q}$ 重建潛在向量。SoundStream 以學習所得的碼本執行此遞迴。[^codec-soundstream] 與前述 wav2vec 2.0 的乘積量化不同，各級在同一向量空間修正殘差，而非串接獨立選取的分組向量。

人工目標為 $(3.5,2.5)$，依序選取 $(2,2)$ 和 $(1,0)$，殘差分別為 $(1.5,0.5)$ 及 $(0.5,0.5)$，最後向量和為 $(3,2)$。實線為加法重建路徑，橘色虛線為相對目標的誤差。圖中僅呈現選中的項目，不包含完整碼本與最近鄰搜尋。移動圓點呈現加法貢獻，不代表實際編解碼時間。此例的潛在殘差變小，不代表聽感品質必然改善特定幅度。

### 碼本前綴：改變位元預算

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-prefix-bitrate-still.svg" data-motion-src="../../../assets/concept-animations/codec-prefix-bitrate-motion.svg" data-still-src="../../../assets/concept-animations/codec-prefix-bitrate-still.svg" alt="三列依序填入前 2、4、8 個碼本索引位置。每秒 75 個影格、每索引 10 位元，完整列的位元率為 1.5、3、6 kb/s。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/codec-prefix-bitrate-still.svg)

若採固定寬度表示，每個碼本含 $V=1024$ 個項目，啟用 $n_q$ 級、潛在影格率為 $f$，則名義索引資料位元率為 $R=f n_q\log_2 V$。24 kHz 音訊及編碼器總步幅 320 對應每秒 75 個影格。2、4、8 級分別需要每影格 20、40、80 位元，對應 1.5、3、6 kb/s。這是 24 kHz EnCodec 模型支援的三種設定，而非所有支援的頻寬。[^codec-encodec] 彩色外框表示所選的碼本前綴，儲存格依級數填入，全部選取位置填滿後才顯示總量。格內的 10 代表位元寬度，而非碼本索引值；其餘級數直接省略，並非傳輸值為零的索引。

改變級數時，殘差向量的加總仍維持相同潛在維度。SoundStream 訓練時使用結構化量化器 dropout，以不同碼本前綴長度支援同一模型的多種位元率。[^codec-soundstream] 公式不包含標頭、填補、封包額外成本與可能採用的熵編碼。圖示為位元預算計算，而非實測檔案大小或網路吞吐量，動畫亦未模擬實際編解碼串流。

兩圖為原創 CC BY-SA 4.0 教學視覺。向量為人工算例；位元率使用已公開的模型設定計算，而非實測結果。MkDocs 可使用播放／暫停控制，窄螢幕可聚焦圖示後水平捲動；GitHub 與減少動態效果的使用者可觀看靜態回退。

### 熵編碼：依條件機率縮小區間

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-entropy-interval-still.svg" data-motion-src="../../../assets/concept-animations/codec-entropy-interval-motion.svg" data-still-src="../../../assets/concept-animations/codec-entropy-interval-still.svg" alt="第一個符號 A 選取零至 0.5 的區間；給定 A 後，符號 B 選取該區間的中間一半，即 0.125 至 0.375。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/codec-entropy-interval-still.svg)

EnCodec 可選擇使用語言模型預測碼本索引的機率，再以算術編碼取代固定寬度索引封裝。[^codec-encodec] 理想化的實數算術編碼中，若符號在條件分布的累積機率上下界為 $a,b$，目前區間 $[l,u)$ 便縮小為 $[l+(u-l)a,l+(u-l)b)$。人工符號 A、B、C 的初始機率為 (0.5, 0.25, 0.25)，選取 A 後保留 $[0,0.5)$；給定 A 後，機率變為 (0.25, 0.5, 0.25)，選取 B 後保留 $[0.125,0.375)$，寬度為 0.25。橘色長條連續縮至選定區間，中間寬度僅為視覺插值，不是額外編碼操作。理想資訊量為 $-\log_2(0.5\times0.5)=2$ 位元，並非實際序列化資料的精確長度。EnCodec 實作採用量化累積分布及有限精度算術編碼，封裝、終止與中繼資料皆影響大小。熵編碼對已量化的索引是無失真的，但不會逆轉編解碼器先前的有失真量化。

### 重疊相加：正規化區段邊界的貢獻

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-overlap-add-still.svg" data-motion-src="../../../assets/concept-animations/codec-overlap-add-motion.svg" data-still-src="../../../assets/concept-animations/codec-overlap-add-still.svg" alt="區段 A 與 B 有四個重疊取樣點，數值分別固定為零與一。B 的正規化權重由 20% 增至 80%，輸出數值由 0.2 增至 0.8。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/codec-overlap-add-still.svg)

48 kHz EnCodec 參考模型使用一秒區段，預設重疊比例 1%，再透過正規化三角權重合併解碼區段。[^codec-encodec] 在取樣位置 $t$，重建值為 $y_t=\sum_i w_{i,t}x_{i,t}/\sum_i w_{i,t}$，只加總涵蓋該位置的區段。人工四取樣點重疊算例中，A 權重正比於 (4,3,2,1)、B 正比於 (1,2,3,4)，取樣值 A=0、B=1，因此 B 的正規化權重依序為 0.2、0.4、0.6、0.8，亦即輸出值。各彩色直條呈現互補的正規化權重，填滿後顯示對應輸出點。若某位置僅被單一區段涵蓋，正規化會抵消該權重。圖中放大重疊範圍並使用人工固定取樣值，並非模型輸出、品質實測或實際執行順序。此混合可降低邊界突變，但不保證音訊完全無失真。

兩圖皆為原創 CC BY-SA 4.0 教學圖示。MkDocs 可使用播放／暫停控制，窄螢幕可聚焦圖示後水平捲動；靜態回退呈現完整計算。

### 區段尺度：保留雙聲道的正規化

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-segment-scale-still.svg" data-motion-src="../../../assets/concept-animations/codec-segment-scale-motion.svg" data-still-src="../../../assets/concept-animations/codec-segment-scale-still.svg" alt="四組雙聲道取樣點先計算單聲道平均值 2、−2、2、−2，其均方根為 2；原始雙聲道除以約 2 的共同尺度，仍保留兩個聲道。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/codec-segment-scale-still.svg)

啟用正規化時，EnCodec 參考實作先計算單聲道訊號 $m_t=C^{-1}\sum_c x_{c,t}$，再計算區段尺度 $a=10^{-8}+\sqrt{T^{-1}\sum_t m_t^2}$。將**原始**多聲道訊號除以此共同純量，而非各聲道各自正規化，並隨編碼影格保留尺度。解碼後先乘回此尺度，再執行重疊相加。見[官方模型實作](https://github.com/facebookresearch/encodec/blob/main/encodec/model.py)。人工雙聲道算例 (4,0)、(0,−4)、(4,0)、(0,−4) 的單聲道平均值為 2、−2、2、−2，均方根為 2。圖中正規化後的數值四捨五入至整數，長條呈現計算進度而非實測時間。此運算不會移除雙聲道，乘回尺度亦無法逆轉量化失真。

### 步幅填補：保留原始輸出長度

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-stride-trim-still.svg" data-motion-src="../../../assets/concept-animations/codec-stride-trim-motion.svg" data-still-src="../../../assets/concept-animations/codec-stride-trim-still.svg" alt="五個輸入位置加上兩個左側及一個右側填補位置，形成三個潛在位置；八個解碼位置由右側裁切至六個，最後保留五個。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/codec-stride-trim-still.svg)

以有效卷積核大小 $k=4$、步幅 $s=2$、長度 $L=5$ 的因果卷積為例，EnCodec 的卷積包裝器加入固定左側填補 $k-s=2$ 與額外右側填補 $\lceil L/s\rceil s-L=1$。三個完整卷積視窗產生 $\lceil L/s\rceil=3$ 個輸出位置。匹配的轉置卷積（無內部填補或 output padding）原始長度為 $(3-1)2+4=8$。預設因果右側裁切移除 $k-s=2$ 個位置，得到六個；最後依原始長度裁去額外的一個位置。見[官方卷積包裝器](https://github.com/facebookresearch/encodec/blob/main/encodec/modules/conv.py)與[模型實作](https://github.com/facebookresearch/encodec/blob/main/encodec/model.py)。P 代表填補位置，並非特定取樣值；數字代表位置索引，而非波形振幅或精確重建保證。此單層示意呈現長度計算，並非完整多層編解碼器或其實際串流延遲。

兩圖皆為原創 CC BY-SA 4.0 教學圖示，採用人工算例而非模型實測值。MkDocs 可使用播放／暫停控制，窄螢幕可聚焦圖示後水平捲動。靜態回退呈現完成的計算。

### 時間熵模型：位移輸入並平行預測各碼本

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-lm-shift-still.svg" data-motion-src="../../../assets/concept-animations/codec-lm-shift-motion.svg" data-still-src="../../../assets/concept-animations/codec-lm-shift-still.svg" alt="時間零的兩個輸入 ID 皆為零。兩個碼本的機率輸出頭依位元串解出索引 0、2；下一步輸入 ID 為 1、3，再解出索引 2、1。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/codec-lm-shift-still.svg)

EnCodec 的選用熵模型對各碼本使用獨立的嵌入表，將嵌入向量相加後輸入串流 Transformer。各碼本有獨立的輸出頭，對該碼本項目執行 softmax。初始輸入 ID 為 0（缺少歷史）；後續使用前一影格的實際索引加 1，因此實際索引 0 不會與缺少歷史的 ID 混淆。模型狀態保留更早的時間脈絡；同一影格的各輸出頭一起預測，不以該影格其他剛解出的索引為條件。見[官方 LMModel](https://github.com/facebookresearch/encodec/blob/main/encodec/model.py) 與[串流壓縮迴圈](https://github.com/facebookresearch/encodec/blob/main/encodec/compress.py)。算術解碼器依碼本順序，使用各預測累積分布從位元串還原索引，而非選取最大機率項目。

人工算例有兩個碼本，各含三個項目，初始輸入 ID 為 (0,0)。兩頭的機率皆為 (0.5,0.25,0.25)，位元串解出索引 (0,2)；解碼後對應長條才轉為橘色。下一步輸入為 (1,3)，兩組機率為 (0.5,0.25,0.25) 與 (0.25,0.5,0.25)，解出 (2,1)。這些是人工機率與索引，並非模型實測輸出。橘色返回訊號表示下一影格的回饋，並非實體傳輸延遲；機率輸出頭並未再次執行 RVQ 搜尋。

### 碼本訓練：先更新指數移動統計量，再相除

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-ema-centroid-still.svg" data-motion-src="../../../assets/concept-animations/codec-ema-centroid-motion.svg" data-still-src="../../../assets/concept-animations/codec-ema-centroid-still.svg" alt="舊的指派計數 4、總和 8，與批次計數 2、總和 8 以衰減率 0.5 合併。更新後計數為 3、總和為 8，質心從 2 移至約 2.67。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/codec-ema-centroid-still.svg)

對某個碼本項目，令 $N$ 為累積指派計數、$S$ 為指派潛在向量的累積總和，新批次的計數及總和為 $n,s$。理想化指數移動平均更新為 $N'=\gamma N+(1-\gamma)n$、$S'=\gamma S+(1-\gamma)s$，當 $N'>0$ 時質心為 $S'/N'$。EnCodec 的 [EuclideanCodebook 參考實作](https://github.com/facebookresearch/encodec/blob/main/encodec/quantization/core_vq.py) 在訓練時分別維護兩種統計量，另對計數執行拉普拉斯平滑，並具有閒置碼本項目替換機制。圖示省略這些機制，採一維質心並以 $\gamma=0.5$ 放大更新幅度，而非預設衰減率。

本例 $N=4,S=8,n=2,s=8$，因此 $N'=3,S'=8$，質心從 2 移至 $8/3\approx2.67$。這不同於直接平均舊質心 2 與批次質心 4（結果為 3）。兩條路徑匯合後才顯示更新後的統計量，兩者皆完成後質心才移動。這是訓練更新的人工算例，並非推論時修改碼本或實測學習動態。

兩圖皆為原創 CC BY-SA 4.0 教學圖示。MkDocs 可使用播放／暫停控制；窄螢幕可聚焦圖示後水平捲動。靜態回退呈現完成的計算。

### 直通估計器：前向與反向使用不同規則

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-ste-gradient-still.svg" data-motion-src="../../../assets/concept-animations/codec-ste-gradient-motion.svg" data-still-src="../../../assets/concept-animations/codec-ste-gradient-still.svg" alt="編碼器值 3 量化為 2，平方損失為 4；反向梯度 4 透過直通估計器原樣傳回編碼器。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/codec-ste-gradient-still.svg)

以單一純量量化器為例，令 $q=Q(x)$，定義 $y=x+\operatorname{stop}(q-x)$，其中 stop 表示停止梯度。前向數值為 $q$，但相對於 $x$ 的代理導數為 1。EnCodec 的 [VectorQuantization 訓練路徑](https://github.com/facebookresearch/encodec/blob/main/encodec/quantization/core_vq.py) 採用此結構。人工算例 $x=3,q=2$、損失 $L=y^2$，前向損失為 4；上游導數 $2y=4$ 原樣傳回 $x$。移動訊號區分前向數值與反向導數。本例假設投影為恆等映射，省略 commitment loss、EMA 更新及其他損失項。這是代理梯度，而非最近鄰查找的真實導數。

### RVQ：減去直通輸出可能抵消殘差梯度

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-rvq-gradient-cancellation-still.svg" data-motion-src="../../../assets/concept-animations/codec-rvq-gradient-cancellation-motion.svg" data-still-src="../../../assets/concept-animations/codec-rvq-gradient-cancellation-still.svg" alt="前向殘差為 3 減 2 等於 1。減去直通輸出的局部導數為 1 減 1 等於零；若對被減值停止梯度，則為 1 減 0 等於一。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/codec-rvq-gradient-cancellation-still.svg)

在相同純量設定中，傳給下一級量化器的殘差為 $r=x-y=1$。直通輸出的代理導數為 1，因此相減得到 $dr/dx=1-1=0$。對照式 $r=x-\operatorname{stop}(y)$ 的前向值相同，但導數為 $1-0=1$。下方兩列比較的是**局部**導數，並非完整編解碼器梯度或實體資料傳輸方向。在第一種情況，後級損失若僅透過第一級殘差反向傳遞，就無法沿此路徑抵達 $x$。

EnCodec [參考實作](https://github.com/facebookresearch/encodec/blob/main/encodec/quantization/core_vq.py) 對歷史 RVQ 訓練梯度問題提出警告（[issue #25](https://github.com/facebookresearch/encodec/issues/25)）；本例以恆等投影單獨呈現抵消機制。不代表所有編碼器或碼本梯度皆為零，也不代表僅分離此運算即為經完整驗證的訓練修正；重建總和、其他損失項與投影仍需分別考量。此人工對照的推論數值不變。

兩圖皆為原創 CC BY-SA 4.0 教學圖示；所有數值皆為人工算例，非模型實測結果。MkDocs 可使用播放／暫停控制；窄螢幕可聚焦圖示後水平捲動。靜態回退呈現完整計算。

### 損失平衡：先重新縮放波形梯度，再加總

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-loss-balancer-still.svg" data-motion-src="../../../assets/concept-animations/codec-loss-balancer-motion.svg" data-still-src="../../../assets/concept-animations/codec-loss-balancer-still.svg" alt="正交梯度 (4,0) 與 (0,1) 分別縮放為 (1,0) 與 (0,3)；向量和為 (1,3)，其範數為根號十。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/codec-loss-balancer-still.svg)

EnCodec 的[損失平衡器](https://github.com/facebookresearch/encodec/blob/main/encodec/balancer.py) 計算各選定損失對共用輸入（例如重建波形）的梯度 $g_i$，並維護其範數的指數移動估計 $\bar n_i$。對非負且總和為正的權重 $w_i$ 與參考範數 $R$，重新縮放後的貢獻為 $\tilde g_i=R(w_i/\sum_j w_j)g_i/(\bar n_i+\epsilon)$；再將這些向量相加並反向傳播。預設逐批次樣本計算範數後平均，以及移動估計與數值穩定項，皆意味著當前貢獻的範數比例不一定精確等於目標比例。

人工二維算例令 $R=4$、權重為 1 與 3，以當前範數代替移動估計，且忽略極小的 epsilon。原始梯度 (4,0)、(0,1) 變為 (1,0)、(0,3)。長條採相同範數尺度，填滿後才顯示數值。各貢獻範數之和為 4，但合併向量 (1,3) 的範數為 $\sqrt{10}$，而非 4；若梯度方向衝突，還可能進一步抵消。這是共用輸入處的梯度貢獻，而非純量損失值、參數梯度比例或訓練實測結果。

### 複數 STFT 判別器：保留相位資訊

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-complex-stft-still.svg" data-motion-src="../../../assets/concept-animations/codec-complex-stft-motion.svg" data-still-src="../../../assets/concept-animations/codec-complex-stft-still.svg" alt="複數係數 3+4i 與 3−4i 的幅值皆為 5，但虛部為 +4 與 −4；判別器接收實部及虛部通道。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/codec-complex-stft-still.svg)

EnCodec 的[多尺度 STFT 判別器](https://github.com/facebookresearch/encodec/blob/main/encodec/msstftd.py) 在各設定解析度計算複數頻譜圖，沿通道軸串接實部與虛部，再重排為時間與頻率網格供二維卷積使用。若波形有 $C$ 個聲道，各頻譜圖便提供 $2C$ 個輸入通道。僅保留幅值會遺失相位資訊。

單一頻率格的人工係數 $3+4i$ 與 $3-4i$ 幅值皆為 5，但相位及虛部不同。向量從原點延伸，隨後揭露幅值、實部及虛部；幅值欄僅供比較，不是額外的判別器輸入。兩個係數不必同時出現在任何實際波形中；本例並未模擬 STFT 加窗、判別器輸出分數或音訊品質實測。

兩圖皆為原創 CC BY-SA 4.0 教學圖示。MkDocs 可使用播放／暫停控制；窄螢幕可聚焦圖示後水平捲動。靜態回退呈現完成的計算。

### 對抗式 Hinge 損失：重建音訊的相反目標

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-hinge-margins-still.svg" data-motion-src="../../../assets/concept-animations/codec-hinge-margins-motion.svg" data-still-src="../../../assets/concept-animations/codec-hinge-margins-still.svg" alt="三條分數與損失曲線：判別器真實分數至少為 1 時損失為零，重建分數至多為負 1 時損失為零；生成器重建分數至少為 1 時損失為零。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/codec-hinge-margins-still.svg)

EnCodec 論文第 3.4 節的訓練目標中，[^codec-encodec] 判別器的真實純量分數 $s_r$ 與重建分數 $s_f$ 分別產生 Hinge 損失 $\max(0,1-s_r)$ 和 $\max(0,1+s_f)$；生成器的對抗式損失項則採用 $\max(0,1-s_f)$。判別器偏好較高的真實分數與較低的重建分數，生成器則偏好較高的重建分數。這些分數並非機率，亦不受機率範圍限制。超過各自邊界後，Hinge 損失進入平坦區間，此損失項對分數的導數為零（轉折點不可微）。

移動標記分別掃過解析曲線，包含平坦區間，以呈現損失不再下降的位置；並非模擬最佳化器更新、同一訓練步驟的同步分數或模型實測輸出。算例每條路徑僅使用一個純量分數，完整目標會彙整多尺度判別器的分數。

### 相對特徵匹配：依真實活化值的尺度正規化

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-relative-feature-match-still.svg" data-motion-src="../../../assets/concept-animations/codec-relative-feature-match-motion.svg" data-still-src="../../../assets/concept-animations/codec-relative-feature-match-still.svg" alt="兩個純量層的真實與重建活化值分別為 4 與 3、2 與 1；絕對差皆為 1，但除以相對應真實幅值得 0.25 與 0.50，平均為 0.375。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/codec-relative-feature-match-still.svg)

EnCodec 論文的相對特徵匹配損失比較真實音訊與重建音訊在判別器中間層的活化值，將各層 L1 差異除以真實活化值的平均絕對幅值（式 2），[^codec-encodec] 再彙整各判別器尺度與層的相對差異。在單一判別器、兩個純量層的人工算例中，若真實活化值 $r_l$ 非零、重建活化值為 $f_l$，則簡化為 $\frac12\sum_{l=1}^2 |r_l-f_l|/|r_l|$。

第一層 $(r_1,f_1)=(4,3)$，第二層 $(r_2,f_2)=(2,1)$。兩者絕對差皆為 1，相對差分別為 $1/4=0.25$ 與 $1/2=0.5$，平均為 $0.375$。長條使用相同活化值尺度，先確定差值與分母，再揭露正規化結果。這不同於只比較判別器最終分數或等權加總絕對誤差。生成器最佳化時，真實特徵作為目標，重建特徵路徑透過判別器提供學習訊號至重建端；圖示未模擬梯度、零分母處理或實際音訊品質。

兩圖皆為原創 CC BY-SA 4.0 教學圖示。所有數值皆為人工算例。MkDocs 可使用播放／暫停控制；窄螢幕可聚焦圖示後水平捲動。靜態回退呈現完成的算例。

### 承諾損失：將潛在向量移向固定目標

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-commitment-step-still.svg" data-motion-src="../../../assets/concept-animations/codec-commitment-step-motion.svg" data-still-src="../../../assets/concept-animations/codec-commitment-step-still.svg" alt="潛在值起始為 3、碼本目標為 1，初始梯度為 4。步長 0.25 的更新使潛在值變為 2，平方誤差從 4 降為 1。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/codec-commitment-step-still.svg)

[EnCodec 向量量化器](https://github.com/facebookresearch/encodec/blob/main/encodec/quantization/core_vq.py)的承諾損失（Commitment Loss）計算潛在向量與停止梯度的量化目標之間的均方誤差，再乘上承諾損失權重。在單一純量、恆等投影與單位權重的假設下，$L=(x-\operatorname{stop}(q))^2$ 對 $x$ 的導數為 $2(x-q)$；目標不會從此損失項接收梯度。

人工算例令 $x_0=3$、固定選取的碼本值 $q=1$，初始損失及梯度皆為 4。直接在潛在空間使用 $\eta=0.25$ 執行一次梯度更新，得到 $x_1=3-0.25(4)=2$，損失為 1。移動點僅插值呈現單次更新，並非多次訓練迭代。碼本值在此算例中不移動；實際訓練透過編碼器的 Jacobian 更新參數，碼本可另外使用 EMA 更新。本例省略其他損失項與重新指派。

### 多尺度 STFT：視窗長度與影格間距

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-stft-scale-hop-still.svg" data-motion-src="../../../assets/concept-animations/codec-stft-scale-hop-motion.svg" data-still-src="../../../assets/concept-animations/codec-stft-scale-hop-still.svg" alt="在相同取樣點座標軸上，512 點視窗每次前進 128 點，2048 點視窗每次前進 512 點。較長 FFT 的頻率格間距為較短 FFT 的四分之一。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/codec-stft-scale-hop-still.svg)

[EnCodec 多尺度判別器](https://github.com/facebookresearch/encodec/blob/main/encodec/msstftd.py)分別計算複數 STFT；參考實作預設包含 FFT／視窗長度 512、1024、2048，對應步幅 128、256、512，使用 Hann 視窗且不置中。以 24 kHz 的示意取樣率比較最短及最長尺度。當視窗長度等於 FFT 長度 $N$，步幅為 $H$ 時，視窗時間長度為 $N/f_s$、影格間隔為 $H/f_s$，FFT 頻率格間距為 $\Delta f=f_s/N$。

短視窗涵蓋約 21.33 ms，每隔 5.33 ms 前進一次；長視窗涵蓋約 85.33 ms，每隔 21.33 ms 前進一次。頻率格間距分別約為 46.88 與 11.72 Hz。動畫標記取樣點 0 至 512 的視窗起點：短視窗為 0、128、256、384、512，長視窗為 0、512；僅呈現這段起點範圍，並非整個座標軸上的所有影格。矩形移動是步幅間的視覺插值，不代表連續計算 STFT。兩種尺度重疊比例皆為 75%；較長視窗具有較密的頻率格，但不保證能區分任意接近的音調。圖示並非波形或判別器輸出的實測結果。

兩圖皆為原創 CC BY-SA 4.0 教學圖示。MkDocs 可使用播放／暫停控制；窄螢幕可聚焦圖示後水平捲動。靜態回退呈現最終狀態。

### 量化器 Dropout：巢狀訓練涵蓋率

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-prefix-training-still.svg" data-motion-src="../../../assets/concept-animations/codec-prefix-training-motion.svg" data-still-src="../../../assets/concept-animations/codec-prefix-training-still.svg" alt="四個樣本使用深度 1、3、2、4 的量化器前綴，因此四級分別有 4、3、2、1 個樣本使用。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/codec-prefix-training-still.svg)

SoundStream 對每個訓練樣本從 $1,\ldots,N_q$ 均勻抽取前綴深度 $n$，僅執行第 1 至第 $n$ 級量化器。[^codec-soundstream] 因此第 $i$ 級的啟用機率為 $(N_q-i+1)/N_q$。這是巢狀遮罩，而非逐級獨立的 Bernoulli Dropout。四個人工樣本的深度依序為 1、3、2、4，填色儲存格表示啟用的前綴，各欄使用次數為 4、3、2、1（分母皆為 4）。此序列刻意涵蓋每種深度，並非隨機抽樣實驗。前級在期望上較常參與，但使用頻率不保證梯度幅度、碼本利用率或感知重要性。推論時依目標位元率選擇深度，而非隨機抽取。前面的位元預算算例關注推論資料量，本圖關注訓練涵蓋率。

### 碼本初始化：先指派，再重算質心

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-kmeans-init-still.svg" data-motion-src="../../../assets/concept-animations/codec-kmeans-init-motion.svg" data-still-src="../../../assets/concept-animations/codec-kmeans-init-still.svg" alt="四個純量批次樣本 0、2、6、8 指派至初始種子 0 與 6，兩個質心移至 1 與 7，平方距離總和由 8 降至 4。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/codec-kmeans-init-still.svg)

SoundStream 使用首批訓練樣本的分群結果初始化量化器碼本。[^codec-soundstream] [EnCodec 參考實作](https://github.com/facebookresearch/encodec/blob/main/encodec/quantization/core_vq.py)提供選用的 k-means 初始化：以樣本作為初始種子，依平方歐氏距離將各樣本指派至最近質心，並以非空群集的樣本平均值更新質心；空群集則保留原質心。

單次人工純量算例使用樣本 0、2、6、8，初始種子為 0、6，得到群集 (0,2) 與 (6,8)，平均值為 1 與 7。群集內平方距離總和從 8 降至 4。虛線連至初始指派位置，實心方塊插值呈現單次質心更新，空心方塊標記舊種子。這不是完整初始化迴圈、後續 EMA 更新或模型實測結果。

兩圖皆為原創 CC BY-SA 4.0 教學圖示。MkDocs 可使用播放／暫停控制；窄螢幕可聚焦圖示後水平捲動。靜態回退呈現完成的算例。

### 熵編碼：保留最小寬度的整數 CDF

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-cdf-min-range-still.svg" data-motion-src="../../../assets/concept-animations/codec-cdf-min-range-motion.svg" data-still-src="../../../assets/concept-animations/codec-cdf-min-range-still.svg" alt="機率 0.75、0.25、0 在總範圍 16 下轉為整數寬度 9、4、2；累積上界為 9、13、15，剩餘一單位未使用。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/codec-cdf-min-range-still.svg)

[EnCodec 參考算術編碼器](https://github.com/facebookresearch/encodec/blob/main/encodec/quantization/ac.py)將模型機率轉為穩定的量化累積分布函數（CDF）。令總範圍 $M=2^b$、符號數 $K$，以及滿足 $Km\le M$ 的最小寬度 $m\ge 2$；省略選用的機率截斷時，整數寬度為 $w_i=m+\lfloor (M-Km)p_i\rfloor$，再計算累積和 $F_j=\sum_{i\le j}w_i$。保留正的最小寬度使估計機率為零的符號仍可編碼。向下取整後的總和可能小於 $M$；參考實作不強制最後的累積上界等於 $M$。

人工算例使用總範圍 16、三個符號與最小寬度 2，剩餘預算為 10。機率 (0.75, 0.25, 0) 得到寬度 (9,4,2) 及累積上界 (9,13,15)，剩餘一單位未使用。逐漸填滿的色條是最終寬度的視覺插值，並非有效的中間 CDF。數值僅為示意，並非模型機率實測值或編碼器預設精度。編碼端與解碼端必須建立相同的整數 CDF。

### 算術編碼：輸出共同二進位前綴

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-arithmetic-prefix-still.svg" data-motion-src="../../../assets/concept-animations/codec-arithmetic-prefix-motion.svg" data-still-src="../../../assets/concept-animations/codec-arithmetic-prefix-still.svg" alt="含端點的上下界 1000 與 1011 共享最高兩位元 10；編碼器輸出這兩個位元，保留 00 至 11 的區間。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/codec-arithmetic-prefix-still.svg)

參考算術編碼器也會輸出含端點的上下界所共享的最高有效位元。當兩界在最高位元位置 $k$ 具有相同位元時，輸出該位元，從兩界減去其貢獻 $b_k2^k$，再將位元位置減一；持續至下一位元不同為止。此操作保留剩餘區間寬度，移除後續區間縮減不再改變的位元。

人工算例使用四位元表示 $[8,11]$：第一個共同位元為 1，剩下三位元的 $[0,3]$；下一個共同位元為 0，剩下兩位元的 $[0,3]$。位元串依序收到 10。移動方塊呈現輸出順序，而非實際資料傳輸。這是獨立的共同前綴輸出操作，不是完整符號序列的編碼；區間擴張、依 CDF 縮減及最終輸出是不同步驟。兩個位元並非實測位元率。

兩圖皆為原創 CC BY-SA 4.0 教學圖示。MkDocs 可使用播放／暫停控制；窄螢幕可聚焦圖示後水平捲動。靜態回退呈現完成的算例。

### 算術編碼：補充整數區間精度

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-range-refill-still.svg" data-motion-src="../../../assets/concept-animations/codec-range-refill-motion.svg" data-still-src="../../../assets/concept-animations/codec-range-refill-still.svg" alt="含端點區間從 2–4 擴張至 4–9、8–19，寬度由 3 加倍至 6、12；讀入位元 1、0 後，解碼器的目前值由 3 變為 7、14。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/codec-range-refill-still.svg)

[EnCodec 參考算術編碼器](https://github.com/facebookresearch/encodec/blob/main/encodec/quantization/ac.py)在處理下一個符號前，若含端點的區間寬度 $H-L+1$ 小於 $M=2^b$，便持續擴張區間。每次更新 $L\gets 2L$、$H\gets 2H+1$；解碼器也讀取位元 $a$，更新目前編碼值 $c\gets 2c+a$。區間寬度恰好加倍，原本成立的 $L\le c\le H$ 仍成立。此為補充有限精度表示的操作，不是新的符號判定。

人工算例的門檻為 $M=8$，並非參考實作的預設值。起始區間為 $[2,4]$、$c=3$，讀入 1 後得到 $[4,9]$、$c=7$，再讀入 0 得到 $[8,19]$、$c=14$。寬度依序為 3、6、12，在 12 時停止，不必恰等於 $M$。各色條共用整數座標軸，每格代表一個可能的整數；橘色圓點為解碼器目前值。色條擴張為離散更新間的視覺插值，並非實際傳輸或實測位元率。

### 算術解碼：二分搜尋符號區間

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-decoder-search-still.svg" data-motion-src="../../../assets/concept-animations/codec-decoder-search-motion.svg" data-still-src="../../../assets/concept-animations/codec-decoder-search-still.svg" alt="目前編碼值 10 大於 B 的上界 7，二分搜尋向右移至 C；10 落在 C 的含端點區間 8–11，最後回傳 C。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/codec-decoder-search-still.svg)

補充區間精度後，參考解碼器搜尋包含目前編碼值的符號子區間。編碼端與解碼端必須使用相同的量化 CDF。令目前寬度為 $D=H-L+1$，累積邊界為 $F_{i-1},F_i$（其中 $F_{-1}=0$），參考實作使用含端點的上下界 $L+\lceil F_{i-1}D/M\rceil$ 與 $L+\lfloor(F_i-1)D/M\rfloor$。解碼器比較目前值與兩界，據此搜尋下一半區間或回傳符號。

另一個獨立人工算例使用 $[L,H]=[0,15]$、$M=D=16$、CDF (4,8,12,16) 與 $c=10$。第一個中點為 B，其區間為 [4,7]；由於 10 大於 7，搜尋向右移至區間為 [8,11] 的 C，並回傳 C。藍色外框記錄第一個候選，移動的綠色軌道呈現下一次探查。選定的子區間會成為新的上下界，之後才移除共同前綴。本例為等寬簡化算例，不是機率 Argmax 或模型實測輸出；兩個算例彼此獨立，不構成同一個完整的壓縮位元串。

兩圖皆為原創 CC BY-SA 4.0 教學圖示。MkDocs 可使用播放／暫停控制；窄螢幕可聚焦圖示後水平捲動。靜態回退呈現完成的算例。

### 固定寬度位元封裝：索引跨越位元組邊界

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-bit-pack-still.svg" data-motion-src="../../../assets/concept-animations/codec-bit-pack-motion.svg" data-still-src="../../../assets/concept-animations/codec-bit-pack-still.svg" alt="三個五位元索引 21、14、19 由最低有效位元起排列；前八位元形成十六進位 D5，剩餘七位元加上一個零填補位元形成 4D。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/codec-bit-pack-still.svg)

未啟用熵編碼時，[EnCodec 二進位參考實作](https://github.com/facebookresearch/encodec/blob/main/encodec/binary.py)以固定寬度封裝碼本索引。新值左移目前待處理位元數，累積至少八位元便輸出最低八位元。人工五位元算例（非模型實測碼）先加入 21 與 14，得到十位元的整數 469；輸出低位元組 0xD5 後剩下兩位元，數值為 1。再加入 19，得到七個待處理位元，數值為 77；最終輸出 0x4D，包含一個零填補位元。色塊保留跨位元組邊界的索引來源。各位元組內由最低有效位元起排列，十六進位標籤採一般表示法。下排保留已輸出的位元供對照，而非實際逐漸清空的累加器。

### 固定寬度位元解封裝：跨位元組還原索引

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-bit-unpack-still.svg" data-motion-src="../../../assets/concept-animations/codec-bit-unpack-motion.svg" data-still-src="../../../assets/concept-animations/codec-bit-unpack-still.svg" alt="兩個位元組 D5、4D 被重新分組為三個五位元索引 21、14、19，最後一個填補位元未使用。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/codec-bit-unpack-still.svg)

反向解封裝器在待處理位元少於五個時讀入位元組，以遮罩取得最低五位元，再將剩餘位元右移。由 0xD5 取出 21，剩下三位元，數值為 6；將 0x4D 接至其高位後，得到十一位元的整數 622，取出 14 後剩六位元，數值為 19；最後取出 19，剩下一個填補位元。上排顯示兩個已儲存的位元組，每組移動色塊代表一次索引取出，而非一次位元組讀取。實際解碼器須依框架中繼資料確認索引數，填補位元不是額外模型 token。本例僅剩一個填補位元，其他位元寬度與數量可能留下足以產生多餘索引的填補位元，不能單靠讀到 EOF 決定索引數。固定寬度封裝不使用機率，與算術編碼不同。

兩圖皆為原創 CC BY-SA 4.0 教學圖示。MkDocs 可使用播放／暫停控制；窄螢幕可聚焦圖示後水平捲動。靜態回退呈現完成的映射。

### 因果卷積：輸出時間點的輸入感受野

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-causal-context-still.svg" data-motion-src="../../../assets/concept-animations/codec-causal-context-motion.svg" data-still-src="../../../assets/concept-animations/codec-causal-context-still.svg" alt="在輸出時間索引 2、3、4，三點因果卷積視窗以橘色輸出時間標記為末端；置中視窗則包含其右側一個位置。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/codec-causal-context-still.svg)

對步幅與膨脹率均為一、核心大小為三的卷積，[EnCodec 卷積包裝器](https://github.com/facebookresearch/encodec/blob/main/encodec/modules/conv.py)在因果模式將兩個固定填補位置配置於左側，非因果模式則平均配置於兩側。在序列內部的輸出索引 $t$，因果視窗讀取 $(x_{t-2},x_{t-1},x_t)$，置中視窗讀取 $(x_{t-1},x_t,x_{t+1})$。因此後者在此層需等待一個未來取樣點，前者在序列內部不需要。

圖中兩個視窗同步掃過輸出索引 2、3、4；橘色圓點標記輸出索引，色帶在停留時標出三個輸入位置。中間移動為視覺插值，並非分數卷積索引。本示意省略邊界填補值、有步幅的其他層、正規化與整個模型的串流延遲；只描述序列內部的相依關係，不保證編解碼器啟動行為，也不是實測延遲。

### 碼本訓練：EMA 指派計數的拉普拉斯平滑

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-laplace-counts-still.svg" data-motion-src="../../../assets/concept-animations/codec-laplace-counts-motion.svg" data-still-src="../../../assets/concept-animations/codec-laplace-counts-still.svg" alt="三個 EMA 指派計數 0、2、6 平滑為 8/11、24/11、56/11，總和仍為 8。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/codec-laplace-counts-still.svg)

[EnCodec EuclideanCodebook 實作](https://github.com/facebookresearch/encodec/blob/main/encodec/quantization/core_vq.py)在將 EMA 向量總和除以 EMA 指派計數前，先平滑計數。令碼本項目數為 $K$、計數為 $N_i$、正總和為 $S=\sum_i N_i$，且 $\epsilon>0$，平滑後計數為 $\widetilde N_i=S(N_i+\epsilon)/(S+K\epsilon)$。當 $S>0$ 時，此操作保留總和 $S$，並令每個項目的分母為正值，但不表示原本未使用的項目真的取得了新指派。

人工算例設定 $K=3$、$N=(0,2,6)$、$\epsilon=1$，得到 $\widetilde N=(8,24,56)/11$，總和仍為 8。刻意使用較大的 epsilon 以突顯重新分配的效果，並非參考實作預設值或模型訓練實測統計。下方色條由原始寬度插值至平滑後寬度，不代表實際 EMA 迭代。閒置碼本項目替換是另一個獨立機制，總和為零的情況亦不在本例範圍。

兩圖皆為原創 CC BY-SA 4.0 教學圖示。MkDocs 可使用播放／暫停控制；窄螢幕可聚焦圖示後水平捲動。靜態回退呈現完成的算例。

### 膨脹卷積：追蹤堆疊感受野

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-dilated-stack-still.svg" data-motion-src="../../../assets/concept-animations/codec-dilated-stack-motion.svg" data-still-src="../../../assets/concept-animations/codec-dilated-stack-still.svg" alt="輸出 y6 相依於 h2、h4、h6；追蹤每個中間位置的三個輸入後，涵蓋 x0 至 x6。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/codec-dilated-stack-still.svg)

[SEANet 編碼器實作](https://github.com/facebookresearch/encodec/blob/main/encodec/modules/seanet.py)將第 $j$ 個殘差區塊的第一個卷積膨脹率設為膨脹基底的 $j$ 次方，第二個卷積則為逐點卷積。考慮兩層因果、步幅為一、核心大小為三的人工堆疊，膨脹率分別為 1 與 2，省略邊界填補與逐點運算。第二層在輸出索引 6 讀取 $h_2,h_4,h_6$，其輸入集合分別為 (0,1,2)、(2,3,4)、(4,5,6)；聯集涵蓋 0 到 6 的全部索引。理論感受野跨度為 $1+(3-1)(1+2)=7$。

藍線先揭露第二層相依關係，綠線再追蹤第一層的三個分支。共享輸入 2 與 4 在感受野集合中各只計算一次，但各參與兩條路徑。這些是結構相依關係，而非實測活化值、梯度或端到端延遲。兩個區塊為示意選擇，並非參考編碼器預設的殘差層數。

### 碼本訓練：閒置項目判定與替換

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-dead-code-still.svg" data-motion-src="../../../assets/concept-animations/codec-dead-code-motion.svg" data-still-src="../../../assets/concept-animations/codec-dead-code-still.svg" alt="EMA 計數 5、1、3 與門檻 2 比較，僅 B 被標記為閒置；在後續 EMA 更新前，選取位置 6 的批次樣本複製至 B。" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub 可讀靜態預覽](../../../assets/concept-animations/codec-dead-code-still.svg)

[EnCodec EuclideanCodebook 實作](https://github.com/facebookresearch/encodec/blob/main/encodec/quantization/core_vq.py)將已儲存的 EMA 計數嚴格低於閒置門檻的項目標記，並以目前批次取樣的向量替換對應嵌入列。人工純量嵌入為 (1,4,9)，計數為 (5,1,3)，門檻為 2，批次樣本為 (2,5,6)，因此僅 B 被標記。若 B 選到位置 6 的樣本，替換操作的結果為 (1,6,9)。綠點表示複製選取的樣本，橘色虛線圓標記 B 的原位置；不是模型實測訓練結果，也不是質心沿梯度下降移動的過程。

值得注意的是，參考實作呼叫閒置判定前，已完成目前批次的量化。替換函式僅寫入嵌入緩衝區，未重設 EMA 計數或 EMA 向量總和；同一次前向運算中的後續 EMA 正規化還會再次寫入嵌入緩衝區。因此圖示止於替換的中間狀態，不宣稱新向量會在完整訓練更新後保留。此操作亦不同於分母平滑或全碼本初始化。

兩圖皆為原創 CC BY-SA 4.0 教學圖示。MkDocs 可使用播放／暫停控制；窄螢幕可聚焦圖示後水平捲動。靜態回退呈現完整相依追蹤與替換中間狀態。

[^codec-soundstream]: Zeghidour, N. 等人（2021）。*SoundStream: An End-to-End Neural Audio Codec*，第 III-C 節。https://arxiv.org/abs/2107.03312
[^codec-encodec]: Défossez, A. 等人（2022）。*High Fidelity Neural Audio Compression*。https://arxiv.org/abs/2210.13438 — 官方模型頻寬設定另見 https://github.com/facebookresearch/encodec。

## 台灣與華語語音

- 台語、客語、原住民族語辨識與合成：教育部、中研院、台大等計畫，以及「台灣媠聲」、意傳科技等
- 中英夾雜（code-switching）是在地語音辨識的難題
- Whisper 對繁中輸出常混入簡體，常需後處理或微調

## 與聽覺神經科學

- 耳蝸將聲音分解成頻率成分（類似短時傅立葉轉換），聽覺皮質具有音調拓撲（tonotopy）
- 以語音任務訓練的深度網路能預測人類聽覺皮質的反應，且呈現與皮質相似的階層（Kell et al., 2018；Li et al., 2023）
- 自監督語音模型（wav2vec 2.0）的表徵與人腦語音處理階層對齊（Millet et al., 2022）
- **雞尾酒會效應**：人類能在吵雜環境中專注於一個說話者，啟發了音源分離與注意力研究
- **語音神經義肢**：從運動皮質解碼想說的話，見 [腦機介面](../../../brain-mind/bci/index.md)

## 倫理風險

深偽語音詐騙、未經同意的聲音複製、配音員權益。對策：語音浮水印、活體偵測、法規（見 [法規與治理](../../../society/governance/index.md)）。

## 學習資源

- Hugging Face Audio Course
- [SpeechBrain](https://speechbrain.github.io/)、[ESPnet](https://github.com/espnet/espnet)、[NeMo](https://github.com/NVIDIA/NeMo)
- 李宏毅《Deep Learning for Human Language Processing》
