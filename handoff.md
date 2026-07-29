# 專案交接文件 (handoff.md)

> 📌 **給接手 Agent 的重要指引**：本專案目標是將現有的 **臺語教材 AI Agent (`taigi-teaching-agent`)** 改造重構為 **粵語（廣東話）教材 AI Agent**。前一位 Agent 已完成原始 Repo 的下載、架構分析與粵語改造可行性評估。請閱讀本交接文件後直接接續執行重構與實作。

---

## 1. 專案背景與需求 (Project Context)

- **原始專案 Repo**：`https://github.com/mathruffian-dot/taigi-teaching-agent`
- **本地 Clone 路徑**：`taigi-teaching-agent/`
- **核心需求**：使用者希望將原本針對臺灣 108 課綱與臺語（閩南語）開發的教材 Agent，修改為適用於**粵語/廣東話（Cantonese）**的教材生成系統。
- **目標成果**：讓使用者能輸入教學需求（年級、主題），Agent 自動生成：
  1. 粵語對話與雙語對照講義
  2. 粵拼標音 (Jyutping)
  3. 粵語語音檔 (Edge-TTS 廣東話)
  4. 離線互動遊戲網站 (聽音配對、拖拉配對)

---

## 2. 目前已完成進度 (Current Progress)

1. ✅ 已複製 GitHub 專案 `taigi-teaching-agent` 至本地。
2. ✅ 已分析原專案架構（`src/`, `knowledge/`, `docs/`, `tests/`）。
3. ✅ 已完成粵語改造技術方案設計（標音、TTS、詞庫、CLI 對照）。

---

## 3. 粵語改造技術方案藍圖 (Technical Blueprint)

原專案架構解耦性高，改造主要聚焦在以下四個核心模組：

### (1) 標音系統 (Romanization)
- **原專案（臺語）**：`src/tailo/` (臺羅拼音 Tailo/KIP, POJ)
- **粵語改造目標**：建立 `src/jyutping/` (粵拼 Jyutping)
- **推薦工具**：Python 套件 `to-jyutping` 或 `pycantonese`，可將漢字轉為數字調粵拼（如 `食飯` ➔ `sik6 faan6`）。

### (2) 語音合成 (TTS Engine)
- **原專案（臺語）**：`src/tts/` (`ithuan` 意傳媠聲 API、教育部音檔 `concat`)
- **粵語改造目標**：採用 **Edge-TTS (廣東話)**
- **推薦語音**：
  - `zh-HK-HiuMaanNeural`（曉曼 - 女聲）
  - `zh-HK-WanLungNeural`（雲龍 - 男聲）
- **優勢**：免費、免 API Key、高音質且無流控限制。

### (3) 詞彙庫與知識庫 (Dictionaries & Curriculum)
- **原專案（臺語）**：`knowledge/dictionaries/vocabulary_db.json` (教育部常用詞)
- **粵語改造目標**：更新為粵語詞庫 JSON（包含 `hanji`, `jyutping`, `zh_tw`, `grade`）
- **參考範例**：
  ```json
  [
    {"id":"vocab_yue_001", "hanji":"食飯", "jyutping":"sik6 faan6", "zh_tw":"吃飯", "grade":["初級"]},
    {"id":"vocab_yue_002", "hanji":"睇書", "jyutping":"tai2 syu1", "zh_tw":"看書", "grade":["初級"]},
    {"id":"vocab_yue_003", "hanji":"街市", "jyutping":"gaai1 si5", "zh_tw":"菜市場", "grade":["初級"]}
  ]
  ```

### (4) 統一 CLI 入口與指令 (CLI & Entrypoint)
- **原專案（臺語）**：`python -m taigi`
- **粵語改造目標**：新增或替換為 `python -m yue` 或 `python -m cantonese`
- **指令設計**：
  - `python -m yue piau "今嗰日天氣真好"` ➔ 標音
  - `python -m yue tts "逐家早晨" -o out.wav` ➔ 生成廣東話音檔
  - `python -m yue generate --case <cases/cantonese_market.json>` ➔ 生成教材

---

## 4. 接手 Agent 的建議下一步 (Next Steps)

請接手的 Agent 依序執行以下工作：

1. **環境準備**：確認 Python 環境與 `.venv`，安裝 `edge-tts` 與 `to-jyutping`。
2. **新增粵拼模組**：建立 `src/jyutping/validator.py` 與 `piau.py`。
3. **擴充 TTS 模組**：在 `src/tts/generator.py` 中新增 `edge_tts_cantonese` Provider。
4. **替換詞庫資料**：更新 `knowledge/dictionaries/vocabulary_db.json` 為粵語詞彙。
5. **建立第一個粵語範例課**：編寫 `tests/test_materials/test_case_market_cantonese.json`（《去街市買嘢》）並進行生成測試。

---
*文件更新時間：2026-07-28*
