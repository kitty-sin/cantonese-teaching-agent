# 粵語 (廣東話) 教材 AI Agent — CLAUDE.md (專案藍圖)

> 📖 **專案簡介**：本專案為專門為廣東話/粵語學習與教學打造的「粵語教材 AI Agent」，能自動生成廣東話對話講義、粵拼 (Jyutping) 標音、廣東話語音 (Edge-TTS)、離線互動遊戲網站與教學簡報。

---

## 專案入口

- **專案名稱**：`cantonese-teaching-agent` (粵語專案)
- **專案用途**：自動生成粵語/廣東話教學素材（講義 Word、考卷、廣東話發音 MP3、PPTX 簡報與 HTML 離線互動網頁）。
- **主要工作目錄**：`C:\Users\PC\Documents\Google-Antigravity\粵語專案`
- **GitHub repo**：`https://github.com/kitty-sin/cantonese-teaching-agent`
- **預設 branch**：`main`

---

## 主要模型與工具選型

1. **標音系統 (Jyutping)**：`pycantonese` (含 Rust 分詞引擎 `rustling`)，自動將廣東話漢字轉換為標準數字調粵拼。
2. **語音合成 (TTS)**：**Edge-TTS (廣東話)** (`zh-HK-HiuMaanNeural` 女聲 / `zh-HK-WanLungNeural` 男聲)，免費、高品質、無流控限制。
3. **粵語詞庫**：`knowledge/dictionaries/vocabulary_db.json`（包含正體粵語漢字、數字調粵拼、華語對照與適用年級）。

---

## 🤖 統一指令入口 (`python -m yue`)

核心功能都可透過 `python -m yue` 使用：

```powershell
python -m yue doctor                                             # 環境健檢
python -m yue piau "今日天氣真係好，我哋一齊去街市買嘢。"        # 廣東話漢字 → 數字調粵拼
python -m yue tts "早晨，歡迎學習廣東話！" -o out.mp3           # 廣東話語音合成 (Edge-TTS)
python -m yue generate --case <測試教案.json>                    # 粵語教材與多媒體一鍵生成
python -m yue games --dir <教材產出目錄>                         # 生成離線互動遊戲網頁
```

---

## 單元測試與執行

- **單元測試**：
  ```powershell
  python -m pytest tests/test_cantonese_modules.py
  ```
- **執行教材生成測試**：
  ```powershell
  python -m yue generate --case tests/test_materials/test_case_market_cantonese.json
  ```
