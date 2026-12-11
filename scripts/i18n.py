"""언어 선택 공통 도구. --lang ko|en|ja, 없으면 시스템 언어(로캘)로 판단하고, 모르면 한국어."""
import locale, os, sys

LANGS = ("ko", "en", "ja")


def detect_lang(argv=None):
    argv = sys.argv if argv is None else argv
    for i, a in enumerate(argv):
        if a.startswith("--lang="):
            v = a.split("=", 1)[1].lower()
            return v if v in LANGS else "ko"
        if a == "--lang" and i + 1 < len(argv):
            v = argv[i + 1].lower()
            return v if v in LANGS else "ko"
    cands = [os.environ.get(k) for k in ("LC_ALL", "LC_MESSAGES", "LANG")]
    try:
        cands.append(locale.getlocale()[0])
    except Exception:
        pass
    if sys.platform.startswith("win"):
        try:
            import ctypes
            buf = ctypes.create_unicode_buffer(85)
            ctypes.windll.kernel32.GetUserDefaultLocaleName(buf, 85)
            cands.append(buf.value)
        except Exception:
            pass
    for c in cands:
        if not c:
            continue
        c = c.lower()
        for l in LANGS:
            if c.startswith(l):
                return l
    return "ko"


def strip_lang(argv):
    """위치 인자 처리용: --lang 과 그 값을 뺀 목록."""
    out, skip = [], False
    for a in argv:
        if skip:
            skip = False; continue
        if a == "--lang":
            skip = True; continue
        if a.startswith("--lang="):
            continue
        out.append(a)
    return out
