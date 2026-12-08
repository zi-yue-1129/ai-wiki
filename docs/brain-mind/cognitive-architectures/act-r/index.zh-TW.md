---
status: draft
last_reviewed: 2026-11-19
translation_reviewed: 2026-11-19
---

# ACT-R：心智的模組化架構（Anderson 等人，2004）

ACT-R 是一種認知架構：以程式實現的心智計算理論，旨在解釋並預測人類在多種認知任務中的行為。

!!! note "本頁的範圍"
    本版內容根據三類來源撰寫：標題所指 2004 年論文的摘要、Ritter 等人的綜述，以及 Laird 等人的標準模型論文。撰寫本版時，無法開啟 2004 年論文的全文，也無法開啟 ACT-R 官方文件。因此子符號層的方程式、時間參數與詳細的實證結果尚未收錄。在補入這些內容之前，本頁仍維持草稿狀態。

## 概覽

**認知架構**（cognitive architecture）是一組固定的機制，共同描述心智的結構與資訊處理方式。其構想是，同一個架構搭配同一組元件，應能解釋許多種任務，而不只是一種。ACT-R 是其中最為人所知的架構之一。

此名稱代表 *adaptive control of thought-rational*（適應性思維控制－理性）。2004 年摘要指出，此架構可追溯至 Anderson 與 Lebiere（1998），並且已經「演變為一種理論，由多個模組組成，同時也說明這些模組如何整合，以產生連貫的認知」。Ritter 等人則把它描述為由可程式化資訊處理機制組成的混合式認知架構，可用來預測並解釋人類行為，包括認知與和環境的互動。

此架構屬於更廣的[認知架構](../index.md)主題，與 Soar 等相關系統並列，也與[CoALA](../coala/index.md)所討論的代理人架構相關。

## 關鍵概念

- **模組**（module）：一個專門化的子系統。2004 年論文以感知－運動模組、目標模組與陳述性記憶模組為例，並指出這些模組與不同的皮質區域相關。
- **緩衝區**（buffer）：模組存放區塊（chunk）的地方，讓系統的其他部分能偵測到它。2004 年論文指出，模組會「把區塊放入緩衝區，使產生式系統能偵測到它們」。
- **產生式規則**（production rule）：條件與動作的規則，會依據各緩衝區的資訊型態作出回應。在任一時刻，只有一條產生式規則會被選中，來回應目前的型態。
- **子符號程序**（subsymbolic process）：一組數量，用來引導哪條規則會被觸發，並影響部分模組的內部運作。ACT-R 中的學習大多是在調整這些程序。
- **混合式架構**（hybrid architecture）：Ritter 等人用來描述 ACT-R 的用語。其綜述追溯了塑造這種形式的歷史，並與其他架構對照。
- **心智的標準模型**（standard model of the mind）：Laird 等人提出的社群共識模型，綜合了 ACT-R、Sigma 與 Soar。

## 問題

認知科學與人工智慧長期需要一套單一的心智計算解釋，同時涵蓋感知、記憶、學習與運動控制。為每一種能力分別建模比較容易，但這無法說明這些能力如何彼此配合。

Laird、Lebiere 與 Rosenbloom 描述了達成這種解釋的努力。他們提出的標準模型「涵蓋結構與處理、記憶與內容、學習，以及感知與運動」，並由三個既有的認知架構延伸而成：ACT-R、Sigma 與 Soar。他們的重點是，這些架構在許多方面一致，在另一些方面則分歧；一個共同的參照模型，能讓這種一致與分歧變得清楚可見。

ACT-R 處理的是這個問題較窄的版本。它探討如何把一組專門化的模組連接起來，使整個系統能產生連貫的行為，並使各部分能從經驗中學習。

## 核心想法

2004 年論文把 ACT-R 視為一個整合的系統。專門化的模組把資訊保存在緩衝區中。產生式系統監看各緩衝區，並挑選一條規則來回應它所看到的型態。子符號數量控制選中哪條規則，以及部分模組如何運作，而學習會隨時間改變這些數量。

Ritter、Tehranchi 與 Oury 則把同一架構描述為以電腦程式實現的認知理論。在他們的綜述中，它是一組可程式化的資訊處理機制，並附有用來建構模型的工具。其目標是在具體任務中預測並解釋行為。綜述指出，ACT-R 在基礎與應用科學兩方面都有數項重大成果，包括對人類行為的見解。

