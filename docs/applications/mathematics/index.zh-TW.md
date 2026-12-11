# 數學與形式證明

AI 在數學中有兩種不同的用法。語言模型以自然語言解題與寫證明，答案可能錯誤且難以檢查。形式系統則以電腦可驗證的語言表達證明，因此模型的嘗試不是通過檢查，就是失敗。最新的進展結合了兩者。

## 概況

| 領域 | 方法 | 說明 |
|---|---|---|
| 形式定理證明 | Lean 等證明助手；對證明步驟進行搜尋與強化學習 | 通過檢查的證明是可靠的獎勵訊號 |
| 奧林匹亞幾何 | 提出輔助構造的語言模型，搭配符號演繹引擎 | AlphaGeometry（Trinh et al., 2024） |
| 奧林匹亞解題 | 以形式化題目做強化學習，以證明檢查器作為獎勵 | AlphaProof（Hubert et al., 2025） |
| 用於發現的程式搜尋 | 語言模型提出程式，評估器在迴圈中保留好的程式 | FunSearch（Romera-Paredes et al., 2024） |
| 語言模型的競賽數學 | 思維鏈推理、取樣與投票 | 以 MATH 與 GSM8K 基準衡量 |
| 猜想引導 | 學習模型提出規律，再由數學家證明 | Davies et al.（2021） |
| 符號計算 | 用於積分與微分方程的序列到序列模型 | Lample & Charton（2019） |

## 為什麼困難

- **驗證**：自然語言證明看起來可能很有說服力，實際上卻可能錯誤。形式證明可由機器檢查，但撰寫時需要形式語言與定義函式庫。
- **資料稀少**：形式證明語料遠少於網路文本，因此模型只能從合成題目與自己成功的證明中學習。
- **稀疏獎勵**：大多數證明嘗試都會失敗，學習訊號因此很少。
- **錯誤形式化**：形式證明可能正確地證明了與原意不同的命題。

## 結合搜尋與驗證的兩個例子

### 幾何證明的輔助構造

AlphaGeometry 在符號演繹未達目標時，由語言模型提出輔助構造，再交由符號引擎繼續演繹。[^math-auxiliary] 輔助構造擴充可用的幾何物件與關係，但構造本身並不是目標命題的證明。

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="可水平捲動的教學圖" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/math-auxiliary-parallel-proof-still.svg" width="640" data-motion-src="../../assets/concept-animations/math-auxiliary-parallel-proof-motion.svg" data-still-src="../../assets/concept-animations/math-auxiliary-parallel-proof-still.svg" alt="三角形 ABC 過 A 作 BC 的平行線；B、C 兩角的同色角弧出現在 A 的兩側，與 A 的內角共同形成平角。">
</div>

*原創教學動畫，CC BY-SA 4.0。* 過 A 作 BC 的平行線。B、C 的橘色與藍色內角分別等於 A 旁的對應內錯角，再加上 A 的綠色內角，三者恰好組成 180 度的平角。這個初等歐氏幾何證明示範新增構造如何提供可供演繹的關係，並非 AlphaGeometry 的實際執行紀錄，也不表示其引擎無法直接推得三角形內角和定理。實際系統會搜尋候選構造，由符號引擎檢查演繹，而非因語言模型提出構造就認定證明成立。

在 MkDocs 網站使用 **播放／暫停**，窄螢幕可水平捲動。GitHub 提供[靜態 SVG 預覽](../../assets/concept-animations/math-auxiliary-parallel-proof-still.svg)。

### FunSearch：評估程式執行結果，而非只有文字

在線上裝箱問題中，FunSearch 演化用來評分各箱子的優先順序函式，固定的裝箱演算法根據分數從可行箱子中選擇。評估器在指定輸入上執行候選程式並評分其裝箱結果；已評分程式可引導後續提案。[^math-packing]

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="可水平捲動的教學圖" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/math-funsearch-packing-heuristic-still.svg" width="640" data-motion-src="../../assets/concept-animations/math-funsearch-packing-heuristic-motion.svg" data-still-src="../../assets/concept-animations/math-funsearch-packing-heuristic-still.svg" alt="兩個容量十的箱子初始負載為四和六。依序到達的物件三、四、三，最佳適配放入第二、第一、第三箱；替代方案放入第一、第二、第一箱，分別使用三箱和兩箱。">
</div>

*原創教學動畫，CC BY-SA 4.0。* 兩種策略都從容量 10、負載分別為 4 與 6 的兩箱開始。最佳適配（best fit）選擇剩餘空間最小且能容納物件的既有箱子：大小 3 放入第二箱、大小 4 放入第一箱，最後的大小 3 需要新箱。替代方案依序放入第一箱、第二箱、第一箱，恰好填滿原本兩箱。每個物件到達時立即分配，不重新搬移先前物件。替代路徑是可行的教學算例，並非 FunSearch 實際發現的函式，也不代表對某資料分布的效能。實際搜尋須在多個輸入上評估優先順序函式、排除無效執行，並在未見過的案例上獨立檢驗泛化能力。

