---
related:
  - engineering/evaluation
  - reference/datasets
tags:
  - evaluation
  - benchmarks
  - language
---

# MMLU

MMLU（Massive Multitask Language Understanding）以選擇題測量知識與問題解決能力，涵蓋 57 個科目，包括國中程度的數學、美國歷史、電腦科學與法律（Hendrycks et al., 2021）。

## 任務與資料

每題有四個選項，模型要選出一個。科目涵蓋理工、人文、社會科學與專業領域。好的表現需要豐富的世界知識，也需要解題能力（Hendrycks et al., 2021）。

## 協定與指標

指標是所有題目的**準確率**，通常也會報告各科目的平均。結果多半是在提示詞中附上少數範例後取得。提示詞的細微變動，或作答字母的擷取方式，都可能改變分數，因此必須報告協定。指標說明見[準確率](../../metrics/classification/accuracy.md)。

### 視覺解讀：逐題加權與科目等權準確率

<div role="region" tabindex="0" aria-label="可使用鍵盤聚焦並水平捲動的教學圖" style="max-width:100%;overflow-x:auto;">
  <img data-source-asset-urls src="../../../../assets/concept-animations/mmlu-aggregation-reversal-still.svg" data-motion-src="../../../../assets/concept-animations/mmlu-aggregation-reversal-motion.svg" data-still-src="../../../../assets/concept-animations/mmlu-aggregation-reversal-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="兩個模型回答八題；科目等權時 X 勝出，逐題等權時 Y 勝出。">
</div>

MMLU 原始評估程式先串接各科目的逐題正誤指標，再取平均。[^mmlu-aggregation] 考慮題數分別為 2 與 6 的兩個科目。模型 X 分別答對 2/2 與 2/6 題；模型 Y 分別答對 0/2 與 5/6 題。動畫以固定的最終分母 8 累積答對數，因此中間百分比是部分貢獻，並非僅針對已揭露題目計算的準確率。逐題平均分別為 4/8 = 50% 與 5/8 = 62.5%；科目等權平均分別為 (1 + 1/3)/2 = 66.7% 與 (0 + 5/6)/2 = 41.7%。即使答案不變，排名仍會反轉，因此報告分數時必須說明加權方式。以上皆為人工教學算例，並非基準實測結果。 網站可用播放／暫停（Enter／Space），窄螢幕可水平捲動。

[GitHub 靜態預覽](../../../../assets/concept-animations/mmlu-aggregation-reversal-still.svg) · [完整動態 SVG](../../../../assets/concept-animations/mmlu-aggregation-reversal-motion.svg). *原創教學圖，CC BY-SA 4.0。*

## 它能說明什麼

發表時，多數模型的分數接近隨機猜測。最大的 GPT-3 平均比隨機猜測高出近 20 個百分點，但在每個科目上仍遠低於專家的準確率。作者也發現，模型常常不知道自己答錯了（Hendrycks et al., 2021）。

## 限制

- **飽和。** 現在模型在 MMLU 上的分數已超過 90%，因此它對前沿進展的衡量能力有限（Phan et al., 2025）。
- **標籤錯誤。** Gema et al.（2024）指出部分題目有錯誤或含義模糊，因此低於 100% 的上限不一定反映模型能力。
- **選擇題格式。** 四個選項意味著猜中的機率為四分之一，這種格式獎勵辨認而非生成。

## 後繼基準

[人類的最後考試](hle.md) 被設計為更困難的封閉式後繼基準。[GPQA](gpqa.md) 則針對研究所程度的科學題目，這些題目難以靠搜尋回答。

## 相關

- [語言家族概述](index.md) 比較各語言基準。
- [準確率](../../metrics/classification/accuracy.md) 是此基準使用的指標。

## 參考文獻

### 開創性論文

- Hendrycks, D. et al. (2021). *Measuring Massive Multitask Language Understanding*. ICLR. https://arxiv.org/abs/2009.03300 — 介紹 57 科目的測試，並報告其第一批結果。
- Brown, T. B. et al. (2020). *Language Models are Few-Shot Learners*. arXiv. https://arxiv.org/abs/2005.14165 — 介紹用於在 MMLU 上評估大型模型的少樣本提示設定。

### 文章與文件

- Hendrycks, D. et al. *MMLU evaluation script*. https://github.com/hendrycks/test/blob/master/evaluate.py — 實作各科目準確率，以及所有科目逐題加權的整體平均。

- Gema, A. P. et al. (2024). *Are We Done with MMLU?* arXiv. https://arxiv.org/abs/2406.04127 — 審視此基準，並報告其中部分題目的錯誤與含義模糊。
- Phan, L. et al. (2025). *Humanity's Last Exam*. arXiv. https://arxiv.org/abs/2501.14249 — 指出模型在 MMLU 上已超過 90%，這也促成了它的後繼基準。

### 補充來源

- Srivastava, A. et al. (2022). *Beyond the Imitation Game: Quantifying and extrapolating the capabilities of language models*. arXiv. https://arxiv.org/abs/2206.04615 — 廣泛的基準集合，把 MMLU 與其他語言任務並列。

[^mmlu-aggregation]: Hendrycks, D. et al. *MMLU evaluation script*. https://github.com/hendrycks/test/blob/master/evaluate.py — 實作各科目準確率，以及所有科目逐題加權的整體平均。
