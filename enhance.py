#!/usr/bin/env python3
"""Оформление заметок: адреса -> код (не кликабельные), диаграммы обмена (Mermaid).
Запуск из корня репозитория:  python enhance.py
Скрипт можно запускать повторно: уже обработанное он не трогает."""
import base64, re, sys, zlib
from pathlib import Path

sys.dont_write_bytecode = True
from enhance_data import SUMMARIES_B64

ROLES = {
    "192.168.1.10": "Клиент", "203.0.113.10": "Сервер", "8.8.8.8": "DNS-резолвер",
    "192.168.1.1": "Маршрутизатор", "198.51.100.7": "Маршрутизатор (NAT)",
    "203.0.113.20": "Медиасервер", "198.51.100.200": "Собеседник",
    "192.0.2.19": "STUN-сервер", "198.51.100.53": "Авторитетный сервер",
    "198.41.0.4": "Корневой сервер", "192.5.6.30": "Сервер TLD .com",
    "Broadcast": "Все (broadcast)",
}
ADDR = re.compile(
    r"(?:\b[a-z][a-z0-9+.-]*://[\w][^\s)`]*)"
    r"|(?:\bwww\.[A-Za-z0-9.-]+(?::\d+)?(?:/[^\s)`]*)?)"
    r"|(?:\b\d{1,3}(?:\.\d{1,3}){3}(?::\d+)?(?:/\d+)?)"
    r"|(?:\b(?:[0-9a-f]{2}:){5}[0-9a-f]{2}\b)"
    r"|(?:\b(?:[a-z0-9-]+\.)+(?:com|org|net|io|local|google)\b(?::\d+)?)",
    re.I)
SKIP = re.compile(r"(```.*?```|`[^`\n]*`|\[[^\]\n]*\]\([^)\n]*\))", re.S)
KEEP = ("vercel.app",)

def wrap(seg):
    def r(m):
        t = m.group(0)
        tail = ""
        while t and t[-1] in ".,;:!?":
            tail = t[-1] + tail; t = t[:-1]
        if any(k in t for k in KEEP):
            return m.group(0)
        return "`" + t + "`" + tail
    return ADDR.sub(r, seg)

def fix_addresses(text):
    parts = SKIP.split(text)
    return "".join(p if i % 2 else wrap(p) for i, p in enumerate(parts))

def clean(s):
    s = re.sub(r"[;#]", ",", s.replace("`", ""))
    return s.strip()[:70]

def diagram(text):
    m = re.search(r"## Журнал пакетов\n(.*?)(?=\n## |\Z)", text, re.S)
    if not m or "```mermaid" in m.group(1) or "## Диаграмма обмена" in text:
        return text
    rows = []
    for ln in m.group(1).splitlines():
        c = [x.strip().replace("`", "") for x in ln.strip().strip("|").split("|")]
        if len(c) >= 7 and c[0].isdigit():
            rows.append(c)
    if not rows:
        return text
    rows = rows[:25]
    names, order = {}, []
    for c in rows:
        for who in (c[2], c[3]):
            if who not in names:
                names[who] = "P%d" % (len(names) + 1); order.append(who)
    out = ["## Диаграмма обмена", "", "```mermaid", "sequenceDiagram"]
    for who in order:
        role = ROLES.get(who)
        label = role if who == "Broadcast" else (f"{role} {who}" if role and role != who else who)
        out.append(f"    participant {names[who]} as {label}")
    for c in rows:
        out.append(f"    {names[c[2]]}->>{names[c[3]]}: {c[0]}. {c[4]} - {clean(c[5])}")
    out += ["```", "", "Диаграмма построена по журналу пакетов ниже; стрелки идут в порядке пакетов.", ""]
    block = "\n".join(out) + "\n"
    return text[:m.start()] + block + text[m.start():]

# Итоги: единый раздел "## Итоги" в каждой заметке.
# Тексты хранятся в enhance_data.py (сжатый блок) и вставляются, только если раздела ещё нет.
SUMMARIES_RAW = zlib.decompress(base64.b64decode(SUMMARIES_B64)).decode("utf-8")

def load_summaries():
    out, key, buf = {}, None, []
    for ln in SUMMARIES_RAW.strip().splitlines():
        if ln.startswith("@"):
            if key:
                out[key] = "\n".join(buf).strip()
            key, buf = ln[1:].strip(), []
        else:
            buf.append(ln)
    if key:
        out[key] = "\n".join(buf).strip()
    return out

SUMMARIES = load_summaries()

def normalize_summary(text):
    text = re.sub(r"^## Итоги урока[ \t]*$", "## Итоги", text, flags=re.M)
    return re.sub(r"(^## Итоги\n\n)\*\*(.+?)\*\*", r"\1\2", text, count=1, flags=re.M)

def add_summary(text, key):
    body = SUMMARIES.get(key)
    if not body or re.search(r"^## Итоги", text, re.M):
        return text
    for marker in ("## Диаграмма обмена", "## Журнал пакетов", "## Связанные протоколы"):
        pos = text.find("\n" + marker)
        if pos != -1:
            return text[:pos + 1] + "## Итоги\n\n" + body + "\n\n" + text[pos + 1:]
    return text

def main():
    root = Path("docs")
    if not root.exists():
        sys.exit("Запустите скрипт из корня репозитория (там, где папка docs).")
    changed = 0
    for f in sorted(root.rglob("*.md")):
        old = f.read_text(encoding="utf-8")
        new = fix_addresses(diagram(add_summary(normalize_summary(old), f.stem)))
        if new != old:
            f.write_text(new, encoding="utf-8"); changed += 1
    print("Обработано файлов:", changed)

if __name__ == "__main__":
    main()
