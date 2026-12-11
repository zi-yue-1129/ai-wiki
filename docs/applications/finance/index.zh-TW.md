# 金融

## 概況

| 領域 | 方法 | 說明 |
|---|---|---|
| 詐欺偵測 | 梯度提升樹、交易網路上的圖神經網路、異常偵測 | 最古老、也最成功的機器學習應用之一 |
| 信用評分與核保 | 邏輯迴歸、提升法；替代資料 | 受法規規範；不利決定必須附上理由 |
| 反洗錢（AML）／KYC | 網路分析、實體解析、文件 AI | 誤報率高是主要成本 |
| 演算法與量化交易 | 統計套利、機器學習訊號、用於下單執行的強化學習 | 訊噪比低；過度擬合與市場狀態改變是主要問題 |
| 造市與交易執行 | 最佳執行、強化學習、市場微結構模型 | |
| 風險管理 | 壓力測試、VaR 模型、情境生成 | 模型風險管理（美國的 SR 11-7） |
| 客戶服務與理財建議 | 聊天機器人、機器人理財（robo-advisor）、供理專使用的 LLM 副駕駛 | 適合性與揭露規則仍然適用 |
| 文件處理 | 財報電話會議、申報文件、合約、保險理賠 | LLM 已廣泛採用 |
| 保險 | 定價、理賠分流、車聯網駕駛資料 | 公平性與歧視疑慮 |

## 為什麼金融對機器學習特別困難

- **非平穩性**：市場會適應，關係隨之改變——包括適應模型本身
- **訊噪比低**：可預測的成分微小
- **回測過度擬合**：測試大量策略，必然會有一些因為運氣而看起來很好（Bailey & López de Prado, 2014）
- **對抗者**：詐欺者會適應偵測器
- **可解釋性要求**：例如美國《平等信用機會法》要求對不利決定發出通知；歐盟 AI 法把信用評估列為高風險

## 不完整標籤與重複試驗的學習評估

### 未知交易標籤與遮罩監督

Weber 等人（2019）提出的 Elliptic 資料集，以節點表示比特幣交易、有向邊表示支付流向，且只有部分節點具有合法或非法的標籤。[^finance-label-mask] 對於二元監督式圖分類器，缺少標籤不代表交易合法。

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="可水平捲動的教學動畫" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/finance-aml-label-mask-still.svg" width="640" data-motion-src="../../assets/concept-animations/finance-aml-label-mask-motion.svg" data-still-src="../../assets/concept-animations/finance-aml-label-mask-still.svg" alt="五個相連的交易節點 A 至 E 的標籤依序為合法、未知、非法、未知及合法。僅 A、C、E 直接納入監督式損失；B、D 被遮罩但保留在圖中。">
</div>

*原創教學動畫，CC BY-SA 4.0。* 移動標記示意沿可用圖邊平行執行一輪訊息傳遞，其中包含與未標註節點相連的邊。損失遮罩接著納入 A、C、E，排除 B、D 的直接監督式損失。若在此示意訓練圖中對未加權的逐節點損失取平均，分母是三個已標註節點，而非全部五個。未知節點仍可影響鄰居的表徵，並透過訊息傳遞運算接收間接梯度。實際損失遮罩也必須排除驗證與測試標籤，且圖結構應符合預測截止時間可取得的資訊。這是合成示意圖，並非 Elliptic 資料集或其模型實作的重現。

在 MkDocs 網站使用 **播放／暫停**，窄螢幕可水平捲動。GitHub 提供[靜態 SVG 預覽](../../assets/concept-animations/finance-aml-label-mask-still.svg)。

### 選擇最佳歷史試驗

