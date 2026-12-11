# 教育

## 概況

| 領域 | 例子 |
|---|---|
| 智慧型教學系統（ITS） | Cognitive Tutor／MATHia（源自 ACT-R）、ASSISTments、AutoTutor |
| LLM 家教 | Khanmigo，以及會引導而非直接給答案的聊天機器人「學習模式」 |
| 適性練習 | 知識追蹤、間隔重複（Duolingo、Anki） |
| 評量 | 自動作文評分、簡答題評分、程式碼回饋 |
| 教師支援 | 課程規劃、差異化教材、批改輔助 |
| 無障礙 | 語音轉文字、文字轉語音、翻譯、簡化文本 |
| 學習分析 | 輟學的早期預警、參與度儀表板 |

## 證據

- **人類一對一家教**效果非常顯著。Bloom 的「2 sigma 問題」（1984）設定了讓團體教學達到一對一家教效果的目標（Bloom, 1984）
- **智慧型教學系統**平均帶來中等程度的學習成效（VanLehn, 2011；Kulik & Fletcher, 2016）
- **LLM 家教**：一項物理課程的隨機試驗發現，依教學最佳實務設計的 AI 家教，比課堂主動學習產生更大的學習成效（Kestin et al., 2025）
- **不加結構的 LLM 使用可能有害**：高中生在無限制使用 GPT-4 時，練習成績較好，但拿掉工具後考試成績變差；家教式的版本則減輕了這種傷害（Bastani et al., 2025, *PNAS*）

## 方法

- **知識追蹤**：貝氏知識追蹤（以隱藏馬可夫模型描述掌握程度）、深度知識追蹤（RNN／Transformer）
- **題目反應理論**用於適性測驗
- **間隔重複**的排程器以遺忘曲線建模（FSRS、SuperMemo）——見[記憶與學習](../../brain-mind/memory-learning/index.md)
- **教學導向的提示與微調**：蘇格拉底式提問、暫時不給答案、檢查理解程度（例如 LearnLM）

### 貝氏知識追蹤：先更新觀測證據，再更新學習狀態

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="可水平捲動的教學圖" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/bkt-observe-learn-still.svg" width="640" data-motion-src="../../assets/concept-animations/bkt-observe-learn-motion.svg" data-still-src="../../assets/concept-animations/bkt-observe-learn-still.svg" alt="連續兩次作答更新掌握機率。答對使先驗 0.40 更新至後驗 0.75，學習後為 0.80；答錯使 0.80 更新至 0.33，學習後為 0.47。">
</div>