因此，此架構的可信度取決於其機制預測行為的成效。它的設計是關於心智結構的主張，而不只是建造智慧系統的工具。

## 方程式或演算法

2004 年論文以具名方程式給出子符號層。論文沒有為方程式編號，因此本頁以名稱引用，並沿用論文本身的符號。

**基礎層級學習方程式。** 區塊的基礎層級啟動值，會隨它被練習的次數增加，並隨距離上次練習的時間拉長而下降。設 \(t_j\) 為第 \(j\) 次練習至今的時間，\(d\) 為衰減參數，則

\[
B_i = \ln \sum_{j=1}^{n} t_j^{-d}
\]

論文以 \(d = 0.5\) 作為預設值。

**啟動方程式。** 總啟動值是在基礎層級啟動值之上加入情境項，即 \(A_i = B_i + \sum_j W_j S_{ji}\)，其中 \(W_j\) 是分配給每個情境元素的注意權重，\(S_{ji}\) 是該元素到區塊的關聯強度。

**提取。** 只有當區塊的啟動值超過門檻 \(\tau\) 時才能被提取，而且啟動值帶有雜訊。提取時間隨啟動值呈指數下降，即 \(T_i = F e^{-A_i}\)，其中 \(F\) 為潛伏期係數。

**產生式選擇。** 每條產生式都有效用 \(U_i\)。在所有可適用的產生式中，產生式 \(i\) 被選中的機率為

\[
P_i = \frac{e^{U_i/t}}{\sum_j e^{U_j/t}}
\]

其中 \(t\) 控制效用中的雜訊，典型值約為 0.5。論文以「若選擇該產生式，達成目標的估計機率 \(P\)」、目標價值 \(G\) 與估計成本 \(C\) 定義效用，形式為 \(U = PG - C\)。

**對這些方程式的注意事項。** 它們是從 IIT Delhi 提供的論文副本讀取，文字擷取時遺失了部分運算子。效用方程式的重建形式（包括負號）與啟動擴散常數的數值，尚未與印刷版核對。論文在不同擬合中對該常數也給出不同數值，因此須連同脈絡理解。在本頁完成前，應以正式期刊版本核對這些方程式。

摘要所指的處理循環如下：每個模組把一個區塊放入自己的緩衝區；產生式系統讀取各緩衝區的組合型態；選出單一條產生式，子符號數值協助決定選哪一條；被選中的產生式作出回應並改變緩衝區或模組的狀態，然後循環重新開始。論文給出的循環時間約為 50 毫秒。


### 教學動畫：每個循環只觸發一條產生式

<div class="concept-motion-scroll" tabindex="0" role="region" aria-label="每個循環只觸發一條產生式">
<img data-source-asset-urls src="../../../assets/concept-animations/actr-production-cycle-still.svg" data-motion-src="../../../assets/concept-animations/actr-production-cycle-motion.svg" data-still-src="../../../assets/concept-animations/actr-production-cycle-still.svg" width="640" alt="目標與視覺緩衝區共同匹配兩條候選產生式。只有規則 1 觸發，使目標由 Read 改為 Recall，並保留視覺區塊 A。">
</div>

[靜態預覽](../../../assets/concept-animations/actr-production-cycle-still.svg)

藍色標記代表兩條適用規則共同考量的緩衝區內容；青綠色外框標示唯一選中的產生式。只有該規則更新目標緩衝區，視覺緩衝區維持不變。虛線箭頭表示更新後的緩衝區內容成為下一次產生式循環的輸入（Anderson 等人，2004）。規則選擇與區塊標籤均為人工設計，並非經擬合的 ACT-R 模型、實測時間，亦不代表各模組只能循序運作。

在 MkDocs 網站可使用**播放／暫停**（按鈕聚焦時按 Enter 或 Space）。偏好減少動態效果時保留靜態圖；窄螢幕可聚焦圖區後水平捲動。GitHub 讀者可使用下方靜態預覽。兩份原創視覺資產採 **CC BY-SA 4.0** 授權。

### 教學動畫：練習近期性與基礎活化值

