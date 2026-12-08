---
status: complete
last_reviewed: 2026-10-28
---

# 啟發法與偏誤（Tversky & Kahneman，1974）

不確定情況下的判斷依賴少數啟發法，即代表性、可得性，以及錨定與調整。每一種都有用，但也都會產生系統性且可預測的錯誤。

## 概覽

人們經常要判斷事情有多可能、多常見，而往往沒有時間、資料或統計訓練來算出精確答案。他們的判斷受快速的心理捷徑所形塑；這些捷徑通常運作良好，但有時會以可預測的方式失準。Tversky 與 Kahneman 在 1974 年刊於《Science》的文章，提出三種這樣的捷徑，並說明每一種產生的典型錯誤。本文摘述了一個研究計畫，其中數個實驗在《Cognitive Psychology》的配套論文中有更完整的報告。

這項工作奠定了後來所謂「啟發法與偏誤」研究計畫的基礎，也引發了長期的辯論：這些捷徑是有缺陷的推理，還是以少量準確度換取大量速度的適應性工具？

## 關鍵概念

- **啟發法（heuristic）**：一種經驗法則，以較容易的問題取代困難的問題，從而快速得到答案。
- **代表性（representativeness）**：依照物件 A 與類別 B 的典型成員有多相似，來判斷 A 是否屬於 B。
- **可得性（availability）**：依照某類事件的實例想起來有多容易，來判斷該事件有多常見或多可能。
- **錨定與調整（anchoring and adjustment）**：從一個數字出發（通常是給定的數字），再由此調整。調整幅度通常不足。
- **基礎比率（base rate）**：某類別在母體中的先驗頻率。機率論要求它必須與關於個體的證據結合。
- **規範性答案（normative answer）**：機率論所給出的答案；實驗以此與人們的判斷相比較。

## 問題

在無法精確計算答案時，人們如何判斷機率與頻率？日常判斷中很少有時間或資料進行完整的統計分析，因此人們必須依賴較快速的途徑。問題在於，這條較快的途徑是否系統性地偏離，若是，偏向哪個方向。

## 核心想法

文章主張，在不確定情況下，人們依賴少數啟發法：

- **代表性**：當人們依照某物件或事件與某類別的相似程度，來判斷它是否屬於該類別時使用。
- **可得性**：當人們依照某類實例想起來的難易，來判斷該類別有多常見或某種發展有多合理時使用。
- **從錨點調整**：當人們從一個手邊可得的數值出發，做數值預測時使用。

這些啟發法經濟且通常有效，但會導致系統性且可預測的錯誤。理解這些啟發法及其產生的偏誤，可以改善不確定情境下的判斷。

## 方程式或演算法

實驗的規範性基準是貝氏定理，它給出在證據 B 之下事件 A 的機率：

$$P(A \mid B) = \frac{P(B \mid A)\, P(A)}{P(B)}$$

其中 $P(A)$ 即基礎比率。代表性傾向於忽略這一項，這正是「基礎比率忽視」之名的由來。此式是實驗用來比較的標準，並非文章用來建模判斷的公式。

文章把代表性判斷描述為一個程序：

1. 閱讀對某個個體或事件的描述。
2. 把描述與每個候選類別的刻板印象相比較。
3. 挑出描述與其刻板印象最吻合的類別。
4. 直接以該類別作為答案，而不依該類別在母體中的常見程度加權。

第 4 步正是偏誤產生之處。當基礎比率應該發揮作用時，此方法卻忽略了它。

### 教學動畫：樣本數與尾端機率

<div class="concept-motion-scroll" tabindex="0" role="region" aria-label="教學動畫：樣本數與尾端機率">
<img data-source-asset-urls src="../../../assets/concept-animations/heuristics-sampling-variation-still.svg" data-motion-src="../../../assets/concept-animations/heuristics-sampling-variation-motion.svg" data-still-src="../../../assets/concept-animations/heuristics-sampling-variation-still.svg" width="640" alt="四次與十六次公平硬幣投擲的精確抽樣分布；正面比例至少 0.75 的橘色機率質量依序累加到下方長條。">
</div>

[靜態預覽](../../../assets/concept-animations/heuristics-sampling-variation-still.svg)

Tversky 與 Kahneman（1974，第 1125 頁）以兩所醫院的比較討論忽略樣本數的現象。這裡另用獨立公平硬幣投擲作為數學算例：正面次數 K 服從試驗數為 n、成功機率為 0.5 的二項分布，樣本比例為 K/n。每根直條代表機率質量，而非機率密度。兩個分布的平均比例皆為 0.5，標準差分別為 0.25（n = 4）與 0.125（n = 16）。橘色直條標出 K/n ≥ 0.75 的結果，其機率質量依序累加至下方長條，兩組共用 0–40% 尺度。四次投擲的尾端機率為 5/16 = 31.25%；十六次則為 2517/65536 ≈ 3.84%。在這個特定極端比例下，小樣本更容易達到該門檻。這些精確機率是硬幣模型的示意算例，不是原始醫院資料或受試者判斷，也未指定心理運作機制。

