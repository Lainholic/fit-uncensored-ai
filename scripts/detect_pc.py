#!/usr/bin/env python3
"""내 PC 사양(GPU VRAM, RAM, 디스크)을 읽어 JSON으로 출력합니다. 읽기만 하고 아무것도 설치/변경하지 않습니다."""
import json, os, platform, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from i18n import detect_lang, strip_lang


def run(cmd):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, errors="replace", timeout=15, check=True).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return ""


def gpu():
    out = run(["nvidia-smi", "--query-gpu=name,memory.total,memory.used", "--format=csv,noheader,nounits"])
    candidates = []
    for line in out.splitlines():
        parts = [part.strip() for part in line.rsplit(",", 2)]
        if len(parts) != 3 or not parts[1].isdecimal():
            continue
        name, total, used = parts
        total = int(total)
        if total <= 0:
            continue
        used = int(used) if used.isdecimal() and int(used) <= total else None
        free = total - used if used is not None else None
        candidates.append((free if free is not None else -1, total, name, used))
    if not candidates:
        return None
    free, total, name, used = max(candidates, key=lambda item: item[:2])
    return {"name": name, "vram_total_gb": round(total / 1024, 2),
            "vram_used_gb": round(used / 1024, 2) if used is not None else None,
            "vram_free_gb": round(free / 1024, 2) if free >= 0 else None}


def ram_gb():
    try:
        if sys.platform.startswith("win"):
            import ctypes

            class MS(ctypes.Structure):
                _fields_ = [("l", ctypes.c_ulong), ("m", ctypes.c_ulong), ("total", ctypes.c_ulonglong)] + [
                    (f"x{i}", ctypes.c_ulonglong) for i in range(6)]
            s = MS()
            s.l = ctypes.sizeof(MS)
            if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(s)) and s.total:
                return round(s.total / 1024**3, 1)
        elif sys.platform == "darwin":
            total = run(["sysctl", "-n", "hw.memsize"])
            if total.isdecimal() and int(total) > 0:
                return round(int(total) / 1024**3, 1)
        elif sys.platform.startswith("linux"):
            with open("/proc/meminfo", encoding="ascii") as f:
                return round(int(f.readline().split()[1]) / 1024**2, 1)
    except (OSError, ValueError, IndexError):
        return None
    return None


def main():
    lang = detect_lang()
    rest = [a for a in strip_lang(sys.argv[1:]) if not a.startswith("--")]
    path = rest[0] if rest else os.path.expanduser("~")
    arch = platform.machine().lower()
    info = {
        "os": sys.platform,
        "arch": arch,
        "apple_silicon": sys.platform == "darwin" and (arch == "arm64" or run(["sysctl", "-n", "hw.optional.arm64"]) == "1"),
        "gpu": gpu(),
        "ram_gb": ram_gb(),
        "disk_free_gb": round(shutil.disk_usage(path).free / 1024**3, 1),
        "ollama_installed": bool(shutil.which("ollama")),
    }
    info["lang"] = lang
    g = info["gpu"]
    unknown = {"ko": "확인 불가", "en": "unknown", "ja": "不明"}[lang]
    gpu_txt = f"{g['name']} {g['vram_total_gb']} GiB" if g else unknown
    ram_txt = f"{info['ram_gb']} GiB" if info["ram_gb"] is not None else unknown
    yes = {True: {"ko": "설치됨", "en": "installed", "ja": "インストール済み"}, False: {"ko": "없음", "en": "not installed", "ja": "未インストール"}}[info["ollama_installed"]][lang]
    summary = {
        "ko": f"GPU: {gpu_txt} / RAM: {ram_txt} / 디스크 여유: {info['disk_free_gb']} GiB / Ollama: {yes}",
        "en": f"GPU: {gpu_txt} / RAM: {ram_txt} / free disk: {info['disk_free_gb']} GiB / Ollama: {yes}",
        "ja": f"GPU: {gpu_txt} / RAM: {ram_txt} / 空き容量: {info['disk_free_gb']} GiB / Ollama: {yes}",
    }[lang]
    print(summary)
    print(json.dumps(info, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
