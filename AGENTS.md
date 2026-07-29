# 粵語 (廣東話) 教材 AI Agent — AGENTS.md (專案藍圖)

> 📖 **給 Agent 與使用者的指引**：本專案為專門針對 **粵語/廣東話 (Cantonese)** 所打造的教材 AI Agent 系統。

---

## 專案入口

- **專案名稱**：`cantonese-teaching-agent` (粵語專案)
- **專案用途**：為廣東話/粵語教師與學習者打造的「粵語教材 AI Agent」，能自動生成廣東話講義、粵拼對照、隨堂考卷、語音檔、離線互動網站與簡報。
- **GitHub repo**：`https://github.com/kitty-sin/cantonese-teaching-agent`
- **預設 branch**：`main`

---

## 主要模型與工具選型

1. **粵拼標音系統 (Jyutping)**：`pycantonese` (含 Rust 分詞引擎 `rustling`)
2. **語音合成 (TTS)**：**Edge-TTS (廣東話)** (`zh-HK-HiuMaanNeural` / `zh-HK-WanLungNeural`)
3. **粵語詞庫**：`knowledge/dictionaries/vocabulary_db.json`

---

## 🤖 統一指令入口

核心功能皆可透過 `python -m yue` 使用：

```powershell
python -m yue doctor                                             # 環境健檢
python -m yue piau "今日天氣真係好，我哋一齊去街市買嘢。"        # 廣東話漢字 → 數字調粵拼
python -m yue tts "早晨，歡迎學習廣東話！" -o out.mp3           # 廣東話語音合成 (Edge-TTS)
python -m yue generate --case <測試教案.json>                    # 粵語教材一鍵生成
python -m yue games --dir <教材產出目錄>                         # 生成離線互動遊戲網頁
```

---

## 工作注意事項 (Do / Don't)

- **Do**：回應與教材內容一律使用正體中文及**香港道地廣東話（粵語）**用語（如：*我哋, 佢哋, 街市, 買嘢, 幾多錢, 唔該, 多謝, 食飯, 睇書, 肚餓* 等）。
- **Do**：羅馬字採標準粵拼 (Jyutping)，數字調標示音節（如 `gam1 jat6`）。
- **Don't**：嚴禁混入閩南語/臺語詞彙與語法（如「咱」、「今仔日」、「菜市仔」、「偌濟錢」等）。
