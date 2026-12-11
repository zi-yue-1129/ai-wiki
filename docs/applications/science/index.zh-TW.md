# 科學發現

AI 正在改變科學的做法：它可以作為**替代模擬器**、**模式發現者**、**假說生成者**、**實驗規劃者**，並且越來越常擔任**研究代理人**。

## 依領域

| 領域 | 例子 |
|---|---|
| 天氣與氣候 | GraphCast（GNN）、Pangu-Weather、FourCastNet、GenCast（擴散式、機率性）；AI 預報在許多指標上可與數值天氣模型相比（Lam et al., 2023） |
| 材料科學 | GNoME 預測了數十萬種穩定晶體（Merchant et al., 2023）；MatterGen 生成具有目標性質的材料；機器學習原子間勢（MACE）加速模擬 |
| 化學 | 逆合成規劃、反應預測、自主化學實驗室（Coscientist、ChemCrow） |
| 物理 | 大型強子對撞機的噴注標記與異常偵測；以強化學習控制託卡馬克電漿（Degrave et al., 2022）；神經網路量子態；以符號迴歸重新發現定律 |
| 天文 | 系外行星偵測、星系形態、重力波偵測，以及利用學習到的先驗重建黑洞陰影影像 |
| 數學 | 引導結理論與表示論中的直覺（Davies et al., 2021）；用於組合數學的 FunSearch；用於奧林匹克題目的 AlphaProof 與 AlphaGeometry；LLM 加上 Lean 形式化 |
| 生物 | 見[生命科學](../life-science/index.md) |
| 地球觀測 | 洪水預報（Google Flood Hub）、森林砍伐監測、作物製圖 |
| 神經科學 | 連結體重建、尖峰分類、行為追蹤——見[神經科學基礎](../../brain-mind/neuroscience/index.md) |

## 典型方法

- **替代模型／仿真器**：訓練網路來逼近昂貴的模擬（流體力學、氣候、分子動力學）——速度快好幾個數量級
- **物理資訊機器學習**：把微分方程或對稱性嵌入模型（PINN、FNO 等神經算子、等變網路）
- **反問題**：利用學習到的先驗，從觀測（影像、斷層掃描）推斷成因
- **閉環發現**：貝氏最佳化加上機器人＝自主實驗室（例如用於材料合成的 A-Lab）
- **以文獻為基礎的發現**：LLM 探勘數百萬篇論文以找出關聯
- **AI 科學家**：能生成假說、執行計算實驗並撰寫論文的代理人（Sakana 的 AI Scientist、Google 的 AI co-scientist、FutureHouse 的代理人）；產出仍需要人類仔細審查

## 材料發現：穩定性與驗證

GNoME 以圖神經網路預測晶體能量，篩選值得進行第一原理計算的候選結構。候選材料必須與相同總組成的其他相競爭；能量較低並不直接代表穩定。[^gnome-hull]

### 新相改變凸包

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="可水平捲動的教學圖" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/gnome-convex-hull-update-still.svg" width="640" data-motion-src="../../assets/concept-animations/gnome-convex-hull-update-motion.svg" data-still-src="../../assets/concept-animations/gnome-convex-hull-update-still.svg" alt="二元組成與形成能圖：舊凸包通過 C 與 D；新相 E 降低凸包，使 C 與 D 分別高於新凸包 0.05 與 0.20 eV/atom。">
</div>

*原創教學動畫，CC BY-SA 4.0。* 虛線是初始已知相的下凸包絡線；凸包線段上的相混合，其能量由組成比例加權決定。純 A、B 的形成能為零，新相 E 在 B 比例 0.5 的形成能為 −0.60 eV/atom，新的凸包改為 A–E–B。B 比例 0.25 的新包絡線為 −0.30，因此形成能 −0.25 的 C 現在高出 0.05 eV/atom；B 比例 0.5 的 D 高出 0.20。C 與 D 的能量並未變動，改變的是競爭相。這些虛構數值用於說明零溫形成能比較，並非真實材料或模型實測預測。有限溫度的自由能、動力學與實驗合成都需要獨立證據。

在 MkDocs 網站使用**播放／暫停**，窄螢幕可水平捲動。GitHub 提供[靜態 SVG 預覽](../../assets/concept-animations/gnome-convex-hull-update-still.svg)。

### DFT 驗證提供新的訓練資料