Bailey 與 López de Prado（2014）討論搜尋大量歷史策略試驗並挑選表面最佳績效時的選擇偏誤。[^finance-trial-max] 隨著納入更多試驗，已觀測分數的最大值不會下降。

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="可水平捲動的教學動畫" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/finance-backtest-running-max-still.svg" width="640" data-motion-src="../../assets/concept-animations/finance-backtest-running-max-motion.svg" data-still-src="../../assets/concept-animations/finance-backtest-running-max-still.svg" alt="五個合成試驗 A 至 E 的分數依序為 0.3、0.9、0.5、1.4、0.7。累積最大值依序為 0.3、0.9、0.9、1.4、1.4；最後選中 D。">
</div>

*原創教學動畫，CC BY-SA 4.0。* 長條隨各試驗的評估逐步成長；橘色階梯保留已完成試驗的最高分數。試驗 D 以 1.4 勝出，但最大值是經過選擇的觀測統計量，並不是未來績效的不偏估計。即使候選策略的真實績效相同，估計雜訊也可能使選出的最大值平均偏高。試驗間的相依性及報酬的非正態性都會影響統計修正。應將真正未參與選擇的時間順序測試集與選擇過程分離；反覆根據測試集調參會破壞其獨立性。所有數值都是示意分數，而非報酬、實測夏普比率或投資建議；本動畫也並非計算修正夏普比率（Deflated Sharpe Ratio）。

在 MkDocs 網站使用 **播放／暫停**，窄螢幕可水平捲動。GitHub 提供[靜態 SVG 預覽](../../assets/concept-animations/finance-backtest-running-max-still.svg)。

## 金融領域的 LLM

- BloombergGPT（Wu et al., 2023）是專為金融設計的 LLM。
- 用途：摘要申報文件與電話會議、研究助理、量化分析師的程式碼、法遵審查、客服
- 風險：數字幻覺、資料洩漏，以及許多機構使用相似模型時產生的羊群效應

## 系統性風險

大量使用相似的模型與供應商，可能提高相關性、順循環性與集中風險，而自動化策略在閃崩情境中可能相互作用。

## 關鍵方法

下列三種方法與本頁最相關。每一項都連結到解釋該方法的頁面。

- [圖神經網路](../../theory/models/gnn/message-passing/index.md)：在交易網路上做訊息傳遞，用於標記可疑帳戶（Weber et al., 2019）。
- [異常偵測](../../theory/paradigms/unsupervised/anomaly-detection/index.md)：學習正常活動並標出偏離的模型，用於詐欺偵測。
- [線上學習](../../theory/paradigms/online/index.md)：隨資料到來而更新的模型，因應市場的非平穩性。

## 參考文獻

### 開創性論文

- Weber et al. (2019). Anti-Money Laundering in Bitcoin: Experimenting with Graph Convolutional Networks for Financial Forensics. arXiv. https://arxiv.org/abs/1908.02591 — 以圖卷積網路偵測比特幣中的非法交易。
- Chen & Guestrin (2016). XGBoost: A Scalable Tree Boosting System. arXiv. https://arxiv.org/abs/1603.02754 — 梯度提升樹，是詐欺與信用模型常用的方法。
- Wu et al. (2023). BloombergGPT: A Large Language Model for Finance. arXiv. https://arxiv.org/abs/2303.17564 — 專為金融設計的大型語言模型，在金融與一般資料上訓練。
- Bailey & López de Prado (2014). The Deflated Sharpe Ratio: Correcting for Selection Bias, Backtest Overfitting, and Non-Normality. *The Journal of Portfolio Management*. https://doi.org/10.3905/jpm.2014.40.5.094 — 依測試過的策略數量調整夏普比率。

### 綜述與教科書

- Dixon, Halperin & Bilokon (2020). *Machine Learning in Finance*. Springer. https://doi.org/10.1007/978-3-030-41068-1 — 金融中機器學習方法的教科書。

[^finance-label-mask]: Weber 等人（2019）。https://arxiv.org/abs/1908.02591 — 說明交易圖建構、部分合法與非法標籤，以及圖分類器。

[^finance-trial-max]: Bailey 與 López de Prado（2014）。https://doi.org/10.3905/jpm.2014.40.5.094 — 討論多次策略試驗及非正態報酬造成的績效高估。
