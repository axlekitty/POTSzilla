"""POTSzilla food log: an optional add-on for the PotsZilla dashboard.

Two things in one file:
  1. Double-click it to open the food log page in your browser (it only listens on this computer and shuts itself down). Each entry goes in
     food_log.csv in potszilla_data/food (older versions kept it in the main app folder; it is moved there for you); foods you save from a label go in my_foods.json next to it.
  2. When this file sits in the plugins folder next to the dashboard script, the Patterns tab gets a "Foods, Flares, and Fluids" subtab.
     Remove the file and the section is simply gone, as if it never existed.

It only reads the flare days the dashboard already found. It never touches Garmin's data, settings or logins, and it sends nothing anywhere.
A few days of data can only point at a pattern, never prove a cause: treat the numbers as a hint to try, not a verdict.
"""
import csv
import datetime as dt
import json
import re
import secrets
import shutil
import threading
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from collections import defaultdict
from html import escape as _esc
from pathlib import Path

ADDON_API = 1
TAB = "patterns"
_HERE = Path(__file__).resolve().parent
_MAIN = _HERE.parent if _HERE.name.lower() == "plugins" else _HERE
_FOOD_FILES = ("food_log.csv", "my_foods.json", "my_foods_removed.json", "food_log_removed.csv", "food_log_before_columns.csv")


def _food_folder():
    """Your food files live in potszilla_data/food (not in the plugins folder, so removing the plugin never removes them). Older versions kept them in the main folder:
    they are copied over once, the copies checked, and only then are the old ones removed. If anything cannot be copied, the old folder keeps being used. Nothing is overwritten."""
    new = _MAIN / "potszilla_data" / "food"
    try:
        new.mkdir(parents=True, exist_ok=True)
        todo = [n for n in _FOOD_FILES if (_MAIN / n).exists() and not (new / n).exists()]
        done = []
        for n in todo:
            try:
                shutil.copy2(_MAIN / n, new / n)
                if (new / n).stat().st_size != (_MAIN / n).stat().st_size:
                    raise OSError("copy is a different size")
                done.append(n)
            except OSError:
                for m in done:
                    try:
                        (new / m).unlink()
                    except OSError:
                        pass
                return _MAIN                                    # could not copy everything: keep using the old place
        for n in done:
            try:
                (_MAIN / n).unlink()
            except OSError:
                try:
                    (_MAIN / n).rename(_MAIN / (n + ".moved.bak"))
                except OSError:
                    pass
        return new
    except OSError:
        return _MAIN


LOG = _food_folder() / "food_log.csv"
HEAD = ["date", "meal", "food", "qty", "calories", "carbs_g", "sodium_mg", "logged_at"]
FOODS = LOG.with_name("my_foods.json")
MEALS = ["", "breakfast", "lunch", "dinner", "snack"]
IDLE_MINUTES = 20        # the page shuts itself down after this long with no activity
WINDOW_DAYS = 1          # a flare or crash on the day you ate it, or the day after, counts as "followed by"
MIN_TIMES = 4            # below this many logs a food is shown as "too few to say"


def read_log():
    """[(date, meal, food)] from food_log.csv; an empty list when there is none or it cannot be read."""
    try:
        if not LOG.exists():
            return []
        out = []
        with open(LOG, newline="", encoding="utf-8-sig") as fh:
            for r in csv.DictReader(fh):
                try:
                    d = dt.date.fromisoformat((r.get("date") or "").strip())
                except ValueError:
                    continue
                food = (r.get("food") or "").strip()
                if food:
                    out.append((d, (r.get("meal") or "").strip(), food))
        return out
    except Exception:
        return []