*原創教學動畫，CC BY-SA 4.0。* 傳統單一技能的貝氏知識追蹤模型（[Corbett 與 Anderson](https://doi.org/10.1007/BF01099821)）將技能掌握表示為二元隱藏狀態。未掌握仍可能猜對（guess），已掌握仍可能失誤答錯（slip）。先依作答觀測使用貝氏法則更新掌握機率，再以獨立的狀態轉移描述學習機會。設先驗為 0.40、失誤機率 0.10、猜對機率 0.20、學習機率 0.20，答對後的後驗為 0.75：掌握狀態的似然加權機率質量為 0.36，總質量為 0.48。學習轉移使剩餘未掌握機率的 20% 轉為掌握，因此得到 0.80。以此作為下一次先驗，答錯後的後驗為 0.08 / (0.08 + 0.16) = 1/3，學習轉移後約為 0.47。此例假設無遺忘且參數固定。長條依序揭露計算結果，而非觀測到的學習軌跡；數值為合成示例，並非學習者的實測估計值。

在 MkDocs 網站使用 **播放／暫停** 檢視各階段；GitHub 提供[靜態 SVG 預覽](../../assets/concept-animations/bkt-observe-learn-still.svg)。

### 適性測驗：試題資訊量隨能力估計而變

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="可水平捲動的教學圖" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/irt-adaptive-item-information-still.svg" width="640" data-motion-src="../../assets/concept-animations/irt-adaptive-item-information-motion.svg" data-still-src="../../assets/concept-animations/irt-adaptive-item-information-still.svg" alt="三條單參數邏輯斯試題資訊量曲線分別在難度 -2、0、2 達峰值。能力估計從 0 移至 2 時，最大資訊量的試題從 B 變為 C。">
</div>

*原創教學動畫，CC BY-SA 4.0。* 在鑑別度為 1 的 Rasch 式單參數邏輯斯模型中，答對機率是能力減去試題難度後的邏輯斯函數值。二元作答的費雪資訊量為答對機率與其補數的乘積，因此能力等於難度時達到最大值 0.25。若可選試題 A、B、C 的難度分別為 -2、0、2，能力估計為 0 時 B 的資訊量最高，估計為 2 時則為 C。移動的指標用於比較不同假設能力估計下的三條曲線，並非能力估計演算法的運算結果；能力為 1 時 B 與 C 的資訊量相同。實際電腦化適性測驗還可能限制試題曝光與內容涵蓋，僅以最大資訊量選題並不是完整的測驗策略（[Eggen 與 Verschoor，2006](https://doi.org/10.1177/0146621606288890)）。參數均為合成示意，非經校準的題庫或學習者實測結果。

在 MkDocs 網站使用 **播放／暫停** 檢視各階段；GitHub 提供[靜態 SVG 預覽](../../assets/concept-animations/irt-adaptive-item-information-still.svg)。

## 對 AI 工具的學習科學啟示

| 原則 | 意涵 |
|---|---|
| 提取練習、間隔、交錯學習 | 出測驗並分散安排，而不只是解釋 |
| 合意的困難 | 有成效的掙扎勝過立即的答案 |
| 認知負荷理論 | 把資訊切分成小塊；初學者需要範例解題 |
| 後設認知 | 提示學習者解釋並自我評估 |
| 回饋的時機與具體性 | 針對錯誤給予即時、有針對性的回饋 |
| 動機與歸屬感 | 人際關係仍然是核心 |

## 風險

- **學術誠信**：AI 文本偵測器並不可靠，而且對非母語寫作者有偏見（Liang et al., 2023）；應改為重新設計評量方式
- **認知卸載**與技能退化
- 解釋中的**幻覺內容**
- **兒童資料的隱私**（FERPA、COPPA、GDPR）
- **公平性**：裝置、網路與付費工具的取得不平等
- 自動評分中的**偏見**

## 關鍵方法

下列兩種方法與本頁最相關。每一項都連結到解釋該方法的頁面。

- [Transformer](../../theory/models/transformer/attention-is-all-you-need/index.md)：用於深度知識追蹤的序列模型，依學習者的歷史預測其下一個回答（Vaswani et al., 2017）。
- [InstructGPT 與 RLHF](../../theory/models/llm/instructgpt-rlhf/index.md)：LLM 家教背後的訓練方法，可調整為引導而非直接給答案（Ouyang et al., 2022）。

## 參考文獻

### 開創性論文

- Corbett, A. T. & Anderson, J. R. Knowledge tracing: Modeling the acquisition of procedural knowledge. *User Modeling and User-Adapted Interaction*, 4, 253–278. https://doi.org/10.1007/BF01099821 — 以程式設計練習建模持續變動的技能掌握機率，並依據估計安排個人化習題順序。
- Eggen, T. J. H. M. & Verschoor, A. J. (2006). Optimal Testing With Easy or Difficult Items in Computerized Adaptive Testing. *Applied Psychological Measurement*. https://doi.org/10.1177/0146621606288890 — 研究單參數與雙參數邏輯斯題庫中的最大資訊量選題，以及不同難度目標的選題策略。

- Bloom (1984). The 2 Sigma Problem: The Search for Methods of Group Instruction as Effective as One-to-One Tutoring. *Educational Researcher*. https://doi.org/10.3102/0013189X013006004 — 設定了一對一家教優於團體教學的基準。
- Kestin et al. (2025). AI tutoring outperforms in-class active learning: an RCT introducing a novel research-based design in an authentic educational setting. *Scientific Reports*. https://doi.org/10.1038/s41598-025-97652-6 — 在物理課程中比較 AI 家教與課堂主動學習的隨機試驗。
- Bastani et al. (2025). Generative AI without guardrails can harm learning: Evidence from high school mathematics. *PNAS*. https://doi.org/10.1073/pnas.2422633122 — 無限制的 GPT-4 使用會損害考試成績，家教式版本可減輕傷害。
- Liang et al. (2023). GPT detectors are biased against non-native English writers. *Patterns*. https://doi.org/10.1016/j.patter.2023.100779 — 顯示 AI 文本偵測器會把非母語英文寫作誤判為機器生成。
- Vaswani, A. et al. (2017). *Attention Is All You Need*. NeurIPS. https://arxiv.org/abs/1706.03762 — 提出 Transformer，以多頭自注意力為核心。
- Ouyang, L. et al. (2022). Training language models to follow instructions with human feedback. NeurIPS. https://arxiv.org/abs/2203.02155 — InstructGPT，以人類偏好回饋進行指令微調。

### 綜述與教科書

- VanLehn (2011). The Relative Effectiveness of Human Tutoring, Intelligent Tutoring Systems, and Other Tutoring Systems. *Educational Psychologist*. https://doi.org/10.1080/00461520.2011.611369 — 比較人類家教、智慧型教學系統與其他教學系統的效果。
- Kulik & Fletcher (2016). Effectiveness of Intelligent Tutoring Systems. *Review of Educational Research*. https://doi.org/10.3102/0034654315581420 — 智慧型教學系統學習成效的統合分析。
