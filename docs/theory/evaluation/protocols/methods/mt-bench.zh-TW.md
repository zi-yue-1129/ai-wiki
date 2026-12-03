---
translation_reviewed: 2026-10-28
last_reviewed: 2026-10-28
related:
  - engineering/evaluation
  - theory/evaluation/protocols/methods/llm-as-judge.md
tags:
  - evaluation
  - protocols
  - llm-as-judge
aliases:
  - MT-Bench
  - 多輪對話評估基準
---

# MT-Bench

!!! info "屬於 LLM 作為評審"
    本方法頁隸屬於 [LLM 作為評審](llm-as-judge.zh-TW.md)。它詳細說明 MT-Bench 的評審研究；上層頁面則比較各種評審方法。

MT-Bench 是一組由 80 個多輪問題組成的基準。提出它的研究顯示，一個強大的語言模型評審這些問題的答案時，其一致性大致與人類專家相當。同一研究也記錄了這類評審會出現的偏誤；其採用的協定為交換答案順序的成對比較。

## 問題

開放式答案（例如對話中的一則回覆）沒有單一的正確字串可供比對。人工評分準確，但緩慢且昂貴；自動的詞彙重疊指標，又無法反映答案是否有幫助。問題在於：語言模型能否作為這類答案便宜且一致的評分者，以及它會犯哪些錯誤。

## 核心想法

以一個強大的模型作為評審，搭配固定的提示與固定的題目集。題目分為八類，每類十題：寫作、角色扮演、資訊擷取、推理、數學、程式設計、STEM 知識，以及人文與社會科學知識。每題都有第二回合，用來測試後續的回應能力。答案以成對方式比較，並交換順序；只有在兩種順序下判定一致時，才算數。否則，該次比較記為平手。

## 程序

1. 對每個題目，向待比較的各模型取得一則答案。
2. 把題目與兩則標示為 A 與 B 的答案交給評審，並要求其給出判定。
3. 以相反的答案順序重做一次比較。
4. 只有在兩種順序都支持同一答案時，才計為勝出；否則計為平手。
5. 把各題的判定彙總成排名，例如使用 [Elo 評分與競技場](elo-rating.zh-TW.md) 中的方法。

## 答案順序交換與判定對應動畫

<div role="region" tabindex="0" aria-label="可水平捲動的教學圖" style="width:100%;overflow-x:auto">
  <img data-source-asset-urls src="../../../../assets/concept-animations/mt-bench-order-swap-still.svg" data-motion-src="../../../../assets/concept-animations/mt-bench-order-swap-motion.svg" data-still-src="../../../../assets/concept-animations/mt-bench-order-swap-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="交換兩則答案的位置，將評審選中的位置映射回原始答案身分。">
</div>

兩組人工設定的例子彼此獨立。第一組中，評審依序選擇位置 1 與 2，兩者皆對應答案 A；第二組則兩次都選擇位置 1，分別對應 A 與 B。依 Zheng et al. (2023) 所描述的保守成對評審協定，第一組判定 A 勝出，第二組記為平手。這裡的平手反映交換順序後的判定不一致，不代表兩則答案品質相等；交換順序也不能保證判定正確或消除其他偏誤。圖中為教學設定的判定，並非評審模型實測結果。

網站可用鍵盤操作播放／暫停按鈕，窄螢幕可水平捲動；偏好減少動態效果時保留靜態圖。[完整動畫 SVG](../../../../assets/concept-animations/mt-bench-order-swap-motion.svg) · [GitHub 可讀靜態回退](../../../../assets/concept-animations/mt-bench-order-swap-still.svg)。*原創教學圖，CC BY-SA 4.0。*

## 結果

與人類專家評分者的一致程度如下（Zheng et al., 2023，表 5(a)，第一回合）：

| 比較 | 含平手 | 不含平手 |
|---|---|---|
| GPT-4 對人類專家 | 66% | 85% |
| 人類專家彼此之間 | 63% | 81% |

第二回合（表 5(b)）的同一比較，GPT-4 與人類同樣為 66% 與 85%。在 Chatbot Arena 的投票中，GPT-4 與人類投票者的一致率為：含平手 64%，不含平手 87%（表 6）。