GNoME 依預測穩定性篩選候選結構，使用密度泛函理論（DFT）評估入選者，並將結構鬆弛後的計算能量納入後續訓練輪次。[^gnome-hull] 模型是篩選工具，而非獨立的實驗證實。

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="可水平捲動的教學圖" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/gnome-dft-feedback-still.svg" width="640" data-motion-src="../../assets/concept-animations/gnome-dft-feedback-motion.svg" data-still-src="../../assets/concept-animations/gnome-dft-feedback-still.svg" alt="三個候選結構取得 GNN 分數。A 與 C 通過示意篩選，DFT 得到 A 的負分數與 C 的正分數，兩筆帶標籤資料都回饋下一輪訓練；B 未經 DFT 評估。">
</div>

*原創教學動畫，CC BY-SA 4.0。* 圖中分數是相對於同一固定參考凸包的虛構帶正負號能量差，而非已納入各候選者的凸包上非負距離。負值代表可能降低參考包絡線。使用示意閾值零，A 與 C 入選。DFT 所得分數與預測不同：A 仍低於參考凸包，C 則高於參考凸包。兩筆計算結果皆能提供後續訓練的能量監督；資料集儲存結構與計算能量，而不只是二元穩定性標籤。B 未經驗證，不能確認其不穩定。閾值、能量、入選比例與時序皆為示意，不是 GNoME 實測結果或實際篩選策略。DFT 仍是計算近似，且須納入競爭結構重新計算凸包。

在 MkDocs 網站使用**播放／暫停**，窄螢幕可水平捲動。GitHub 提供[靜態 SVG 預覽](../../assets/concept-animations/gnome-dft-feedback-still.svg)。

## 疑慮

- **可重現性**：以機器學習為基礎的科學中，資料洩漏十分普遍（Kapoor & Narayanan, 2023 在多個領域都發現了洩漏）
- **驗證**：AI 生成的假說與主張（例如「數百萬種新材料」）需要實驗證實；部分主張後來受到批評
- **理解與預測**：預測精準，卻沒有機制層面的洞見
- **單一文化**：過度依賴相同的工具與資料集，會使研究的視野變窄（Messeri & Crockett, 2024, *Nature*）

## 關鍵方法

下列三種方法與本頁最相關。每一項都連結到解釋該方法的頁面。

- [主動學習](../../theory/paradigms/active/index.md)：閉環式發現，由模型選擇下一個實驗，如自動化實驗室（Wang et al., 2023）。
- [符號 AI](../../theory/paradigms/symbolic-ai/index.md)：從資料中恢復可解釋定律的符號迴歸。
- [代理人](../../theory/models/agents/index.md)：產生假說並執行實驗的 LLM 代理人，如 AI 科學家（Wang et al., 2023）。

## 參考文獻

### 開創性論文

- Lam et al. (2023). Learning skillful medium-range global weather forecasting. *Science*. https://doi.org/10.1126/science.adi2336 — GraphCast，以圖神經網路預測全球天氣。
- Merchant et al. (2023). Scaling deep learning for materials discovery. *Nature*. https://doi.org/10.1038/s41586-023-06735-9 — GNoME，預測大量穩定的新晶體。
- Davies et al. (2021). Advancing mathematics by guiding human intuition with AI. *Nature*. https://doi.org/10.1038/s41586-021-04086-x — 以機器學習引導數學家探索結理論與表示論中的猜想。
- Kapoor & Narayanan (2023). Leakage and the reproducibility crisis in machine-learning-based science. *Patterns*. https://doi.org/10.1016/j.patter.2023.100804 — 記錄多個領域中以機器學習為基礎的科學研究所出現的資料洩漏。

### 綜述與教科書

- Wang et al. (2023). Scientific discovery in the age of artificial intelligence. *Nature*. https://doi.org/10.1038/s41586-023-06221-2 — 回顧 AI 在科學發現各階段的應用。
- Karniadakis et al. (2021). Physics-informed machine learning. *Nature Reviews Physics*. https://doi.org/10.1038/s42254-021-00314-5 — 回顧把物理定律嵌入機器學習模型的方法。
- Messeri & Crockett (2024). Artificial intelligence and illusions of understanding in scientific research. *Nature*. https://doi.org/10.1038/s41586-024-07146-0 — 主張 AI 工具可能在科學研究中製造理解的假象。

[^gnome-hull]: Merchant 等人（2023），[Scaling deep learning for materials discovery](https://www.nature.com/articles/s41586-023-06735-9)，GNoME 與 Active learning — 說明相對於競爭相的穩定性、模型篩選候選結構、DFT 評估及以計算能量反覆訓練。
