# 社會科學與人文學

## 計算社會科學

- **文本即資料**：以主題模型、嵌入向量與 LLM，衡量演說、新聞與社群媒體中的意識形態、情緒、框架與政策立場
- **網路分析**：社會關係、資訊與錯誤資訊的擴散
- **數位足跡資料**：移動軌跡、網路行為、行政紀錄
- **預測與解釋**：Fragile Families Challenge 顯示，即使有豐富資料與機器學習，人生結果仍然幾乎無法預測（Salganik et al., 2020, *PNAS*）——這對預測性的政策工具是發人深省的教訓
- **LLM 作為標註者**：零樣本的 LLM 編碼在許多任務上能與群眾外包工作者相當或更好（Gilardi et al., 2023），但必須針對每項任務加以驗證，而且可能編碼了偏見

## 模擬人與社會

- **矽樣本**：以人口統計背景設定 LLM，以近似調查回應（Argyle et al., 2023）；結果因族群與問題而異，並且低估了變異與少數意見
- **以 LLM 代理人為基礎的代理人模型**：Generative Agents（Park et al., 2023），以及後來根據訪談模擬 1,000 位真人態度的研究（Park et al., 2024）
- **用途**：試辦調查與實驗、探索假說；**不能**取代真實的受試者

## 經濟學

- 用於處理效應的因果機器學習（雙重／去偏機器學習、因果森林）
- 以衛星影像與替代資料進行即時估計（例如以夜間燈光與日間影像繪製貧窮地圖，Jean et al., 2016）
- AI 對經濟的影響：見[經濟與就業](../../society/economics/index.md)

## 政治學與公共政策

- 衡量極化、宣傳與審查
- 說服研究：在一項大型研究中，個人化的 AI 對話降低了對陰謀論的相信程度（Costello, Pennycook & Rand, 2024）
- 政府中的演算法決策在錯誤未被檢查時可能造成嚴重傷害

## 數位人文

- 檔案的 OCR 與手寫文字辨識（Transkribus）
- 古代文本的解讀與修復：用於希臘銘文的 Ithaca（Assael et al., 2022）
- 文體計量與作者歸屬
- 對數百萬本書、圖像與電影的文化分析
- 瀕危語言的翻譯與復振

### Ithaca：優先修復信心最高的缺字位置

Ithaca 的文字修復輸出頭根據銘文上下文預測缺失字元。其非循序束搜尋（beam search）依照信心選擇缺字位置，而非要求所有缺字都由左至右填入。原研究的束寬為 100，並向歷史學家呈現排名前 20 的解碼修復假設。[^ithaca-restoration]

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="可水平捲動的教學圖" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/ithaca-confidence-restore-still.svg" width="640" data-motion-src="../../assets/concept-animations/ithaca-confidence-restore-motion.svg" data-still-src="../../assets/concept-animations/ithaca-confidence-restore-still.svg" alt="三個缺字位置的示意信心分數為 0.55、0.90、0.70。先將 B 填入第二個位置；重新計算信心後選擇第一個位置，最後填入第三個位置，得到 A B C。">
</div>

*原創教學動畫，CC BY-SA 4.0。* 每個數字代表尚未填入的位置中，假設最佳候選字元的信心分數。橘框標示信心最高的缺字位置；綠色字元代表已填入的結果。第二個位置填入 B 後，重新計算其他缺字的信心，因此接著選擇第一個位置，最後才是第三個位置。圖中只展示一條示意束搜尋路徑，並非完整束搜尋或 Ithaca 的實測執行紀錄。實際搜尋會保留替代假設，高模型分數也不能證明修復結果在歷史上正確。歷史學家仍須以獨立的文本與考古證據比較候選結果。

在 MkDocs 網站使用 **播放／暫停**，窄螢幕可水平捲動。GitHub 提供[靜態 SVG 預覽](../../assets/concept-animations/ithaca-confidence-restore-still.svg)。

### Ithaca：以日期區間而非單一年份表示監督訊號

在年代歸屬任務中，Ithaca 預測以十年為一區間的類別機率分布。年代標註可能是一段範圍，而不是某個已知年份；原論文將跨越數個十年的標註範圍表示為分配至所涵蓋區間的機率質量。[^ithaca-dates]

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="可水平捲動的教學圖" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/ithaca-date-interval-still.svg" width="640" data-motion-src="../../assets/concept-animations/ithaca-date-interval-motion.svg" data-still-src="../../assets/concept-animations/ithaca-date-interval-still.svg" alt="兩張長條圖使用相同機率尺度。110 至未滿 140 年的區間涵蓋三個十年區間，各分配三分之一目標機率；125 年的單點標註則將所有目標機率分配至 120 至未滿 130 年的區間。">
</div>

