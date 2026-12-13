# PotsZilla
> ## ⚠️ Early alpha: a very crude work in progress
> PotsZilla is **early alpha software**. It is rough, unfinished and changing quickly. Expect bugs, rough edges and awkward screens, and changes from one version to the next. Features may break, move or disappear. The numbers are calculated from your own data, but this is a personal pacing aid, so please check what it tells you against how you actually feel and what your doctors say.

The mascot reacts to your day:

| Steady | Strained | Short night | Flare | Good day |
|---|---|---|---|---|
| <img src="screenshots/mascot-walk.gif" width="110"> | <img src="screenshots/mascot-strain.gif" width="110"> | <img src="screenshots/mascot-rest.gif" width="110"> | <img src="screenshots/mascot-flare.gif" width="110"> | <img src="screenshots/mascot-good-day.gif" width="110"> |

A personal health dashboard that turns your Garmin watch data (and, optionally, a Visible export) into a plain-language picture of how your body is doing, tracks and rates flares, and tells you when to take it easy. It is a single Python script that opens a small window to log in, then builds one self-contained, dark-themed HTML page and opens it in your browser. A pixel-art Derpy dinosaur mascot in the banner reacts to your day.

**Version 5.0.1** (see [CHANGELOG.md](CHANGELOG.md))

**Who it might help:** people managing a chronic illness where energy, symptoms and flares don't follow a schedule, such as ME/CFS, POTS, lupus and other autoimmune or dysautonomia conditions. It is not specific to any one condition, and it only compares you with your own normal.

<a id="top"></a>

