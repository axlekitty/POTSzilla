# PotsZilla
> ## ⚠️ Early alpha: a very crude work in progress
> PotsZilla is **early alpha software**. It is rough, unfinished and changing quickly. Expect bugs, rough edges and awkward screens, and changes from one version to the next. Features may break, move or disappear. The numbers are calculated from your own data, but this is a personal pacing aid, so please check what it tells you against how you actually feel and what your doctors say.

The mascot reacts to your day:

| Steady | Strained | Short night | Flare | Good day |
|---|---|---|---|---|
| <img src="screenshots/mascot-walk.gif" width="110"> | <img src="screenshots/mascot-strain.gif" width="110"> | <img src="screenshots/mascot-rest.gif" width="110"> | <img src="screenshots/mascot-flare.gif" width="110"> | <img src="screenshots/mascot-good-day.gif" width="110"> |

A personal health dashboard that turns your Garmin watch data (and, optionally, a Visible export) into a plain-language picture of how your body is doing, tracks and rates flares, and tells you when to take it easy. It is a single Python script that opens a small window to log in, then builds one self-contained, dark-themed HTML page and opens it in your browser. A pixel-art Derpy dinosaur mascot in the banner reacts to your day.

## Screenshots

All pictures use made-up demo data.

Click any picture to see it full size. They are made from a made-up person's data, not anyone's real health records.

| | | |
|---|---|---|
| <sub><b>A flare day</b></sub><br><a href="screenshots/today-flare-day.png"><img src="screenshots/today-flare-day.png" alt="Today tab on a flare day (made-up demo data)" width="250"></a> | <sub><b>A good day</b></sub><br><a href="screenshots/today-good-day.png"><img src="screenshots/today-good-day.png" alt="Today tab on a good day (made-up demo data)" width="250"></a> | <sub><b>Sleep</b></sub><br><a href="screenshots/sleep.png"><img src="screenshots/sleep.png" alt="Sleep tab: stages and sleep score (made-up demo data)" width="250"></a><br><br><sub><b>Sleep history</b></sub><br><a href="screenshots/sleep-history.png"><img src="screenshots/sleep-history.png" alt="Sleep history by stage, flare days marked (made-up demo data)" width="250"></a> |
| <sub><b>Calendar</b></sub><br><a href="screenshots/calendar.png"><img src="screenshots/calendar.png" alt="Eight-week calendar (made-up demo data)" width="250"></a> | <sub><b>Pace points</b></sub><br><a href="screenshots/pace-points.png"><img src="screenshots/pace-points.png" alt="Pace tab: gauge and pace points chart (made-up demo data)" width="250"></a><br><br><sub><b>Intensity minutes</b></sub><br><a href="screenshots/intensity-minutes.png"><img src="screenshots/intensity-minutes.png" alt="Intensity minutes (made-up demo data)" width="250"></a> | <sub><b>Timeline</b></sub><br><a href="screenshots/timeline.png"><img src="screenshots/timeline.png" alt="Everything on one timeline (made-up demo data)" width="250"></a> |
| <sub><b>Cycle</b></sub><br><a href="screenshots/cycle.png"><img src="screenshots/cycle.png" alt="Cycle tab (made-up demo data)" width="250"></a> | <sub><b>Patterns</b></sub><br><a href="screenshots/patterns.png"><img src="screenshots/patterns.png" alt="Patterns tab (made-up demo data)" width="250"></a> | <sub><b>Recovery</b></sub><br><a href="screenshots/recovery.png"><img src="screenshots/recovery.png" alt="Recovery tab (made-up demo data)" width="250"></a><br><br><sub><b>Flare triggers</b></sub><br><a href="screenshots/triggers.png"><img src="screenshots/triggers.png" alt="What tends to set off a flare (made-up demo data)" width="250"></a> |
| <sub><b>Doctor tab</b></sub><br><a href="screenshots/doctor-summary.png"><img src="screenshots/doctor-summary.png" alt="Doctor tab: key findings and heart-rate episodes (made-up demo data)" width="250"></a> | <sub><b>How long flares lasted</b></sub><br><a href="screenshots/doctor-flares.png"><img src="screenshots/doctor-flares.png" alt="Doctor tab: flare lengths and events (made-up demo data)" width="250"></a> | <sub><b>Cycles and flares</b></sub><br><a href="screenshots/cycle-and-flares.png"><img src="screenshots/cycle-and-flares.png" alt="Cycle and Flares strip (made-up demo data)" width="250"></a> |