在 MkDocs 網站使用 **播放／暫停**，窄螢幕可水平捲動。GitHub 提供[靜態 SVG 預覽](../../assets/concept-animations/math-funsearch-packing-heuristic-still.svg)。

## 關鍵方法

- [思維鏈推理](../../theory/models/reasoning/chain-of-thought.md)：逐步的自然語言推理，是語言模型處理競賽數學的常用途徑。
- [測試時擴展](../../theory/models/reasoning/test-time-scaling.md)：推論時投入更多運算，對許多解法進行取樣或搜尋。
- [符號 AI、搜尋與規劃](../../theory/paradigms/symbolic-ai/index.md)：形式演繹與證明搜尋，是定理證明的古典一側，AlphaGeometry 把它與神經模型結合。
- [強化學習](../../theory/paradigms/reinforcement-learning/index.md)：從證明檢查器的判定中學習證明策略，AlphaProof 一類系統即是如此。

## 相關連結

- 機器學習所用的數學基礎見[數學](../../theory/math/index.md)頁。
- 形式證明與符號搜尋是本頁的理論面。見[符號 AI](../../theory/paradigms/symbolic-ai/index.md)。
- 人們如何建構證明、直覺從何而來，是[認知科學](../../brain-mind/cognitive-science/index.md)的研究對象。數學直覺也是 AI 引導發現所嘗試建模的問題之一。
- 競賽數學同時也是推理模型的基準，見[推理模型](../../theory/models/reasoning/index.md)。

## 應用

- 在 Lean 等證明助手中檢查與撰寫形式證明
- 協助數學家找出規律、檢驗猜想
- 軟體與硬體的自動驗證，使用的正是同一套證明技術
- 數學推理的教學與評量（見[教育](../education/index.md)）

## 風險與限制

- **基準污染**：公開競賽的題目可能已出現在訓練資料中，使分數被高估。
- **錯誤形式化**：對錯誤命題做出的機器檢查證明，是一種容易被忽略的失敗。
- **誇大宣稱**：奧林匹亞等級表現的報告，涵蓋的是經挑選的題目與特定的形式環境。
- **歸屬**：當發現來自程式搜尋時，結果的信用與理解需要分開處理。

## 開放問題

- 形式證明搜尋能否擴展到研究等級的數學，而那裡的形式函式庫仍然稀少。
- 數學家應如何引用、檢驗與信任有 AI 協助產生的結果。

## 參考文獻

### 開創性論文

- Hendrycks, D. et al. (2021). Measuring Mathematical Problem Solving With the MATH Dataset. arXiv. https://arxiv.org/abs/2103.03874 — 含逐步解答的競賽等級數學題基準，用於衡量語言模型的推理能力。
- Cobbe, K. et al. (2021). Training Verifiers to Solve Math Word Problems. arXiv. https://arxiv.org/abs/2110.14168 — 提出 GSM8K 基準，並訓練驗證器對取樣得到的解答排序。
- de Moura, L. & Ullrich, S. (2021). The Lean 4 Theorem Prover and Programming Language. *CADE 2021, Lecture Notes in Computer Science*. https://doi.org/10.1007/978-3-030-79876-5_37 — 介紹 Lean 4，是多數現行形式數學 AI 系統所用的證明助手。
- Trinh, T. H. et al. (2024). Solving olympiad geometry without human demonstrations. *Nature*. https://doi.org/10.1038/s41586-023-06747-5 — 以語言模型搭配符號演繹引擎，解決奧林匹亞幾何題。
- Romera-Paredes, B. et al. (2024). Mathematical discoveries from program search with large language models. *Nature*. https://doi.org/10.1038/s41586-023-06924-6 — 以語言模型提出程式、由評估器評分，產生新的數學構造。
- Hubert, T. et al. (2025). Olympiad-level formal mathematical reasoning with reinforcement learning. *Nature*. https://doi.org/10.1038/s41586-025-09833-y — 介紹 AlphaProof，以強化學習在 Lean 中學習證明形式化的奧林匹亞題。

### 綜述與教科書

- Davies, A. et al. (2021). Advancing mathematics by guiding human intuition with AI. *Nature*. https://doi.org/10.1038/s41586-021-04086-x — 展示學習模型如何提出猜想，再由數學家證明，涵蓋紐結理論與表示論。
- Lample, G. & Charton, F. (2019). Deep Learning for Symbolic Mathematics. arXiv. https://arxiv.org/abs/1912.01412 — 訓練序列到序列模型求解積分與微分方程。

[^math-auxiliary]: Trinh et al.（2024），https://doi.org/10.1038/s41586-023-06747-5 — 說明 AlphaGeometry 的輔助構造與符號演繹交替迴圈。
[^math-packing]: Romera-Paredes et al.（2024），https://doi.org/10.1038/s41586-023-06924-6 — 說明線上裝箱的程式演化與評估器評分。