**Jump to:**
[What it does](#what-it-does) ·
[Why it helps](#why-it-helps-in-daily-life) ·
[New in 5.0.1](#new-in-501) ·
[Download](#download) ·
[Install](#installation) ·
[Visible exports](#getting-your-visible-exports-onto-your-computer) ·
[Import Fitbit data](#importing-fitbit-data-google-takeout) ·
[Doctor tab](#doctor-tab) ·
[Sleep](#sleep-in-more-detail) ·
[Cycle tracking](#cycle-tracking-optional) ·
[Plugins](#plugins-optional-add-ons) ·
[Food Log](#food-log) ·
[Privacy](#your-data-stays-on-your-computer) ·
[Tidy old files](#tidying-old-file-locations) ·
[Known limits](#known-limits) ·
[How the numbers are made](#how-the-numbers-are-made)

## What it does

- **Today:** an eight-week calendar where each flare is one strip and each day shows its stability, a banner of badges for every warning (flare, HRV, resting heart rate, stability, strain and more) plus sleep and your next period, then a list of cards: flare status first, then pace points, sleep, resting heart rate, overnight HRV, stability and strain. Cards that need attention get a CAUTION / WARNING / ALERT tag and a thicker border, so the level never depends on colour alone. Each card shows the last 14 days against your own usual range.

<details open>
<summary><b>Screenshots (made-up demo data)</b></summary>

<a href="screenshots/today-flare-day.png"><img src="screenshots/today-flare-day.png" alt="Today tab on a flare day (made-up demo data)" width="250"></a>
<a href="screenshots/today-good-day.png"><img src="screenshots/today-good-day.png" alt="Today tab on a good day (made-up demo data)" width="250"></a>
<a href="screenshots/calendar.png"><img src="screenshots/calendar.png" alt="Eight-week calendar (made-up demo data)" width="250"></a>

</details>

- **Flare detection:** your own 60-day, flare-resistant baseline for HRV, resting heart rate, stress and sleep, with a stability score from 1 to 5 (calibrated to your Visible history when you have one), flare signs, active-flare detection, and strain that comes only from your body signals.
- **Sleep:** a sleep timing chart (bed to wake, disrupted nights flagged), how your sleep looks around flares, Garmin's sleep stages with a movement overlay, plus a dashboard-estimated sleep score (duration, overnight stress and recovery, restfulness, depth), since older watches report no score.
- **Pace:** a daily pace-point budget with a gauge and a "REST!" verdict, the minutes spent in the over-exertion zone, and the intensity minutes you actually used.

<details open>
<summary><b>Screenshots (made-up demo data)</b></summary>

<a href="screenshots/pace-points.png"><img src="screenshots/pace-points.png" alt="Pace tab: gauge and pace points chart (made-up demo data)" width="380"></a>
<a href="screenshots/intensity-minutes.png"><img src="screenshots/intensity-minutes.png" alt="Intensity minutes (made-up demo data)" width="380"></a>

</details>

- **Cycle (optional):** phase, wheel, flare-by-phase patterns, period markers and Today banners for the luteal phase and an upcoming period. It can be switched off entirely, and every cycle-related file can be deleted from Settings.
- **Visible (only if you use it):** your Visible PDF reports and Visible's own HRV, stability and pace-point graphs.
- **Doctor:** a printable summary for appointments, with heart-rate episodes, flare lengths and blood pressure.
- **Settings:** pull all your Garmin history, import a Fitbit export, water and recorded-exercise options, and cycle data controls.
- **Recovery:** how many days each flare took to recover, and what came before it (exertion, pressure drops).

<details open>
<summary><b>Screenshots (made-up demo data)</b></summary>

<a href="screenshots/recovery.png"><img src="screenshots/recovery.png" alt="Recovery tab (made-up demo data)" width="380"></a>

</details>

- **Timeline, Patterns and How it works:** shared-axis charts, what seems linked to what (grouped and summarised in plain language), what tends to set off your flares (pressure drops, disrupted nights, big step or strain days), a flare-prediction backtest, and the reasoning behind every number.

<details open>
<summary><b>Screenshots (made-up demo data)</b></summary>

<a href="screenshots/patterns.png"><img src="screenshots/patterns.png" alt="Patterns tab (made-up demo data)" width="380"></a>
<a href="screenshots/triggers.png"><img src="screenshots/triggers.png" alt="What tends to set off a flare (made-up demo data)" width="380"></a>

<details>
<summary><b>Timeline in four parts</b></summary>

<a href="screenshots/timeline-1.png"><img src="screenshots/timeline-1.png" alt="Timeline, part 1 of 4 (made-up demo data)" width="760"></a>

<a href="screenshots/timeline-2.png"><img src="screenshots/timeline-2.png" alt="Timeline, part 2 of 4 (made-up demo data)" width="760"></a>

<a href="screenshots/timeline-3.png"><img src="screenshots/timeline-3.png" alt="Timeline, part 3 of 4 (made-up demo data)" width="760"></a>

<a href="screenshots/timeline-4.png"><img src="screenshots/timeline-4.png" alt="Timeline, part 4 of 4 (made-up demo data)" width="760"></a>

</details>

</details>

- **Accessibility:** a colourblind-safe palette, slow animation (nothing flashes faster than about 2 to 3 changes per second), and a Settings switch to turn the mascot animation off.

[↑ Back to top](#top)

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

[↑ Back to top](#top)

## New in 5.0.1

- **Fitbit zips and period data:** with cycle data off, importing a Fitbit zip that still holds period files now asks whether to resave it without them, delete it, or leave it.
- **Better REM totals (optional):** with `scikit-learn` installed, the REM estimate can also learn each night's total, read against your own watch's usual night. See [step 4](#installation).
- **Doctor PDF** holds only the summary, with no banners or footer notes.

Everything below is new since 4.x (5.0.0):

- **Doctor tab:** one printable page for appointments. See [Doctor tab](#doctor-tab) below.
- **Blood pressure** on the Doctor tab, from readings in Garmin Connect.
- **Cycle and Flares strip** in the Cycle tab: one row per cycle, each flare day marked.
- **Sleep:** restless sleep is built in, a Fitbit-style sleep score and an estimated REM. See [Sleep](#sleep-in-more-detail).
- **Fitbit / Google Health import** for history from before your Garmin. See [Importing Fitbit data](#importing-fitbit-data-google-takeout).
- **Pull all Garmin history**, plus water and recorded-exercise settings, in Settings.
- **Plugins folder** with a Food Log add-on. See [Plugins](#plugins-optional-add-ons).
- Smaller things: a new day starts when you wake, Visible's morning resting heart rate is preferred when you use Visible, a rough-weather day marker, a clearer check-in flow, and a Polar research group in the research list.

[↑ Back to top](#top)

## Download

* **[Download POTSzilla_dashboard_5.0.1.pyw](https://raw.githubusercontent.com/axlekitty/POTSzilla/main/POTSzilla_dashboard_5.0.1.pyw)** *(Right-click and choose **Save link as...**)*
* **[Download requirements.txt](https://raw.githubusercontent.com/axlekitty/POTSzilla/main/requirements.txt)** *(Right-click and choose **Save link as...**)*
* **[Download the Food Log add-on (POTSzilla_Food_Log.pyw)](https://raw.githubusercontent.com/axlekitty/POTSzilla/main/plugins/POTSzilla_Food_Log.pyw)** *(Right-click and choose **Save link as...**, then put it in a folder named `plugins` next to the dashboard. See [Plugins](#plugins-optional-add-ons).)*
* **[Browse the plugins folder](https://github.com/axlekitty/POTSzilla/tree/main/plugins)** *(GitHub cannot download a single folder as a zip, so save the add-on files one at a time, or use the full repository zip below, which already contains the `plugins` folder.)*
* **[Download the full repository (.zip)](https://github.com/axlekitty/POTSzilla/archive/refs/heads/main.zip)** *(One-click download of all files)*

[↑ Back to top](#top)

## Installation

PotsZilla is one Python script. It was built and tested on Windows; Mac and Linux should work but are untested.

**1. Install Python (3.10 or newer)**
- **Windows:** download it from [python.org/downloads](https://www.python.org/downloads/). In the installer, tick **"Add python.exe to PATH"** on the first screen, then choose Install Now. This also installs Tk, which the app windows need.
- **Mac:** install from python.org (it includes Tk). The Homebrew version needs `brew install python-tk` as well.
- **Linux (Debian/Ubuntu):** `sudo apt install python3 python3-pip python3-tk`

Check it worked by opening a terminal (Command Prompt or PowerShell on Windows) and running `python --version` (on Mac/Linux, `python3 --version`).

**2. Install the modules**
The script needs four packages: `pandas`, `numpy`, `plotly` and `garminconnect` (plus the optional `scikit-learn`, see step 4). Everything else it uses ships with Python. In a terminal, in the folder with the script:

```
pip install -r requirements.txt
```

or install them directly:

```
pip install pandas numpy plotly garminconnect
```

(On Mac/Linux use `pip3`. If `pip` is not found on Windows, try `python -m pip install ...`.)

**3. Run it**
Put `POTSzilla_dashboard_5.0.1.pyw` in a folder of its own (for example a folder called `PotsZilla` on your Desktop, not loose on the Desktop itself). Keep it in its own folder because it creates its data folders (`garmin_cache` and `potszilla_data`) next to the script, and when you update, put the new version in the same folder so it keeps your saved data. Then double-click it (Windows) or run `python POTSzilla_dashboard_5.0.1.pyw` (`python3` on Mac/Linux). Log in to Garmin, or choose "Use saved data", and add a Visible export CSV when asked. The dashboard opens in your browser.

**4. Optional: let it learn REM sleep from your Fitbit history**

Some watches, such as the Forerunner 735XT, do not record REM sleep. If you have a Fitbit export from before your Garmin, the dashboard can learn from the nights Fitbit recorded REM and then estimate REM for the nights your watch gave none.

- **Works without anything extra.** The basic estimate is a small neural network written in plain `numpy`, which you already have. Nothing is sent anywhere.
- **Optional: `pip install scikit-learn`** gives a slightly better estimate of each night's total REM time. In my own check the typical miss went from 17 to 16 minutes and the match with Fitbit from 0.78 to 0.81, so it is a small gain. If it is installed, the dashboard tries it and keeps it only if it does better on nights it did not train on. If it is not installed, nothing changes.
- **Different watch, different heart rate:** Garmin and Fitbit do not read heart rate the same way, and some medicines change it too. So the boosted total reads each night against your own usual night on the watch being estimated. It needs at least 30 nights from that watch; with fewer, the plain estimate is used.
- **Retrain on demand:** When scikit-learn is installed, Settings shows a **Retrain scikit-learn for REM** button. It clears the saved model so the next run learns it once more.
- **It does not repeat.** The model is learned once, which takes a few extra seconds the first time, then saved in `potszilla_data`. It is only learned again when your Fitbit data changes or you add or remove scikit-learn.
- **What to do:** import your Fitbit export first (see [Importing Fitbit data](#importing-fitbit-data-google-takeout)), then run the dashboard as usual. You need enough Fitbit nights that include REM and heart rate. If there are too few, it simply skips the step.
- **The first run is slower.** It shows "First time only: learning REM from your Fitbit nights" and takes a minute or two. The result is saved in `potszilla_data/rem_model.json` and is only rebuilt when your Fitbit data changes.
- **It is an estimate.** The REM tab shows how closely the model agreed with Fitbit's own REM on nights it had not seen, and estimated nights are labelled as estimates. A watch that reports REM itself never uses this.

If a window does not appear, check `garmin_error_log.txt` in the same folder; the app writes its errors there.

Keep the script in a folder of its own. It saves everything next to itself: your Garmin login tokens and cached Garmin data in `garmin_cache/`, and your settings, Visible and Fitbit history and exports in `potszilla_data/`, plus the dashboard page. A `symptoms.csv` in the same folder is optional and lets you log your own columns.

[↑ Back to top](#top)

## Getting your Visible exports onto your computer

Visible is a phone app, so its exports start on your phone. The dashboard looks for the files in the PotsZilla folder and in your Downloads folder (including `Downloads\Phone Link`), copies what it finds into its own folder, and asks whether to move or keep the original.

**Easiest: Phone Link (Windows 10 and 11)**

1. On your PC, open **Phone Link** (search for it in the Start menu) and pair it with your phone. Windows walks you through it, and on your phone you install the **Link to Windows** app. It works with Android phones and with iPhone for some features, so check what yours supports.
2. In Visible on your phone, export your data and choose to share or save it to your phone.
3. On the PC, open Phone Link, go to **Photos** or **Messages**, or share the file from your phone to your PC. Files you send land in `Downloads\Phone Link` and are automatically imported the next time you run the dashboard.

**Alternative: email it to yourself**

1. In Visible on your phone, export your data and share it by email to yourself.
2. On your computer, open that email and save the attachment, then move or copy it into the PotsZilla folder (or leave it in Downloads).
3. Run the dashboard. It is imported automatically.

Keep Visible exports private. They hold your symptom history, and a copy left in your email or Downloads folder stays there until you delete it.

[↑ Back to top](#top)

## Importing Fitbit data (Google Takeout)

If you used a Fitbit before your Garmin, you can bring that history in. Sleep with stages, resting heart rate, HRV, breathing rate, steps and logged water from before your Garmin starts are added. Days Garmin already has are never changed, the zip is only read, and everything stays on your computer.

1. Open the **Google Health** app (the Fitbit app, renamed) and tap your name or profile picture to open your account.
2. Choose **Your data in Google Health**.
3. Press **Export your data**. Google prepares a zip and tells you when it is ready, which can take anywhere from minutes to days.
4. Download the zip. Its name starts with `takeout`.
5. Drop the zip into the PotsZilla folder (next to the script). The next time you run the dashboard it imports the days and then moves the zip into a folder named Fitbit exports (imported). Nothing is deleted.

You can also pick the zip yourself from **Settings**. If cycle tracking is off, period days in the export are skipped.

[↑ Back to top](#top)

## Doctor tab

A single clean page meant for a doctor's visit. **Print or save as PDF** at the top gives you a paper copy. It covers the last 6 months and uses only your own numbers. It never states or assumes any medicine.

- **Key findings:** a short numbered list written in plain clinical wording.
- **Heart rate:** how often your heart rate stayed at 100, 120 or 140 bpm or more for at least 6 minutes, in all episodes and only those outside any recorded exercise (walking you did not log still counts as outside, and a note says how many of those days were higher-step days). It also shows what time of day episodes start, how long they last and how often they repeat, and which symptoms were worse on days with a high heart-rate episode.
- **Daily numbers:** resting heart rate, overnight HRV and more for 7 days, 14 days, 30 days and 6 months, next to your own 6-month average.
- **Flares, crashes and sleep:** *peak flare days* (the flare at its worst) are counted separately from *days in a flare* (the whole stretch, like the strip on the calendar). A table lists every flare with its length, its peak days and its crash days, and a note says a flare counts as recovered once your numbers are back to your own baseline. Days over your pace ceiling, higher-step days (with the cutoff stated), short nights and crash days are counted too.
- **Symptoms and cycle:** every symptom you have ever rated, a flare-by-month strip for the last 6 months, and cycle information if cycle tracking is on.
- **Blood pressure:** only appears when Garmin Connect holds readings from the last 6 months (typed in by hand or from a connected cuff). It charts systolic and diastolic readings with lines only between back-to-back days, plus a summary by period and the latest readings. Garmin does not record whether you were lying, sitting or standing, and the page says so.
- **About these numbers:** how pace points and the flare rules work, so a doctor can see what the numbers mean.

<details open>
<summary><b>Screenshots (made-up demo data)</b></summary>

<a href="screenshots/doctor-summary.png"><img src="screenshots/doctor-summary.png" alt="Doctor tab: key findings and heart-rate episodes (made-up demo data)" width="380"></a>
<a href="screenshots/doctor-flares.png"><img src="screenshots/doctor-flares.png" alt="Doctor tab: flare lengths and events (made-up demo data)" width="380"></a>

</details>

[↑ Back to top](#top)

## Sleep in more detail

- **Restless sleep** is now built into the dashboard (the old Restless Sleep add-on is no longer needed and is ignored if it is still in your plugins folder). Movement during the night marks restless minutes on the sleep charts.
- **Sleep score:** older Garmin watches report no score, so the dashboard estimates one in the style of Fitbit's. The weights were fitted to one person's Fitbit scores, so treat it as a guide and not as the real thing.
- **REM estimate:** a Forerunner 735XT records no REM, so the dashboard estimates it and learns from your own nights. The estimate is shown as an estimate. The REM tab cites the research it relies on.

<details open>
<summary><b>Screenshots (made-up demo data)</b></summary>

<a href="screenshots/sleep.png"><img src="screenshots/sleep.png" alt="Sleep tab: stages and sleep score (made-up demo data)" width="380"></a>
<a href="screenshots/sleep-history.png"><img src="screenshots/sleep-history.png" alt="Sleep history by stage, flare days marked (made-up demo data)" width="380"></a>

</details>

[↑ Back to top](#top)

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

<details open>
<summary><b>Screenshots (made-up demo data)</b></summary>

<a href="screenshots/cycle-and-flares.png"><img src="screenshots/cycle-and-flares.png" alt="Cycle and Flares strip (made-up demo data)" width="760"></a>

</details>


Phases are calendar estimates, not measured hormones.

### Keeping period data off your computer

**Why this is built the way it is.** Cycle data is some of the most personal information a person can keep. Health information held in apps, backups and cloud accounts is often not covered by the privacy rules that protect records at a doctor's office, and in some places others can request it through legal process. It might also be a shared computer or a synced phone backup. So cycle tracking is optional, everything stays on your own computer, and when you turn it off or delete it, it is really gone, with the tools below to check. It's your decision, and PotsZilla works fine without it.

- **Turn off cycle data** in Settings and the app never requests, reads, saves or shows anything about periods. If a Visible file you import still lists period entries, a popup tells you, saves only the non-period data, and offers to delete the original file (only inside the app folder or the Phone Link folder).
- **Delete period data** in Settings first writes period-free copies of `symptoms.csv`, your saved Visible history and the Visible files in the app folder, checks each copy, and only then deletes the originals. It also deletes the last dashboard page and `garmin_export.csv`.
- **Fitbit / Google Health exports:** with cycle data off, the app never reads the period, flow, symptom or mood files in a Takeout zip, but the zip itself still holds them. After an import a popup says so and lets you **resave the zip without those files** (the copy is checked before the original is deleted), **delete the zip**, or **leave it**. **Delete period data** also removes any imported Fitbit cycle days and gives you the same three choices for a zip in the app folder or in `Fitbit exports (imported)`. A copy of the zip in Downloads, a backup or your Google account is not touched, so remove period data there yourself if you want it gone everywhere.
- **To confirm nothing is left,** put [`POTSzilla_Check_For_Period_Data.pyw`](POTSzilla_Check_For_Period_Data.pyw) in your PotsZilla folder and double-click it. It only reads: it lists any file that still holds period data, including a Fitbit / Google Health zip or saved Fitbit period days, and never changes anything (use Delete period data in Settings to clean them). It cannot see copies outside the folder (Downloads, backups, cloud sync, your Visible account), so check those yourself.

[↑ Back to top](#top)

## Plugins (optional add-ons)

PotsZilla loads any add-on file placed in a folder named `plugins` next to the dashboard script. Add-ons are plain Python files, so only use ones you trust and have read. Delete the file and its section is gone.

### Food Log

[`plugins/POTSzilla_Food_Log.pyw`](plugins/POTSzilla_Food_Log.pyw) is a food and water log.

- **Log food:** double-click the file. It opens a food page in your browser (it only listens on your own computer and closes itself). Choose Today, Yesterday or an earlier day, slide to pick the meal, tap a saved food or type anything, and press Save.
- **Save foods from a label:** enter a food's serving size, calories, carbs, sugar and sodium once and it appears under Saved foods.
- **See it in the dashboard:** with the file in your `plugins` folder, the Patterns tab gets a "Foods, flares, and fluids" section. It shows which foods you logged before flare days and before good days, and a Water section from the water you log in Garmin Connect (bars per day against your goal).
- **Your data:** entries are saved in `potszilla_data/food` as plain files on your computer, not in the plugins folder, so removing the add-on never removes them. It sends nothing anywhere.
- **Setup:** put the file in a folder named `plugins` next to the dashboard and restart the dashboard. A few days of food data can only point at a pattern, never prove a cause.

[↑ Back to top](#top)

## Your data stays on your computer

> ### ⚠️ Protect your login token files
> After you log in, PotsZilla keeps Garmin login tokens in `garmin_cache/tokens`. **Anyone who has those files can get into your Garmin Connect account without your password.**
> - **Never share, email, upload or post them.** That includes screenshots, zip files, chats and help requests. If you ask for help or send someone your folder, leave `tokens` out.
> - **Never commit them to GitHub.** The included `.gitignore` leaves `garmin_cache/` out. If you fork the project or make your own repository, keep that line.
> - **If you think a token was shared,** sign out of Garmin Connect on all your devices (Garmin account settings) and change your Garmin password. Then delete the `tokens` folder so the app logs in fresh.
> - The same goes for the rest of your folder: `potszilla_data`, your Visible and Fitbit exports and `symptoms.csv` hold your health history.

The script makes only these network calls: Garmin Connect (the login and data you ask for), [Open-Meteo](https://open-meteo.com) for barometric pressure and [Zippopotam.us](https://zippopotam.us) to turn a ZIP code into coordinates. At start-up it also asks GitHub for one small file (`latest.txt`) to see whether a newer version exists; nothing about you is sent, it only downloads a new version if you click Update, and it can be turned off in Settings. Plotly's JavaScript is loaded in the generated page. There is no account, server or analytics of its own.

**Never commit your data.** The included `.gitignore` excludes the cache folder, exports, symptom logs and the generated page. Only the script is meant to be shared.

[↑ Back to top](#top)

## Tidying old file locations

Newer versions keep PotsZilla's own files in `potszilla_data` (settings, the saved Visible history in `visible`, imported Fitbit days in `fitbit`, and the files it writes for you in `exports`) and keep only what came from Garmin in `garmin_cache`. The dashboard moves older files over by itself when it runs. If some are still in the old places, put [`POTSzilla_Tidy_Old_Files.pyw`](POTSzilla_Tidy_Old_Files.pyw) in your PotsZilla folder and double-click it.

- It lists what it would move and asks Yes or No before doing anything. It never replaces a file that is already in the new place.
- If you run it again later, it checks whether an old copy is exactly the same as the file in the new place (same size and contents) and asks a separate Yes or No before deleting that old copy. Files that differ are always kept.
- It does not touch your Garmin login, `symptoms.csv`, or your Visible and Fitbit export files.

[↑ Back to top](#top)

## Known limits

- It uses the unofficial `garminconnect` library, so Garmin login can fail (HTTP 401) or break when Garmin changes things. The app can fall back to saved data.
- The sleep-score weights are a judgment call, not a validated formula.
- Tuned and tested on a Forerunner 735XT. Other devices report different fields.
-

[↑ Back to top](#top)

## How the numbers are made

The ideas behind PotsZilla come from published research. Where a study supports a signal, such as heart-rate variability falling around flares, or symptoms shifting across the menstrual cycle, the app's "How it works" tab names the source. But the formulas that turn those ideas into numbers (the stability score, flare detection, pace points, the estimated sleep score and their weights) are my own. I tried to be as scientific as I could, comparing you against your own recent baseline and borrowing from how other trackers do similar things, but in the end I'm making educated guesses. None of them have been clinically validated or tested against a medical standard. Treat every score as a rough guide to how you're doing compared with your own usual, not as a measurement. If you know the research better than I do and see something that should change, please open an issue.

[↑ Back to top](#top)