在 MkDocs 網站可使用 **播放／暫停**（聚焦後按 Enter 或空白鍵）；偏好減少動態效果時保留靜態圖。窄螢幕可聚焦圖表區域後水平捲動。GitHub 讀者可開啟上方靜態預覽。原創圖示採 **CC BY-SA 4.0** 授權。

### 教學動畫：相同證據、不同先驗

<div class="concept-motion-scroll" role="region" tabindex="0" aria-label="水平捲動教學動畫" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img data-source-asset-urls="true" src="../../../assets/concept-animations/heuristics-prior-cue-still.svg" data-motion-src="../../../assets/concept-animations/heuristics-prior-cue-motion.svg" data-still-src="../../../assets/concept-animations/heuristics-prior-cue-still.svg" alt="兩組各有 100 人，工程師分別占 70 人與 30 人。相同線索匹配 80% 的工程師與 40% 的律師，匹配者中的工程師比例分別為 56/68 與 24/52。" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。* Tversky 與 Kahneman（1974，第 1124–1125 頁）的工程師與律師實驗改變先驗組成，同時維持人物描述不變。這個合成算例以 E 表示工程師、L 表示律師。兩組人口分別由 70 名 E 與 30 名 L、30 名 E 與 70 名 L 組成。假設相同線索在 E 與 L 中出現的條件機率分別為 0.8 與 0.4。依照這些比例縮減先驗長條，第一組留下 56 名 E 與 12 名 L，第二組留下 24 名 E 與 28 名 L。將保留的機率質量正規化後，E 的後驗機率分別為 56/68 ≈ 82.4% 與 24/52 ≈ 46.2%。兩組線索的概似比均為 2；忽略先驗便無法反映這項差異。長條變化是在確切計算狀態之間插值，不代表個人的連續判斷過程。人口組成對應原研究設計，但線索機率及後驗計算為示意，並非實驗判斷或實測概似。

在 MkDocs 網站使用播放／暫停（控制項取得焦點後按 Enter 或 Space）；減少動態效果偏好會保留靜態圖。窄螢幕可聚焦圖表區域後使用方向鍵或觸控水平捲動。GitHub 讀者可直接開啟[靜態預覽](../../../assets/concept-animations/heuristics-prior-cue-still.svg)。

### 教學動畫：沒有處置時的平均數迴歸

<div class="concept-motion-scroll" role="region" tabindex="0" aria-label="水平捲動教學動畫" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img data-source-asset-urls="true" src="../../../assets/concept-animations/heuristics-repeat-regression-still.svg" data-motion-src="../../../assets/concept-animations/heuristics-repeat-regression-motion.svg" data-still-src="../../../assets/concept-animations/heuristics-repeat-regression-still.svg" alt="依第一次分數 70 或 30 篩選的兩組，第二次分數均可能為 30、50 或 70，各有三分之一機率，因此條件平均值皆為 50。" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。* Tversky 與 Kahneman（1974，第 1127 頁）討論平均數迴歸如何使人誤判回饋效果。假設真實分數固定為 50，每次測量的獨立誤差為 −20、0 或 +20，三者等機率。依第一次觀測分數篩選 70 分與 30 分兩組。藍色分支逐步揭露兩組第二次測量的三種等機率結果（30、50、70）；橘色虛線連接初始分數與第二次測量的條件期望值 50。即使沒有任何處置或能力變化，高分組的期望差異仍為 −20，低分組則為 +20。線段表示可能結果及條件期望值，不代表測量期間的連續軌跡，也不保證每個人都會向平均值移動。這些分數為人工算例，並非原始研究資料；若能力存在持續的個體差異或測量誤差相關，迴歸幅度可能不同。

在 MkDocs 網站使用播放／暫停（控制項取得焦點後按 Enter 或 Space）；減少動態效果偏好會保留靜態圖。窄螢幕可聚焦圖表區域後使用方向鍵或觸控水平捲動。GitHub 讀者可直接開啟[靜態預覽](../../../assets/concept-animations/heuristics-repeat-regression-still.svg)。

## 結果

判斷會朝可預測的方向偏離規範性答案。以下是 1974 年文章及其配套研究中的例子：

- **基礎比率。** 在工程師與律師的研究中，對同一份個人描述所做的機率判斷，幾乎相同，無論群體是 70 位工程師與 30 位律師，或是反過來。貝氏定理要求這兩種條件應有明顯差異。當描述不含診斷性資訊時，受試者給出的機率約為 .5，無論工程師佔群體的 70% 或 30%，而非使用基礎比率。
- **樣本大小。** 在 1972 年關於主觀抽樣分布的研究中，樣本大小為 10、100 或 1000 對主觀抽樣分布沒有影響，儘管較大的樣本較為可靠。
- **錨定。** 受試者先轉動一個幸運輪，指針停在 10 或 65，然後估計聯合國中非洲國家所佔的百分比。以 10 為錨點的組，中位數估計為 25；以 65 為錨點的組，中位數估計為 45。即使以準確度計酬，這種效應也沒有減弱。
- **可得性。** 以 *r* 開頭的單字被判斷為比第三個字母是 *r* 的單字更常見，即使有些子音實際上在第三位出現得更頻繁。名人名單中若某性別的名人較多，受試者就判斷名單中該性別的人也較多。

