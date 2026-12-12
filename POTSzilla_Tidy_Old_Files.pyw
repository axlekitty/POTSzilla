"""PotsZilla: move files left in their OLD places into the new folder layout. Double-click to run.

Older versions kept PotsZilla's own files in garmin_cache or loose in the main folder. Newer versions keep them like this:

    garmin_cache/            only what was pulled from Garmin (and your login). Safe to delete to pull everything again.
    potszilla_data/          settings, weather, notes the app keeps
        visible/             your saved Visible history
        fitbit/              days imported from a Fitbit / Google Health export
        exports/             files the app writes for you to read (garmin_export.csv, period_cycles.csv, error log)

Put this file in the same folder as the dashboard. It shows what it would move and asks Yes or No first. It MOVES files and never overwrites a file
that is already in the new place. If you have run it before and a file is already in the new place, it checks that the old copy is exactly the same
(same size and same contents) and then asks a SEPARATE Yes or No before deleting that old copy. Different files are never deleted. It never touches
your login (garmin_cache/tokens), symptoms.csv, or your Visible and Fitbit export files.
The dashboard does the same move by itself every time it runs; this is only a way to do it by hand and see exactly what happened.
"""
import hashlib
import shutil
import sys
from pathlib import Path


def find_main_folder():
    here = Path(sys.argv[1]).expanduser() if len(sys.argv) > 1 else Path(__file__).resolve().parent
    if here.name.lower() in ("garmin_cache", "potszilla_data"):
        here = here.parent
    return here


def plan(main):
    cache, data = main / "garmin_cache", main / "potszilla_data"
    vis, fit, exp = data / "visible", data / "fitbit", data / "exports"
    pairs = []
    for n in ("settings.json", "sleep_checked.txt", "no_period_question.txt", "weather.json"):
        pairs.append((cache / n, data / n))
    for n in ("visible_history.csv", "visible_last_folder.txt", "visible_last_import.txt"):
        pairs += [(cache / n, vis / n), (data / n, vis / n)]
    pairs.append((data / "fitbit_history.json", fit / "fitbit_history.json"))
    for n in ("garmin_export.csv", "garmin_export_summary.txt", "period_cycles.csv", "garmin_error_log.txt"):
        pairs.append((main / n, exp / n))
    seen, out = set(), []
    for old, new in pairs:
        if old.is_file() and old not in seen:
            seen.add(old)
            out.append((old, new))
    return out


def fold_nested_cache(main):
    """A garmin_cache folder inside garmin_cache (and a second tokens folder in it) from an old bug: list what would move up."""
    cache = main / "garmin_cache"
    inner = cache / "garmin_cache"
    out = []
    if inner.is_dir() and not inner.is_symlink():
        for it in sorted(inner.iterdir()):
            out.append((it, cache / it.name))
    return out


def same_file(a, b):
    """True only when both are files with the same size and the same contents."""
    try:
        if not (a.is_file() and b.is_file()) or a.stat().st_size != b.stat().st_size:
            return False
        ha, hb = hashlib.sha256(), hashlib.sha256()
        with open(a, "rb") as fa, open(b, "rb") as fb:
            while True:
                x, y = fa.read(1 << 20), fb.read(1 << 20)
                ha.update(x)
                hb.update(y)
                if not x and not y:
                    break
        return ha.digest() == hb.digest()
    except OSError:
        return False


def sort_items(items):
    """Splits the (old, new) pairs: to_move (nothing in the new place yet), same (already in the new place and identical), differ (already there but not the same)."""
    to_move, same, differ = [], [], []
    for old, new in items:
        if not new.exists():
            to_move.append((old, new))
        elif same_file(old, new):
            same.append((old, new))
        else:
            differ.append((old, new))
    return to_move, same, differ


def move_all(items):
    moved, failed = [], []
    for old, new in items:
        try:
            if new.exists():
                continue
            new.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(old), str(new))
            moved.append((old, new))
        except Exception as ex:
            failed.append((old, f"{type(ex).__name__}: {ex}"))
    for d in sorted({o.parent for o, _ in items if o.parent.name == "garmin_cache" and o.parent.parent.name == "garmin_cache"}):
        try:
            d.rmdir()                         # only succeeds when the folder is empty
        except OSError:
            pass
    return moved, failed


def delete_old_copies(items):
    """Deletes the old copy of each pair, but only if it is still exactly the same as the file in the new place."""
    gone, failed = [], []
    for old, new in items:
        try:
            if same_file(old, new):
                old.unlink()
                gone.append(old)
            else:
                failed.append((old, "no longer identical to the new copy, so it was kept"))
        except Exception as ex:
            failed.append((old, f"{type(ex).__name__}: {ex}"))
    return gone, failed


NOTICE = ("This tidies PotsZilla's folders. Files that older versions left in the wrong place are moved into the new layout. "
          "A file is never replaced if one is already in the new place.\n\n"
          "If you have run this before, it also checks old copies against the files in the new place. Nothing is deleted without a separate "
          "Yes: an old copy is only offered for deletion when it is exactly the same file (same size and contents). Different files are always kept.\n\n"
          "Your Garmin login, symptoms.csv and your Visible and Fitbit export files are not touched.")


def lines(root, pairs):
    return "\n".join(f"{old.relative_to(root)}   ->   {new.relative_to(root)}" for old, new in pairs)


