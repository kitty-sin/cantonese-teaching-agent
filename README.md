# 粵語 (廣東話) 教材 AI Agent (cantonese-teaching-agent)

本專案已成功重構為專門針對 **粵語/廣東話（Cantonese）** 的教材 AI Agent 系統。
教師或學習者只需提供教學主題（如《去街市買嘢》），系統即可自動生成：
1. **粵語對話與講義** (含香港正體漢字與標準粵拼 Jyutping 對照)
2. **廣東話語音檔** (採用免費高音質 Edge-TTS `zh-HK-HiuMaanNeural` / `zh-HK-WanLungNeural`)
3. **Word 講義與考卷** (學生學習單、教師解答版、隨堂測驗卷)
4. **HTML 離線互動網頁** (聽音選圖、聽音配對、選擇題)
5. **PPTX 教學簡報與教師審核報告**

---

## 5 分鐘快速上手 (統一指令入口 `python -m yue`)

```powershell
# 1. 安裝依賴 (含 pycantonese 粵拼引擎與 edge-tts 語音引擎)
pip install -r requirements.txt

# 2. 環境健檢
python -m yue doctor

# 3. 測試廣東話漢字標音 (Jyutping)
python -m yue piau "今日天氣真係好，我哋一齊去街市買嘢。"

# 4. 測試廣東話語音合成 (Edge-TTS)
python -m yue tts "早晨，歡迎學習廣東話！" -o test_output.mp3

# 5. 一鍵生成完整粵語教案與多媒體 (示範課《去街市買嘢》)
python -m yue generate --case tests/test_materials/test_case_market_cantonese.json
```

---

## 核心指令說明

| 指令 | 說明 | 範例 |
| :--- | :--- | :--- |
| `python -m yue doctor` | 檢查 Python 依賴、pycantonese、Edge-TTS 及 ffmpeg 環境 | `python -m yue doctor` |
| `python -m yue piau` | 將廣東話漢字自動轉為數字調粵拼與漢羅對照 | `python -m yue piau "今朝有酒今朝醉"` |
| `python -m yue tts` | 使用 Edge-TTS 合成標準廣東話語音檔 | `python -m yue tts "唔該老細" -o thx.mp3` |
| `python -m yue generate` | 輸入 JSON 教案，一鍵產出講義、考卷、音檔與互動網頁 | `python -m yue generate --case <json_path>` |

---

## 單元測試驗證

本專案包含完整的粵語標音與語音單元測試：

```powershell
python -m pytest tests/test_cantonese_modules.py
```