## 限制

啟發法是以文字描述，並非形式化模型。文章沒有說明每種啟發法確切適用於何時，因此必須從人們所犯的錯誤中推斷他們使用的是哪一種。許多實驗使用簡短的假設性問題，未必能反映真實情境中的判斷。

後來的研究對偏誤框架提出了挑戰。Gigerenzer 與 Gaissmaier（2011）把啟發法描述為忽略部分資訊的高效認知過程，並主張在某些環境中，較少的資訊與運算反而能提高準確度。依此觀點，許多啟發法是適應性的，而不只是有偏誤。這場辯論尚無定論，本文也未解決。

## 關鍵方法

以下簡要比較與本主題相關的幾種代表性說法：

- **代表性**（Kahneman & Tversky，1972）：依照與某類別的相似程度判斷。它能解釋基礎比率與樣本大小的忽視，但不能涵蓋所有的誤判情形。
- **可得性**（Tversky & Kahneman，1973）：依照想起實例的難易判斷頻率。它能解釋由生動、近期或易於想像的事件所引發的錯誤。
- **錨定與調整**（Tversky & Kahneman，1974）：從手邊可得的數字出發，調整不足。它能解釋任意的起始值如何影響估計。
- **快速節儉式啟發法**（Gigerenzer & Gaissmaier，2011）：對同樣捷徑的另一種解讀，以其在特定環境中的準確度來評判，而非以偏離機率論的程度來評判。
- 規範性基準是[貝氏推論](../../../theory/paradigms/probabilistic/index.md)，實驗以它作為正確判斷的標準。

## 連結

- 母頁：[認知科學](../index.md)
- 相關頁面：[打造像人一樣學習的機器](../building-machines-like-people/index.md)，主張類人機器需要因果與直覺的結構，這與人的捷徑為何會出錯有關。
- [心理學](../../psychology/index.md)提供判斷的更廣泛實證背景，[決策與獎賞](../../decision-reward/index.md)則說明判斷如何影響選擇。
- [機率方法](../../../theory/paradigms/probabilistic/index.md)說明貝氏推理，即貫穿各實驗的規範性標準。

## 應用

- **醫療與風險判斷。** 診斷需要把某種疾病的基礎比率與檢驗證據結合。1974 年所描述的基礎比率忽視，說明了為何臨床人員與病人可能誤讀陽性結果。
- **預測與風險認知。** 可得性說明了為何近期的意外等生動事件，會使風險看起來比其實際頻率更大（Tversky & Kahneman，1973）。
- **數值估計。** 錨定的結果顯示，即使以準確度計酬，任意的起始值仍會左右估計（Tversky & Kahneman，1974）。
- **機器學習。** 以相似性判斷與以明確先驗推理之間的對比，是[Lake 等人的頁面](../building-machines-like-people/index.md)要求學習系統採用結構化、機率性模型的原因之一。

## 未解問題

- 啟發法何時會產生錯誤，何時又是適應性的？Gigerenzer 與 Gaissmaier（2011）提出一種答案，但問題尚未解決。
- 訓練能在多大程度上消除基礎比率忽視與錨定，而效果能否延續到實驗室之外？
- 三種啟發法能否被轉化為形式化模型，以預測人在特定情境下會使用哪一種？
- 哪些腦部歷程實現了代表性與可得性，它們是否不同於計算機率的歷程？

## 參考文獻

### 開創性論文

- Tversky, A. & Kahneman, D. (1974). Judgment under Uncertainty: Heuristics and Biases. *Science*. https://doi.org/10.1126/science.185.4157.1124 — 提出代表性、可得性，以及錨定與調整，並說明各自產生的系統性錯誤。
- Kahneman, D. & Tversky, A. (1972). Subjective probability: A judgment of representativeness. *Cognitive Psychology*. https://doi.org/10.1016/0010-0285(72)90016-3 — 顯示主觀抽樣分布會忽略樣本大小，這是依代表性判斷的結果。
- Tversky, A. & Kahneman, D. (1973). Availability: A heuristic for judging frequency and probability. *Cognitive Psychology*. https://doi.org/10.1016/0010-0285(73)90033-9 — 提出可得性，並以字詞頻率、名人與錯覺相關的實驗加以說明。

### 綜述與教科書

- Gigerenzer, G. & Gaissmaier, W. (2011). Heuristic decision making. *Annual Review of Psychology*. https://doi.org/10.1146/annurev-psych-120709-145346 — 回顧作為高效認知過程的啟發法，它們在不確定環境中可以很準確。
- Gigerenzer, G. & Brighton, H. (2009). Homo heuristicus: Why biased minds make better inferences. *Topics in Cognitive Science*. https://doi.org/10.1111/j.1756-8765.2008.01006.x — 回顧較少資訊與運算反而能提高準確度的證據，這是偏誤觀點的主要替代說法。
