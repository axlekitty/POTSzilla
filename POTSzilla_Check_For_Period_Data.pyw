"""Read-only check: looks through a PotsZilla folder for anything that still holds period or cycle data. Changes nothing.
Put this file in the folder you want checked (next to garmin_cache and symptoms.csv) and double-click it. A window shows the result.
Skips any folder or file with 'token' in its name, and settings.json. Copies elsewhere (Downloads, backups, cloud sync, Visible) are not checked."""
import csv, re, sys
from pathlib import Path

WORDS = re.compile(r"period|menstru|cycle|ovulat|luteal|follicular|spotting|cramp|pms|discharge|pregnan|fertil|cervical|bleed", re.I)
SYM_COLS = ("period", "mood", "discharge", "period_symptoms")


def skip(p):
    return any("token" in part.lower() for part in p.parts) or p.name.lower() == "settings.json"


def scan(base):
    base = Path(base)
    problems, checked = [], 0
    for f in sorted(base.rglob("*")):
        if not f.is_file() or skip(f.relative_to(base)) or f.suffix.lower() not in (".csv", ".json", ".html", ".txt"):
            continue
        checked += 1
        rel = f.relative_to(base)
        try:
            ext = f.suffix.lower()
            if ext == ".csv":
                with open(f, newline="", encoding="utf-8-sig", errors="replace") as fh:
                    rows = list(csv.DictReader(fh))
                cols = [c.strip().lower() for c in (rows[0].keys() if rows else [])]
                if "tracker_name" in cols:                                 # a Visible file: tracker names and categories
                    hits = [r for r in rows if WORDS.search((r.get("tracker_name") or "") + " " + (r.get("tracker_category") or ""))]
                    if hits:
                        problems.append(f"{rel}: {len(hits)} Visible row(s) about periods or the cycle")
                elif f.name.lower() == "symptoms.csv":                     # your own log: the cycle columns must be empty
                    for c in SYM_COLS:
                        n = sum(1 for r in rows if (r.get(c) or "").strip())
                        if n:
                            problems.append(f"{rel}: column '{c}' still has {n} entr{'y' if n == 1 else 'ies'}")
                else:
                    head = [c for c in cols if WORDS.search(c)]
                    if head:
                        problems.append(f"{rel}: has cycle-related column(s): {', '.join(head)}")
            elif ext in (".html", ".txt"):
                text = f.read_text(encoding="utf-8", errors="replace")
                text = re.sub(r"<(style|script).*?</\1>", "", text, flags=re.S | re.I)
                n = len(WORDS.findall(re.sub(r"<[^>]+>", " ", text)))
                if n and f.name.lower().startswith(("garmin_dashboard", "garmin_export")):
                    problems.append(f"{rel}: mentions period/cycle words {n} time(s)")
            elif f.name.lower().startswith("menstrual"):
                problems.append(f"{rel}: Garmin cycle-tracking file is still here")
        except Exception as ex:
            problems.append(f"{rel}: could not be read ({ex})")
    head = f"Folder checked:\n{base}\n\nFiles looked at: {checked}\n\n"
    body = ("STILL CONTAINS CYCLE DATA:\n" + "\n".join("  - " + p for p in problems)) if problems else "No period or cycle data found in these files."
    return head + body + "\n\nThis only covers this folder. Copies elsewhere (Downloads, Phone Link, backups, cloud sync, your Visible account) are not checked."


def main():
    base = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
    try:
        import tkinter as tk
        from tkinter import filedialog
    except Exception:
        print(scan(base))
        return
    root = tk.Tk()
    root.title("Check for period data")
    root.geometry("640x420")
    bar = tk.Frame(root)
    bar.pack(side="bottom", fill="x", pady=6)             # packed first so the buttons always stay visible
    box = tk.Text(root, wrap="word", font=("Segoe UI", 10), padx=10, pady=10)
    box.pack(side="top", fill="both", expand=True)

    def show(p):
        box.config(state="normal")
        box.delete("1.0", "end")
        box.insert("1.0", scan(p))
        box.config(state="disabled")

    def other():
        d = filedialog.askdirectory(parent=root, title="Choose the folder to check", initialdir=str(base))
        if d:
            show(d)
    tk.Button(bar, text="Check a different folder...", command=other).pack(side="left", padx=10)
    tk.Button(bar, text="Close", command=root.destroy).pack(side="right", padx=10)
    show(base)
    root.mainloop()


if __name__ == "__main__":
    main()