**Version 5.0.0** (see [CHANGELOG.md](CHANGELOG.md))

**Who it might help:** people managing a chronic illness where energy, symptoms and flares don't follow a schedule, such as ME/CFS, POTS, lupus and other autoimmune or dysautonomia conditions. It is not specific to any one condition, and it only compares you with your own normal.

## Why it helps in daily life

Living with a fluctuating illness means making the same guess every morning: *is today a day I can do things, or a day I pay for later?* Your watch gives you numbers, but a number on its own doesn't tell you what it means for you. PotsZilla turns that data into answers you can act on.

- **Know before you crash, not after.** Your own baseline shows when resting heart rate, HRV, stress or sleep are drifting away from your normal, so a rough day can be spotted early enough to rest.
- **A budget instead of guilt.** Pace points give you a daily ceiling that moves with how your body is doing, a gauge that shows how much is left, and a clear "REST!" when you've gone over. Pacing becomes something you can see, not something you second-guess.
- **A calendar that shows how your weeks really went.** Each flare is one strip, each day shaded by how steady you were. It is easy to show a doctor, and it replaces trying to remember how last month went.
- **Find your own triggers.** It lines up flares with pressure drops, disrupted nights, big step days and heavy-strain days, and says plainly when the pattern is clear, only a maybe, or not clear at all.
- **See how long recovery really takes.** After each flare you can see how many days it took to settle and what came before it, which helps with planning around events and with setting expectations for yourself and other people.
- **Cycle patterns, if you want them.** Optional and fully deletable: see whether your symptoms and flares line up with the phases of your cycle.
- **Gentle and accessible.** A colourblind-safe palette, slow animation, and warnings that never rely on colour alone. It works from the data you already collect, so there is nothing new to log on bad days, though you can add a quick check-in or correct a night when the watch gets it wrong.
- **Yours alone.** It runs on your own computer. Your data stays in files on your machine. There is no PotsZilla account or server (the few network calls it makes are listed under "Your data stays on your computer" below).

> **Not medical advice.** PotsZilla compares you with your own recent normal. It is not a diagnosis, and nothing in it replaces your doctor.

## New in 5.0.0