def summary(root, moved, failed, differ):
    out = [f"Moved {len(moved)} file(s)."] if moved else []
    for old, why in failed:
        out.append(f"Could not move {old.relative_to(root)} ({why}). The dashboard still reads it from where it is.")
    if differ:
        out.append("These old files are NOT the same as the file in the new place, so they were kept. Compare them yourself:\n" + lines(root, differ))
    return "\n\n".join(out)


def run_window(root, items):
    import tkinter as tk
    from tkinter import scrolledtext
    to_move, same, differ = sort_items(items)
    win = tk.Tk()
    win.title("PotsZilla: tidy old files")
    win.geometry("780x560")
    tk.Label(win, text="Tidy PotsZilla's old files", font=("Segoe UI", 14, "bold")).pack(anchor="w", padx=14, pady=(14, 4))
    tk.Label(win, text=NOTICE, justify="left", wraplength=740).pack(anchor="w", padx=14)
    tk.Label(win, text=f"Folder: {root}", justify="left", fg="#555").pack(anchor="w", padx=14, pady=(8, 0))
    box = scrolledtext.ScrolledText(win, height=14, wrap="none")
    box.pack(fill="both", expand=True, padx=14, pady=8)
    bar = tk.Frame(win)
    bar.pack(fill="x", padx=14, pady=(0, 14))
    state = {"moved": [], "failed": []}

    def show(text):
        box.config(state="normal")
        box.delete("1.0", "end")
        box.insert("1.0", text)
        box.config(state="disabled")

    def buttons(question, yes_text, yes_cmd, no_text="No, close"):
        for w in bar.winfo_children():
            w.destroy()
        if question:
            tk.Label(bar, text=question).pack(side="left")
        tk.Button(bar, text=no_text, width=14, command=win.destroy).pack(side="right", padx=(8, 0))
        if yes_cmd:
            tk.Button(bar, text=yes_text, width=18, command=yes_cmd).pack(side="right")

    def offer_delete(intro=""):
        if same:
            show(intro + "These old copies are exactly the same as the files in the new place:\n\n" + lines(root, same)
                 + "\n\nDeleting them removes only the old copies. The files in the new place stay.")
            buttons("Delete the old copies?", "Yes, delete old copies", do_delete, "No, keep them")
        else:
            show((intro or "") + (summary(root, state["moved"], state["failed"], differ) or "Nothing more to do.") + "\n\nNothing was deleted.")
            buttons("", "", None, "Close")

    def do_move():
        state["moved"], state["failed"] = move_all(to_move)
        offer_delete(summary(root, state["moved"], state["failed"], []) + ("\n\n" if state["moved"] or state["failed"] else ""))

    def do_delete():
        gone, failed = delete_old_copies(same)
        out = f"Deleted {len(gone)} old copy(ies). The files in the new place were not touched."
        for old, why in failed:
            out += f"\n\nKept {old.relative_to(root)}: {why}"
        if differ:
            out += "\n\n" + summary(root, [], [], differ)
        show(out)
        buttons("", "", None, "Close")

    if to_move:
        show("These would be moved:\n\n" + lines(root, to_move) + ("\n\nAlso found, already in the new place:\n\n" + lines(root, same + differ) if same or differ else ""))
        buttons("Move these files now?", "Yes, move them", do_move, "No, close")
    elif same:
        offer_delete()
    elif differ:
        show(summary(root, [], [], differ) + "\n\nNothing was changed.")
        buttons("", "", None, "Close")
    else:
        show("Nothing to tidy: every file is already where it belongs.")
        buttons("", "", None, "Close")
    win.mainloop()


def ask(q):
    return input(q + " Type y for yes or n for no, then press Enter: ").strip().lower() in ("y", "yes")


def run_console(root, items):
    to_move, same, differ = sort_items(items)
    print(NOTICE + f"\n\nFolder: {root}\n")
    if not (to_move or same or differ):
        print("Nothing to tidy: every file is already where it belongs.")
        return
    moved, failed = [], []
    if to_move:
        print("These would be moved:\n\n" + lines(root, to_move) + "\n")
        if ask("Move them now?"):
            moved, failed = move_all(to_move)
            print("\n" + (summary(root, moved, failed, []) or "") + "\n")
        else:
            print("Nothing was changed.")
            return
    if same:
        print("These old copies are exactly the same as the files in the new place:\n\n" + lines(root, same) + "\n")
        if ask("Delete the old copies? The files in the new place stay."):
            gone, bad = delete_old_copies(same)
            print(f"\nDeleted {len(gone)} old copy(ies).")
            for old, why in bad:
                print(f"Kept {old.relative_to(root)}: {why}")
        else:
            print("The old copies were kept.")
    if differ:
        print("\n" + summary(root, [], [], differ))


def main():
    root = find_main_folder()
    if not (root / "garmin_cache").is_dir() and not (root / "potszilla_data").is_dir():
        msg = "I can't see a garmin_cache or potszilla_data folder here. Put this file in the same folder as the dashboard and run it again."
        try:
            import tkinter as tk
            from tkinter import messagebox
            r = tk.Tk(); r.withdraw(); messagebox.showinfo("PotsZilla: tidy old files", msg); r.destroy()
        except Exception:
            print(msg)
        return
    items = plan(root) + fold_nested_cache(root)
    try:
        import tkinter  # noqa: F401
    except Exception:
        return run_console(root, items)
    run_window(root, items)


if __name__ == "__main__":
    main()