*原創教學動畫，CC BY-SA 4.0。* 示意區間 [110, 140) 涵蓋三個十年區間，各分配三分之一目標機率，其餘區間為零。單點日期 125 年則將所有目標機率分配至 [120, 130) 區間。兩種目標機率總和皆為一；長條逐漸增高只是展示目標向量的建構，並非銘文的時間演進或最佳化軌跡。目標分布用來編碼年代標註，預測分布則是模型的輸出。標註範圍與預測分布的平均值都無法確立精確的歷史年代。圖中日期及機率為教學示意，並非 Ithaca 的實測預測。

在 MkDocs 網站使用 **播放／暫停**，窄螢幕可水平捲動。GitHub 提供[靜態 SVG 預覽](../../assets/concept-animations/ithaca-date-interval-still.svg)。

## 方法上的提醒

- 以人工編碼的黃金標準驗證測量結果
- 在著名文本上使用 LLM 時，留意訓練資料的污染
- 為了可重現性，記錄提示與模型版本；封閉模型會無聲地改變
- 考量網路爬取與同意的倫理問題

## 關鍵方法

下列三種方法與本頁最相關。每一項都連結到解釋該方法的頁面。

- [Transformer](../../theory/models/transformer/attention-is-all-you-need/index.md)：上文文字資料與標註工具背後的架構（Vaswani et al., 2017）。
- [InstructGPT 與 RLHF](../../theory/models/llm/instructgpt-rlhf/index.md)：可作為零樣本標註器的指令遵循模型（Gilardi et al., 2023）。
- [代理人](../../theory/models/agents/index.md)：用於模擬個人與社會的 LLM 代理人（Park et al., 2023；Park et al., 2024）。

## 參考文獻

### 開創性論文

- Salganik et al. (2020). Measuring the predictability of life outcomes with a scientific mass collaboration. *PNAS*. https://doi.org/10.1073/pnas.1915006117 — Fragile Families 挑戰，顯示預測生命結果的侷限。
- Gilardi et al. (2023). ChatGPT outperforms crowd workers for text-annotation tasks. *PNAS*. https://doi.org/10.1073/pnas.2305016120 — 比較 ChatGPT 零樣本標註與群眾工作者的結果。
- Argyle et al. (2023). Out of One, Many: Using Language Models to Simulate Human Samples. *Political Analysis*. https://doi.org/10.1017/pan.2023.2 — 以人口背景條件化語言模型，模擬調查樣本。
- Park et al. (2023). Generative Agents: Interactive Simulacra of Human Behavior. arXiv. https://arxiv.org/abs/2304.03442 — 在模擬小鎮中會規劃與記憶的 LLM 代理人。
- Park et al. (2024). LLM Agents Grounded in Self-Reports Enable General-Purpose Simulation of Individuals. arXiv. https://arxiv.org/abs/2411.10109 — 以訪談紀錄模擬個人，並比對其調查回答。
- Jean et al. (2016). Combining satellite imagery and machine learning to predict poverty. *Science*. https://doi.org/10.1126/science.aaf7894 — 以衛星影像與機器學習預測貧窮。
- Costello, Pennycook & Rand (2024). Durably reducing conspiracy beliefs through dialogues with AI. *Science*. https://doi.org/10.1126/science.adq1814 — 與 AI 對話，在大規模實驗中持久降低陰謀論信念。
- Assael et al. (2022). Restoring and attributing ancient texts using deep neural networks. *Nature*. https://doi.org/10.1038/s41586-022-04448-z — Ithaca，用於修復與定年希臘銘文的神經網路。

### 綜述與教科書

- Ziems et al. (2024). Can Large Language Models Transform Computational Social Science? *Computational Linguistics*. https://doi.org/10.1162/coli_a_00502 — 回顧大型語言模型如何用於計算社會科學。

[^ithaca-restoration]: Assael et al.（2022），https://doi.org/10.1038/s41586-022-04448-z — 方法段落說明依信心排序的束搜尋與修復假設排序。
[^ithaca-dates]: Assael et al.（2022），https://doi.org/10.1038/s41586-022-04448-z — 說明年代類別機率分布與十年區間的目標編碼。