def add_entries(day, meal, text):
    """Adds one row per food (foods separated by commas). Returns how many were added."""
    foods = [x.strip() for x in text.replace(";", ",").split(",") if x.strip()]
    if not foods:
        return 0
    new = not LOG.exists() or LOG.stat().st_size == 0
    with open(LOG, "a", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        if new:
            w.writerow(HEAD)
        for x in foods:
            w.writerow([day.isoformat(), meal, x])
    return len(foods)


def _num(x, hi=100000):
    """A non-negative number or None. Accepts what people type: 518, "518 mg", "1,553", "31 g"."""
    if isinstance(x, (int, float)) and not isinstance(x, bool):
        v = float(x)
    else:
        m = re.search(r"\d[\d,]*\.?\d*|\.\d+", str(x or ""))
        if not m:
            return None
        try:
            v = float(m.group().replace(",", ""))
        except ValueError:
            return None
    return round(v, 2) if 0 <= v <= hi else None


def read_foods():
    """Foods you saved from a label: [{name, unit, cal, carb, sugar, na}]."""
    try:
        if FOODS.exists():
            data = json.loads(FOODS.read_text(encoding="utf-8"))
            return [x for x in data if isinstance(x, dict) and str(x.get("name", "")).strip()]
    except Exception:
        pass
    return []


def save_food(d):
    """Adds or replaces (same name) a saved food. Raises ValueError when the name is empty."""
    name = " ".join(str(d.get("name", "")).split())[:80]
    if not name:
        raise ValueError("Give the food a name.")
    item = {"name": name, "unit": " ".join(str(d.get("unit", "")).split())[:80],
            "cal": _num(d.get("cal")), "carb": _num(d.get("carb")), "sugar": _num(d.get("sugar")), "na": _num(d.get("na"))}
    foods = [x for x in read_foods() if _key(x["name"]) != _key(name)] + [item]
    tmp = FOODS.with_suffix(".tmp")
    tmp.write_text(json.dumps(foods, indent=1), encoding="utf-8")
    tmp.replace(FOODS)
    return item


def delete_food(name):
    """Removes a saved food from my_foods.json. The removed food is kept in my_foods_removed.json, so a mistake can be undone by hand.
    Log entries are never touched. Returns True when something was removed."""
    foods = read_foods()
    keep = [x for x in foods if _key(x["name"]) != _key(name)]
    gone = [x for x in foods if _key(x["name"]) == _key(name)]
    if not gone:
        return False
    try:
        old = json.loads(FOODS.with_name("my_foods_removed.json").read_text(encoding="utf-8"))
    except Exception:
        old = []
    FOODS.with_name("my_foods_removed.json").write_text(json.dumps(old + gone, indent=1), encoding="utf-8")
    tmp = FOODS.with_suffix(".tmp")
    tmp.write_text(json.dumps(keep, indent=1), encoding="utf-8")
    tmp.replace(FOODS)
    return True


def _ensure_header():
    """An older log with only date, meal and food gets the extra columns. A copy of the old file is kept first."""
    if not LOG.exists() or LOG.stat().st_size == 0:
        return
    with open(LOG, newline="", encoding="utf-8-sig") as fh:
        rows = list(csv.DictReader(fh))
        cols = csv.reader(open(LOG, newline="", encoding="utf-8-sig")).__next__()
    if cols == HEAD:
        return
    bak = LOG.with_name("food_log_before_columns.csv")
    if not bak.exists():
        bak.write_bytes(LOG.read_bytes())
    with open(LOG, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(HEAD)
        for r in rows:
            w.writerow([r.get(c, "") for c in HEAD])


def add_items(day, meal, items):
    """items: [{food, qty, cal, carb, na}] where the numbers are per one. One row per food; returns how many rows were added."""
    rows = []
    for it in items:
        food = " ".join(str(it.get("food", "")).split())[:80]
        qty = _num(it.get("qty"), 100)
        if not food or not qty:
            continue
        per = [_num(it.get(k)) for k in ("cal", "carb", "na")]
        tot = ["" if v is None else round(v * qty, 1) for v in per]
        rows.append([day.isoformat(), meal, food, f"{qty:g}"] + tot + [dt.datetime.now().replace(microsecond=0).isoformat()])
    if not rows:
        return 0
    _ensure_header()
    new = not LOG.exists() or LOG.stat().st_size == 0
    with open(LOG, "a", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        if new:
            w.writerow(HEAD)
        w.writerows(rows)
    return len(rows)



def _adopt_strays():
    """Older copies may have left food_log.csv or my_foods.json inside the plugins folder. Merge them into the main folder's files
    (no duplicates), then rename the leftovers to *.merged.bak so nothing is lost and the plugin folder holds no data."""
    try:
        if _HERE.name.lower() != "plugins" or _HERE == LOG.parent:
            return
        sl = _HERE / "food_log.csv"
        if sl.exists() and sl.stat().st_size:
            with open(sl, newline="", encoding="utf-8-sig") as fh:
                old = list(csv.DictReader(fh))
            have = set()
            if LOG.exists() and LOG.stat().st_size:
                _ensure_header()
                with open(LOG, newline="", encoding="utf-8-sig") as fh:
                    have = {(r.get("date"), r.get("meal"), r.get("food"), r.get("logged_at")) for r in csv.DictReader(fh)}
            new = not LOG.exists() or LOG.stat().st_size == 0
            with open(LOG, "a", newline="", encoding="utf-8") as fh:
                w = csv.writer(fh)
                if new:
                    w.writerow(HEAD)
                for r in old:
                    if (r.get("date"), r.get("meal"), r.get("food"), r.get("logged_at")) not in have:
                        w.writerow([r.get(c, "") for c in HEAD])
            sl.rename(sl.with_name("food_log.csv.merged.bak"))
        sf = _HERE / "my_foods.json"
        if sf.exists():
            try:
                old = json.loads(sf.read_text(encoding="utf-8"))
            except Exception:
                old = []
            cur = read_foods()
            names = {str(x.get("name", "")).lower() for x in cur}
            add = [x for x in old if isinstance(x, dict) and str(x.get("name", "")).strip() and str(x.get("name", "")).lower() not in names]
            if add:
                FOODS.write_text(json.dumps(cur + add, indent=1), encoding="utf-8")
            sf.rename(sf.with_name("my_foods.json.merged.bak"))
    except Exception:
        pass


def read_entries(days=120):
    """Every logged row from the last `days` days, with its position in the file: [{i, date, meal, food, qty, cal, carb, na, at}]."""
    out = []
    try:
        if not LOG.exists():
            return out
        cut = dt.date.today() - dt.timedelta(days=days)
        with open(LOG, newline="", encoding="utf-8-sig") as fh:
            for i, r in enumerate(csv.DictReader(fh)):
                try:
                    d = dt.date.fromisoformat((r.get("date") or "").strip())
                except ValueError:
                    continue
                food = (r.get("food") or "").strip()
                if food and d >= cut:
                    out.append({"i": i, "date": d.isoformat(), "meal": (r.get("meal") or "").strip(), "food": food, "qty": _num(r.get("qty")) or 1,
                                "cal": _num(r.get("calories")), "carb": _num(r.get("carbs_g")), "na": _num(r.get("sodium_mg")), "at": (r.get("logged_at") or "").strip()})
    except Exception:
        pass
    return out


def remove_entry(i, day, food):
    """Takes one row out of food_log.csv and puts it in food_log_removed.csv instead of erasing it. The row must match the date and food shown. Returns True when moved."""
    if not LOG.exists():
        return False
    with open(LOG, newline="", encoding="utf-8-sig") as fh:
        rows = list(csv.reader(fh))
    if not rows or not (0 <= i < len(rows) - 1):
        return False
    head, row = rows[0], rows[i + 1]
    rec = dict(zip(head, row))
    if (rec.get("date") or "").strip() != day or (rec.get("food") or "").strip() != food:
        return False
    gone = LOG.with_name("food_log_removed.csv")
    new = not gone.exists() or gone.stat().st_size == 0
    with open(gone, "a", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        if new:
            w.writerow(head + ["removed_at"])
        w.writerow(row + [dt.datetime.now().replace(microsecond=0).isoformat()])
    tmp = LOG.with_suffix(".tmp")
    with open(tmp, "w", newline="", encoding="utf-8") as fh:
        csv.writer(fh).writerows(rows[:i + 1] + rows[i + 2:])
    tmp.replace(LOG)
    return True


def _key(food):
    return " ".join(food.lower().split())


def water_html(f):
    """Water you logged in Garmin Connect, set against flare days. Empty string when Garmin has no water numbers at all."""
    import pandas as pd
    if "water_ml" not in f or not (f["water_ml"].fillna(0) > 0).any():
        return ""
    w = f["water_ml"].where(f["water_ml"] > 0)
    goal = f["water_goal_ml"] if "water_goal_ml" in f else pd.Series(float("nan"), index=f.index)
    known = f.index
    fl_s = f["flare_day"].fillna(False).astype(bool) if "flare_day" in f else pd.Series(False, index=known)
    cr_s = (f["pem"] == 1).fillna(False) if "pem" in f else pd.Series(False, index=known)
    bad = fl_s | cr_s
    logged = w.dropna()
    full_days = [d for d in logged.index if d != known[-1]]                       # today is still being drunk
    last7 = logged[logged.index > known[-1] - pd.Timedelta(days=7)]
    avg7 = last7.mean() if len(last7) else float("nan")
    hit = [d for d in full_days if pd.notna(goal.get(d)) and goal.get(d) > 0 and w[d] >= goal[d]]
    with_goal = [d for d in full_days if pd.notna(goal.get(d)) and goal.get(d) > 0]
    litres = lambda v: "%.1f L" % (v / 1000.0)
    tiles = (f"<div style='display:flex;flex-wrap:wrap;gap:12px;margin:2px 0 14px'>"
             f"<div class='panel' style='flex:1;min-width:150px;margin:0'><div class='muted' style='font-size:12px'>Last 7 days, daily average</div><div style='font-size:24px;font-weight:700'>{litres(avg7) if avg7 == avg7 else 'none yet'}</div></div>"
             f"<div class='panel' style='flex:1;min-width:150px;margin:0'><div class='muted' style='font-size:12px'>Days you met your goal</div><div style='font-size:24px;font-weight:700'>{len(hit)} of {len(with_goal)}</div></div>"
             f"<div class='panel' style='flex:1;min-width:150px;margin:0'><div class='muted' style='font-size:12px'>Days with water logged</div><div style='font-size:24px;font-weight:700'>{len(full_days)}</div></div></div>")
    # one bar per day for the last 14 days, with a tick at that day's goal
    top = max([float(logged.tail(14).max())] + [float(goal.tail(14).max())] if goal.tail(14).notna().any() else [float(logged.tail(14).max())])
    bars = ""
    for d in known[-14:]:
        v = w.get(d)
        g_ = goal.get(d)
        h = 0 if pd.isna(v) else max(3, int(round(float(v) / top * 70)))
        met = pd.notna(v) and pd.notna(g_) and g_ > 0 and v >= g_
        col = "#56B4E9" if met else "#7F90A8"
        tick = f"<div style='position:absolute;left:0;right:0;bottom:{int(round(float(g_) / top * 70))}px;border-top:1px dashed #E4E2DC;opacity:.5'></div>" if pd.notna(g_) and g_ > 0 else ""
        tip = f"{d:%b} {d.day}: " + ("nothing logged" if pd.isna(v) else f"{litres(v)}") + (f" (goal {litres(g_)})" if pd.notna(g_) and g_ > 0 else "")
        bars += (f"<div title='{tip}' style='flex:1;min-width:0;text-align:center'><div style='position:relative;height:70px;display:flex;align-items:flex-end'>"
                 f"{tick}<div style='width:100%;height:{h}px;background:{col};border-radius:3px 3px 0 0'></div></div>"
                 f"<div class='muted' style='font-size:10.5px;margin-top:3px'>{d.day}</div></div>")
    strip = f"<div style='display:flex;gap:4px;align-items:flex-end;margin:4px 0 6px'>{bars}</div>"
    note = "<div class='muted' style='font-size:12.5px;line-height:1.5'>Only water you log in Garmin Connect (or on the watch) shows up here. Each bar is a day, a dashed tick is that day's goal, and blue means the goal was met.</div>"
    return "<h2>Water</h2><p class='sub'>Your water log.</p><div class='panel'>" + tiles + strip + note + "</div>"


def section_html(f, raw_sleep=None):
    """The 'Foods, flares, and fluids' section for the Patterns tab."""
    water = water_html(f)
    _adopt_strays()
    entries = read_log()
    head = "<h2>Foods, flares, and fluids</h2>" + water
    if not entries:
        return head + "<div class='panel muted'>Nothing logged yet. Open POTSzilla_Food_Log.pyw to log what you ate.</div>"
    import pandas as pd
    bad = f["flare_day"].fillna(False).astype(bool) if "flare_day" in f else pd.Series(False, index=f.index)
    if "pem" in f:
        bad = bad | (f["pem"] == 1).fillna(False)
    known = f.index
    followed, f_fl, f_cr = {}, {}, {}
    fl_s = f["flare_day"].fillna(False).astype(bool) if "flare_day" in f else pd.Series(False, index=f.index)
    cr_s = (f["pem"] == 1).fillna(False) if "pem" in f else pd.Series(False, index=f.index)
    for d in known:
        followed[d.date()] = any(bool(bad.get(d + pd.Timedelta(days=k), False)) for k in range(WINDOW_DAYS + 1))
        f_fl[d.date()] = any(bool(fl_s.get(d + pd.Timedelta(days=k), False)) for k in range(WINDOW_DAYS + 1))
        f_cr[d.date()] = any(bool(cr_s.get(d + pd.Timedelta(days=k), False)) for k in range(WINDOW_DAYS + 1))
    cover = [d.date() for d in known if (d + pd.Timedelta(days=WINDOW_DAYS)) <= known[-1]]
    base = (sum(followed[d] for d in cover) / len(cover) * 100) if cover else float("nan")
    per = defaultdict(set)
    shown = {}
    waiting = set()                               # foods eaten on a day that can't be judged yet (the next day isn't in the data)
    for d, meal, food in entries:
        if d in followed and (d + dt.timedelta(days=WINDOW_DAYS)) <= known[-1].date():
            per[_key(food)].add(d)
            shown.setdefault(_key(food), food.strip())
        else:
            waiting.add(_key(food))
    table = []
    for k, days in per.items():
        n = len(days)
        hit = sum(1 for d in days if followed[d])
        table.append((hit / n, n, k, hit))
    chip = lambda txt, col: f"<span class='chip' style='border-color:{col};color:{col}'>{txt}</span>"
    rows = ""
    for pct, n, k, hit in sorted([x for x in table if x[1] >= MIN_TIMES], key=lambda x: (-x[0], -x[1], x[2])):
        hi, lo = pct * 100 > base + 15, pct * 100 < base - 15
        nf, nc_ = sum(1 for d in per[k] if f_fl[d]), sum(1 for d in per[k] if f_cr[d])
        rows += (f"<tr><td>{_esc(shown[k])}</td><td>{n}</td><td>{nf} of {n}</td><td>{nc_} of {n}</td><td>{hit} of {n} ({pct * 100:.0f}%)</td><td class='muted'>{'above' if hi else 'below' if lo else 'about the same as'} your usual ({base:.0f}%)</td>"
                 f"<td>{chip('Maybe', '#E08A00') if hi or lo else chip('No clear difference', '#8D96A3')}</td></tr>")
    few = sorted([x for x in table if x[1] < MIN_TIMES], key=lambda x: (-x[1], x[2]))
    few_html = ""
    if few:
        few_html = ("<div class='muted' style='margin-top:14px;font-size:12.5px'>Not enough logs yet to say anything (a food needs at least "
                    f"{MIN_TIMES} days):</div><div style='margin-top:4px;font-size:13.5px;line-height:1.7'>"
                    + ", ".join(f"{_esc(shown[k])} <span class='muted'>({n})</span>" for _, n, k, _h in few) + "</div>")
    order = {m: i for i, m in enumerate(["breakfast", "lunch", "dinner", "snack", ""])}
    by_day = defaultdict(list)
    for e in read_entries(60):
        by_day[e["date"]].append(e)
    recent = ""
    for day in sorted(by_day, reverse=True)[:7]:                 # one block per day: the date, a divider, then that day's list
        d_ = dt.date.fromisoformat(day)
        items = "".join(f"<li>{_esc(e['meal'].title() + ': ') if e['meal'] else ''}{('%g &times; ' % e['qty']) if e['qty'] != 1 else ''}{_esc(e['food'])}</li>"
                        for e in sorted(by_day[day], key=lambda e: (order.get(e['meal'], 9), e['i'])))
        recent += (f"<div style='margin:12px 0 0;font-weight:600'>{d_:%A, %b} {d_.day}</div>"
                   f"<div style='border-top:1px solid #2a323d;margin:4px 0 2px'></div><ul class='notes' style='margin:4px 0 0'>{items}</ul>")
    if table:
        logged_days = {d for _, _n, k, _h in table for d in per[k]}
        top = ""
        if rows:
            top = ("<table style='width:100%;border-collapse:collapse;font-size:13.5px'><tr class='muted' style='text-align:left'>"
                   "<th>Food</th><th>Days logged</th><th>Followed by a flare</th><th>Followed by a crash</th><th>Either</th><th>Compared with all days</th><th>How sure</th></tr>"
                   f"{rows}</table>")
        else:
            top = (f"<div style='font-size:14px;line-height:1.55'>No food has been logged on enough days to compare yet. You have {len(logged_days)} "
                   f"day{'s' if len(logged_days) != 1 else ''} of food so far, and a food needs at least {MIN_TIMES} days before this page says anything about it. "
                   "Until then it only counts what you ate, so a food that happened to sit near a flare is not a warning sign.</div>")
        tip = ("<div style='margin-top:14px;padding:10px 12px;border-left:3px solid #56B4E9;background:rgba(86,180,233,.07);font-size:13px;line-height:1.55'>"
               "<b>Tip:</b> it can help to log a dish as its separate ingredients instead of one full dish. A pizza is really crust, cheese, tomato sauce and toppings, "
               "and each of those shows up in other meals too, so the page has more days to compare and can tell which part, if any, lines up with flares.</div>")
        body = (top + few_html + tip
                + f"<div class='muted' style='margin-top:12px;font-size:12.5px;line-height:1.5'>'Followed by' means a flare day or crash on the day you ate it or the next day. "
                  f"On all days, about {base:.0f}% are followed by one. A food with few logs can look bad or good by chance, and things you ate together get blamed together, "
                  f"so a hint here is something to test, not proof.</div>"
                + ("<div class='muted' style='margin-top:8px;font-size:12.5px;line-height:1.5'>Note: foods you logged today (or on any day the next day's data isn't in yet) are left out until that data arrives, "
                   "because there is no way to tell yet whether a flare or crash followed them. They still show under Latest entries.</div>" if waiting else ""))
    else:
        body = "<div class='muted'>Entries are logged, but none has a full day after it in your data yet.</div>"
    try:
        _where = str(Path(__file__).resolve().parent)
    except NameError:
        _where = "your plugins folder"
    _open = (f"<p class='sub'>To log more later, double-click POTSzilla_Food_Log.pyw (in {_esc(_where)}). "
             "It opens in your browser and closes itself when you close the tab.</p>")
    return head + "<h2>Foods</h2>" + _open + f"<div class='panel'>{body}<div class='muted' style='margin-top:14px'>Latest entries</div>{recent}</div>"



def subsections(f, raw_sleep=None, helpers=None):
    """The Patterns tab gets a Foods, Flares, and Fluids subtab (water sits inside it when Garmin has water numbers)."""
    html = section_html(f, raw_sleep)
    return [{"key": "foods", "title": "Foods, Flares, and Fluids", "icon": "grid", "badge": 0, "html": html}] if html else []



_PAGE = r"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>POTSzilla food log</title>
<style>
:root{--bg:#0E1621;--s:#162231;--s2:#1c2b3d;--line:#243246;--fg:#EAF0F6;--mu:#93A3B5;--ac:#56B4E9;--acd:#10344a;--am:#F0C05A;--te:#52C2A8}
*{box-sizing:border-box}html,body{margin:0}
body{background:#080d14;font:15px/1.4 "Segoe UI Variable","Segoe UI",system-ui,-apple-system,sans-serif;color:var(--fg);display:flex;justify-content:center;padding:20px 22px}
.win{width:100%;max-width:1100px;background:var(--bg);border-radius:20px;padding:24px 28px 20px;border:1px solid var(--line);position:relative;align-self:flex-start}
h1{font-size:24px;font-weight:650;letter-spacing:-.01em;margin:0 0 2px}
.cols{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:26px;align-items:start}@media (max-width:860px){.cols{grid-template-columns:1fr;gap:0}}
#lab{max-width:640px}
.sub{color:var(--mu);font-size:14px;margin:0 0 16px}
.when{background:var(--s);border-radius:16px;padding:14px 16px 12px;margin-bottom:18px}
.whenrow{display:flex;justify-content:space-between;align-items:baseline;gap:8px;flex-wrap:wrap}
.when b{font-size:19px;font-weight:600}
.days{display:flex;gap:4px;align-items:center}
.d{padding:5px 10px;border:0;border-radius:999px;font:inherit;font-size:13px;background:transparent;color:var(--mu);cursor:pointer;transition:background .4s,color .4s}
.d.on{background:var(--acd);color:#fff}
.d:focus-visible,.step button:focus-visible,.save:focus-visible,.add:focus-visible,.back:focus-visible{outline:2px solid var(--ac);outline-offset:2px}
#dpick{background:var(--s2);border:1px solid var(--line);border-radius:10px;color:var(--fg);font:inherit;font-size:13px;padding:3px 6px;display:none;color-scheme:dark}
input[type=range]{-webkit-appearance:none;appearance:none;width:100%;height:30px;background:transparent;margin:0;cursor:pointer}
input[type=range]:focus{outline:none}input[type=range]:focus-visible::-webkit-slider-thumb{box-shadow:0 0 0 5px rgba(86,180,233,.5)}
input[type=range]::-webkit-slider-runnable-track{height:4px;border-radius:4px;background:linear-gradient(90deg,var(--ac) var(--p,100%),var(--line) var(--p,100%))}
input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:24px;height:24px;margin-top:-10px;border-radius:50%;background:var(--fg);box-shadow:0 0 0 5px rgba(86,180,233,.28)}
input[type=range]::-moz-range-track{height:4px;border-radius:4px;background:var(--line)}
input[type=range]::-moz-range-progress{height:4px;border-radius:4px;background:var(--ac)}
input[type=range]::-moz-range-thumb{width:24px;height:24px;border:0;border-radius:50%;background:var(--fg);box-shadow:0 0 0 5px rgba(86,180,233,.28)}
input[type=range]:focus-visible::-moz-range-thumb{box-shadow:0 0 0 5px rgba(86,180,233,.5)}
.slide{position:relative;margin:34px 30px 0}
.pop{position:absolute;top:-30px;left:0;transform:translateX(-50%) translateY(6px) scale(.9);padding:4px 13px;border-radius:999px;background:var(--ac);color:#05202f;font-weight:650;font-size:13px;opacity:0;transition:opacity .6s,transform .6s;pointer-events:none;white-space:nowrap}
.pop.show{opacity:1;transform:translateX(-50%) translateY(0) scale(1)}
.pop:after{content:"";position:absolute;left:50%;bottom:-4px;width:8px;height:8px;background:var(--ac);transform:translateX(-50%) rotate(45deg)}
.stops{position:relative;height:22px;margin:0 30px}.stops span{position:absolute;top:0;width:90px;margin-left:-45px;text-align:center;color:var(--mu);font-size:13px;transition:color .5s}
.stops span:nth-child(1){left:20%}.stops span:nth-child(2){left:50%}.stops span:nth-child(3){left:80%}.stops span.cur{color:var(--fg);font-weight:600}
.list{display:flex;flex-direction:column;gap:10px}
.food{background:var(--s);border-radius:14px;padding:11px 14px;display:flex;align-items:center;gap:14px;border:1.5px solid transparent;transition:border-color .5s,background .5s}
.food .nm{flex:1;min-width:0}.food .nm b{display:block;font-weight:600;font-size:15px;overflow-wrap:anywhere}
.food .nm small{display:block;color:var(--mu);font-size:13px}
.food.on{background:var(--s2);border-color:var(--ac)}
.step{display:flex;align-items:center;gap:6px}
.step button{width:34px;height:34px;border-radius:10px;border:0;background:var(--line);color:var(--fg);font-size:20px;line-height:1;cursor:pointer;transition:background .4s}
.step button:hover{background:#2f4159}.step output{min-width:30px;text-align:center;font-size:19px;font-weight:650}
.add{border:1.5px dashed var(--line);background:transparent;color:var(--mu);justify-content:center;cursor:pointer;font:inherit;width:100%}
.add:hover{border-color:var(--ac);color:var(--fg)}
.empty{color:var(--mu);font-size:14px;padding:4px 2px 2px}
.other{display:flex;gap:8px}.other .in{flex:1}
.sum{margin:14px 0 12px;display:grid;grid-template-columns:1fr 1fr 1.3fr;gap:10px}
.m{background:var(--s);border-radius:14px;padding:11px 13px}
.m big{display:block;white-space:nowrap;font-size:21px;font-weight:650;letter-spacing:-.01em}
.m span{color:var(--mu);font-size:12.5px;display:flex;align-items:center;gap:6px}
.m svg{width:11px;height:11px}
.save{width:100%;border:0;border-radius:14px;background:var(--ac);color:#05202f;font:650 17px "Segoe UI Variable","Segoe UI",system-ui,sans-serif;padding:14px;cursor:pointer;transition:filter .4s}
.edit{background:none;border:0;color:var(--mu);font:inherit;font-size:12.5px;text-decoration:underline;cursor:pointer;padding:0;margin-top:2px}.edit:hover{color:var(--fg)}.trash{width:34px;height:34px;border-radius:10px;border:0;background:transparent;color:var(--mu);cursor:pointer;display:flex;align-items:center;justify-content:center;transition:background .4s,color .4s}.trash:hover{background:var(--line);color:var(--fg)}.trash svg{width:17px;height:17px}.trash:focus-visible{outline:2px solid var(--ac);outline-offset:2px}.ask{flex:1;min-width:0;font-size:14px}.ask b{overflow-wrap:anywhere}.ask div{margin-top:8px;display:flex;gap:8px}.ask button{border:0;border-radius:10px;padding:7px 14px;font:inherit;font-size:13.5px;cursor:pointer}.ask .del{background:#E69F00;color:#241800;font-weight:650}.ask .keep{background:var(--line);color:var(--fg)}.skip{width:100%;border:0;background:none;color:var(--mu);font:inherit;font-size:14px;text-decoration:underline;cursor:pointer;margin-top:12px}.save:hover{filter:brightness(1.08)}.save[disabled]{opacity:.5;cursor:default}
.fine{text-align:center;color:var(--mu);font-size:12.5px;margin-top:11px}
.toast{background:var(--acd);border-radius:12px;padding:10px 14px;margin-bottom:14px;font-size:14px;display:none}
.form label{display:block;margin:12px 0 5px;color:var(--mu);font-size:13.5px}
.in{background:var(--s);border:1px solid var(--line);border-radius:12px;padding:12px 14px;color:var(--fg);font:inherit;font-size:16px;width:100%}
.in:focus{outline:2px solid var(--ac);outline-offset:1px}
.form .g{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.hint{background:var(--s);border-radius:12px;padding:11px 13px;color:var(--mu);font-size:13.5px;margin-top:14px}
.back{color:var(--mu);font:inherit;font-size:14px;margin-bottom:10px;background:none;border:0;cursor:pointer;padding:0}
.blk{margin-top:0}#save{margin-top:14px}.blk+.blk{margin-top:22px;padding-top:16px;border-top:1px solid var(--line)}.blk h2{font-size:15px;font-weight:650;margin:0 0 3px}.hd{color:var(--mu);font-size:13px;margin:0 0 10px}.logged .none{color:var(--mu);font-size:14px}
.le{background:var(--s);border-radius:12px;padding:9px 12px;margin-bottom:8px;display:flex;align-items:center;gap:10px}.le .tx{flex:1;min-width:0;font-size:14px}.le .tx b{font-weight:600;overflow-wrap:anywhere}
.le small{display:block;color:var(--mu);font-size:12.5px;margin-top:1px}.le .tg{font-size:11.5px;color:var(--mu);border:1px solid var(--line);border-radius:6px;padding:1px 6px;text-transform:capitalize}
.lt{color:var(--mu);font-size:13px;margin-top:4px}.dup{display:none;background:#3a2a05;color:#F6E3B0;border-radius:12px;padding:10px 14px;margin-top:10px;font-size:14px}.dup div{margin-top:8px;display:flex;gap:8px}.dup button{border:0;border-radius:10px;padding:7px 14px;font:inherit;font-size:13.5px;cursor:pointer}.dup .go{background:#E69F00;color:#241800;font-weight:650}.dup .no{background:var(--line);color:var(--fg)}
.recent{margin-top:20px;border-top:1px solid var(--line);padding-top:12px;color:var(--mu);font-size:13px}.recent li{margin:3px 0}.recent ul{margin:6px 0 0;padding-left:18px}
[hidden]{display:none!important}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
</style>
<body>
<section class="win" id="main">
  <h1>What did you eat?</h1>
  <p class="sub">Pick it, set how much, save. That's all.</p>
  <div class="toast" id="toast" role="status"></div>
  <div class="cols"><div class="l">
  <div class="when"><div class="whenrow"><b id="wl">Dinner</b>
    <span class="days"><button class="d" data-day="0">Today</button><button class="d" data-day="1">Yesterday</button><button class="d" data-day="x">Earlier</button><input type="date" id="dpick" aria-label="Pick a date"></span></div>
    <div class="slide"><div class="pop" id="pop">Snack</div><input type="range" id="sl" min="0" max="100" step="1" value="80" aria-label="Which meal"></div>
    <div class="stops"><span data-m="20">Breakfast</span><span data-m="50">Lunch</span><span class="cur" data-m="80">Dinner</span></div></div>
  <button class="food add" id="addlab" style="margin-top:12px">＋ Save a food from its label</button>
  <div class="other" style="margin-top:10px"><input class="in" id="oth" placeholder="Something else: just type its name" maxlength="80" aria-label="Something else"><button class="step-add d on" id="othb" style="border-radius:12px;padding:0 16px">Add</button></div>
  <div class="sum" id="sum"></div>
  <button class="save" id="save">Save</button>
  <div class="dup" id="dup" role="alert"></div>
  <div class="fine">Stays on this computer. Never sent anywhere.</div>
  </div><div class="r">
  <section class="blk"><h2>Saved foods</h2><p class="hd">Foods you saved from a label. Use + to choose how many you are adding, then press Save. Nothing here is logged until you save.</p>
  <div class="list" id="list"></div></section>
  <section class="blk logged" id="logged"></section>
  </div></div>
</section>
<section class="win" id="lab" hidden>
  <button class="back" id="back">&#8249; Back</button>
  <h1>Save a food from its label</h1>
  <p class="sub">Type it once from the box. Next time it's one tap.</p>
  <div class="form">
    <label for="f_name">Name</label><input class="in" id="f_name" maxlength="80" placeholder="Freschetta ham &amp; pineapple">
    <label for="f_unit">What counts as one</label><input class="in" id="f_unit" maxlength="80" placeholder="1 slice = 1/8 pizza">
    <div class="g"><div><label for="f_cal">Calories</label><input class="in" id="f_cal" inputmode="decimal"></div><div><label for="f_carb">Carbs (g)</label><input class="in" id="f_carb" inputmode="decimal"></div></div>
    <div class="g"><div><label for="f_sugar">Sugar (g)</label><input class="in" id="f_sugar" inputmode="decimal"></div><div><label for="f_na">Sodium (mg)</label><input class="in" id="f_na" inputmode="decimal"></div></div>
    <div class="hint">If the box lists a bigger serving than the one you ate, scale it: 1/6 of a pizza to 1/8 is 0.75 times each number. Not sure? Leave a box empty.</div>
  </div>
  <button class="save" id="savef" style="margin-top:20px">Save this food</button>
  <button class="skip" id="skipnum" hidden>Skip the numbers and just log the name</button>
</section>
<script>
const T="__T__";
const $=id=>document.getElementById(id);
const api=(p,b)=>fetch(p,{method:b?"POST":"GET",headers:{"X-Token":T,"Content-Type":"application/json"},body:b?JSON.stringify(b):undefined}).then(r=>r.json());
let foods=[],qty={},extra=[],dayOff="0",pickDate="";
const still=matchMedia('(prefers-reduced-motion:reduce)').matches;
const fmt=n=>Math.round(n).toLocaleString('en-US');
const iso=d=>d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0");
function chosenDate(){if(dayOff==="x")return pickDate||iso(new Date());const d=new Date();d.setDate(d.getDate()-(+dayOff));return iso(d)}
function el(tag,cls,txt){const e=document.createElement(tag);if(cls)e.className=cls;if(txt!=null)e.textContent=txt;return e}
const TRASH='<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 6h12M8 6V4h4v2M6 6l.7 10h6.6L14 6M8.5 9v4.5M11.5 9v4.5"/></svg>';
function row(f,i){
  const saved=f.key.startsWith("s:");
  const r=el("div","food"+((qty[f.key]||0)>0?" on":""));
  const nm=el("div","nm");nm.append(el("b",null,f.name));
  const nums=[f.cal!=null?fmt(f.cal)+" cal":"",f.carb!=null?fmt(f.carb)+" g carbs":"",f.na!=null?fmt(f.na)+" mg sodium":""].filter(Boolean).join(", ");
  const sub=[f.unit,nums].filter(Boolean).join(" \u00b7 ");
  if(sub)nm.append(el("small",null,sub));
  if(saved){const ed=el("button","edit","Edit");ed.onclick=()=>openForm(f);nm.append(ed)}
  const st=el("div","step");const mi=el("button",null,"\u2212"),pl=el("button",null,"+"),o=el("output",null,String(qty[f.key]||0));
  mi.setAttribute("aria-label","Fewer "+f.name);pl.setAttribute("aria-label","More "+f.name);
  mi.onclick=()=>{qty[f.key]=Math.max(0,(qty[f.key]||0)-1);draw()};pl.onclick=()=>{qty[f.key]=(qty[f.key]||0)+1;draw()};
  const tr=el("button","trash");tr.innerHTML=TRASH;tr.setAttribute("aria-label","Delete "+f.name);
  tr.onclick=()=>{
    if(!saved){extra=extra.filter(x=>x.key!==f.key);delete qty[f.key];draw();return}
    r.className="food";r.replaceChildren();const ask=el("div","ask");ask.append(el("b",null,"Delete \u201c"+f.name+"\u201d from your saved foods?"));
    const bt=el("div");const yes=el("button","del","Delete"),no=el("button","keep","Keep it");
    yes.onclick=async()=>{await api("/api/delfood",{name:f.name});delete qty[f.key];await load()};no.onclick=()=>draw();
    bt.append(yes,no);ask.append(bt);r.append(ask);no.focus()};
  st.append(mi,o,pl,tr);r.append(nm,st);return r}
let skipName="";
function openForm(f,name){
  skipName=name||"";
  ["name","unit","cal","carb","sugar","na"].forEach(k=>{$("f_"+k).value=f&&f[k]!=null?f[k]:(k==="name"&&name?name:"")});
  $("skipnum").hidden=!name;$("main").hidden=true;$("lab").hidden=false;$((name?"f_cal":"f_name")).focus()}
function draw(){
  const list=$("list");list.replaceChildren();
  const all=[...foods,...extra];
  if(!all.length)list.append(el("div","empty","No saved foods yet. Save one from its label below, or just type a name under the list."));
  all.forEach((f,i)=>list.append(row(f,i)));

  let c=0,k=0,s=0,any=false,hc=false,hk=false,hs=false;
  all.forEach(f=>{const q=qty[f.key]||0;if(!q)return;if(f.cal!=null){c+=q*f.cal;hc=any=true}if(f.carb!=null){k+=q*f.carb;hk=any=true}if(f.na!=null){s+=q*f.na;hs=any=true}});
  const sum=$("sum");sum.replaceChildren();sum.hidden=!any;
  [[hc?fmt(c):"\u2014","calories"+(hc?"":" (not saved)"),"#52C2A8","c"],[hk?fmt(k)+" g":"\u2014","carbs"+(hk?"":" (not saved)"),"#56B4E9","s"],[hs?fmt(s)+" mg":"\u2014","sodium"+(hs?"":" (not saved)"),"#F0C05A","t"]].forEach(([v,l,col,sh])=>{
    const m=el("div","m");m.append(el("big",null,v));const sp=el("span");const svg=document.createElementNS("http://www.w3.org/2000/svg","svg");svg.setAttribute("viewBox","0 0 10 10");
    const p=document.createElementNS("http://www.w3.org/2000/svg",sh==="c"?"circle":sh==="s"?"rect":"path");
    if(sh==="c"){p.setAttribute("cx",5);p.setAttribute("cy",5);p.setAttribute("r",5)}else if(sh==="s"){p.setAttribute("width",10);p.setAttribute("height",10);p.setAttribute("rx",2)}else p.setAttribute("d","M5 0L10 10H0z");
    p.setAttribute("fill",col);svg.append(p);sp.append(svg,l);m.append(sp);sum.append(m)});
  $("save").disabled=!all.some(f=>(qty[f.key]||0)>0)}
let entries=[];
function dayLabel(){return dayOff==="0"?"today":dayOff==="1"?"yesterday":(pickDate||"that day")}
function timeOf(at){if(!at)return"";const d=new Date(at);if(isNaN(d))return"";return d.toLocaleTimeString([],{hour:"numeric",minute:"2-digit"})}
function drawLogged(){const box=$("logged");box.replaceChildren();const day=chosenDate();const es=entries.filter(e=>e.date===day);
  box.append(el("h2",null,"Logged for "+dayLabel()));box.append(el("p","hd","Already saved to your food log for this day. Use the trash can if one was added by mistake."));
  if(!es.length){box.append(el("div","none","Nothing logged for "+dayLabel()+" yet."));return}
  const order=["breakfast","lunch","dinner","snack",""];let c=0,k=0,s=0,hc=0,hk=0,hs=0;
  es.sort((a,b)=>order.indexOf(a.meal)-order.indexOf(b.meal)||a.i-b.i).forEach(e=>{
    const r=el("div","le");const tx=el("div","tx");tx.append(el("b",null,fmt(e.qty)+" \u00d7 "+e.food));
    const nums=[e.cal!=null?fmt(e.cal)+" cal":"",e.carb!=null?fmt(e.carb)+" g carbs":"",e.na!=null?fmt(e.na)+" mg sodium":""].filter(Boolean).join(", ");
    const when=e.at?"added "+timeOf(e.at)+(e.at.slice(0,10)!==e.date?" on "+new Date(e.at).toLocaleDateString([],{month:"short",day:"numeric"}):""):"";
    const sm=[nums,when].filter(Boolean).join(" \u00b7 ");if(sm)tx.append(el("small",null,sm));
    if(e.cal!=null){c+=e.cal;hc=1}if(e.carb!=null){k+=e.carb;hk=1}if(e.na!=null){s+=e.na;hs=1}
    r.append(el("span","tg",e.meal||"meal"),tx);
    const tr=el("button","trash");tr.innerHTML=TRASH;tr.setAttribute("aria-label","Remove "+e.food);
    tr.onclick=()=>{r.replaceChildren();const ask=el("div","ask");ask.append(el("b",null,"Remove \u201c"+e.food+"\u201d from "+dayLabel()+"?"));const bt=el("div");
      const yes=el("button","del","Remove"),no=el("button","keep","Keep it");
      yes.onclick=async()=>{await api("/api/delentry",{i:e.i,date:e.date,food:e.food});await load()};no.onclick=()=>drawLogged();bt.append(yes,no);ask.append(bt);r.append(ask);no.focus()};
    r.append(tr);box.append(r)});
  box.append(el("div","lt","Total for "+dayLabel()+": "+(hc?fmt(c)+" cal":"\u2014 cal")+", "+(hk?fmt(k)+" g carbs":"\u2014 carbs")+", "+(hs?fmt(s)+" mg sodium":"\u2014 sodium")))}
async function load(){const st=await api("/api/state");
  foods=st.foods.map(f=>({...f,key:"s:"+f.name}));entries=st.entries||[];drawLogged();draw()}
// meal slider: Breakfast, Lunch, Dinner snap into place; Snack appears only when the handle rests between meals
const sl=$("sl"),pop=$("pop"),wl=$("wl"),saveb=$("save");
const MEALS=[[20,"Breakfast"],[50,"Lunch"],[80,"Dinner"]],GAPS=[[5,"before breakfast"],[35,"mid-morning"],[65,"afternoon"],[95,"after dinner"]];
function where(v){for(const [m,n] of MEALS)if(Math.abs(v-m)<=8)return{at:m,name:n,snack:false};
  const g=GAPS.reduce((a,b)=>Math.abs(b[0]-v)<Math.abs(a[0]-v)?b:a);return{at:g[0],name:"Snack",snack:true,when:g[1]}}
function mealNow(){const w=where(+sl.value);return w.snack?"snack":w.name.toLowerCase()}
function paint(v){sl.style.setProperty("--p",v+"%");const w=where(v),t=sl.offsetWidth-24;pop.style.left=(12+v/100*t)+"px";
  const on=w.snack&&Math.abs(v-w.at)<1;pop.classList.toggle("show",on);
  document.querySelectorAll(".stops span").forEach(x=>x.classList.toggle("cur",!w.snack&&+x.dataset.m===w.at));
  if(on){wl.textContent="Snack ";const s=el("small",null,w.when);s.style.cssText="color:var(--mu);font-weight:400;font-size:14px";wl.append(s)}else if(!w.snack)wl.textContent=w.name;
  }
function glide(to){const from=+sl.value;if(still||from===to){sl.value=to;paint(to);return}
  const t0=performance.now(),D=450;(function f(t){const k=Math.min(1,(t-t0)/D),e=1-Math.pow(1-k,3);sl.value=from+(to-from)*e;paint(+sl.value);if(k<1)requestAnimationFrame(f)})(t0)}
sl.addEventListener("input",()=>paint(+sl.value));
sl.addEventListener("change",()=>glide(where(+sl.value).at));
// day chips
function setDay(v){dayOff=v;document.querySelectorAll(".d[data-day]").forEach(x=>x.classList.toggle("on",x.dataset.day===v));$("dpick").style.display=v==="x"?"inline-block":"none";if(v==="x")$("dpick").focus();drawLogged();$("dup").style.display="none"}
document.querySelectorAll(".d[data-day]").forEach(b=>b.addEventListener("click",()=>setDay(b.dataset.day)));
$("dpick").max=iso(new Date());$("dpick").addEventListener("change",e=>{pickDate=e.target.value;drawLogged()});
// something else: just a name
function addOther(){const n=$("oth").value.trim();if(!n)return;
  const f=[...foods,...extra].find(x=>x.name.toLowerCase()===n.toLowerCase());
  if(f){qty[f.key]=(qty[f.key]||0)+1;$("oth").value="";draw();return}
  $("oth").value="";openForm(null,n)}
$("skipnum").onclick=()=>{const key="x:"+skipName;if(!extra.some(x=>x.key===key))extra.push({name:skipName,key});qty[key]=(qty[key]||0)+1;skipName="";$("lab").hidden=true;$("main").hidden=false;draw()};
$("addlab").onclick=()=>openForm(null);
$("othb").onclick=addOther;$("oth").addEventListener("keydown",e=>{if(e.key==="Enter"){e.preventDefault();addOther()}});
// save the meal
async function doSave(items){
  saveb.disabled=true;$("dup").style.display="none";
  try{const r=await api("/api/log",{day:chosenDate(),meal:mealNow(),items});
    if(r.ok){const t=$("toast");t.textContent="Saved "+r.n+" food"+(r.n===1?"":"s")+" for "+mealNow()+", "+dayLabel()+".";t.style.display="block";qty={};extra=[];await load();window.scrollTo({top:0,behavior:still?"auto":"smooth"})}
    else{alert(r.error||"Could not save.")}}catch(e){alert("Could not save: "+e)}
  draw()}
saveb.onclick=()=>{
  const items=[...foods,...extra].filter(f=>(qty[f.key]||0)>0).map(f=>({food:f.name,qty:qty[f.key],cal:f.cal,carb:f.carb,na:f.na}));
  if(!items.length)return;
  if(dayOff==="x"&&!pickDate){$("dpick").focus();return}
  const day=chosenDate(),meal=mealNow();
  const same=items.filter(it=>entries.some(e=>e.date===day&&e.meal===meal&&e.food.toLowerCase()===it.food.toLowerCase()));
  if(same.length){const d=$("dup");d.replaceChildren();d.append(el("span",null,"Already logged for "+meal+" "+dayLabel()+": "+same.map(x=>x.food).join(", ")+". Add it again?"));
    const bt=el("div");const go=el("button","go","Add again"),no=el("button","no","Cancel");go.onclick=()=>doSave(items);no.onclick=()=>{d.style.display="none"};bt.append(go,no);d.append(bt);d.style.display="block";return}
  doSave(items)};
// label form
$("back").onclick=()=>{$("lab").hidden=true;$("main").hidden=false};
$("lab").addEventListener("keydown",e=>{if(e.key==="Enter"&&e.target.tagName==="INPUT"){e.preventDefault();$("savef").click()}});
$("savef").onclick=async()=>{const b={name:$("f_name").value,unit:$("f_unit").value,cal:$("f_cal").value,carb:$("f_carb").value,sugar:$("f_sugar").value,na:$("f_na").value};
  if(!b.name.trim()){$("f_name").focus();return}
  const r=await api("/api/food",b);if(!r.ok){alert(r.error||"Could not save.");return}
  ["f_name","f_unit","f_cal","f_carb","f_sugar","f_na"].forEach(i=>$(i).value="");
  await load();const f=foods.find(x=>x.name===r.name);if(f)qty[f.key]=1;$("lab").hidden=true;$("main").hidden=false;draw();paint(+sl.value);
  const it=r.item||{},t=$("toast"),p=[it.cal!=null?fmt(it.cal)+" cal":"no calories",it.carb!=null?fmt(it.carb)+" g carbs":"no carbs",it.na!=null?fmt(it.na)+" mg sodium":"no sodium"];
  t.textContent="Saved \u201c"+r.name+"\u201d: "+p.join(", ")+(b.na.trim()&&it.na==null?". The sodium you typed (\u201c"+b.na+"\u201d) could not be read as a number.":".");t.style.display="block"};
// tell the app the page was closed so it can stop
addEventListener("pagehide",()=>{try{navigator.sendBeacon("/api/bye?t="+T,"")}catch(e){}});
setDay("0");paint(80);load();
</script></html>"""


def _make_handler(token, port, state):
    class H(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def _ok_host(self):
            return (self.headers.get("Host") or "") in (f"127.0.0.1:{port}", f"localhost:{port}")

        def _send(self, code, body, ctype="application/json"):
            data = body if isinstance(body, bytes) else body.encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", ctype + "; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            self.wfile.write(data)

        def _authed(self):
            return self._ok_host() and secrets.compare_digest(self.headers.get("X-Token", ""), token)

        def do_GET(self):
            state["last"] = time.time()
            path = self.path.split("?")[0]
            if not self._ok_host():
                return self._send(403, "{}")
            if path == "/":
                q = self.path.split("?t=")[-1] if "?t=" in self.path else ""
                if not secrets.compare_digest(q, token):
                    return self._send(403, "Open the food log from the app so it gets its key.", "text/plain")
                return self._send(200, _PAGE.replace("__T__", token), "text/html")
            if path == "/api/state" and self._authed():
                return self._send(200, json.dumps({"foods": read_foods()[::-1], "entries": read_entries()}))
            self._send(404, "{}")

        def do_POST(self):
            state["last"] = time.time()
            path = self.path.split("?")[0]
            if path == "/api/bye":
                if self._ok_host() and secrets.compare_digest(self.path.split("?t=")[-1] if "?t=" in self.path else "", token):
                    state["bye"] = True
                return self._send(204, "")
            if not self._authed():
                return self._send(403, json.dumps({"ok": False, "error": "Not allowed."}))
            try:
                n = int(self.headers.get("Content-Length") or 0)
                if n > 200000:
                    raise ValueError("too large")
                body = json.loads(self.rfile.read(n) or b"{}")
                if path == "/api/log":
                    day = dt.date.fromisoformat(str(body.get("day", "")))
                    meal = str(body.get("meal", "")).strip().lower()
                    if meal not in MEALS:
                        raise ValueError("Unknown meal.")
                    items = body.get("items") or []
                    if not isinstance(items, list) or len(items) > 60:
                        raise ValueError("Too many foods at once.")
                    cnt = add_items(day, meal, [x for x in items if isinstance(x, dict)])
                    return self._send(200, json.dumps({"ok": cnt > 0, "n": cnt, "error": "" if cnt else "Nothing to save."}))
                if path == "/api/food":
                    it = save_food(body)
                    return self._send(200, json.dumps({"ok": True, "name": it["name"], "item": it}))
                if path == "/api/delentry":
                    return self._send(200, json.dumps({"ok": remove_entry(int(body.get("i", -1)), str(body.get("date", "")), str(body.get("food", "")))}))
                if path == "/api/delfood":
                    return self._send(200, json.dumps({"ok": delete_food(str(body.get("name", "")))}))
            except (ValueError, OSError, json.JSONDecodeError) as e:
                return self._send(200, json.dumps({"ok": False, "error": str(e)}))
            self._send(404, "{}")
    return H


def start_server(open_browser=False):
    """Starts the page on 127.0.0.1 with a random port and a one-time key. Returns (server, url, state)."""
    _adopt_strays()
    token = secrets.token_urlsafe(16)
    state = {"last": time.time(), "bye": False}
    srv = ThreadingHTTPServer(("127.0.0.1", 0), BaseHTTPRequestHandler)
    port = srv.server_address[1]
    srv.RequestHandlerClass = _make_handler(token, port, state)
    url = f"http://127.0.0.1:{port}/?t={token}"
    if open_browser:
        webbrowser.open(url)
    return srv, url, state


def _watch(srv, state):
    """Stops the page when the browser tab was closed, or after IDLE_MINUTES without activity."""
    while True:
        time.sleep(2)
        idle = time.time() - state["last"]
        if (state["bye"] and idle > 8) or idle > IDLE_MINUTES * 60:
            srv.shutdown()
            return
        if state["bye"] and idle <= 8:
            continue


def on_startup(root):
    """Called by the dashboard before it builds the page: offers to log what you ate, opens the page in the browser, and waits until you press Continue
    (or close the page) so the dashboard builds with the new entries. Not asking for anything else, and it stops its own page afterwards."""
    import tkinter as tk
    from tkinter import messagebox
    if not messagebox.askyesno("Food log", "Log what you ate before the dashboard builds?", parent=root):
        return
    srv, url, state = start_server(open_browser=True)
    threading.Thread(target=srv.serve_forever, kwargs={"poll_interval": 0.5}, daemon=True).start()
    try:
        win = tk.Toplevel(root)
        win.title("POTSzilla food log")
        win.configure(bg="#0E1621", padx=24, pady=20)
        win.attributes("-topmost", True)
        tk.Label(win, text="Your food log is open in your browser.", bg="#0E1621", fg="#EAF0F6", font=("Segoe UI", 13, "bold")).pack(anchor="w")
        tk.Label(win, text="Add what you ate, then come back here.\nIf the page did not open, copy this address into your browser:", bg="#0E1621", fg="#93A3B5",
                 font=("Segoe UI", 10), justify="left").pack(anchor="w", pady=(6, 4))
        box = tk.Entry(win, width=52, bg="#162231", fg="#EAF0F6", relief="flat", insertbackground="#EAF0F6", font=("Consolas", 10), readonlybackground="#162231", disabledforeground="#EAF0F6", highlightthickness=0,
                       selectbackground="#56B4E9", selectforeground="#05202f")
        box.insert(0, url)
        box.configure(state="readonly")
        box.pack(anchor="w", pady=(0, 14))
        tk.Button(win, text="Continue to the dashboard", command=win.destroy, bg="#56B4E9", fg="#05202f", relief="flat", font=("Segoe UI", 11, "bold"),
                  padx=16, pady=8, cursor="hand2").pack(anchor="e")

        def poll():                      # the page was closed a few seconds ago: carry on without needing a click
            try:
                if state["bye"] and time.time() - state["last"] > 8:
                    win.destroy()
                    return
                win.after(1000, poll)
            except Exception:
                pass
        win.after(1000, poll)
        win.wait_window()
    finally:
        try:
            srv.shutdown()
            srv.server_close()
        except Exception:
            pass


def _window():
    srv, url, state = start_server(open_browser=True)
    threading.Thread(target=_watch, args=(srv, state), daemon=True).start()
    try:
        srv.serve_forever(poll_interval=0.5)
    finally:
        srv.server_close()


if __name__ == "__main__":
    _window()