<div class="concept-motion-scroll" role="region" tabindex="0" aria-label="水平捲動教學動畫" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img data-source-asset-urls="true" src="../../../assets/concept-animations/actr-practice-recency-still.svg" data-motion-src="../../../assets/concept-animations/actr-practice-recency-motion.svg" data-still-src="../../../assets/concept-animations/actr-practice-recency-still.svg" alt="兩個記憶組塊各有三次練習，距今分別為 1、4、9 秒與 4、9、16 秒。累加平方根倒數後取對數，得到活化值 0.606 與 0.080。" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block">
</div>
</div>

基礎活化學習方程式（Anderson 等人，2004，第 1042 頁）依照每次練習距今的時間給予權重。此處兩個組塊皆有三次練習，但在同一評估時刻，距今時間分別為 1、4、9 秒與 4、9、16 秒。衰減指數設為 0.5，彩色長條依序累加 1、1/2、1/3 與 1/2、1/3、1/4。各自加總後取自然對數，基礎活化值約為 0.606 與 0.080。即使練習次數相同，較近期的練習紀錄仍有較高活化值。長條的變化呈現計算步驟，而非生理時間的流逝。這是人工輸入與計算結果，並非受試者實測資料或擬合後的 ACT-R 模型；未納入情境活化及提取雜訊。

在 MkDocs 網站可使用**播放／暫停**（聚焦控制項後按 Enter 或 Space）；減少動態效果的偏好設定會保留靜態圖。窄螢幕可聚焦區域並使用方向鍵捲動。[GitHub 靜態預覽](../../../assets/concept-animations/actr-practice-recency-still.svg)。原創教學圖採用 **CC BY-SA 4.0** 授權。

## 結果

2004 年摘要描述了「一些簡單與複雜的實證範例」，用來說明各模組單獨與協同運作時的功能。這些範例是架構運作的示例，摘要並未報告單一的基準測試數字，本頁也不給出數字。

Ritter 等人的綜述以一般性的方式描述 ACT-R 的成果：在基礎與應用科學兩方面都有數項重大成果，包括對人類行為的見解。標準模型論文報告的是另一類結果：綜合 ACT-R、Sigma 與 Soar 之間的一致之處。它指出架構一致與分歧的地方，並說明共識仍不完整的範圍。

論文正文列出了它所用的實證範例，包括句子辨認中的 fan 效應、把聲音音調任務與手動位置任務配對的雙任務研究、河內塔與倫敦塔、兩鍵機率學習、成對聯想回憶，以及海軍防空的辨識任務。每個範例都用來說明各模組如何協同運作，而非單一的基準分數。

## 限制

- **涵蓋不完整。** Ritter 等人的綜述列出了幾個它預期要加入的領域，包括情緒與生理學、可用性，以及非生成式模型的運用。這些是此架構目前呈現方式中的缺口，而非已解決的問題。
- **示例式的證據。** 2004 年摘要把其實證範例呈現為各模組如何運作的說明，而非跨任務的系統性檢驗。
- **架構之間的分歧。** 標準模型論文強調 ACT-R、Sigma 與 Soar 在某些方面相異，因此沒有單一架構被接受為完整的解釋。
- **模型建構的選擇。** 認知架構要針對某一任務設定後才能預測行為。本頁所讀的來源並未說明，模型的吻合程度有多少來自架構，有多少來自設定時的選擇。

## 主要方法

- [CoALA](../coala/index.md)（Sumers 等人，2023）：把認知架構的語彙應用於語言代理人。它是概念框架，而非人類行為的模型。
- Soar：產生式系統架構，是標準模型綜合的三個架構之一。
- Sigma：標準模型綜合中提到的第三個架構。它與其他架構一樣，目標是心智的共同解釋，但本頁所讀的來源未描述其細節。

## 連結

- 母頁：[認知架構](../index.md)
- 同一主題的另一方法：[CoALA](../coala/index.md)
- [記憶與學習](../../memory-learning/index.md)：大腦的記憶系統，認知架構如 ACT-R 嘗試在功能層次上對其建模。2004 年摘要把 ACT-R 的模組與不同的皮質區域相連。
- [Building machines that learn and think like people](../../cognitive-science/building-machines-like-people/index.md)：Lake 等人主張，類人學習需要因果模型、直覺理論與組合性，這對任何架構都是高要求。
- [心理學與 AI](../../psychology/index.md)：ACT-R 等架構所依據並加以檢驗的認知心理學傳統。
- [全域工作空間](../../consciousness/global-workspace/index.md)：另一種心智的架構理論，較著重於資訊如何在整個系統中共享。
- [AI 代理人](../../../theory/models/agents/index.md)：在環境中採取行動的系統，CoALA 以類似架構的類別來分類它們。

