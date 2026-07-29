# 粵語 (Cantonese) 教材 AI Agent 統一指令入口 (python -m yue)
#
# 子指令：
#   doctor    環境健檢（Python/ffmpeg/依賴/pycantonese/edge-tts）
#   tts       廣東話語音合成（預設 Edge-TTS zh-HK-HiuMaanNeural）
#   piau      漢字 → 粵拼標音（pycantonese 標音）
#   check     教材內容檢核
#   generate  教材生成 (Word, HTML, Audio)
#   games     互動遊戲網站生成
#
import argparse
import json
import os
import shutil
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_DIR = os.path.join(PROJECT_ROOT, "src")
for p in (SRC_DIR, PROJECT_ROOT):
    if p not in sys.path:
        sys.path.insert(0, p)

from utils import safe_print
print = safe_print


def _emit(args, data: dict, human_lines):
    if getattr(args, "json", False):
        print(json.dumps(data, ensure_ascii=False))
    else:
        for line in human_lines:
            print(line)


# ==================== doctor ====================
def cmd_doctor(args) -> int:
    import platform
    results = []

    def check(name, required, ok, detail, fix=""):
        mark = "✅" if ok else ("❌" if required else "⚠️")
        results.append({"name": name, "required": required, "ok": bool(ok),
                        "mark": mark, "detail": detail, "fix": fix})

    py_ok = sys.version_info >= (3, 10)
    check("Python >= 3.10", True, py_ok, platform.python_version(), "請升級 Python 至 3.10 以上")

    for mod, pkg in [("pycantonese", "pycantonese"), ("edge_tts", "edge-tts"),
                     ("requests", "requests"), ("jinja2", "Jinja2"),
                     ("docx", "python-docx"), ("pptx", "python-pptx"), ("PIL", "Pillow")]:
        try:
            __import__(mod)
            check(f"套件 {pkg}", True, True, "已安裝")
        except ImportError:
            check(f"套件 {pkg}", True, False, "未安裝", f"pip install {pkg}")

    ff = shutil.which("ffmpeg")
    check("ffmpeg", False, bool(ff), ff or "未在 PATH 中", "winget install Gyan.FFmpeg（用於轉檔）")

    cfg_exists = os.path.exists(args.config)
    check("config.json", False, cfg_exists, args.config if cfg_exists else "不存在（退用預設）", "可建立 config.json")

    has_fail = any(r["required"] and not r["ok"] for r in results)
    hlines = ["=== 粵語 AI Agent 環境健檢報告 ==="]
    for r in results:
        hlines.append(f"{r['mark']} {r['name']}: {r['detail']}")
        if not r['ok'] and r['fix']:
            hlines.append(f"   💡 修復指引: {r['fix']}")

    _emit(args, {"ok": not has_fail, "checks": results}, hlines)
    return 1 if has_fail else 0


# ==================== piau ====================
def cmd_piau(args) -> int:
    text = args.text
    if not text:
        _emit(args, {"error": "請提供要標音的漢字內容"}, ["[-] 請提供要標音的漢字內容"])
        return 1

    from jyutping.piau import JyutpingPiau
    p = JyutpingPiau()
    res = p.piau(text)
    _emit(args, res, [
        f"[*] 漢字：{text}",
        f"  [+] 粵拼 (Jyutping): {res['jyutping']}",
        f"  [+] 漢羅/對照: {res['hanlo']}"
    ])
    return 0


# ==================== tts ====================
def cmd_tts(args) -> int:
    text = args.text
    out = args.output or "output.mp3"
    voice = args.voice or "zh-HK-HiuMaanNeural"

    from tts.generator import TaigiTTS
    tts = TaigiTTS(config_path=args.config)
    tts.provider = "edge_tts"
    tts.tts_config["voice"] = voice

    ok = tts.synthesize_sentence(text, out)
    if ok:
        _emit(args, {"ok": True, "text": text, "output": out, "voice": voice},
              [f"[+] 成功合成廣東話語音: {out} (語音: {voice})"])
        return 0
    else:
        _emit(args, {"ok": False, "error": "TTS 合成失敗"}, ["[-] TTS 合成失敗"])
        return 1


# ==================== generate ====================
def cmd_generate(args) -> int:
    case_path = args.case
    if not os.path.exists(case_path):
        _emit(args, {"error": f"找不到案例檔案: {case_path}"}, [f"[-] 找不到案例檔案: {case_path}"])
        return 1

    from generators.material_generator import MaterialGenerator
    gen = MaterialGenerator(config_path=args.config)
    # 強制設定語音 provider 為 edge_tts
    gen.tts.provider = "edge_tts"
    res = gen.generate_all(case_path)
    _emit(args, {"ok": bool(res), "result": res}, [f"[+] 粵語教材生成完畢！結果目錄: {res}"])
    return 0 if res else 1


# ==================== games ====================
def cmd_games(args) -> int:
    target_dir = args.dir
    if not os.path.exists(target_dir):
        _emit(args, {"error": f"目錄不存在: {target_dir}"}, [f"[-] 目錄不存在: {target_dir}"])
        return 1

    from generators.game_generator import GameGenerator
    gen = GameGenerator()
    out_file = gen.generate_interactive_web(target_dir)
    if out_file:
        _emit(args, {"ok": True, "output": out_file}, [f"[+] 離線互動遊戲網頁已生成: {out_file}"])
        return 0
    return 1


def main():
    parser = argparse.ArgumentParser(description="粵語 (Cantonese) 教材 AI Agent CLI")
    parser.add_argument("--config", default="config.json", help="設定檔路徑")
    parser.add_argument("--json", action="store_true", help="以 JSON 格式輸出")

    subparsers = parser.add_subparsers(dest="subcommand", help="子指令")

    # doctor
    subparsers.add_parser("doctor", help="環境健檢")

    # piau
    p_piau = subparsers.add_parser("piau", help="漢字 → 粵拼標音")
    p_piau.add_argument("text", help="要標音的廣東話漢字文本")

    # tts
    p_tts = subparsers.add_parser("tts", help="廣東話語音合成")
    p_tts.add_argument("text", help="文本內容")
    p_tts.add_argument("-o", "--output", default="output.mp3", help="輸出檔名")
    p_tts.add_argument("--voice", default="zh-HK-HiuMaanNeural", help="語音 (zh-HK-HiuMaanNeural / zh-HK-WanLungNeural)")

    # generate
    p_gen = subparsers.add_parser("generate", help="教材生成")
    p_gen.add_argument("--case", required=True, help="測試教案 JSON 路徑")

    # games
    p_games = subparsers.add_parser("games", help="互動遊戲網站生成")
    p_games.add_argument("--dir", required=True, help="教材產出資料夾路徑")

    args = parser.parse_args()

    if not args.subcommand:
        parser.print_help()
        sys.exit(0)

    handlers = {
        "doctor": cmd_doctor,
        "piau": cmd_piau,
        "tts": cmd_tts,
        "generate": cmd_generate,
        "games": cmd_games,
    }

    handler = handlers.get(args.subcommand)
    if handler:
        sys.exit(handler(args))
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