位置一致性是指評審在兩種順序下給出相同判定的比率。以預設提示計算，GPT-4 為 65.0%，GPT-3.5 為 46.2%（表 2）。作者報告了以下緩解方法，但每項都只在小型測試集上驗證，因此數字只能作為參考：

- 少樣本評審把 GPT-4 的一致性從 65.0% 提高到 77.5%，而 API 成本約為四倍。
- 思維鏈提示與參考答案引導的評分，把一組數學測試（20 次比較，表 4）的失敗率從 14/20 降至 6/20 與 3/20。
- 經過微調的 Vicuna-13B 評審達到 65.0% 的一致性；零樣本基準在表 15 為 15.0%（附錄正文則寫 16.2%）。其與人類的一致率在含平手時為 56.8%。

## 已知偏誤

- **位置偏誤。** 評審的判定可能因兩則答案的順序改變而改變，前述的一致性數字即是證據。交換順序並只計入一致的判定，是論文採用的協定。
- **冗長偏誤。** 在對 23 則答案進行的「重複列表」測試中，Claude-v1 的失敗率為 91.3%，GPT-3.5 為 91.3%，GPT-4 為 8.7%。
- **自我增強。** GPT-4 讓自己的答案在勝率上高出 10%，Claude-v1 則高出 25%。作者表示，這些資料無法確定地證明此偏誤。
- **參考答案。** 在表 4 的數學測試中，預設提示的失敗次數為 20 次中的 14 次；加入參考答案引導後降為 3 次。

## 限制

- 題目集有 80 題，因此一致性數字帶有抽樣的不確定性。
- - 結果描述的是 2023 年測試的評審。託管的評審模型會隨時間改變，因此任何新結果都需要自己的一致性檢查。

## 關聯

- 評審協定本身，以及其他評審方法，見[LLM 作為評審](llm-as-judge.zh-TW.md)頁面。
- 自動評審的長度偏誤，以及 AlpacaEval 所用的修正，見[長度控制 AlpacaEval](length-controlled-alpacaeval.zh-TW.md)。
- 由成對判定為多個模型排名，見[Elo 評分與競技場](elo-rating.zh-TW.md)。
- 評審也是一種以模型為基礎的評估，其應用層面的指引見[評估與基準](../../../../engineering/evaluation/index.zh-TW.md)。

## 開放問題

- 人類評分的一致性，在其他語言、領域與任務類型中能保持多少？
- 能否訓練評審減少位置與冗長偏誤，同時不大幅增加成本？
- 當人類評分小組本身對哪個答案較好有分歧時，應如何為評審打分？

## 參考文獻

### 開創性論文

- Zheng, L. et al. (2023). *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena*. NeurIPS Datasets and Benchmarks Track. https://arxiv.org/abs/2306.05685 — 提出 MT-Bench 與成對評審協定，並報告與人類的一致性及主要的評審偏誤。
- Chiang, W.-L. et al. (2024). *Chatbot Arena: An Open Platform for Evaluating LLMs by Human Preference*. arXiv. https://arxiv.org/abs/2403.04132 — 描述眾包的成對競技場，MT-Bench 評審即以其投票作為比較對象。
- Wang, P. et al. (2023). *Large Language Models are not Fair Evaluators*. arXiv. https://arxiv.org/abs/2305.17926 — 顯示候選答案的順序，會改變 LLM 評估者偏好的答案。
- Liu, Y. et al. (2023). *G-Eval: NLG Evaluation using GPT-4 with Better Human Alignment*. arXiv. https://arxiv.org/abs/2303.16634 — 以思維鏈步驟與表單填寫進行 LLM 評分；報告其與人類在摘要任務上的 Spearman 相關係數為 0.514。
- Dubois, Y. et al. (2024). *Length-Controlled AlpacaEval: A Simple Way to Debias Automatic Evaluators*. arXiv. https://arxiv.org/abs/2404.04475 — 顯示自動評審偏好較長的答案，並提出長度控制的勝率。