- **Doctor tab:** a printable summary for appointments (use "Print or save as PDF"). It covers heart-rate episodes, when they happen and how long they last, how long each flare lasted, peak flare days versus days in a flare, days over pace, higher-step days, symptoms on high-heart-rate days, and blood pressure when Garmin has readings. Numbers are the patient's own, never medicine advice.
- **Blood pressure:** if you log readings with a Garmin-compatible cuff, the Doctor tab charts the last 6 months.
- **Cycle and Flares strip:** one row per cycle, each flare day marked, so you can see whether flares cluster at a point in your cycle.
- **Sleep:** restless sleep is built in, a Fitbit-style sleep score (calibrated on one person's Fitbit data, so treat it as a guide) and an estimated REM that learns from your own nights.
- **Fitbit / Google Health Takeout import**, an option to pull all your Garmin history, and water and recorded-exercise settings.
- **Plugins:** drop add-ons into a `plugins` folder next to the script. See below.

## Plugins (optional add-ons)

PotsZilla loads any add-on file placed in a folder named `plugins` next to the dashboard script. Add-ons are plain Python files, so only use ones you trust and have read.

- [`plugins/POTSzilla_Food_Log.pyw`](plugins/POTSzilla_Food_Log.pyw): a food and water log. It adds a "Foods, flares, and fluids" section to the Patterns tab, showing which foods you logged before good and bad days and how much water you drank. Put the file in your `plugins` folder, restart the dashboard, and log foods from its window. If you used the older Restless Sleep add-on, you no longer need it: restless sleep is built in and the old file is ignored.

## Cycle tracking (optional)

If you want it, PotsZilla follows your cycle alongside your health data. Switch it off and the Cycle tab and every cycle question disappear; every cycle-related file can be deleted from Settings.

[<img src="screenshots/cycle.png" alt="Cycle tab: phase wheel, time between periods and what each phase usually means (made-up demo data)" width="760">](screenshots/cycle.png)

- **A phase wheel** with today's day and phase, your expected next period (a range, not a single guess), and an ovulation and fertile window estimate when you log discharge.
- **Your own cycle length**, learned from the periods you log, with every cycle listed.
- **Flare rate by phase**, from your own history, so you can see whether harder days cluster in a phase (it says so when they don't).
- **A Histamine and Mast Cells subtab** explaining how hormones affect mast cells, with your own numbers by phase, what the research does and does not show, and sources. It is information to bring to a doctor, not medical advice.
- **Period days** shown on the Today calendar, and a **Next period** badge on the Today tab.
- **Slim banners on Today** in the luteal phase and within 4 days of a period, since resting heart rate and HRV can shift then and a harder day is not unusual:

[<img src="screenshots/cycle-banners.png" alt="Period due soon and Luteal phase banners (made-up demo data)" width="760">](screenshots/cycle-banners.png)

Phases are calendar estimates, not measured hormones.

### Keeping period data off your computer

- **Turn off cycle data** in Settings and the app never requests, reads, saves or shows anything about periods. If a Visible file you import still lists period entries, a popup tells you, saves only the non-period data, and offers to delete the original file (only inside the app folder or the Phone Link folder).
- **Delete period data** in Settings first writes period-free copies of `symptoms.csv`, your saved Visible history and the Visible files in the app folder, checks each copy, and only then deletes the originals. It also deletes the last dashboard page and `garmin_export.csv`.
- **To confirm nothing is left,** put [`POTSzilla_Check_For_Period_Data.pyw`](POTSzilla_Check_For_Period_Data.pyw) in your PotsZilla folder and double-click it. It only reads: it lists any file that still holds period data and never changes anything. It cannot see copies outside the folder (Downloads, backups, cloud sync, your Visible account), so check those yourself.

## Tidying old file locations

Newer versions keep PotsZilla's own files in `potszilla_data` (settings, the saved Visible history in `visible`, imported Fitbit days in `fitbit`, and the files it writes for you in `exports`) and keep only what came from Garmin in `garmin_cache`. The dashboard moves older files over by itself when it runs. If some are still in the old places, put [`POTSzilla_Tidy_Old_Files.pyw`](POTSzilla_Tidy_Old_Files.pyw) in your PotsZilla folder and double-click it.

- It lists what it would move and asks Yes or No before doing anything. It never replaces a file that is already in the new place.
- If you run it again later, it checks whether an old copy is exactly the same as the file in the new place (same size and contents) and asks a separate Yes or No before deleting that old copy. Files that differ are always kept.
- It does not touch your Garmin login, `symptoms.csv`, or your Visible and Fitbit export files.

## What it does

- **Today:** an eight-week calendar where each flare is one strip and each day shows its stability, a banner of badges for every warning (flare, HRV, resting heart rate, stability, strain and more) plus sleep and your next period, then a list of cards: flare status first, then pace points, sleep, resting heart rate, overnight HRV, stability and strain. Cards that need attention get a CAUTION / WARNING / ALERT tag and a thicker border, so the level never depends on colour alone. Each card shows the last 14 days against your own usual range.
- **Flare detection:** your own 60-day, flare-resistant baseline for HRV, resting heart rate, stress and sleep, with a stability score from 1 to 5 (calibrated to your Visible history when you have one), flare signs, active-flare detection, and strain that comes only from your body signals.
- **Sleep:** a sleep timing chart (bed to wake, disrupted nights flagged), how your sleep looks around flares, Garmin's sleep stages with a movement overlay, plus a dashboard-estimated sleep score (duration, overnight stress and recovery, restfulness, depth), since older watches report no score.
- **Pace:** a daily pace-point budget with a gauge and a "REST!" verdict, the minutes spent in the over-exertion zone, and the intensity minutes you actually used.
- **Cycle (optional):** phase, wheel, flare-by-phase patterns, period markers and Today banners for the luteal phase and an upcoming period. It can be switched off entirely, and every cycle-related file can be deleted from Settings.
- **Visible (only if you use it):** your Visible PDF reports and Visible's own HRV, stability and pace-point graphs.
- **Recovery:** how many days each flare took to recover, and what came before it (exertion, pressure drops).
- **Timeline, Patterns and How it works:** shared-axis charts, what seems linked to what (grouped and summarised in plain language), what tends to set off your flares (pressure drops, disrupted nights, big step or strain days), a flare-prediction backtest, and the reasoning behind every number.
- **Accessibility:** a colourblind-safe palette, slow animation (nothing flashes faster than about 2 to 3 changes per second), and a Settings switch to turn the mascot animation off.

## Download

* **[Download POTSzilla_dashboard_5.0.0.pyw](https://raw.githubusercontent.com/axlekitty/POTSzilla/main/POTSzilla_dashboard_5.0.0.pyw)** *(Right-click and choose **Save link as...**)*
* **[Download requirements.txt](https://raw.githubusercontent.com/axlekitty/POTSzilla/main/requirements.txt)** *(Right-click and choose **Save link as...**)*
* **[Download the full repository (.zip)](https://github.com/axlekitty/POTSzilla/archive/refs/heads/main.zip)** *(One-click download of all files)*

## Installation

PotsZilla is one Python script. It was built and tested on Windows; Mac and Linux should work but are untested.

**1. Install Python (3.10 or newer)**
- **Windows:** download it from [python.org/downloads](https://www.python.org/downloads/). In the installer, tick **"Add python.exe to PATH"** on the first screen, then choose Install Now. This also installs Tk, which the app windows need.
- **Mac:** install from python.org (it includes Tk). The Homebrew version needs `brew install python-tk` as well.
- **Linux (Debian/Ubuntu):** `sudo apt install python3 python3-pip python3-tk`

Check it worked by opening a terminal (Command Prompt or PowerShell on Windows) and running `python --version` (on Mac/Linux, `python3 --version`).

**2. Install the modules**
The script needs four packages: `pandas`, `numpy`, `plotly` and `garminconnect`. Everything else it uses ships with Python. In a terminal, in the folder with the script:

```
pip install -r requirements.txt
```

or install them directly:

```
pip install pandas numpy plotly garminconnect
```

(On Mac/Linux use `pip3`. If `pip` is not found on Windows, try `python -m pip install ...`.)

**3. Run it**
Put `POTSzilla_dashboard_5.0.0.pyw` in a folder of its own, then double-click it (Windows) or run `python POTSzilla_dashboard_5.0.0.pyw` (`python3` on Mac/Linux). Log in to Garmin, or choose "Use saved data", and add a Visible export CSV when asked. The dashboard opens in your browser.

If a window does not appear, check `garmin_error_log.txt` in the same folder; the app writes its errors there.

Everything the app saves (login tokens, cached Garmin data, settings, the dashboard page) goes into a `garmin_cache/` folder next to the script. A `symptoms.csv` in the same folder is optional and lets you log your own columns.

## Your data stays on your computer

The script makes only these network calls: Garmin Connect (the login and data you ask for), [Open-Meteo](https://open-meteo.com) for barometric pressure and [Zippopotam.us](https://zippopotam.us) to turn a ZIP code into coordinates. At start-up it also asks GitHub for one small file (`latest.txt`) to see whether a newer version exists; nothing about you is sent, it only downloads a new version if you click Update, and it can be turned off in Settings. Plotly's JavaScript is loaded in the generated page. There is no account, server or analytics of its own.

**Never commit your data.** The included `.gitignore` excludes the cache folder, exports, symptom logs and the generated page. Only the script is meant to be shared.

## Known limits

- It uses the unofficial `garminconnect` library, so Garmin login can fail (HTTP 401) or break when Garmin changes things. The app can fall back to saved data.
- The sleep-score weights are a judgment call, not a validated formula.
- Tuned and tested on a Forerunner 735XT. Other devices report different fields.
-

## How the numbers are made

The ideas behind PotsZilla come from published research. Where a study supports a signal, such as heart-rate variability falling around flares, or symptoms shifting across the menstrual cycle, the app's "How it works" tab names the source. But the formulas that turn those ideas into numbers (the stability score, flare detection, pace points, the estimated sleep score and their weights) are my own. I tried to be as scientific as I could, comparing you against your own recent baseline and borrowing from how other trackers do similar things, but in the end I'm making educated guesses. None of them have been clinically validated or tested against a medical standard. Treat every score as a rough guide to how you're doing compared with your own usual, not as a measurement. If you know the research better than I do and see something that should change, please open an issue.