目前大腦方面的連結屬於概念層次。2004 年摘要把模組連到皮質區域，而標準模型論文以涵蓋認知科學與神經科學為寫作目標，因此這些架構被期望與兩個領域的解釋相互比較。

## 應用

- **人類行為建模**：如 Ritter 等人所述，ACT-R 被用來在基礎與應用研究中解釋並預測人類表現。
- **研究的共同參照**：標準模型為人工智慧、認知科學、神經科學與機器人學的研究者提供一組可供比對的共同元件。
- **代理人設計**：CoALA 借用認知架構的記憶與決策循環語彙，來組織現代的語言代理人。

## 未解問題

- **單一架構能否作為標準模型？** Laird 等人提出一個共識模型，但指出它本身並不是一個架構，並列出需要解決的分歧。
- **情緒與生理學。** 如 Ritter 等人所建議，這些要素應如何加入目前以認知為核心的模型？
- **可用性。** 研究者要如何更容易地用此架構建立並測試模型？
- **非生成式模型。** 如綜述所建議，不產生行為的模型應如何在此架構中使用？
- **哪些子符號設定最關鍵？** 摘要指出學習會調整子符號程序。其中哪些設定決定了模型與人類資料在各任務間的吻合程度，是完整論文要回答的問題，本頁尚未回答。

## 參考文獻

### 開創性論文

- Anderson, J. R.、Bothell, D.、Byrne, M. D.、Douglass, S.、Lebiere, C. 與 Qin, Y.（2004）。An Integrated Theory of the Mind. *Psychological Review*, 111(4), 1036–1060. https://doi.org/10.1037/0033-295X.111.4.1036 — 標題所指的論文。提出 ACT-R 的模組、緩衝區與產生式系統，以及子符號學習如何調整它們。本版係根據其摘要閱讀。
- Laird, J. E.、Lebiere, C. 與 Rosenbloom, P. S.（2017）。A Standard Model of the Mind: Toward a Common Computational Framework Across Artificial Intelligence, Cognitive Science, Neuroscience, and Robotics. *AI Magazine*, 38(4), 13–26。https://doi.org/10.1609/aimag.v38i4.2744 — 提出由 ACT-R、Sigma 與 Soar 綜合而成的社群共識心智模型，並指出各架構一致與分歧之處。
- Lake, B. M.、Ullman, T. D.、Tenenbaum, J. B. 與 Gershman, S. J.（2017）。Building machines that learn and think like people. *Behavioral and Brain Sciences*, 40, e253. https://doi.org/10.1017/S0140525X16001837 — 主張類人學習需要因果模型、物理與心理的直覺理論，以及組合性。
- Park, J. S.、O'Brien, J. C.、Cai, C. J.、Morris, M. R.、Liang, P. 與 Bernstein, M. S.（2023）。Generative Agents: Interactive Simulacra of Human Behavior. *UIST '23*, 1–22。ACM。https://doi.org/10.1145/3586183.3606763 — 描述一種語言模型代理人，它儲存經驗、對其反思，並檢索這些記憶以規劃可信的行為。
- Sumers, T. R.、Yao, S.、Narasimhan, K. 與 Griffiths, T. L.（2023）。Cognitive Architectures for Language Agents. arXiv. https://arxiv.org/abs/2309.02427 — 依記憶、行動空間與決策程序來組織語言代理人，並借鑑認知架構。

### 綜述與教科書

- Ritter, F. E.、Tehranchi, F. 與 Oury, J. D.（2019）。ACT-R: A cognitive architecture for modeling cognition. *WIREs Cognitive Science*, 10(3), e1488. https://doi.org/10.1002/wcs.1488 — 綜述 ACT-R 的歷史、以電腦程式實現的認知理論、其工具，以及在基礎與應用科學中的成果。
