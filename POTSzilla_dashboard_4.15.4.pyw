"""
POTS dashboard (PotsZilla) - version 4.15.4   <- bump VERSION below and add a line here whenever the script changes

Changelog (newest first; one heading per version)

  4.15.4
    - Pace tab gauge: all three zones (under 80%, 80 to 100% and over your ceiling) are always drawn at full color and the needle is longer, so it is clear which zone you are in. The faded unfilled part of the middle band used to look like the over-ceiling zone.
    - Small fixes.

  4.15.3
    - Subtabs: the Today, Cycle, Sleep, Pace and Patterns tabs are split into subtabs. Today: Overview, Right Now, Body, Cycle and Signals, Last 8 Weeks. Cycle: Where You Are, Period History, Phases, My Numbers, Histamine and Mast Cells. Sleep: Last Night, Sleep Score, Timing, History, Sleep and Flares. Pace: Today's Pace, Daily Points, Exertion. Patterns: Summary, Sleep and Activity, Cycle, Early Warning, Triggers, Crashes and Flares. A new page always opens on Today, with each tab on its first subtab.
    - New Histamine and Mast Cells subtab in the Cycle tab: a plain explanation of how hormones affect mast cells, your own numbers by phase, what the research does and does not show (including H1 plus H2 blockers around periods), notes on mast cell activation syndrome with a gently worded supplements list, and sources. It is information to bring to a doctor, not medical advice. The studies are also listed under Research used in How it works.
    - Redesigned sections: Recovery after a flare (summary tiles and a day-by-day bar for each flare), Period History (a bar per cycle), My Numbers and Your own numbers (one card per phase) and Crashes and flares (tiles, a six-week strip and recent crashes).
    - All section titles use the arrow style, and intro text now spans the full width.
    - Symptom burden card: says whether it comes from Visible or from your own check-in, and has a scrolling "Also logged" list of what you entered by hand.
    - With cycle data turned off, every trace of periods, mood, discharge and cycle symptoms is hidden everywhere, including calendar hovers, the events strip and the Timeline. The Settings note now also explains who may want to leave it on.
    - Pace: the pace-by-hour chart has a white midline between today and yesterday, and the dial and bars in the Today pace card are re-spaced. The bar beside the dinosaur turns yellow when you are over your pace ceiling (it keeps yellow, orange or red if it already has one).
    - Recovery fixes: the typical flare length now counts the same days as the table, and "after exertion" no longer counts pressure drops as exertion. The recovery date reads "back to normal from" the first good day.
    - Patterns: the Summary subtab shows "How to read these cards" first and keeps its card at a readable width. Triggers uses the same pills as the other cards. The per-period rows in Period start and flares now have a "How sure" pill.
    - Visible tab: your usual HRV lines up with a stability score of 3 on the HRV and stability chart.
    - Cleanup: unused code and leftover variables were removed, and the page was checked with cycle data off and on, with and without Visible data, and with 4 to 120 days of history.
    - Period due soon banner: shorter text so it fits on one line.
    - Pace warning banner: when the newest hour is back under your ceiling pace it says the hour since has been calmer, instead of saying you are over-exerting.

  4.15.2
    - How it works: "Research used" now gives each study its own short paragraph, grouped by topic, with the Visible and WHOOP studies added. The cycle studies only show when cycle tracking is on.

  4.15.1
    - Cycle tab: the four phase cards now sit two by two instead of leaving one alone on a second row. README pictures were refreshed to match the new card layouts.

  4.15.0
    - Today and Cycle tabs: game-style cards. The Cycle tab has a phase wheel with day-by-day blocks, quest cards and phase cards marked YOU ARE HERE.
    - Sleep tab: weekly bars are colored by stage (awake at the bottom, then deep, light and REM). Nights you marked by hand use the watch's stages inside your marked hours, and those stages now feed the sleep score and the stage bars too.
    - Sleep score: larger wheel and labels. Sleep timing now sits right under the sleep score, and its chart has fewer overlapping ticks and a range that ignores old, unusually long nights. Sleep history starts on 2 weeks.
    - Patterns tab: every card now has the same layout (a one-line intro, a table with a "How sure" column), including Period start and flares, which no longer drops its pill below the text.
    - Timeline: starts on the last 2 weeks and adds Sleep, Bedtime, Pace, Symptoms and Mood panels. Stress and Breathing panels appear only when your watch reports them.
    - Visible tab: HRV and Stability are overlaid on one graph, each in its own color with its own title.
    - The analyzing step now runs while the progress window stays responsive.
    - Warning banners are a little larger.

  4.14.0
    - Pace tab: a new hourly pace points card (today and yesterday by hour, with a dashed line at each day's ceiling pace and sleep shown in its own colors), a calmer layout with a teal three-level daily chart, and a gauge that keeps the data from the top card. Today uses a blue spread, yesterday a purple spread, from light to dark with how hard the hour was.
    - New warning banners: Pace warning (the last two hours ran above your ceiling pace, only while the heart-rate data is fresh) and Over your pace points (stays up until the next day).
    - Today pace card is slightly smaller and shows gray ghost bars of yesterday instead of dotted lines.
    - The analyzing stage is faster (about 5 seconds instead of about 21 on a long history).
    - Today cards: the Pressure change card is no longer stretched full width; the mascot's calm-day count and several other numbers in the text now follow your data instead of being fixed; Resting heart rate has a small note along the bottom when its color uses the stricter usual-based yardstick; the Last sleep bar follows your own usual range (teal above, light blue inside, yellow below, orange under 6 hours) with a note when it differs from a fixed 7 hours; HRV cards say Visible HRV for a real Visible reading and Overnight HRV for watch or estimated values; hover text now uses the same usual value as the card.
    - Body cards start with Stability, then HRV, then the rest. The Cycle phase card shows the next estimated period (date, days away, likely range) on its right when cycle data is on.
    - Cycle data off now hides all cycle information everywhere: cycle comparisons on the Patterns tab, the cycle and research text on the numbers tab, cycle columns in the symptoms.csv instructions, and Visible notes or symptom trackers about periods.
    - Visible import with cycle data off: if the file lists period entries a popup says so, saves only the non-period data, and asks whether to delete the original file after copying (only inside the app folder or the Phone Link folder; a file with period rows is never copied into the app folder).
    - Delete period data now writes period-free copies of symptoms.csv, your saved Visible history and the Visible files in the app folder, checks each copy, and only then deletes the originals. The app refuses to delete anything outside its own folder. Turn off cycle data now sits next to Delete period data in Settings.
    - Spelling is American throughout; unused code was removed.

  4.13.0
    - The Today tab has a new full-width Pace points card in its own section above Right now: a dial that empties as you use points, the points used out of your ceiling, an orange pill for minutes in the over-exertion zone, small yesterday and typical-day badges, the day in hourly bars (a typical day dashed for the hours still to come) and the pace-rate line.
    - Flare status shows Easing (blue, arrow up) when today has few or no flare signs after recent flare days, and the headline says so. An active flare keeps the arrow down.
    - An earlier HRV drop shows as a Past badge under Body, not under Right now, and a sudden drop today is red.
    - New slim warning banners under the header: a pressure drop (when your own history links drops to flares), the luteal phase, and a period due within 4 days (cycle tracking only; the period banner replaces the luteal one).
    - The top badge strip keeps only badges that matter today, so a recovering day no longer shows an orange warning stripe.
    - Visible import also looks in Downloads and Downloads/Phone Link for any Windows user, copies the file into the app folder and asks whether to move or keep the original. Old copies are archived, never deleted.

  4.12.1
    - The start-up tidy no longer empties your main folder when a renamed copy of the script (a test copy, say) is run.
      A renamed copy keeps the highest official POTSzilla_dashboard_x.y.z.pyw already in the folder and moves only lower
      versions, and moves nothing if there is none. A script with the official name still keeps itself and moves every
      lower version. Nothing is ever deleted.

  4.12.0
    - The Today tab's Last 8 weeks calendar is reworked. Each flare is one orange strip from its first to its last day,
      including any better days in between (the same span the Recovery tab uses). Each day is shaded and given a bar by
      its stability: lower is taller and redder, the number sits beside the bar, and a ~ with a faded bar means
      estimated. A 3 inside a flare is yellow. Period days show a droplet, large pressure drops show a bright triangle,
      and the legend sits on the right so the whole calendar fits on one screen. Hover a day for the details.
    - Two flares are now counted as one when the quiet days between them number 3 or fewer and none has any HRV data,
      since missing data cannot show recovery.
    - New Visible tab (only when Visible data or monthly PDF reports exist): your Visible PDF reports are shown there,
      monthly reports found in the main folder are moved into their own folder, and Visible's own HRV, stability score
      and pace points graphs are copied in (hidden when Visible does not provide them).
    - Patterns tab: new What tends to set off a flare panel. For a big pressure drop, a disrupted night, a high-step day
      and a high-strain day it shows how many flares started on that day or the next compared with ordinary days, and
      how often stability fell in the next 2 days. It is worded as a lean, not proof, and notes that stability is partly
      estimated from the same watch data.
    - Patterns tab: a comparison card that finds no difference now says so, instead of saying results will show as more
      days are logged.
    - Sleep tab: new Sleep timing chart (bed to wake for every night, your usual bedtime, disrupted nights flagged) and
      a Sleep around your flares panel. A night counts as disrupted when it is under 5 hours or the bedtime is far from
      your usual; a night with 0 hours counts too. Naps are no longer tracked because the watch does not detect them.
    - Pressure card: the graph shows the deviation from your normal pressure, highlights sudden drops, and is larger.
      Hovering a small graph shows that day's value.
    - Crashes no longer count toward flare signs; a separate panel shows the crashes you or Visible logged and what
      happened around them. The daily check-in and Change an earlier day both have optional nap and crash questions.
    - The stability estimate for days without a Visible score is calibrated against your own Visible history when you
      have at least 14 rated days, and a Visible score always wins. A stability field is in the check-in.
    - Pace card: shows a clear message when the day has not started, and a burn-rate line comparing the pace points you
      have used with the rate you are using, so you can see if you will run out.
    - The top flare level that said High now says Warning. The tab row is one justified line on a wider page, emojis
      were removed from the Right now cards and their setting, the header is toned down and the badges are smaller and
      sit on one row.
    - Today tab colors: good values are teal and typical values light blue on the Today tab only; every other tab keeps
      its blue and gray. High resting heart rate is red and strain is orange. Long sleep keeps its dark blue and purple.
    - Every clock time is shown as AM/PM with no leading zero, including the sleep-stage chart and the Garmin sleep
      lines in the pop-ups.
    - Typing 0 for hours slept in a sleep correction is accepted (no sleep that night); the bed and wake boxes are
      ignored then.
    - The Settings window now scrolls and keeps its Close button in view; check-in and Change an earlier day windows are
      scrollable and centered.
    - The Cycle tab and cycle questions are hidden when cycle tracking is off. Period start, end, prediction and
      confirmation handling was improved.
    - Start-up tidy: older POTSzilla_dashboard_x.y.z.pyw files next to the running script are moved into an old_versions
      folder (or your existing Old Scripts folder). A garmin_cache folder inside garmin_cache is folded into the outer
      one, with duplicates kept in Old duplicates. A Visible_Data_Export*.csv whose rows are all confirmed in the saved
      history is moved into a Visible exports (imported) folder.

  4.11.2
    - When you press Update, the app now moves the old script into an old_versions folder next to it, opens the new
      version by itself and closes the old copy, so only one version is left in the main folder.

  4.11.1
    - Flare status: when the flare rule still says Active but today has no flare signals at all and is lower than the
      worst of the last 4 days, the card, badge, headline and mascot say "looking better, don't push, take it easy.
      Your data shows you are recovering" in orange instead of a red Active flare. The flare rule, strain and pace
      ceiling are unchanged; telling the app you are in a flare turns it red again.
    - The HRV drop badge now says when the drop happened (today, yesterday or N days ago, with the date) and only says
      "possible flare incoming" when it was today.
    - The Symptoms badge only appears when you logged symptoms today or yesterday; an older entry stays on its card,
      grayed out and marked "not used today".
    - The check-in's period start date is filled in from your logged period if it is still going, otherwise today, and
      is labelled as the day the period started.
    - Fixed Yes, No and Skip all looking ticked in the check-in questions: only Skip shows as chosen until you answer.
    - New in the app's Settings window: "Change an earlier day..." (any of the last 7 days: flare, sleep times,
      period, mood, HRV, with what Garmin has for that day and a Use Garmin data button per section) and "Correct a
      night..." for sleep times.
    - The dashboard's Settings tab points to where earlier days can be changed.

  4.11.0
    - Update check at start-up: the app asks GitHub for one small file (latest.txt) to see whether a newer version exists.
      If so, a window offers Update, Not now or Skip this version. Update saves the new script as a new file next to
      this one; your old script, saved data and settings are not touched. Nothing about you is sent.
    - New Settings option to turn the update check off.

  4.10.1
    - A second copy of the app no longer starts while one is already open: it says PotsZilla is already open and
      exits. The check uses a local-only marker on your computer that is released when the app closes.
    - The intensity-minutes panel's message (shown when every day is zero) points to the project's GitHub page instead
      of talking to the developer.

  4.10.0
    - Top banner (Today tab only): game-style badges for every warning plus Sleep and Next period. Flare, Sleep and
      Next period are the top line, the rest sit on a second line, all centered and sized to fit a 1366 x 768 screen.
      New pixel icons: flame (flare), shield (stability), bolt (strain), wave (stress), cross (symptoms) and a
      calendar with a phase mark (ZZ luteal, green ++ follicular, red double chevron menstrual, rabbit ovulation),
      colored like the Cycle tab. Badges that read "=" are hidden. An HRV drop badge says "possible flare incoming",
      and the strain badge shows "Activity effort".
    - Date, place, Visible and Garmin status and the version moved into a slim bar above the tabs. The sentence chips
      under the badges are gone.
    - Today cards are an organized two-per-line list with the graph on the right. The Flare status graph uses fixed
      flare colors, the Visible status pill is colored like the Garmin pill, and flare percentages are colored by
      severity.
    - Flare scoring: after a sudden HRV drop, the drop keeps counting (up to 7 days) while your HRV is still below its
      usual, so a flare is not cleared early.
    - Normal-range bands adapt to your own level and spread (steps, resting HR, stress, sleep score, symptoms), so the
      gray band follows your normal activity. Steps above your usual show as caution.
    - Strain now comes only from your body signals (resting HR, HRV as a 3-day average, stress) and is no longer
      lifted by the flare status, which is shown separately. Strain numbers carry "SD".
    - New Recovery tab: how many days each flare took to recover (two days in a row with no flare day and 3-day HRV,
      resting HR and stability back in your normal range), the exertion or pressure drop in the 3 days before it, and
      pressure drops while recovering. Flares less than 5 days apart with no recovery between them count as one.
    - Patterns tab reorganized: a "What your data shows" summary, comparison tables grouped into sleep, activity and
      weather, your cycle and early warning signs, and the research text folded under "Why this matters".
    - Cycle tab: phase boxes are bulleted, the same height and show your flare rate per phase; research is folded
      under "Research behind this". The usual period length is learned from your own logged periods (no 8-day cap).
    - Pace tab: a pace-points gauge, and the minutes spent in the over-exertion zone are shown under the heading. The
      intensity-minutes panel says so when every day is zero or Garmin sends no value.
    - Pace points: when today has no points yet, the card says its number is the last day's total (and is not shown as
      an alert). Time with no recorded wake-up (days without sleep) is no longer counted as one 24-hour day.
    - Study information now sits at the bottom of each section (a "Research" block at the end of each phase card, the
      general-research note under the wheel, and "Research used" last in How it works), and study names are
      highlighted.
    - Cycle tab: the table of time between periods lists every logged period, including the latest one, and marks gaps
      over 60 days as "not counted" instead of leaving them out.
    - Flare wording: the Flare status card says "Flare signs" (was "Possible flare symptoms") and "Active flare" (was
      "Active"); the banner headline says "Flare signs are showing. Go easy today." when it is the orange level
    - The lowest alert level is now a bell with a CAUTION tag (was an eyes emoji and WATCH).
    - The top banner shows when Garmin data was last pulled and the newest day of Garmin data (and sleep) held in the
      saved data; the pill is green when the pull is recent and turns yellow with a CAUTION tag when it is more than a
      day old.
    - HRV warnings: a fall from the day before now counts as a drop even after a run of low days; a sudden drop is
      worth 1 flare point and a major drop 2; the banner shows a badge when the latest Visible HRV is more than 2 days
      old; the daily check-in has an optional box for today's Visible HRV so a drop shows before the next export.
    - The top banner headline is colored by severity (orange for flare signs, red for an active flare) and matches
      the banner's edge stripe.
    - The top banner shows videogame-style pixel badges (heart, pulse, moon...) with an up/down/steady arrow and a
      plain-words line instead of sentences.
    - Flare status: when flare signals were seen in the last few days but there is no recent HRV, Visible export or
      answer, the card says "Flare signs" with "limited data" instead of "Not enough data". Days with no resting heart
      rate, sleep or HRV leave strain and stability blank instead of reading as a good day.
    - Nights of 9 hours or more are flagged gently on the Last sleep card ("you've been sleeping more than usual") and
      earn fewer sleep-score duration points. For HRV and sleep, far from your usual in either direction is shown in
      orange (near your usual is healthy). The bars graph (Settings) is now centered on your usual: up is better, down
      is worse.
    - New "HRV drop" card with a SUDDEN DROP / MAJOR DROP badge when your HRV falls sharply from your last few
      readings; a major drop also counts as a flare point.
    - Clicking a card on the Today tab opens the tab with that signal in detail, and the browser's back button returns
      to the previous tab (sleep cards open Sleep, cycle cards open Cycle, pace opens Pace, the rest open Timeline).

  4.9.0
    - A failed Garmin call for a day's sleep or heart rate is no longer saved as an empty day (it is retried next
      run), and sleep that was empty is re-checked for the last week.
    - Settings has a "Re-pull recent days from Garmin" button (3, 7 or 14 days), and recent days saved with no heart
      rate and no sleep are asked for again automatically.
    - A new Visible_Data_Export*.csv in the script's folder is found and imported automatically before the app asks
      you for a file.
    - Strain now starts from the signal that looks most off, so a normal resting heart rate can't cancel a low HRV. It
      never goes below 0 and is held up while flare signals are showing, and the Today card says which signals are
      off.

  4.8.7
    - Calendar: the word for stability 1 is now "lowest" so it no longer wraps onto a second line in the day squares.

  4.8.6
    - The mascot dino is now the icon on the app's windows (instead of Tk's default feather).

  4.8.5
    - Period days in the Timeline events strip are a red circle instead of the blood-drop emoji (which did not show on
      some systems).

  4.8.4
    - Calendar days show a small word next to the stability number (lowest, low, mid, good, great); the key under the
      calendar is set off with a divider line.

  4.8.3
    - Calendar days are now square.

  4.8.2
    - The calendar squares are all the same, smaller size (date and symbols on top, stability below; strain is in the
      hover text).

  4.8.1
    - Today cards: the sleep cards now sit in the Right now row, and the cycle cards share a row with the other
      signals.

  4.8.0
    - Today card graphs: the up/down bars are replaced by dots on a shaded band of your usual range (ringed dot =
      today). Bars with a dashed usual line are a Settings choice.

  4.7.9
    - Today cards no longer stretch across two columns; every card is the same width. Fixed alert-level cards (4.7.7)
      dropping out of their groups, so Flare status is back under Right now.

  4.7.8
    - The little line graphs on the Today cards are now up/down bars: each of the last 14 days as distance above or
      below your usual. Teal is better than usual, light blue is typical, orange is worse (where better and worse apply), today is solid.

  4.7.7
    - Today cards that are yellow, orange or red now also get an emoji, a WATCH / HIGH / ALERT tag, a light tint and a
      thicker top border, so the level shows without relying on color. A Settings checkbox turns the tint and emoji
      off (the word tag stays).

  4.6.0
    - A pixel-art mascot in the top banner reacts to your day (walks when steady, startled when strained, sleeps with
      Zs when you need rest, hops on a good day). The tabs are now a pixel-style menu with icons. Animation can be
      switched off in Settings.

  4.5.3
    - Sleep and pace chart legends moved above the plot (they were drawing over it).

  4.5.2
    - HRV on days with no Visible reading is estimated from the overnight watch data (scaled to your Visible readings,
      shown as hollow markers) when the two clearly agree. Period markers in the events strip stay pink.

  4.5.1
    - Pink is now only for period/cycle data (the worst-case color is red). "How it works" is a set of collapsible
      cards; rounder, outlined panels and cards.

  4.5.0
    - Modernized the top banner: pills for date, place and data status, a status dot, a sans-serif headline and the
      key facts as tiles.

  4.4.5
    - Login window is bigger so the skip button shows; if Garmin rejects the login, the app offers to use the saved
      data instead.

  4.4.4
    - If the script sits inside garmin_cache, the app uses the folder above it (so saved data, tokens, delete and
      skip-login find your files). Plain-language message for a rejected Garmin login.

  4.4.3
    - The login window has a "Skip login: use saved data" button whenever saved Garmin data exists.

  4.4.2
    - Delete popup shows which folder it is searching and lets you pick another; results name the folder. The script
      folder is resolved to a full path.

  4.4.1
    - Delete-period-data popup is larger, scrolls, and keeps the confirmation box and buttons pinned at the bottom.

  4.4.0
    - Settings window: turn cycle data off, and permanently delete all period-related data stored by this app. When
      cycle data is off, nothing about periods is requested from Garmin or read from saved files.

  4.3.2
    - Garmin cycle calendar is fetched in 90-day pieces (Garmin rejects ranges over 92 days).

  4.3.1
    - Histamine background reworded as evidence only, no usage guidance.

  4.3.0
    - The page is split into tabs: Today, Cycle, Sleep, Pace, Timeline, Patterns, How it works.

  4.2.7
    - Footer disclaimer reworded.

  4.2.6
    - Histamine card: removed the trials commentary.

  4.2.5
    - Histamine card: reworded to reflect widespread reports of H1 + H2 blocker relief and the lack of trials.

  4.2.4
    - Cycle tracker: histamine / mast cell and H1-H2 blocker note added (menstrual and luteal descriptions plus a
      sourced card).

  4.2.3
    - Cycle tracker moved to the top (under the summary cards); section headings larger with a divider, descriptions
      slightly larger.

  4.2.2
    - Linked-to-what section: removed hedging language, made the status messages larger and the background notes
      clearly separate, added a "Period start and flares" card.

  4.2.1
    - Range buttons sit a few lines above the chart titles so they no longer overlap them. Pace points matched to
      Visible's documented names (PacePoints, PacePoint budget).

  4.2.0
    - Top cards: explanations moved to hover text (with an info mark); resting heart rate card shows Garmin resting
      HR, Visible's morning reading and today's average; pace points card reads used/ceiling. If your Visible export
      has pace points (premium), they replace the app's own numbers. (Visible's pace-point format is untested.)

  4.1.1
    - period_cycles.csv now says which lengths are estimated (carried forward from the first logged day) and which
      gaps are too long to count.

  4.1.0
    - Garmin cycle parser now reads the cycle start date Garmin reports (so a period that began with spotting is dated
      correctly), shows Garmin's own cycle summary, and lists long gaps between periods. Version number added (shown
      at the top of this file, in the window titles and on the dashboard).

  4.0.0
    - Everything built on top of v3: Visible CSV import and cache, flare detection, pace points (own section, "REST!"
      verdict), colorblind-safe palette, events strip, cycle tracker with wheel and phase notes, Garmin cycle/steps
      pulls, saved-data option, before/after comparisons, low-HRV and low-step cards, and the flare-prediction
      backtest.

POTS dashboard v3

What changed from v2 (v3):
  * After the Garmin fetch (and barometric pressure) a window asks for an optional Visible export CSV.
    Visible's HRV, stability, crash, period, infection, sleep rating and every symptom tracker it finds are
    read modularly, so it works for any user's tracker list.
  * Baselines are now a 60-day, flare-resistant baseline on log-HRV (lnRMSSD), so a multi-day flare cannot
    silently become your "normal".
  * Stability (1-5) is direction-aware (only worse-than-usual HR/HRV/stress/sleep lowers it) and is calibrated
    to your own Visible stability history when available. Visible's own score overrides it on days you have one.
  * Active flare detection and daytime nap detection (possible crash).

What changed from v1:
  * Uses Garmin's own sleep stages, sleep score and overnight HRV when available.
    The HR-only sleep detector is now just a fallback for nights Garmin has no data for.
  * One shared date axis: every panel lines up, hovering shows all metrics for that day,
    and shading marks pressure-drop days across the whole stack.
  * Baselines are "your last 28 days" (excluding the day itself), not a hand-picked best window.
  * Plain-language summary, a "what seems linked to what" section, and a fixed calendar.
  * Today's data is re-fetched each run, pressure uses the forecast API for recent days,
    errors are logged instead of swallowed, and Garmin login tokens are reused.

Not medical advice. The score compares you with your own recent normal; it is not a diagnosis.
"""
import itertools
import os
import math
import contextlib
import json
import re
import sys
import webbrowser
import traceback
import urllib.request
import urllib.parse
import datetime as dt
import time
from datetime import date, timedelta
from pathlib import Path
from html import escape as _esc

import numpy as np
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

try:
    import tkinter as tk
    from tkinter import ttk, messagebox, simpledialog, filedialog
except ImportError:  # headless / tests
    tk = None

# ----------------------------------------------------------------- settings
DAYS = 120
BASELINE_DAYS = 28           # used for the pace-point ceiling
BASELINE_LONG = 60           # "your normal" window for HRV / HR / stress / sleep (days)
BASELINE_MIN = 5             # fewest readings in that window before a baseline is shown (Visible readings are sparse)
ANCHOR_Q = 0.60              # baseline = this quantile of the window for "higher is better" metrics (0.40 for the others),
                             # so a run of bad days cannot drag "normal" down with it. A heuristic, not a published standard.
VISIBLE_MIN_HRV_DAYS = 5     # use Visible HRV as the HRV series once at least this many days are in the window
# Naps. Heart rate alone cannot reliably tell a nap from quiet resting when your sleep times move around and your daytime resting HR sits
# close to your sleeping HR (true for the data this was tuned on), so the HR-only guess is OFF by default. Garmin's own nap total (when the
# watch reports one) and a "nap" column in symptoms.csv are used instead. Set AUTO_NAP_DETECT = True to add the heart-rate guess.
AUTO_NAP_DETECT = False
NAP_MIN_MINUTES = 30         # shortest daytime rest that counts as a nap
NAP_MAX_MINUTES = 240
NAP_HOURS = (9.0, 19.5)      # the HR guess only looks between these clock hours
NAP_HR_OFFSET = 2            # HR guess: heart rate at or below resting HR + this many bpm
LONG_SLEEP_H = 9.0           # a night this long is flagged gently ("more than usual") and earns fewer duration points
FLARE_DROP_DAYS = 7          # a sudden HRV drop keeps counting for up to this many days while HRV has not recovered
HRV_DROP_SUDDEN = 1.0         # HRV z-score fall from your last few readings (in SD) that earns a SUDDEN DROP badge
HRV_DROP_MAJOR = 1.75        # ... and a MAJOR DROP badge (a sudden drop is worth 1 flare point, a major one 2)
FLARE_HRV_Z = -1.0           # flare signals (each worth 1 point per day)
FLARE_RHR_Z = 1.5
FLARE_STABILITY = 2          # Visible/estimated stability at or below this
FLARE_SYMPTOM_Z = 1.0        # symptom burden this many SD above your usual
FLARE_DAY_POINTS = 2         # a day with this many signals counts as a flare day
FLARE_SOLO_STABILITY = 1     # a stability score this low is a flare day on its own
FLARE_WINDOW = 4             # active flare = flare days on at least 2 of the last this-many days
# Visible's sleep question stores a number, not a label, and the direction is not documented. In your export higher
# codes line up with worse days, so labels are left as raw codes. Fill this in once you are sure, e.g. {1: "Fair"}.
SLEEP_LABELS = {}
BAND_SD = 1.5                # shaded "normal range" half-width
BACKTEST_HORIZON = 7         # the flare backtest asks: will a flare start within this many days?
BACKTEST_MIN_LABELED = 50    # labeled days needed before the backtest reports accuracy
BACKTEST_MIN_FLARES = 8      # separate flares (a flare day after a non-flare day) needed
CACHE_FRESH_HOURS = 12        # if the Garmin data was pulled this recently, offer to skip the login and use the saved data (0 = never ask)
VERSION = "4.15.4"
VISIBLE_PACE_MIN_DAYS = 5    # use Visible's own pace points once at least this many days of them are in the export
TRACK_PERIOD = True          # set False here to switch cycle tracking off for good; otherwise use the Settings window (saved in garmin_cache/settings.json)
TRACK_PERIOD_DEFAULT = TRACK_PERIOD
PERIOD_LENGTH_DEFAULT = 5    # days of flow used when your own logs are too sparse to tell
CYCLE_LENGTH_DEFAULT = 28    # used until you have two logged period starts 21-45 days apart
LUTEAL_DAYS = 14             # ovulation is guessed to be this many days before the next period
PRESSURE_DROP_HPA = -3.0     # day-over-day drop that gets flagged
SLEEP_MIN_MINUTES = 180      # fallback detector: shortest night it will report
# Pace-point zones, relative to YOUR resting HR (not % of max HR, which is often above the
# anaerobic threshold in ME/CFS). Based on user-reported descriptions of Visible and the
# Workwell "resting HR + ~15" rule of thumb. These are NOT official Visible numbers: adjust to taste.
ACTIVITY_OFFSET = 8          # bpm above resting HR where the "activity" zone starts
OVEREXERT_OFFSET = 15        # bpm above resting HR where "over-exertion" starts
POINTS_PER_MIN = 0.05        # points per minute in the activity zone
OVEREXERT_MULT = 4.0         # over-exertion minutes cost this many times more
CEILING_ADJUST = ((2.5, 0.60), (1.5, 0.75), (0.5, 0.90))   # (strain >=, share of usual) heuristic, not validated
# Daily pace ceiling = this quantile of your recent points on NON-flare days (a median would be exceeded on half of ordinary days).
CEILING_QUANTILE = 0.75
CEILING_MIN_DAYS = 7         # fewest usable days before a ceiling is shown
MIN_AWAKE_MINUTES = 240      # a day needs this much awake heart-rate coverage to count toward your usual (a missing-data day looks like a rest day)
FLARE_CEILING = {"active": 0.60, "watch": 0.80}   # share of the ceiling kept while flare signals are showing, heuristic, not validated

HERE = Path(__file__).resolve().parent
if HERE.name.lower() == "garmin_cache":      # the script was dropped inside garmin_cache: use the folder above it, where the rest of the app's files live
    HERE = HERE.parent
OUTPUT = HERE / "garmin_dashboard.html"
CACHE_DIR = HERE / "garmin_cache"
TOKEN_DIR = CACHE_DIR / "tokens"
CACHES = {k: CACHE_DIR / f"{k}.json" for k in ("stats", "hr", "sleep", "hrv", "stresstl", "weather", "menstrual")}
LAST_PULL = CACHE_DIR / "last_pull.txt"
REPULL_FILE = CACHE_DIR / "repull_days.txt"
EXPORT_CSV = HERE / "garmin_export.csv"
EXPORT_TXT = HERE / "garmin_export_summary.txt"
SYMPTOMS_CSV = HERE / "symptoms.csv"
PERIOD_EXPORT = HERE / "period_cycles.csv"
PERIOD_OFF = CACHE_DIR / "no_period_question.txt"
SETTINGS_FILE = CACHE_DIR / "settings.json"
PERIOD_WORDS = ("period", "menstru", "spotting", "ovulat", "cervical", "fertil", "pregnan", "pms", "cycle")   # Visible rows with these words in the name or category count as period data
CYCLE_WORDS = r"period|menstru|cycle|ovulat|luteal|follicular|pms|discharge|bleed|spotting|cramp"      # names and notes that count as cycle information while cycle data is off
PERIOD_SYMPTOM_COLS = ("period", "mood", "discharge", "period_symptoms")                                  # symptoms.csv columns that hold cycle information
VISIBLE_DIR_FILE = CACHE_DIR / "visible_last_folder.txt"
VISIBLE_CACHE = CACHE_DIR / "visible_history.csv"      # every Visible row you have ever imported, merged (newest import wins)
SLEEP_CHECKED = CACHE_DIR / "sleep_checked.txt"       # nights you told the app "Garmin is right" about
SYMPTOM_COLS = ["date", "symptoms", "pem", "stand_hr_rise", "period", "nap", "flare", "bed", "wake", "sleep_h", "mood", "discharge", "period_symptoms", "hrv", "stab"]
ERROR_LOG = HERE / "garmin_error_log.txt"

BG, PANEL, GRID, TEXT, MUTED = "#12161c", "#1a2029", "#252d38", "#e4e2dc", "#8d96a3"
# Color-blind-safe status colors (Okabe-Ito based). There is no plain red or green anywhere: "better" is the Okabe-Ito bluish green (teal), "typical" is light blue (gray would look like missing data), and
# "worse" climbs yellow -> orange -> red. Pink is kept for period and cycle data only. Checked with color-blindness simulations (deuteranopia, protanopia, tritanopia): every
# pair stays clearly apart. Every flag also has a text label or a hover value, so color is never the only cue.
BETTER, TYPICAL, WATCH, WARN, ALERT = "#56B4E9", "#C9D0D9", "#F0E442", "#E08A00", "#D1432C"       # every tab except Today: blue = better, gray = typical
TODAY_BETTER, TODAY_TYPICAL = "#009E73", "#56B4E9"      # the Today tab only: teal = better than usual, light blue = typical (swapped on request: light blue reads as "normal")
FLARE_SEVERE_COLOR = "#7A0F1F"   # flare score 4 or 5: very dark red, much darker than the red of score 3 so the two stay apart for every kind of color vision; the bar is also the tallest
LONG_SLEEP_COLOR = "#A24FCB"      # a long night (LONG_SLEEP_H or more) that is also ABOVE your usual range: plum purple, a different hue from the teal "better" color, the light blue "typical" color and the indigo "Fair" score band
STRAIN_NEAR, STRAIN_FAR = "#A9B4EE", "#D6338A"   # the Strain today graph only: light periwinkle = within your usual, deep magenta = far from it either way (so it does not look like the HRV, heart rate and sleep graphs next to it)
LONG_INBAND_COLOR = "#1F3F94"     # a long night that is within or below your usual range: dark blue, much darker than the light blue "typical" color
DEEP, LIGHT, REM, AWAKE, EST = "#4b3a9e", "#7d6fd6", "#bc8cff", "#e3b341", "#8d96a3"

LOG = []
MANUAL_DAYS = {"hrv": set(), "stab": set()}     # days where the HRV or stability shown is a number you typed (no Visible reading for that day)


def log(msg):
    if msg not in LOG:
        LOG.append(msg)
        print(msg)


# ----------------------------------------------------------------- helpers
def load_cache(path):
    try:
        return json.loads(path.read_text()) if path.exists() else {}
    except Exception as e:
        log(f"Could not read {path.name}: {e}")
        return {}


def save_cache(name, data):
    CACHE_DIR.mkdir(exist_ok=True)
    CACHES[name].write_text(json.dumps(data))


def zone(s):
    """s = strain-style number: 0 is your normal, positive means body working harder."""
    if s is None or pd.isna(s):
        return "No data", MUTED
    if s < -0.5:
        return "Better than usual", BETTER
    if s < 0.5:
        return "Typical for you", TYPICAL
    if s < 1.5:
        return "A little off", WATCH
    if s < 2.5:
        return "Clearly off, go easy", WARN
    return "Danger zone: rest", ALERT


def fmt12(ts):
    """A time as 9:05 PM (no leading zero, same on every system). Every clock time the dashboard shows uses this."""
    return f"{ts.hour % 12 or 12}:{ts.minute:02d} {'AM' if ts.hour < 12 else 'PM'}"


SLEEP_DAY_START = 18.0      # bedtimes are measured from 6 PM, so late nights stay in one piece (1 AM = 7 h)
SLEEP_SHORT_H = 5.0         # a night under this many hours asleep counts as disrupted
SLEEP_SHIFT_H = 3.0         # so does a bedtime this many hours or more away from your usual (or twice your own usual spread, if that is larger)


def mark_sleep_disruption(f):
    """Adds bed_usual (median bedtime of your previous 14 nights, in hours after 6 PM), bed_shift (hours later is +, earlier is -),
    sleep_disrupt (True for a night under SLEEP_SHORT_H hours asleep, or a bedtime at least bed_limit hours from your usual) and sleep_disrupt_why."""
    usual = f["bed_h"].shift(1).rolling(14, min_periods=5).median()
    f["bed_usual"] = usual
    f["bed_shift"] = f["bed_h"] - usual
    short = (f["sleep_h"] < SLEEP_SHORT_H).fillna(False)
    spread = f["bed_h"].shift(1).rolling(14, min_periods=5).std()      # how much YOUR bedtime normally varies: a late night only counts when it is unusual for you
    f["bed_limit"] = np.maximum(SLEEP_SHIFT_H, 2 * spread.fillna(0))
    shift = (f["bed_shift"].abs() >= f["bed_limit"]).fillna(False)
    f["sleep_disrupt"] = short | shift
    why = []
    for sh, sf, h, bs in zip(short, shift, f["sleep_h"], f["bed_shift"]):
        bits = []
        if sh:
            bits.append(f"only {h:.1f} h asleep")
        if sf:
            bits.append(f"bedtime {abs(bs):.0f} h {'later' if bs > 0 else 'earlier'} than usual")
        why.append(", ".join(bits))
    f["sleep_disrupt_why"] = why


def hhmm(ts):
    return fmt12(ts) if isinstance(ts, (dt.datetime, pd.Timestamp)) else ""


# ----------------------------------------------------------------- Garmin fetch
QUICK_REFRESH = False      # refresh with the saved login and skip the questions


def quick_square(root, bg, on_click):
    """A small click area in the top-left corner of a window. Clicking it calls on_click()."""
    sq = tk.Frame(root, width=14, height=14, bg=bg, bd=0, highlightthickness=0, cursor="arrow")
    sq.place(x=0, y=0)
    sq.bind("<Button-1>", lambda e: on_click())
    sq.lift()
    return sq


def garmin_login(email, password):
    from garminconnect import Garmin
    TOKEN_DIR.mkdir(parents=True, exist_ok=True)

    def mfa():
        if QUICK_REFRESH:
            raise RuntimeError("Garmin asked for a verification code, which the quick refresh does not ask for")
        if tk:
            return simpledialog.askstring("Garmin", "Enter the verification code Garmin sent you:")
        return input("Garmin verification code: ")

    try:
        g = Garmin(email, password, prompt_mfa=mfa)
    except TypeError:
        g = Garmin(email, password)
    try:
        g.login(str(TOKEN_DIR))      # reuses saved tokens when present
    except TypeError:
        g.login()
    return g


def _call(fn, *args):
    try:
        return fn(*args)
    except Exception as e:
        log(f"{getattr(fn, '__name__', 'call')} failed: {type(e).__name__}: {e}")
        return None


def _call_ok(fn, *args):
    """Like _call, but tells a failed call (an exception) apart from a call that worked and returned nothing. Returns (worked, value)."""
    try:
        return True, fn(*args)
    except Exception as e:
        log(f"{getattr(fn, '__name__', 'call')} failed: {type(e).__name__}: {e}")
        return False, None


def load_settings():
    try:
        d = json.loads(SETTINGS_FILE.read_text(encoding="utf-8"))
        return d if isinstance(d, dict) else {}
    except Exception:
        return {}


def save_settings(d):
    CACHE_DIR.mkdir(exist_ok=True)
    SETTINGS_FILE.write_text(json.dumps(d, indent=1), encoding="utf-8")


def apply_settings():
    """Reads garmin_cache/settings.json. Cycle data is on unless you turned it off here or set TRACK_PERIOD = False at the top of the script."""
    global TRACK_PERIOD
    TRACK_PERIOD = bool(TRACK_PERIOD_DEFAULT and load_settings().get("track_period", True) and not PERIOD_OFF.exists())   # "Don't ask about periods again" also switches cycle data off
    return TRACK_PERIOD


def _wipe(path):
    """Overwrites a file with zeros before it is removed or rewritten, so the old contents are not left sitting on the disk."""
    try:
        size = Path(path).stat().st_size
        with open(path, "r+b") as fh:
            done = 0
            while done < size:
                n = min(1 << 20, size - done)
                fh.write(b"\0" * n)
                done += n
            fh.flush()
            os.fsync(fh.fileno())
    except OSError:
        pass


def _inside(path, root):
    """True only if `path` is a real file or folder inside `root` (symlinks and paths that climb out of it with .. do not count)."""
    try:
        path = Path(path)
        if path.is_symlink():
            return False
        path.resolve().relative_to(Path(root).resolve())
        return True
    except (ValueError, OSError):
        return False


def phone_link_folder():
    """The Phone Link folder inside this Windows user's Downloads folder: the one place outside the app folder where the app may delete a Visible file."""
    try:
        return Path.home() / "Downloads" / "Phone Link"
    except Exception:
        return None


def deletable_root(path):
    """The folder that lets the app delete `path`: its own folder, or the Phone Link folder. None for anything else."""
    for root in (HERE, phone_link_folder()):
        if root is not None and _inside(path, root):
            return root
    return None


def delete_forever(path, root=None):
    """Permanent delete (never the recycle bin). Returns True if a file was removed. Refuses anything outside the app's own folder
    (or outside `root`, the app folder you chose in the delete window), so this can never remove a file that is not the app's."""
    path = Path(path)
    if not _inside(path, root or HERE):
        raise PermissionError(f"{path.name} is outside the PotsZilla app folder, so the app will not delete it")
    if not path.exists():
        return False
    _wipe(path)
    path.unlink()
    return True


def is_period_row(df):
    """True for Visible rows that are about periods or cycles (by tracker name or category)."""
    txt = (df["tracker_name"].fillna("") + " " + df["tracker_category"].fillna("")).str.lower()
    m = pd.Series(False, index=df.index)
    for w in PERIOD_WORDS:
        m |= txt.str.contains(w, regex=False)
    return m


def _swap_in_clean_copy(path, clean, check, final_name=None, root=None):
    """Writes `clean` (a DataFrame) next to `path` as a new file, re-reads it and runs check(df) on what was read back. Only if the new file
    is confirmed good is the original (which still holds period data) permanently deleted; the clean file then takes `final_name`
    (default: the original's name, so the app keeps finding it). Returns the final Path. Raises if anything does not check out, leaving the original alone."""
    path = Path(path)
    if not _inside(path, root or HERE):
        raise PermissionError(f"{path.name} is outside the PotsZilla app folder, so the app will not change it")
    tmp = path.with_name(path.stem + ".period-free-new" + path.suffix)
    clean.to_csv(tmp, index=False, encoding="utf-8")
    try:
        back = pd.read_csv(tmp, dtype=str, keep_default_na=False)
        if not check(back):
            raise ValueError("the new period-free copy did not match what it should hold")
    except Exception:
        try:
            tmp.unlink()
        except OSError:
            pass
        raise
    delete_forever(path, root)
    final = path.with_name(final_name) if final_name else path
    tmp.replace(final)
    return final


def _visible_files_in_app_folder(base):
    """Visible export files kept in the app's own folder (loose, or in 'Visible exports (imported)') that still hold period rows, as (path, rows)."""
    found = []
    for folder in (base, base / "Visible exports (imported)"):
        if not folder.is_dir():
            continue
        for f_ in sorted(folder.glob("*.csv")):
            if f_.is_symlink():
                continue
            try:
                v = read_visible_rows(f_)
                if is_period_row(v).any():
                    found.append((f_, v))
            except Exception:
                continue
    return found


def erase_period_data(base=None):
    """Permanently removes everything period-related this app stored on this computer. Returns a list of plain-language lines saying what was done.
    base = the folder holding the app's files (the script's own folder unless you pick another one)."""
    base = Path(base) if base else HERE
    if base.resolve() != HERE.resolve() and not (base / "garmin_cache").is_dir():
        return [f"Nothing was changed: {base} does not look like a PotsZilla app folder (it has no garmin_cache folder)."]
    cache = base / "garmin_cache"
    mens, p_exp, outp, exp_csv = cache / "menstrual.json", base / "period_cycles.csv", base / "garmin_dashboard.html", base / "garmin_export.csv"
    sym_csv, vis_cache = base / "symptoms.csv", cache / "visible_history.csv"
    out = [f"Folder searched: {base}"]
    for path, what in ((mens, "Garmin cycle-tracking data (menstrual.json)"), (p_exp, "period_cycles.csv"),
                       (outp, "the last dashboard page (garmin_dashboard.html)"), (exp_csv, "garmin_export.csv")):
        try:
            out.append(("Deleted " if delete_forever(path, base) else "Not found, nothing to delete: ") + what)
        except OSError as ex:
            out.append(f"COULD NOT DELETE {what}: {ex}")
    try:                                                    # symptoms.csv: clear only the cycle columns, keep everything else
        if sym_csv.exists():
            d = pd.read_csv(sym_csv, dtype=str, keep_default_na=False)
            cols = [c for c in PERIOD_SYMPTOM_COLS if c in d.columns]
            n = int((d[cols] != "").any(axis=1).sum()) if cols else 0
            keep_cols = [c for c in d.columns if c not in cols]
            clean = d.copy()
            for c in cols:
                clean[c] = ""
            _swap_in_clean_copy(sym_csv, clean, lambda b: list(b.columns) == list(d.columns) and len(b) == len(d)
                                and b[keep_cols].equals(d[keep_cols]) and all((b[c] == "").all() for c in cols), root=base)
            out.append(f"Made a period-free copy of symptoms.csv, checked it, then deleted the old file ({n} day(s) had period, mood, discharge or period-symptom entries; your other entries are kept)")
        else:
            out.append("Not found, nothing to clean: symptoms.csv")
    except Exception as ex:
        out.append(f"COULD NOT CLEAN symptoms.csv: {ex}")
    try:                                                    # saved Visible history: drop the period rows, keep the rest
        if vis_cache.exists():
            v = pd.read_csv(vis_cache, dtype=str, keep_default_na=False)
            m = is_period_row(v)
            good = v[~m].reset_index(drop=True)
            _swap_in_clean_copy(vis_cache, good, lambda b: len(b) == len(good) and not is_period_row(b).any() and b.equals(good), root=base)
            out.append(f"Made a period-free copy of your saved Visible history, checked it, then deleted the old file ({int(m.sum())} period/cycle row(s) left out)")
        else:
            out.append("Not found, nothing to clean: saved Visible history")
    except Exception as ex:
        out.append(f"COULD NOT CLEAN the saved Visible history: {ex}")
    try:                                                    # Visible exports kept in the app's own folder: same, one file at a time
        for f_, v in _visible_files_in_app_folder(base):
            m = is_period_row(v)
            full = pd.read_csv(f_, dtype=str, keep_default_na=False)
            full.columns = [c.strip().lower().lstrip("\ufeff") for c in full.columns]
            keep = full[~m.reindex(full.index).fillna(False)].reset_index(drop=True)
            try:
                new = _swap_in_clean_copy(f_, keep, lambda b, keep=keep: len(b) == len(keep) and b.equals(keep),
                                          final_name=f_.stem + " (period-free)" + f_.suffix, root=base)
                out.append(f"{f_.name}: saved a period-free copy as '{new.name}', checked it, then deleted the original ({int(m.sum())} period/cycle row(s) left out)")
            except Exception as ex:
                out.append(f"COULD NOT CLEAN {f_.name} (the original was left as it was): {ex}")
    except Exception as ex:
        out.append(f"COULD NOT CHECK the Visible export files in the app folder: {ex}")
    return out


def parse_daily_stats(raw):
    """Garmin's daily summary: total steps and intensity minutes (None when the call failed)."""
    if not isinstance(raw, dict):
        return None, None
    steps = raw.get("totalSteps")
    has = raw.get("moderateIntensityMinutes") is not None or raw.get("vigorousIntensityMinutes") is not None
    mins = (raw.get("moderateIntensityMinutes") or 0) + 2 * (raw.get("vigorousIntensityMinutes") or 0)
    return (int(steps) if steps is not None else None), (int(mins) if (steps is not None and has) else None)


def parse_hr(raw):
    if not isinstance(raw, dict):
        return None, []
    pts = [[p[0], p[1]] for p in (raw.get("heartRateValues") or []) if p and len(p) > 1 and p[1]]
    return raw.get("restingHeartRate"), pts


def parse_stress(raw):
    if not isinstance(raw, dict):
        return None
    v = raw.get("avgStressLevel")
    return v if isinstance(v, (int, float)) and v >= 0 else None


def parse_sleep(raw):
    s = (raw or {}).get("dailySleepDTO") if isinstance(raw, dict) else None
    if not s or not s.get("sleepTimeSeconds") or not s.get("sleepStartTimestampLocal"):
        return {}
    score = ((s.get("sleepScores") or {}).get("overall") or {}).get("value")
    levels = []
    try:  # stage timeline; stage names are inferred by matching totals to Garmin's stage totals
        off = (s["sleepStartTimestampLocal"] - s["sleepStartTimestampGMT"]) / 1000.0
        segs, tot = [], {}
        for x in raw.get("sleepLevels") or []:
            a = dt.datetime.fromisoformat(str(x["startGMT"]).split(".")[0]) + timedelta(seconds=off)
            b = dt.datetime.fromisoformat(str(x["endGMT"]).split(".")[0]) + timedelta(seconds=off)
            v = float(x["activityLevel"])
            segs.append((a, b, v))
            tot[v] = tot.get(v, 0.0) + (b - a).total_seconds()
        stages = ["deep", "light", "rem", "awake"]
        want = [s.get("deepSleepSeconds") or 0, s.get("lightSleepSeconds") or 0, s.get("remSleepSeconds") or 0,
                s.get("awakeSleepSeconds") or 0]
        vals = sorted(tot)
        if segs and len(vals) <= 4:
            def err(p):
                return sum(abs(tot[v] - want[stages.index(n)]) for v, n in zip(vals, p))
            best = min(itertools.permutations(stages, len(vals)), key=err)
            if err(best) <= 0.25 * sum(tot.values()):
                m = dict(zip(vals, best))
                levels = [[a.isoformat(), b.isoformat(), m[v]] for a, b, v in segs]
    except Exception as e:
        log(f"Could not read sleep stage timeline: {type(e).__name__}: {e}")
    movement = []
    try:  # how much you moved each minute (the wrist's motion sensor), the line Garmin draws under the stages
        moff = (s["sleepStartTimestampLocal"] - s["sleepStartTimestampGMT"]) / 1000.0
        for x in raw.get("sleepMovement") or []:
            lvl = x.get("activityLevel")
            if lvl is None:
                continue
            a = dt.datetime.fromisoformat(str(x["startGMT"]).split(".")[0]) + timedelta(seconds=moff)
            movement.append([a.isoformat(), round(float(lvl), 2)])
    except Exception as e:
        log(f"Could not read sleep movement: {type(e).__name__}: {e}")
    return {"onset_ms": s["sleepStartTimestampLocal"], "offset_ms": s["sleepEndTimestampLocal"], "movement": movement,
            "asleep_s": s.get("sleepTimeSeconds"), "deep_s": s.get("deepSleepSeconds"),
            "light_s": s.get("lightSleepSeconds"), "rem_s": s.get("remSleepSeconds"),
            "awake_s": s.get("awakeSleepSeconds"), "score": score,
            "resp": s.get("averageRespirationValue"), "nap_s": s.get("napTimeSeconds"), "levels": levels}


def parse_stress_timeline(raw):
    """[[epoch_ms, stress 0-100], ...] with unmeasured (negative) readings dropped."""
    if not isinstance(raw, dict):
        return []
    return [[int(a), int(b)] for a, b in (raw.get("stressValuesArray") or []) if a is not None and b is not None and b >= 0]


def parse_hrv(raw):
    if not isinstance(raw, dict):
        return None
    return (raw.get("hrvSummary") or {}).get("lastNightAvg")


def fetch_weather(zip_code, cache, start, end):
    def get(url):
        last = None
        for wait in (0, 2, 5):                      # a slow or briefly unavailable weather service gets two more tries
            if wait:
                time.sleep(wait)
            try:
                with urllib.request.urlopen(url, timeout=30) as r:
                    return json.loads(r.read().decode())
            except Exception as e:
                last = e
        raise last

    loc = cache.get("_loc")
    if not loc or loc.get("zip") != zip_code:
        try:
            p = get("https://api.zippopotam.us/us/" + zip_code)["places"][0]
            loc = {"zip": zip_code, "lat": p["latitude"], "lon": p["longitude"],
                   "city": p["place name"], "state": p["state abbreviation"]}
            cache["_loc"] = loc
        except Exception as e:
            log(f"Zip lookup failed: {e}")
            return cache.get("_loc")

    def merge(data):
        by_day = {}
        h = data.get("hourly", {})
        for t, v in zip(h.get("time", []), h.get("surface_pressure", [])):
            if v is not None:
                by_day.setdefault(t[:10], []).append(v)
        for d, vals in by_day.items():
            cache[d] = {"mean": round(float(np.mean(vals)), 1), "min": round(min(vals), 1),
                        "max": round(max(vals), 1)}

    base = {"latitude": loc["lat"], "longitude": loc["lon"], "hourly": "surface_pressure", "timezone": "auto"}
    try:  # archive lags ~5 days, so ask it only for older dates
        a_end = end - timedelta(days=7)
        q = dict(base, start_date=start.isoformat(), end_date=a_end.isoformat())
        merge(get("https://archive-api.open-meteo.com/v1/archive?" + urllib.parse.urlencode(q)))
    except Exception as e:
        log(f"Pressure archive fetch failed ({type(e).__name__}: {e}). Older days come from the saved cache.")
    try:  # recent days from the forecast API
        q = dict(base, past_days=10, forecast_days=1)
        merge(get("https://api.open-meteo.com/v1/forecast?" + urllib.parse.urlencode(q)))
    except Exception as e:
        log(f"Pressure recent fetch failed ({type(e).__name__}: {e}). The weather service did not answer, so recent days use what was saved earlier; it retries next run.")
    return loc


def fetch_all(email, password, zip_code, progress, offline=False):
    end = date.today()
    start = end - timedelta(days=DAYS)
    all_dates = [(start + timedelta(days=i)).isoformat() for i in range(DAYS + 1)]
    C = {k: load_cache(p) for k, p in CACHES.items()}
    refresh = set(all_dates[-2:])                       # today and yesterday are never final
    # Recent days saved with no heart rate and no sleep are gaps (a failed pull, or a watch that had not synced). Ask for them again.
    for d in all_dates[-14:]:
        if d in C["stats"] and C["stats"][d].get("rhr") is None and not C["sleep"].get(d):
            refresh.add(d)
    try:  # the Settings button "Re-pull recent days" leaves a number of days to ask for again
        n_days = int(REPULL_FILE.read_text().strip()) if REPULL_FILE.exists() else 0
    except (OSError, ValueError):
        n_days = 0
    if n_days > 0:
        refresh.update(all_dates[-n_days:])
    todo = [d for d in all_dates if d not in C["stats"] or d in refresh]
    sleep_only = [d for d in all_dates if d not in todo and C["sleep"].get(d) and ("levels" not in C["sleep"][d] or "nap_s" not in C["sleep"][d] or "movement" not in C["sleep"][d])]

    # A night Garmin had not received yet (for example the watch had not synced) is saved as empty. Keep asking for the last week.
    sleep_empty = [d for d in all_dates[-8:] if d not in todo and d in C["sleep"] and not C["sleep"][d]]
    stress_only = [d for d in all_dates if d not in todo and d not in C["stresstl"]]
    steps_only = [d for d in all_dates if d not in todo and not C["stats"].get(d, {}).get("steps_checked")]

    if offline:
        progress.update("Using saved Garmin data (no login)...", 60)
    elif todo or sleep_only or sleep_empty or stress_only or steps_only:
        progress.update("Logging in to Garmin Connect...", 3)
        g = garmin_login(email, password)
        for n, d in enumerate(todo):
            progress.update("Fetching Garmin data...", 5 + 80 * n / len(todo), f"{d}  ({n + 1}/{len(todo)})")
            hr_ok, hr_raw = _call_ok(g.get_heart_rates, d)
            sl_ok, sleep_raw = _call_ok(g.get_sleep_data, d)
            if not (hr_ok and sl_ok):
                log(f"{d}: Garmin did not answer for {'heart rate' if not hr_ok else 'sleep'}, so that day is not saved and will be tried again next run.")
                continue                                  # a failed call is not "no data": retry next run instead of saving an empty day
            rhr, pts = parse_hr(hr_raw)
            sleep = parse_sleep(sleep_raw)
            st_raw = _call(g.get_stress_data, d)
            if st_raw is not None:
                C["stresstl"][d] = parse_stress_timeline(st_raw)
            stats_ok, stats_raw = _call_ok(g.get_stats, d)
            stp, imin = parse_daily_stats(stats_raw)
            C["stats"][d] = {"rhr": rhr, "stress": parse_stress(st_raw),
                             "resp": sleep.get("resp"), "steps": stp, "imin": imin, "steps_checked": bool(stats_ok)}
            C["sleep"][d] = sleep
            C["hrv"][d] = {"hrv": parse_hrv(_call(g.get_hrv_data, d))}
            if pts:
                C["hr"][d] = pts
            if n % 15 == 14:
                for k in ("stats", "hr", "sleep", "hrv", "stresstl"):
                    save_cache(k, C[k])
        for n, d in enumerate(stress_only):
            progress.update("Adding overnight stress timelines (one time)...", 85 + 4 * n / len(stress_only), d)
            st_raw = _call(g.get_stress_data, d)
            if st_raw is not None:
                C["stresstl"][d] = parse_stress_timeline(st_raw)
        for n, d in enumerate(steps_only):
            progress.update("Adding daily steps (one time)...", 89 + 1 * n / max(1, len(steps_only)), d)
            stp, imin = parse_daily_stats(_call(g.get_stats, d))
            C["stats"][d].update({"steps": stp, "imin": imin, "steps_checked": True})
        for d in sleep_empty:
            progress.update("Checking again for sleep Garmin did not have before...", 90, d)
            ok, raw_s = _call_ok(g.get_sleep_data, d)
            got = parse_sleep(raw_s) if ok else {}
            if got:
                C["sleep"][d] = got
                log(f"{d}: sleep was missing before and has now been pulled from Garmin.")
        for n, d in enumerate(sleep_only):
            progress.update("Adding sleep stage and movement timelines (one time)...", 85 + 5 * n / len(sleep_only), d)
            raw_s = _call(g.get_sleep_data, d)
            if raw_s is not None:
                C["sleep"][d] = parse_sleep(raw_s)
        for k in ("stats", "hr", "sleep", "hrv", "stresstl"):
            save_cache(k, C[k])
        if n_days > 0:
            try:
                REPULL_FILE.unlink()
            except OSError:
                pass
        if TRACK_PERIOD:
            try:
                fetch_menstrual(g, C["menstrual"], start, end, progress)
                save_cache("menstrual", C["menstrual"])
            except Exception as ex:
                log(f"Cycle-tracking pull failed: {type(ex).__name__}: {ex}")
        else:
            log("Cycle data is turned off in Settings, so nothing about periods was requested from Garmin.")
        try:
            CACHE_DIR.mkdir(exist_ok=True)
            LAST_PULL.write_text(dt.datetime.now().isoformat(timespec="seconds"))
        except OSError:
            pass
    else:
        progress.update("All data cached.", 85)

    loc = None
    if zip_code and not offline:
        progress.update("Fetching barometric pressure...", 90)
        loc = fetch_weather(zip_code, C["weather"], start, end)
        save_cache("weather", C["weather"])
    elif C["weather"].get("_loc"):
        loc = C["weather"]["_loc"]

    raw = {k: {d: v for d, v in C[k].items() if d in set(all_dates)} for k in ("stats", "hr", "sleep", "hrv", "stresstl")}
    raw["weather"] = {d: v for d, v in C["weather"].items() if not d.startswith("_")}
    raw["menstrual"] = C["menstrual"] if TRACK_PERIOD else {}
    raw["loc"] = loc
    return raw, start, end


# ----------------------------------------------------------------- analysis
def detect_sleep_fallback(hr_by_date, rhr, skip):
    """HR-only sleep finder for nights Garmin has no sleep record. Returns {wake_date: record}."""
    nights = {}
    for d, pts in hr_by_date.items():
        for t, v in pts:
            ts = dt.datetime.fromtimestamp(t / 1000)
            nights.setdefault((ts + timedelta(hours=12)).strftime("%Y-%m-%d"), []).append((ts, v))
    out = {}
    for key, pts in nights.items():
        if key in skip:
            continue
        s = pd.Series({t: v for t, v in sorted(pts)}, dtype=float)
        k = pd.Timestamp(key)
        s = s[(s.index >= k - pd.Timedelta(hours=4)) & (s.index <= k + pd.Timedelta(hours=11))]
        if len(s) < 60:
            continue
        r = rhr.get(k, np.nan)
        r = float(r) if not pd.isna(r) else float(rhr.median()) if rhr.notna().any() else 60.0
        smooth = s.rolling(5, center=True, min_periods=3).median()
        # asleep = near resting HR AND near this night's own lowest readings
        thr = min(r + 6, float(s.quantile(0.10)) + 10)
        asleep = (smooth < thr).values
        idx = s.index
        gap_min = np.diff(idx.values).astype("timedelta64[s]").astype(float) / 60
        dur = np.append(np.minimum(gap_min, 5.0), 2.0)
        n = len(s)
        runs, i = [], 0
        while i < n:
            if asleep[i]:
                j = i
                while j + 1 < n and asleep[j + 1] and gap_min[j] <= 30:
                    j += 1
                runs.append([i, j])
                i = j + 1
            else:
                i += 1
        merged = []
        for a, b in runs:
            if merged and (idx[a] - idx[merged[-1][1]]).total_seconds() / 60 <= 25:
                merged[-1][1] = b
            else:
                merged.append([a, b])
        if not merged:
            continue
        a, b = max(merged, key=lambda r_: idx[r_[1]] - idx[r_[0]])
        span = (idx[b] - idx[a]).total_seconds() / 60 + 2
        asleep_min = float(dur[a:b + 1][asleep[a:b + 1]].sum())
        if asleep_min < SLEEP_MIN_MINUTES:
            continue
        seg = asleep[a:b + 1]
        wakes = int(((seg[:-1]) & (~seg[1:])).sum())
        eff = asleep_min / span
        out[key] = {"onset": idx[a].to_pydatetime(), "offset": idx[b].to_pydatetime(),
                    "sleep_h": asleep_min / 60, "awake_h": max(0, span - asleep_min) / 60,
                    "score": int(round(min(1, asleep_min / 480) * 70 + eff * 30)), "src": "est", "wakes": wakes}
    return out






PLUGINS = []      # optional plugins: every .py or .pyw file in the "plugins" folder next to this script; none when the folder is not there
ADDON = None      # the add-on that adds extra sleep detail (the one that defines restless_stretches), or None


def load_plugins():
    """Loads every plugin in the plugins folder (next to this script). A plugin is one Python file that declares ADDON_API = 1 and can define
    section_html(f, raw_sleep) to add a section, with TAB = "sleep" or "patterns" (default) saying where. No plugins folder means nothing is
    added and the app behaves as if plugins never existed. A file that fails to load is skipped with a one-line data note."""
    mods, folder = [], HERE / "plugins"
    if not folder.is_dir():
        return mods
    for path in sorted(list(folder.glob("*.pyw")) + list(folder.glob("*.py"))):
        if path.name.startswith("_"):
            continue
        try:
            from importlib.machinery import SourceFileLoader
            import importlib.util
            ld = SourceFileLoader("pz_plugin_" + path.stem, str(path))
            mod = importlib.util.module_from_spec(importlib.util.spec_from_loader(ld.name, ld))
            ld.exec_module(mod)
            if getattr(mod, "ADDON_API", 0) == 1:
                mods.append(mod)
            else:
                log(f"plugins/{path.name} is for a different version of the app, so it was skipped.")
        except Exception as e:
            log(f"plugins/{path.name} could not be loaded and was skipped: {type(e).__name__}: {e}")
    return mods


def run_startup_hooks(root):
    """Lets a plugin ask something before the dashboard builds (for example to ask a quick question). A plugin opts in by defining
    on_startup(root). With no plugins nothing happens. A plugin that fails here is skipped with a one-line data note."""
    for mod in load_plugins():
        fn = getattr(mod, "on_startup", None)
        if fn:
            try:
                fn(root)
            except Exception as e:
                log(f"A plugin's start-up step failed and was skipped: {type(e).__name__}: {e}")


class _Shared(dict):
    """Big per-day tables kept in DataFrame.attrs. pandas deep-copies attrs on nearly every operation, which made the build several times slower;
    this dict says 'copying me returns me', so those copies cost nothing."""
    def __deepcopy__(self, memo):
        return self

    def __copy__(self):
        return self


def compute_pace(hr_by_date, rhr_series, sleep_windows=()):
    """Pace points per 'waking day' from time spent above your own resting HR.
    Rest (<= RHR + ACTIVITY_OFFSET) is free; activity zone costs POINTS_PER_MIN; over-exertion (>= RHR + OVEREXERT_OFFSET) costs
    OVEREXERT_MULT times more. Time Garmin recorded as sleep is never counted, and each awake sample belongs to the day of the wake-up
    before it, so your day starts when you wake (not at midnight) whatever hours you keep. sleep_windows = [(onset, offset, day_key)]."""
    rhr14 = rhr_series.rolling(14, min_periods=5).mean()
    samples = {}
    for pts in hr_by_date.values():
        for p_ in pts:
            samples[int(p_[0])] = p_[1]
    if not samples:
        return {}
    ts_ms = np.array(sorted(samples), dtype=float)
    hr = np.array([samples[int(t)] for t in ts_ms], dtype=float)
    mins = np.append(np.minimum(np.diff(ts_ms) / 60000.0, 5.0), 2.0)
    when = [dt.datetime.fromtimestamp(t / 1000) for t in ts_ms]
    wins = sorted((a, b, k) for a, b, k in sleep_windows if a and b)
    offs = [b for _, b, _ in wins]
    asleep = np.zeros(len(when), dtype=bool)
    keys, anchored = [], []
    j = 0
    for i_, w in enumerate(when):
        while j < len(wins) and offs[j] <= w:
            j += 1
        # j = number of wake-ups at or before this sample; the one before it is the current waking day
        in_sleep = any(a <= w <= b for a, b, _ in wins[max(0, j - 1): j + 2])
        asleep[i_] = in_sleep
        key = None
        if j > 0:                       # awake time belongs to the wake-up before it, up to the next sleep (days can run past midnight)
            span_end = wins[j][0] if j < len(wins) else w
            limit_h = 30 if (span_end - offs[j - 1]).total_seconds() <= 30 * 3600 else 22   # a missing night means no sleep to end the day: stop at 22 h
            if (w - offs[j - 1]).total_seconds() <= limit_h * 3600:
                key = wins[j - 1][2]
        keys.append(key or w.strftime("%Y-%m-%d"))
        anchored.append(bool(key))
    out = {}
    df = pd.DataFrame({"key": keys, "hr": hr, "mins": mins, "asleep": asleep, "t": when, "anch": anchored})
    # Time with no wake-up to start from (no sleep recorded for days) is left out: it would count as one very long day.
    df = df[~df["asleep"] & df["anch"]]
    for d, g in df.groupby("key"):
        r = rhr14.get(pd.Timestamp(d), np.nan)
        if pd.isna(r):
            continue
        over = g["hr"].values >= r + OVEREXERT_OFFSET
        act = (g["hr"].values > r + ACTIVITY_OFFSET) & ~over
        m = g["mins"].values
        _hr_idx = ((g["t"] - g["t"].min()).dt.total_seconds() // 3600).astype(int).values
        _pts = m * POINTS_PER_MIN * np.where(over, OVEREXERT_MULT, np.where(act, 1.0, 0.0))
        hourly = [round(float(_pts[_hr_idx == k].sum()), 2) for k in range(int(_hr_idx.max()) + 1)] if len(_hr_idx) else []
        out[d] = {"hourly": hourly, "act": round(float(m[act].sum() * POINTS_PER_MIN), 2),
                  "over": round(float(m[over].sum() * POINTS_PER_MIN * OVEREXERT_MULT), 2),
                  "min_act": float(m[act].sum()), "min_over": float(m[over].sum()),
                  "awake_min": float(m.sum()), "last": fmt12(g["t"].max()),
                  "avg_hr": float((g["hr"].values * m).sum() / m.sum()) if m.sum() > 0 else float("nan")}
    return out


def ensure_symptoms_header():
    """Creates symptoms.csv, or adds the new columns to its header when the file has nothing but a header line."""
    head = ",".join(SYMPTOM_COLS)
    try:
        if not SYMPTOMS_CSV.exists():
            SYMPTOMS_CSV.write_text(head + "\n")
        else:
            lines = [x for x in SYMPTOMS_CSV.read_text(encoding="utf-8-sig").splitlines() if x.strip()]
            if len(lines) == 1 and lines[0].strip() != head and lines[0].lower().startswith("date"):
                SYMPTOMS_CSV.write_text(head + "\n")
    except OSError:
        pass


def parse_clock(x):
    """'07:30', '7:30 am', '7am' -> datetime.time, or None."""
    x = str(x).strip()
    for fmt in ("%H:%M", "%I:%M %p", "%I:%M%p", "%I %p", "%I%p"):
        try:
            return dt.datetime.strptime(x.upper(), fmt).time()
        except ValueError:
            continue
    return None


def load_sleep_overrides():
    """Nights you corrected in symptoms.csv: {'YYYY-MM-DD': {'bed': time|None, 'wake': time|None, 'sleep_h': float|None}}.
    The date is the day you woke up. Garmin's sleep times can be wrong, so anything here replaces them for that night."""
    out = {}
    try:
        if not SYMPTOMS_CSV.exists():
            return out
        d = pd.read_csv(SYMPTOMS_CSV, dtype=str, keep_default_na=False)
        for c in ("bed", "wake", "sleep_h"):
            if c not in d:
                d[c] = ""
        for _, r in d.iterrows():
            day = pd.to_datetime(str(r["date"]).strip(), errors="coerce")
            if pd.isna(day):
                continue
            bed, wake = parse_clock(r["bed"]) if r["bed"].strip() else None, parse_clock(r["wake"]) if r["wake"].strip() else None
            try:
                hrs = float(r["sleep_h"]) if r["sleep_h"].strip() else None
            except ValueError:
                hrs = None
            if (bed and wake) or hrs is not None:
                out[day.strftime("%Y-%m-%d")] = {"bed": bed, "wake": wake, "sleep_h": hrs}
    except Exception as e:
        log(f"Could not read sleep corrections from symptoms.csv: {e}")
    return out


def apply_sleep_overrides(rows, overrides):
    """Replaces Garmin's (or the heart-rate guess's) sleep for the nights you corrected. Stages and score are dropped for those nights."""
    for d, ov in overrides.items():
        base = rows.get(d)
        hrs = ov.get("sleep_h")
        if ov.get("bed") and ov.get("wake"):
            day = dt.datetime.strptime(d, "%Y-%m-%d").date()
            off = dt.datetime.combine(day, ov["wake"])
            on = dt.datetime.combine(day - timedelta(days=1) if ov["bed"] > ov["wake"] else day, ov["bed"])
            span = (off - on).total_seconds() / 3600.0
            h = min(hrs, span) if hrs is not None else span
            rows[d] = {"onset": on, "offset": off, "sleep_h": h, "awake_h": max(0.0, span - h), "score": None, "src": "manual"}
        elif hrs is not None and base:
            span = (base["offset"] - base["onset"]).total_seconds() / 3600.0
            rows[d] = {"onset": base["onset"], "offset": base["offset"], "sleep_h": hrs, "awake_h": max(0.0, span - hrs), "score": None, "src": "manual"}
        elif hrs is not None:                 # no Garmin night and no times typed (for example 0 hours: you did not sleep): keep the hours, with no bed or wake time
            rows[d] = {"onset": None, "offset": None, "sleep_h": hrs, "awake_h": None, "score": None, "src": "manual"}
    return rows


def load_symptoms(idx):
    """Optional symptoms.csv: date, symptoms (0-10), pem (0/1), stand_hr_rise (bpm after 10 min standing), period (1 on flow days),
    nap (1 if you napped, 0 if not), flare (1 if you are in a flare that day, 0 if not). Anything you enter here wins over the Visible import for that day.
    Optional sleep corrections (bed, wake as HH:MM, sleep_h hours actually asleep) are read by load_sleep_overrides()."""
    cols = ["symptoms", "pem", "stand_hr_rise", "period", "nap", "flare", "mood"]
    ensure_symptoms_header()
    if not SYMPTOMS_CSV.exists():
        return pd.DataFrame(np.nan, index=idx, columns=cols)
    try:
        d = pd.read_csv(SYMPTOMS_CSV)
        d["date"] = pd.to_datetime(d["date"])
        d = d.drop_duplicates("date", keep="last").set_index("date")
        for c in cols:
            d[c] = pd.to_numeric(d[c], errors="coerce") if c in d else np.nan
        return d[cols].reindex(idx)
    except Exception as e:
        log(f"Could not read symptoms.csv: {e}")
        return pd.DataFrame(np.nan, index=idx, columns=cols)


def load_manual_hrv():
    """HRV (ms) you typed into the daily check-in, from the hrv column of symptoms.csv: Series by date. Used for days the Visible export does not have yet."""
    try:
        if not SYMPTOMS_CSV.exists():
            return pd.Series(dtype=float)
        d = pd.read_csv(SYMPTOMS_CSV, dtype=str, keep_default_na=False)
        if "hrv" not in d:
            return pd.Series(dtype=float)
        d["date"] = pd.to_datetime(d["date"], errors="coerce")
        d["hrv"] = pd.to_numeric(d["hrv"].str.strip(), errors="coerce")
        d = d.dropna(subset=["date", "hrv"])
        d = d[(d["hrv"] > 0) & (d["hrv"] < 400)]
        return d.drop_duplicates("date", keep="last").set_index("date")["hrv"].astype(float)
    except Exception as e:
        log(f"Could not read the hrv column of symptoms.csv: {e}")
        return pd.Series(dtype=float)


def load_manual_stab():
    """Stability score (1 to 5) you typed into the check-in, from the stab column of symptoms.csv: Series by date."""
    try:
        if not SYMPTOMS_CSV.exists():
            return pd.Series(dtype=float)
        d = pd.read_csv(SYMPTOMS_CSV, dtype=str, keep_default_na=False)
        if "stab" not in d:
            return pd.Series(dtype=float)
        d["date"] = pd.to_datetime(d["date"], errors="coerce")
        d["stab"] = pd.to_numeric(d["stab"].str.strip(), errors="coerce")
        d = d.dropna(subset=["date", "stab"])
        d = d[(d["stab"] >= 1) & (d["stab"] <= 5)]
        return d.drop_duplicates("date", keep="last").set_index("date")["stab"].astype(float)
    except Exception as e:
        log(f"Could not read the stab column of symptoms.csv: {e}")
        return pd.Series(dtype=float)


def merge_manual_visible(visible):
    """HRV and stability you typed into the check-in fill the days a Visible export does not cover, with or without an export. Visible always wins:
    the typed numbers stay in symptoms.csv, but wherever a Visible reading exists for a day (now, or imported later) it is the one used."""
    mh, ms = load_manual_hrv(), load_manual_stab()
    if not len(mh) and not len(ms):
        return visible
    if visible:
        vd = visible["daily"]
        base = visible
    else:
        vd = pd.DataFrame(index=pd.DatetimeIndex([]), columns=VIS_COLS, dtype=float)
        base = {"symptoms": pd.DataFrame(), "sym_cat": {}, "scale": 3.0, "notes": pd.Series(dtype=object), "info": "numbers typed into the check-in only (no Visible export)"}
    vd = vd.reindex(vd.index.union(mh.index).union(ms.index)).sort_index()
    for col, m in (("vis_hrv", mh), ("vis_stab", ms)):
        if col not in vd:
            vd[col] = np.nan
        MANUAL_DAYS[col[4:]] = {d for d in m.index if pd.isna(vd.at[d, col])} if len(m) else set()
        vd[col] = vd[col].combine_first(m)
    return dict(base, daily=vd)


def fill_hrv_from_watch(vis, alt, log_alt=False, min_overlap=6, min_r=0.35):
    """Estimates Visible-style HRV (ms) on days with no Visible reading from the watch-based overnight series.
    The watch series is put on Visible's scale with a straight-line fit on the days you have both (in log units, since HRV is skewed).
    Returns (series in ms or None, correlation). None when there are too few shared days or the two do not move together."""
    a = np.log(alt.where(alt > 0)) if log_alt else alt.astype(float)
    v = np.log(vis.where(vis > 0))
    both = pd.concat([a, v], axis=1).dropna()
    if len(both) < min_overlap or both.iloc[:, 0].std() == 0:
        return None, float("nan")
    r = float(both.iloc[:, 0].corr(both.iloc[:, 1]))
    if not (r >= min_r):
        return None, r
    slope = r * both.iloc[:, 1].std() / both.iloc[:, 0].std()            # least-squares line
    icpt = both.iloc[:, 1].mean() - slope * both.iloc[:, 0].mean()
    return np.exp(icpt + slope * a), r


def estimate_hrv(raw, windows, idx):
    """Best-effort HRV stand-in when the watch gives no HRV. True HRV needs beat-to-beat intervals,
    which the Garmin feed does not include, so this builds a relative index (50 = your typical night)
    from three overnight signals:
      stress  - Garmin's stress score is derived from beat timing, so lower overnight stress = higher HRV  (weight 0.6)
      steady  - RMSSD of the 2-minute sleeping HR samples; a smoother night suggests calmer autonomic tone   (weight 0.2)
      low_hr  - how low your sleeping HR sits (mean of the lowest 20% of samples); lower is better        (weight 0.2)
    """
    comp = {"stress": {}, "steady": {}, "low_hr": {}}
    for d, (on, off) in windows.items():
        days = [(pd.Timestamp(d) - pd.Timedelta(days=1)).strftime("%Y-%m-%d"), d]
        st = [v for day in days for t, v in raw.get("stresstl", {}).get(day, [])
              if on <= dt.datetime.fromtimestamp(t / 1000) <= off]
        if len(st) >= 10:
            comp["stress"][d] = float(np.mean(st))
        hr = sorted((t, v) for day in days for t, v in raw["hr"].get(day, [])
                    if on <= dt.datetime.fromtimestamp(t / 1000) <= off)
        if len(hr) >= 30:
            arr = np.array([v for _, v in hr], dtype=float)
            comp["steady"][d] = float(np.sqrt(np.mean(np.diff(arr) ** 2)))
            comp["low_hr"][d] = float(np.sort(arr)[: max(5, len(arr) // 5)].mean())
    cdf = pd.DataFrame({k: pd.Series({pd.Timestamp(d): v for d, v in c.items()}, dtype=float) for k, c in comp.items()}).reindex(idx)
    z = (cdf - cdf.mean()) / cdf.std().replace(0, np.nan)
    wts = {"stress": -0.6, "steady": 0.2, "low_hr": -0.2}      # sign = direction that means "higher HRV"
    num = sum(z[k].fillna(0) * w for k, w in wts.items())
    den = sum(z[k].notna() * abs(w) for k, w in wts.items())
    est = (num / den.replace(0, np.nan))
    if est.notna().sum() < 14 or not est.std() > 0:
        return pd.Series(np.nan, index=idx), cdf
    return 50 + 10 * (est - est.mean()) / est.std(), cdf


def _series(src, key, idx):
    vals = {pd.Timestamp(k): v.get(key) for k, v in src.items() if isinstance(v, dict) and v}
    return pd.Series(vals, dtype=float).reindex(idx)


# ----------------------------------------------------------------- Visible import
NON_SYMPTOM_CATS = {"measurement", "sleep", "experience", "note", "physical"}


VIS_NEED = ["observation_date", "tracker_name", "tracker_category", "observation_value"]


def read_visible_rows(path):
    """Reads a Visible export into a plain 4-column table (checks that it really is one)."""
    raw = pd.read_csv(path, dtype=str, keep_default_na=False)
    raw.columns = [c.strip().lower().lstrip("\ufeff") for c in raw.columns]
    if not set(VIS_NEED).issubset(raw.columns):
        raise ValueError("This does not look like a Visible export. Missing columns: " + ", ".join(sorted(set(VIS_NEED) - set(raw.columns))))
    return raw[VIS_NEED].copy()


def read_visible_cache():
    try:
        return read_visible_rows(VISIBLE_CACHE) if VISIBLE_CACHE.exists() else None
    except Exception as e:
        log(f"Could not read the saved Visible history: {e}")
        return None


def visible_cache_last_date():
    c = read_visible_cache()
    if c is None or c.empty:
        return None
    d = pd.to_datetime(c["observation_date"].str.strip(), errors="coerce").dropna()
    return d.max() if len(d) else None


VISIBLE_PERIOD_ROWS = 0       # how many period / cycle rows the last imported Visible file held while cycle tracking was off (0 = none)


def ask_visible_period_data(parent, n, path=None):
    """Cycle tracking is off but the Visible file just imported lists period data: say so plainly and ask whether to delete the original file
    once the rest of its data is safely saved. True = yes, delete it. Asked once per import; nothing is deleted without a Yes."""
    try:
        if path is not None and deletable_root(path) is None:   # the app only deletes files inside its own folder or the Phone Link folder
            messagebox.showwarning(
                "This Visible file contains period data",
                f"The Visible file you just imported contains period or cycle entries ({n} rows).\n\n"
                "Cycle tracking is turned off, so PotsZilla did not read or save any of them. Only the rest of the file's data was saved, inside the app's "
                "garmin_cache folder (garmin_cache/visible_history.csv).\n\n"
                "Period and pregnancy-related records can be used against people in places where those things are criminalized. This file is outside the "
                f"PotsZilla folder and the Phone Link folder (it is in {Path(path).parent}), so the app will not delete it. It, any synced or backed-up copy (such as Downloads), and your "
                "Visible account still hold the period information. You can delete the file yourself, and the app will not keep a copy of it.", parent=parent)
            return False
        return bool(messagebox.askyesno(
            "This Visible file contains period data",
            f"The Visible file you just imported contains period or cycle entries ({n} rows).\n\n"
            "Cycle tracking is turned off, so PotsZilla did not read or save any of them. Only the rest of the file's data was saved, inside the app's "
            "garmin_cache folder (garmin_cache/visible_history.csv).\n\n"
            "Period and pregnancy-related records can be used against people in places where those things are criminalized. The file you imported, any "
            "synced or backed-up copy of it (such as Downloads), and your Visible account still hold the period information.\n\n"
            "Would you like to import the non-period data only and delete the original file after copying? The app first checks that every non-period "
            "entry is saved, then deletes the file permanently (not to the recycle bin). Choose No to leave the file where it is; the app will not keep a "
            "copy of it either way.", parent=parent, default="no"))
    except Exception as ex:
        log(f"Could not show the period-data question: {ex}")
        return False


def delete_original_after_copy(path):
    """Permanently deletes a Visible file that holds period rows, but only after confirming every one of its non-period rows is in the saved
    Visible history (garmin_cache/visible_history.csv). Returns a short plain-language result."""
    path = Path(path)
    root = deletable_root(path)
    if root is None:
        return "kept: the file is outside the PotsZilla app folder and the Phone Link folder, so the app does not delete it"
    try:
        orig = read_visible_rows(path)
        keep = orig[~is_period_row(orig)]
        saved = read_visible_cache()
        if saved is None:
            return "kept: the saved Visible history could not be read, so the original was not deleted"
        key = lambda d: set(zip(d["observation_date"].str.strip(), d["tracker_name"].str.strip(), d["tracker_category"].str.strip(), d["observation_value"].str.strip()))
        if not key(keep).issubset(key(saved)):
            return "kept: not every non-period entry was found in the saved history, so the original was not deleted"
        delete_forever(path, root)
        return f"deleted {path.name} after confirming {len(keep)} non-period entries are saved"
    except Exception as ex:
        return f"kept: could not delete the original ({ex})"


def load_visible_csv(path=None):
    """Visible data = what is saved from earlier imports + the new export (if you picked one). The merged history is saved back to
    garmin_cache/visible_history.csv, so skipping the file picker later still uses everything you have imported before."""
    new = read_visible_rows(path) if path else None
    global VISIBLE_PERIOD_ROWS
    VISIBLE_PERIOD_ROWS = 0
    if new is not None and not TRACK_PERIOD:
        _pr = is_period_row(new)
        VISIBLE_PERIOD_ROWS = int(_pr.sum())
        new = new[~_pr]                                     # cycle data is off: period rows in a new export are not saved
    old = read_visible_cache()
    parts = [x for x in (old, new) if x is not None and len(x)]
    if not parts:
        raise ValueError("There is no Visible data to read yet.")
    merged = pd.concat(parts, ignore_index=True)
    merged["observation_date"] = merged["observation_date"].str.strip()
    for c in ("tracker_name", "tracker_category"):
        merged[c] = merged[c].str.strip()
    merged = merged.drop_duplicates(["observation_date", "tracker_name", "tracker_category"], keep="last")   # a newer export wins
    if new is not None:
        try:
            CACHE_DIR.mkdir(exist_ok=True)
            merged.to_csv(VISIBLE_CACHE, index=False, encoding="utf-8")
        except OSError as e:
            log(f"Could not save the Visible history: {e}")
    if not TRACK_PERIOD:
        merged = merged[~is_period_row(merged)]            # and saved ones are ignored while it is off
    return parse_visible(merged)


def parse_visible(rows):
    """Reads Visible rows (long format: observation_date, tracker_name, tracker_category, observation_value).
    Nothing about the user's tracker list is hard-coded: the measurements, sleep, experience flags and notes are picked up by
    name, and EVERY other category (Pain, Brain, Gastrointestinal, a custom one...) is treated as a symptom tracker.
    Returns a dict with a per-day table, the symptom matrix, notes and a short description of what was found."""
    raw = rows.copy()
    raw["date"] = pd.to_datetime(raw["observation_date"].str.strip(), errors="coerce").dt.normalize()
    raw = raw.dropna(subset=["date"])
    raw["name"] = raw["tracker_name"].str.strip()
    raw["cat"] = raw["tracker_category"].str.strip()
    raw["catl"], raw["namel"] = raw["cat"].str.lower(), raw["name"].str.lower()
    raw["num"] = pd.to_numeric(raw["observation_value"].str.strip(), errors="coerce")

    notes = raw[(raw["catl"] == "note") & (raw["observation_value"].str.strip() != "")]
    notes = notes.groupby("date")["observation_value"].apply(lambda v: " / ".join(x.strip() for x in v))
    num = raw[(raw["catl"] != "note")].dropna(subset=["num"])

    def pick(cat, name):
        return num[(num["catl"] == cat) & (num["namel"] == name)].groupby("date")["num"].last()

    daily = pd.concat({"vis_hrv": pick("measurement", "hrv"), "vis_rhr": pick("measurement", "resting hr"),
                       "vis_stab": pick("measurement", "stability score"), "vis_sleep": pick("sleep", "sleep"),
                       "vis_crash": pick("experience", "crash"), "vis_period": pick("experience", "period"),
                       "vis_infection": pick("experience", "infection")}, axis=1).astype(float)
    phys = num[num["catl"] == "physical"].groupby("date")["num"].mean()
    daily["vis_active"] = phys.reindex(daily.index)
    pace_rows = num[num["namel"].str.contains("pace", na=False)]                       # Visible premium: pace points (name and category not documented, so matched by name)
    is_lim = pace_rows["namel"].str.contains("limit|max|target|budget|ceiling|goal|allowance", na=False)
    daily["vis_pace"] = pace_rows[~is_lim].groupby("date")["num"].last().reindex(daily.index)
    daily["vis_pace_limit"] = pace_rows[is_lim].groupby("date")["num"].last().reindex(daily.index)

    fc = num[num["catl"].str.startswith("funcap")]
    if len(fc):                                           # Funcap items are 0-6, higher = more able
        scale = max(6.0, float(fc["num"].max()))
        daily["vis_funcap"] = (fc.groupby("date")["num"].mean() / scale * 10).reindex(daily.index)
    else:
        daily["vis_funcap"] = np.nan

    sym = num[~num["catl"].isin(NON_SYMPTOM_CATS) & ~num["catl"].str.startswith("funcap") & ~num["namel"].str.contains("pace", na=False)]
    if not TRACK_PERIOD:                                  # cycle data is off: period-related symptom trackers (cramps and so on) are left out too
        sym = sym[~sym["namel"].str.contains(CYCLE_WORDS, na=False)]
    if len(sym):
        mat = sym.pivot_table(index="date", columns="name", values="num", aggfunc="last")
        sym_cat = sym.drop_duplicates("name").set_index("name")["cat"].to_dict()
        scale = max(3.0, float(mat.max().max()))          # Visible rates symptoms 0-3; adapts if a tracker uses more
        logged = mat.notna().sum(axis=1) >= min(3, mat.shape[1])
        burden = (mat.mean(axis=1) / scale * 10).where(logged)
    else:
        mat, sym_cat, scale, burden = pd.DataFrame(), {}, 3.0, pd.Series(dtype=float)
    daily["vis_burden"] = burden.reindex(daily.index) if len(burden) else np.nan
    daily = daily.reindex(daily.index.union(mat.index)).sort_index()
    daily["vis_burden"] = burden.reindex(daily.index) if len(burden) else np.nan
    flags = sorted({n for n in num[num["catl"] == "experience"]["name"] if n.lower() not in ("crash", "period", "infection")})
    info = (f"{raw['date'].nunique()} days from {raw['date'].min():%b %d, %Y} to {raw['date'].max():%b %d, %Y}; "
            f"{len(sym_cat)} symptom trackers in {len(set(sym_cat.values()))} categories"
            + (f"; extra experience flags: {', '.join(flags)}" if flags else "")
            + (f"; pace points on {int(daily['vis_pace'].notna().sum())} days" if daily["vis_pace"].notna().any() else ""))
    return {"daily": daily, "symptoms": mat, "sym_cat": sym_cat, "scale": scale, "notes": notes, "info": info}


def visible_full_tips(vis, idx):
    """Every Visible symptom logged for the day (value above 0) plus the full note, for the calendar hover."""
    mat = vis["symptoms"]
    out = []
    for d in idx:
        parts = []
        if len(mat) and d in mat.index:
            row = mat.loc[d].dropna()
            row = row[row > 0].sort_values(ascending=False)
            if len(row):
                parts.append("Visible symptoms: " + ", ".join(f"{n} {int(round(v))}" for n, v in row.items()))
        if d in vis["notes"].index and _note_ok(vis["notes"][d]):
            parts.append("Note: " + vis["notes"][d][:300])
        out.append(" | ".join(parts))
    return out


def _note_ok(text):
    """A Visible note that mentions periods or the cycle is left out while cycle data is off."""
    return TRACK_PERIOD or not re.search(CYCLE_WORDS, str(text), re.I)


def visible_tooltips(vis, idx):
    """Per-day hover text: the symptoms rated 2+ (scale-aware) and the Visible note, for any tracker list."""
    mat = vis["symptoms"]
    tips = []
    for d in idx:
        parts = []
        if len(mat) and d in mat.index:
            row = mat.loc[d].dropna()
            top = row[row >= max(2.0, vis["scale"] * 2 / 3)].sort_values(ascending=False).head(4)
            if len(top):
                parts.append("; ".join(f"{n} {int(v)}" for n, v in top.items()))
        if d in vis["notes"].index and _note_ok(vis["notes"][d]):
            parts.append("Note: " + vis["notes"][d][:110])
        tips.append(" | ".join(parts))
    return tips


# ----------------------------------------------------------------- baselines, stability, flares, naps
STRAIN_OTHERS = 0.35                      # share of each additional off-signal added to the strongest one
STRAIN_FLARE_FLOOR = {"active": 2.0, "watch": 1.0}   # no longer applied to strain; only marks days with flare signs for the strain note


def strain_from_signals(rhr_z, hrv_z, stress_z):
    """Returns (strain, why). Signals are signed so positive = worse than your usual. strain = the worst one + STRAIN_OTHERS x the other
    off ones, never below 0. why names the signals that are clearly off (0.75 or more)."""
    parts = pd.concat([rhr_z, -hrv_z, stress_z], axis=1)
    parts.columns = ["resting HR high", "HRV low", "stress high"]
    pos = parts.clip(lower=0).where(parts.notna())
    top = pos.max(axis=1)
    rest = pos.sum(axis=1, min_count=1) - top
    strain = (top + STRAIN_OTHERS * rest).where(parts.notna().any(axis=1))
    why = parts.apply(lambda r: ", ".join(k for k, v in r.sort_values(ascending=False).items() if pd.notna(v) and v >= 0.75), axis=1)
    return strain, why


def anchored_z(series, floor, good_high, log=False, robust=False, adapt=None):
    """Flare-resistant personal baseline. HRV is log-transformed (lnRMSSD is the usual scale in HRV research because raw RMSSD is
    skewed). The baseline is the previous BASELINE_LONG days (today excluded) at quantile ANCHOR_Q (or 1-ANCHOR_Q), not the median,
    so a run of bad days cannot drag your 'normal' down with it. Returns base/lo/hi in the series' own units plus the z-score."""
    s = np.log(series.where(series > 0)) if log else series
    prior = s.shift(1)
    roll = prior.rolling(BASELINE_LONG, min_periods=BASELINE_MIN)
    base = roll.quantile(ANCHOR_Q if good_high else 1 - ANCHOR_Q)
    sd = roll.apply(lambda a: 1.4826 * np.nanmedian(np.abs(a - np.nanmedian(a))), raw=True) if robust else roll.std()     # robust: one big day does not widen the band
    if adapt and not log:       # adaptive minimum spread: a share of your own typical level, never above the fixed floor and never below 3% of it
        fl = (adapt * roll.median().abs()).clip(lower=floor * 0.03, upper=floor).fillna(floor)
        sd = sd.clip(lower=fl)
    else:
        sd = sd.clip(lower=floor)
    conv = np.exp if log else (lambda x: x)
    return pd.DataFrame({"base": conv(base), "lo": conv(base - BAND_SD * sd), "hi": conv(base + BAND_SD * sd), "z": (s - base) / sd})


def adverse_score(hrv_z=None, rhr_z=None, stress_z=None, sleep_z=None):
    """Direction-aware strain on a Visible-like scale: positive = worse than your usual. Only worse-than-usual HRV, resting HR,
    stress and sleep push it up; better-than-usual readings pull it down a little (30%), so a good day is not penalized.
    Weights are renormalized over whatever is available that day."""
    comps = [(hrv_z, -1, 0.45), (rhr_z, 1, 0.35), (stress_z, 1, 0.10), (sleep_z, -1, 0.10)]
    num = den = None
    for z, sign, w in comps:
        if z is None:
            continue
        v = sign * z
        v = v.where(v > 0, 0.3 * v)
        num = v.fillna(0) * w if num is None else num + v.fillna(0) * w
        den = v.notna() * w if den is None else den + v.notna() * w
    if num is None:
        return None
    core = (hrv_z.notna() if hrv_z is not None else False) | (rhr_z.notna() if rhr_z is not None else False)
    return (num / den.replace(0, np.nan)).where(core)


DEFAULT_CUTS = (-0.25, 0.25, 1.0, 2.0)      # adverse-score edges for stability 5|4, 4|3, 3|2, 2|1 when there is no Visible history


def calibrate_cuts(adverse, vis_stab):
    """Matches the share of days at each stability level to YOUR Visible history, so the estimate lands on Visible's scale."""
    ok = adverse.notna() & vis_stab.notna()
    if ok.sum() < 14:
        return DEFAULT_CUTS, False
    shares = vis_stab[ok].round().value_counts(normalize=True)
    cum, run = [], 0.0
    for lvl in (5, 4, 3, 2):
        run += float(shares.get(lvl, 0))
        cum.append(min(max(run, 0.02), 0.98))
    cuts = [float(adverse.dropna().quantile(c)) for c in cum]       # the share of days at each level comes from the days you rated; the cut points come from every day with data, so a rarely-rated top level stays rare
    for i in range(1, 4):
        if cuts[i] <= cuts[i - 1]:
            cuts[i] = cuts[i - 1] + 1e-6
    return tuple(cuts), True


def to_stability(adverse, cuts):
    return pd.cut(adverse, [-np.inf, *cuts, np.inf], labels=[5, 4, 3, 2, 1]).astype(float)


def detect_daytime_naps(hr_by_date, rhr, wake_by_date, stress_tl, sleep_windows=()):
    """Daytime rest that looks like a nap: heart rate down at your resting level for NAP_MIN_MINUTES or more, between
    NAP_HOURS, after you were up for 45 minutes, with low stress when stress data exists. This is a guess from heart rate: quiet
    sitting can look the same, so treat it as 'possible nap'. Log naps in symptoms.csv (nap = 1) to overrule it."""
    out = {}
    r_med = rhr.rolling(14, min_periods=3).median()
    for d, pts in hr_by_date.items():
        k = pd.Timestamp(d)
        r = rhr.get(k, np.nan)
        r = r_med.get(k, np.nan) if pd.isna(r) else r
        if pd.isna(r) or not pts:
            continue
        day0 = k.to_pydatetime()
        lo, hi = day0 + timedelta(hours=NAP_HOURS[0]), day0 + timedelta(hours=NAP_HOURS[1])
        if wake_by_date.get(d):
            lo = max(lo, wake_by_date[d] + timedelta(minutes=45))
        s = pd.Series({dt.datetime.fromtimestamp(t / 1000): v for t, v in pts}, dtype=float).sort_index()
        s = s[(s.index >= lo) & (s.index <= hi)]
        for a, b in sleep_windows:                          # time Garmin already recorded as sleep is not a nap
            s = s[(s.index < a - timedelta(minutes=15)) | (s.index > b + timedelta(minutes=45))]
        if len(s) < 12:
            continue
        low = (s.rolling(3, center=True, min_periods=2).median() <= r + NAP_HR_OFFSET).values
        idx = s.index
        runs, i = [], 0
        while i < len(s):
            if low[i]:
                j = i
                while j + 1 < len(s) and (low[j + 1] or (j + 2 < len(s) and low[j + 2])) and (idx[j + 1] - idx[j]).total_seconds() <= 420:
                    j += 1
                runs.append([idx[i], idx[j]])
                i = j + 1
            else:
                i += 1
        merged = []
        for a, b in runs:
            if merged and (a - merged[-1][1]).total_seconds() <= 600:
                merged[-1][1] = b
            else:
                merged.append([a, b])
        st = stress_tl.get(d) or []
        naps = []
        for a, b in merged:
            mins = (b - a).total_seconds() / 60 + 2
            if not NAP_MIN_MINUTES <= mins <= NAP_MAX_MINUTES:
                continue
            sv = [v for t, v in st if a <= dt.datetime.fromtimestamp(t / 1000) <= b]
            if len(sv) >= 3 and np.mean(sv) > 35:        # not calm enough to be asleep
                continue
            naps.append((a, mins))
        if naps:
            out[d] = {"min": float(sum(m for _, m in naps)), "n": len(naps), "first": fmt12(naps[0][0])}
    return out


def detect_flares(f):
    """Flags days that look like a flare from several signals (each is a plain yes/no, so you can see why):
      body   - stability <= FLARE_STABILITY, HRV z <= FLARE_HRV_Z, or resting-HR z >= FLARE_RHR_Z (counts once; a second point
               if two of the three agree)
      nap    - a daytime nap (detected or logged)
      symptoms - symptom burden >= FLARE_SYMPTOM_Z SD above your usual
      you    - you said you are in a flare (flare = 1 in symptoms.csv, or the startup check-in); worth 3 points on its own
    2+ points (or a stability of FLARE_SOLO_STABILITY) = a flare day. Active = flare days on 2 of the last FLARE_WINDOW days (or 3+ points
    today); "Flare signs" = one flare day recently.
    "Clear" is only said when there is real evidence to say it: Visible HRV or stability, real HRV from the watch, logged symptoms, or an answer from you within the last FLARE_WINDOW days. Resting heart rate alone cannot see a flare, so without any of those the
    status is "unknown" (shown as "Not enough data") rather than a false all-clear.
    This is pattern tracking for pacing and for your doctors, not a diagnosis."""
    b_stab = (f["stability"] <= FLARE_STABILITY).fillna(False)
    b_hrv = (f["hrv_z"] <= FLARE_HRV_Z).fillna(False)
    b_rhr = (f["rhr_z"] >= FLARE_RHR_Z).fillna(False)
    body = b_stab.astype(int) + b_hrv.astype(int) + b_rhr.astype(int)
    nap = ((f["nap_min"] >= NAP_MIN_MINUTES) | (f["nap_logged"] == 1)).fillna(False)
    symp = (f["symptom_z"] >= FLARE_SYMPTOM_Z).fillna(False)
    you = (f["flare_manual"] == 1).fillna(False)
    dz = f["hrv_drop"] if "hrv_drop" in f else pd.Series(np.nan, index=f.index)
    drop = (dz >= HRV_DROP_SUDDEN).fillna(False)
    drop_pts = (dz >= HRV_DROP_SUDDEN).fillna(False).astype(int) + (dz >= HRV_DROP_MAJOR).fillna(False).astype(int)   # sudden 1 point, major 2 (a flare day on its own)
    # A sudden drop keeps counting (1 point a day) until HRV is back within half a standard deviation of your usual, for at most FLARE_DROP_DAYS days:
    # the body does not bounce back overnight, and a reading that is still well under your baseline is the drop not having recovered yet.
    hz = f["hrv_z"] if "hrv_z" in f else pd.Series(np.nan, index=f.index)
    carry, live, since = [], False, 0
    for i in range(len(f)):
        if drop_pts.iloc[i] >= 1:
            live, since = True, 0
            carry.append(0)
            continue
        since += 1
        if live and (since > FLARE_DROP_DAYS or (not pd.isna(hz.iloc[i]) and hz.iloc[i] >= -0.5)):
            live = False
        carry.append(1 if (live and not pd.isna(hz.iloc[i])) else 0)          # no reading that day: nothing to count, but the drop stays open
    drop_carry = pd.Series(carry, index=f.index)
    drop_pts = np.maximum(drop_pts, drop_carry)
    score = ((body >= 1).astype(int) + (body >= 2).astype(int) + nap.astype(int) + symp.astype(int) + 3 * you.astype(int)
             + drop_pts)
    has = f[["stability", "hrv_z", "rhr_z", "nap_min", "symptom_z", "flare_manual"]].notna().any(axis=1)
    score = score.where(has)
    day = ((score >= FLARE_DAY_POINTS) | (f["stability"] <= FLARE_SOLO_STABILITY)).fillna(False)
    recent = day.astype(int).rolling(FLARE_WINDOW, min_periods=1).sum()
    status = pd.Series("clear", index=f.index)
    status[recent >= 1] = "watch"
    status[(recent >= 2) | (score >= 3)] = "active"
    # evidence that makes a "Clear" trustworthy
    real_hrv = f["hrv"].notna() if f.attrs.get("hrv_src") == "garmin" else pd.Series(False, index=f.index)
    evidence = (f["vis_hrv"].notna() | f["vis_stab"].notna() | real_hrv | f["symptoms"].notna() | f["flare_manual"].notna())
    recent_evidence = evidence.astype(int).rolling(FLARE_WINDOW, min_periods=1).sum() >= 1
    status[(~recent_evidence) & (status != "active")] = "unknown"
    # Flare days were seen recently but there is no real HRV, Visible or logged answer to back them: still say so, but as limited data.
    f["flare_limited"] = ((status == "unknown") & (recent >= 1)).fillna(False)
    why = []
    for i in range(len(f)):
        r = []
        if you.iloc[i]: r.append("you reported a flare")
        if b_stab.iloc[i]: r.append("low stability")
        if drop.iloc[i]: r.append("sudden HRV drop")
        elif drop_carry.iloc[i]: r.append("HRV still down after a drop")
        if b_hrv.iloc[i]: r.append("low HRV")
        if b_rhr.iloc[i]: r.append("high resting HR")
        if nap.iloc[i]: r.append("daytime nap")
        if symp.iloc[i]: r.append("symptoms up")
        why.append(", ".join(r))
    return score, day, status, why


VIS_COLS = ["vis_hrv", "vis_rhr", "vis_stab", "vis_sleep", "vis_crash", "vis_period", "vis_infection", "vis_active", "vis_funcap", "vis_burden", "vis_pace", "vis_pace_limit"]


def load_symptom_text(idx):
    """discharge and period_symptoms (free text) from symptoms.csv, aligned to idx."""
    out = pd.DataFrame("", index=idx, columns=["discharge", "period_symptoms"])
    try:
        if SYMPTOMS_CSV.exists():
            d = pd.read_csv(SYMPTOMS_CSV, dtype=str, keep_default_na=False)
            d["date"] = pd.to_datetime(d["date"], errors="coerce")
            d = d.dropna(subset=["date"]).drop_duplicates("date", keep="last").set_index("date")
            for c in out.columns:
                if c in d:
                    out[c] = d[c].reindex(idx).fillna("").astype(str).str.strip()
    except Exception as e:
        log(f"Could not read the discharge/symptom columns of symptoms.csv: {e}")
    return out


def _walk(o, path=""):
    yield path, o
    if isinstance(o, dict):
        for k, v in o.items():
            yield from _walk(v, path + "." + str(k).lower())
    elif isinstance(o, list):
        for v in o:
            yield from _walk(v, path + "[]")


def _names(v):
    """Strings out of a Garmin value that may be a string, a number, a dict or a list of those."""
    out = []
    if isinstance(v, str):
        out.append(v)
    elif isinstance(v, dict):
        for k in ("name", "displayName", "type", "symptomType", "title", "value", "key"):
            if isinstance(v.get(k), str):
                out.append(v[k]); break
    elif isinstance(v, list):
        for x in v:
            out += _names(x)
    return out


def parse_menstrual(M, idx):
    """Best-effort read of whatever Garmin's cycle-tracking pages returned (stored raw in menstrual.json). The exact layout is not documented, so this
    looks for periods, flow, symptoms, mood and discharge by name instead of by position. Returns a frame on idx and a short summary line."""
    cols = ["g_period", "g_flow", "g_symptoms", "g_mood", "g_discharge"]
    out = pd.DataFrame({"g_period": np.nan, "g_flow": "", "g_symptoms": "", "g_mood": "", "g_discharge": ""}, index=idx)
    if not isinstance(M, dict) or not (M.get("days") or M.get("calendar")):
        return out, ""
    today = idx[-1]
    for d, raw in (M.get("days") or {}).items():
        try:
            k = pd.Timestamp(d)
        except Exception:
            continue
        if k not in out.index or not raw:
            continue
        syms, mood, disc, flow, per, predicted = [], [], [], [], False, False
        ds = raw.get("daySummary") if isinstance(raw, dict) else None
        if isinstance(ds, dict):
            sd = ds.get("startDate")
            if isinstance(sd, str) and re.match(r"\d{4}-\d{2}-\d{2}", sd) and not ds.get("predictedCycle"):
                kk = pd.Timestamp(sd[:10])
                if kk in out.index and kk <= today:
                    out.loc[kk, "g_period"] = 1.0                    # the day Garmin counts as day 1 of the cycle
            if d == max(M["days"]):
                out.attrs["summary"] = {key: ds.get(key) for key in ("startDate", "dayInCycle", "periodLength", "predictedCycleLength", "cycleType")}
        for path, v in _walk(raw):
            leaf = path.rsplit(".", 1)[-1].rstrip("[]")
            if "predict" in leaf and v is True:
                predicted = True
            if "symptom" in path and isinstance(v, (str, list, dict)) and not isinstance(v, bool):
                syms += _names(v) if not isinstance(v, dict) or len(v) < 6 else []
            elif "mood" in path and isinstance(v, (str, list)):
                mood += _names(v)
            elif ("discharge" in path or "mucus" in path) and isinstance(v, (str, list)):
                disc += _names(v)
            elif ("flow" in leaf or "bleed" in leaf) and isinstance(v, (str, int, float)) and not isinstance(v, bool):
                if str(v).strip().lower() not in ("", "0", "none", "no_flow", "null"):
                    flow.append(str(v)); per = True
            elif leaf in ("isperiod", "periodday", "onperiod", "isperiodday") and v is True:
                per = True
            elif leaf in ("currentphase", "phase", "phasetype") and isinstance(v, str) and ("menstr" in v.lower() or v.lower() in ("period", "bleeding")):
                per = per or not predicted
        clean = lambda xs: ", ".join(dict.fromkeys(x.strip().replace("_", " ").lower() for x in xs if x and x.strip()))
        if per and not predicted:
            out.loc[k, "g_period"] = 1.0
        out.loc[k, "g_flow"], out.loc[k, "g_symptoms"], out.loc[k, "g_mood"], out.loc[k, "g_discharge"] = clean(flow), clean(syms), clean(mood), clean(disc)
    for path, v in _walk(M.get("calendar") or {}):
        if isinstance(v, dict) and not any("predict" in str(k).lower() and val is True for k, val in v.items()):
            st = next((val for k, val in v.items() if "start" in str(k).lower() and isinstance(val, str) and re.match(r"\d{4}-\d{2}-\d{2}", val)), None)
            ln = next((val for k, val in v.items() if "period" in str(k).lower() and "length" in str(k).lower() and isinstance(val, (int, float))), None)
            if st and ln and 0 < ln <= 14:
                for k in pd.date_range(pd.Timestamp(st[:10]), periods=int(ln)):
                    if k in out.index and k <= today:
                        out.loc[k, "g_period"] = 1.0
    n_p = int((out["g_period"] == 1).sum())
    n_s, n_m, n_d = int((out["g_symptoms"] != "").sum()), int((out["g_mood"] != "").sum()), int((out["g_discharge"] != "").sum())
    return out, f"Garmin cycle tracking: {n_p} period days, {n_s} days with symptoms, {n_m} with mood, {n_d} with discharge."


def fetch_menstrual(g, M, start, end, progress):
    """Pulls Garmin's cycle-tracking calendar and daily pages into menstrual.json (raw), so nothing has to be fetched twice."""
    days = M.setdefault("days", {})
    today = date.today().isoformat()
    if M.get("_none") and (date.today() - date.fromisoformat(M["_none"])).days < 7 and not days:
        return
    cal_fn, day_fn = getattr(g, "get_menstrual_calendar_data", None), getattr(g, "get_menstrual_data_for_date", None)
    got = False
    if cal_fn:
        progress.update("Fetching Garmin cycle tracking...", 86)
        chunks, a0 = [], start
        while a0 <= end:                                        # Garmin allows at most 92 days per call, so ask in 90-day pieces
            a1 = min(a0 + timedelta(days=89), end)
            c = _call(cal_fn, a0.isoformat(), a1.isoformat())
            if c:
                chunks.append(c)
            a0 = a1 + timedelta(days=1)
        if chunks:
            M["calendar"], got = {"chunks": chunks}, True
    if day_fn:
        want = [(start + timedelta(days=i)).isoformat() for i in range(DAYS + 1)]
        todo = [d for d in want if d not in days or d >= (end - timedelta(days=2)).isoformat()]
        misses = 0
        for n, d in enumerate(reversed(todo)):                 # newest first
            progress.update("Fetching Garmin cycle tracking...", 86 + 3 * n / max(1, len(todo)), d)
            r = _call(day_fn, d)
            if r is None:
                misses += 1
                if misses >= 3 and not got and not days:
                    break                                       # probably no cycle tracking on this account
                continue
            days[d] = r
            got = True
    if not got and not days:
        M["_none"] = today
        log("Garmin returned no cycle-tracking data for this account, so only Visible and your own entries are used for periods.")
    else:
        M.pop("_none", None)



def infer_cycle(idx, logged, disc=None, today=None):
    """Turns sparse period logs into whole periods, cycle lengths and a cycle phase for every day.
    idx may reach back further than the dashboard window so older cycles count. logged: 1 = period/spotting day recorded (by you, Garmin or Visible),
    0 = you said no, NaN = not logged. disc: optional text per day (cervical mucus). A run of logged days is one period (gaps of up to 8 days join),
    carried forward for the usual length, or through today while you keep logging it; a later 'no' ends it.
    Completed cycles use their own length (ovulation is about 14 days before the next period starts); the current cycle uses your typical length.
    Phases are estimates from the calendar, not measured ovulation."""
    nan = lambda: pd.Series(np.nan, index=idx)
    out = {"period": nan(), "period_est": pd.Series(False, index=idx), "cycle_day": nan(), "phase": pd.Series(None, index=idx, dtype=object),
           "cycle_id": nan(), "premens": pd.Series(False, index=idx)}
    info = {"episodes": [], "cycle_len": CYCLE_LENGTH_DEFAULT, "cycle_len_src": "default", "period_len": PERIOD_LENGTH_DEFAULT,
            "next_start": None, "next_range": None, "starts": [], "gaps": [], "ov_day": None, "ov_src": "calendar", "stats": None}
    ones = list(logged.index[logged == 1])
    if not ones:
        return out, info
    today = today if today is not None else idx[-1]
    eps, cur = [], [ones[0]]
    for d in ones[1:]:
        if (d - cur[-1]).days <= 8:
            cur.append(d)
        else:
            eps.append(cur)
            cur = [d]
    eps.append(cur)
    lens = [(e[-1] - e[0]).days + 1 for e in eps if (len(e) >= 4 or (len(e) >= 2 and logged.get(e[-1] + pd.Timedelta(days=1), np.nan) == 0)) and (today - e[-1]).days > 2 and (e[-1] - e[0]).days <= 13]
    plen = int(np.clip(round(float(np.median(lens))), 2, 14)) if lens else PERIOD_LENGTH_DEFAULT
    info["period_len"] = plen
    per = pd.Series(0.0, index=idx)
    est = pd.Series(False, index=idx)
    starts = []
    for e in eps:
        start, last = e[0], e[-1]
        end = max(last, start + pd.Timedelta(days=plen - 1))
        if (today - last).days <= 1:
            end = max(end, min(today, start + pd.Timedelta(days=13)))
        end = min(end, today)
        d = start
        while d <= end:
            if d > last and logged.get(d, np.nan) == 0:
                end = d - pd.Timedelta(days=1)
                break
            d += pd.Timedelta(days=1)
        for d in pd.date_range(start, end):
            if d in per.index:
                per[d] = 1.0
                if logged.get(d, np.nan) != 1:
                    est[d] = True
        starts.append(start)
        info["episodes"].append({"start": start, "end": end, "logged_days": len(e), "length": (end - start).days + 1})
    out["period"], out["period_est"] = per, est
    gaps = [(a, b, (b - a).days) for a, b in zip(starts, starts[1:]) if 18 <= (b - a).days <= 60]   # longer gaps are probably unlogged periods
    info["gaps"] = gaps
    recent = [g[2] for g in gaps][-6:]
    if recent:
        L = int(round(float(np.median(recent))))
        info["cycle_len"], info["cycle_len_src"] = L, "your logs"
        allg = [g[2] for g in gaps]
        info["stats"] = {"n": len(allg), "mean": float(np.mean(allg)), "median": float(np.median(allg)), "min": min(allg), "max": max(allg),
                         "sd": float(np.std(allg)) if len(allg) > 1 else 0.0, "recent_min": min(recent), "recent_max": max(recent)}
    L = info["cycle_len"]
    last_start = starts[-1]
    lo, hi = (min(recent), max(recent)) if len(recent) >= 2 else (L, L)
    lo, hi = min(lo, L - 2), max(hi, L + 2)
    info["next_start"] = last_start + pd.Timedelta(days=L)
    info["next_range"] = (last_start + pd.Timedelta(days=lo), last_start + pd.Timedelta(days=hi))
    # per-cycle length and ovulation day
    cyc_len, ov_by = {}, {}
    nxt = {a: b for a, b in zip(starts, starts[1:])}
    for a in starts:
        done = a in nxt and 18 <= (nxt[a] - a).days <= 60
        Lc = (nxt[a] - a).days if done else L
        cyc_len[a] = (Lc, done)
        ov = max(Lc - LUTEAL_DAYS, plen + 3)
        src = "calendar"
        if disc is not None:                                       # cervical mucus: the last wet, stretchy day is close to ovulation
            seg = disc[(disc.index >= a) & (disc.index < a + pd.Timedelta(days=Lc))].fillna("").str.lower()
            peak = seg[seg.str.contains("egg|stretch|clear", regex=True)]
            if peak.empty:
                peak = seg[seg.str.contains("water", regex=True)]
            if len(peak):
                ov, src = int((peak.index[-1] - a).days) + 1, "discharge"
        ov_by[a] = (ov, src)
    info["ov_day"], info["ov_src"] = ov_by[last_start]
    st = pd.Series(idx.where(idx.isin(starts)), index=idx).ffill()
    cd = (idx.to_series() - st).dt.days + 1
    cd[st.isna()] = np.nan
    cd[cd > 60] = np.nan
    cid = st.where(cd.notna()).map(lambda v: v.toordinal() if pd.notna(v) else np.nan)
    phase, prem = [], []
    for d, c, s0 in zip(idx, cd, st):
        if pd.isna(c):
            phase.append(None); prem.append(False); continue
        Lc, done = cyc_len[s0]
        ov = ov_by[s0][0]
        ph = "Menstrual" if (per.get(d, 0) == 1 or c <= plen) else "Follicular" if c <= ov - 2 else "Ovulation window" if c <= ov + 1 else "Luteal"
        phase.append(ph)
        prem.append(bool(done and c > Lc - 5))
    out["cycle_day"], out["cycle_id"] = cd, cid
    out["phase"] = pd.Series(phase, index=idx, dtype=object)
    out["premens"] = pd.Series(prem, index=idx)
    info["starts"] = starts
    return out, info


def build_frame(raw, start, end, visible=None):
    idx = pd.date_range(start, end, freq="D", name="date")
    f = pd.DataFrame(index=idx)
    f["rhr"] = _series(raw["stats"], "rhr", idx)
    f["stress"] = _series(raw["stats"], "stress", idx)
    f["resp"] = _series(raw["stats"], "resp", idx)
    f["steps"] = _series(raw["stats"], "steps", idx)
    f["imin"] = _series(raw["stats"], "imin", idx)
    f["hrv"] = _series(raw["hrv"], "hrv", idx)
    f.attrs["hrv_src"] = "garmin"
    visible = merge_manual_visible(visible)             # HRV and stability typed into the check-in fill the days Visible does not cover; Visible always wins
    vd = visible["daily"] if visible else None
    for c in VIS_COLS:                                   # Visible columns (all NaN when no file was imported)
        f[c] = vd[c].reindex(idx) if visible else np.nan
    wide = pd.date_range(min(idx[0], vd.index.min()), idx[-1], freq="D") if visible and len(vd) else idx
    use_visible_hrv = f["vis_hrv"].notna().sum() >= VISIBLE_MIN_HRV_DAYS
    if not any(v for v in raw["sleep"].values()):
        log("No Garmin sleep stages were found, so sleep is estimated from heart rate and shown without stages.")

    rows = {}
    for d, s in raw["sleep"].items():
        if not s:
            continue
        on = dt.datetime.fromtimestamp(s["onset_ms"] / 1000, tz=dt.timezone.utc).replace(tzinfo=None)
        off = dt.datetime.fromtimestamp(s["offset_ms"] / 1000, tz=dt.timezone.utc).replace(tzinfo=None)
        h = lambda k: (s.get(k) or 0) / 3600.0
        rows[d] = {"onset": on, "offset": off, "sleep_h": h("asleep_s"), "deep_h": h("deep_s"),
                   "light_h": h("light_s"), "rem_h": h("rem_s"), "awake_h": h("awake_s"),
                   "score": s.get("score"), "src": "garmin"}
    hr_pts = raw["hr"]
    for d, rec in detect_sleep_fallback(hr_pts, f["rhr"], set(rows)).items():
        rows[d] = rec
    global ADDON, PLUGINS
    PLUGINS = load_plugins()
    ADDON = next((m for m in PLUGINS if hasattr(m, "restless_stretches")), None)
    overrides = load_sleep_overrides()
    f.attrs["sleep_fix"] = {}
    _fixer = next((m for m in PLUGINS if hasattr(m, "sleep_corrections")), None)        # an add-on may move the END of a night Garmin got wrong; your own entries in symptoms.csv always win
    if _fixer:
        try:
            for d_, fx_ in (_fixer.sleep_corrections(rows, hr_pts, f["rhr"]) or {}).items():
                r_ = rows.get(d_)
                if d_ in overrides or not r_ or r_.get("src") != "garmin":
                    continue
                on_, off_ = fx_.get("onset") or r_["onset"], fx_.get("offset") or r_["offset"]
                if not (r_["onset"] <= on_ < off_ <= r_["offset"]) or (on_ == r_["onset"] and off_ == r_["offset"]):
                    continue
                span_ = (off_ - on_).total_seconds() / 3600.0
                h_ = min(r_.get("sleep_h") or span_, span_)
                rows[d_] = {"onset": on_, "offset": off_, "sleep_h": h_, "awake_h": max(0.0, span_ - h_), "score": None, "src": "manual"}
                f.attrs["sleep_fix"][pd.Timestamp(d_)] = {"was": r_["offset"], "now": off_, "bed_was": r_["onset"], "bed_now": on_,
                                                          "reason": str(fx_.get("reason", "")), "source": str(fx_.get("source", "auto"))}
            if f.attrs["sleep_fix"]:
                log(f"{len(f.attrs['sleep_fix'])} night(s) had their sleep times adjusted by an add-on (see the Sleep tab).")
        except Exception as e:
            log(f"An add-on failed and was skipped: {type(e).__name__}: {e}")
            f.attrs["sleep_fix"] = {}
    if overrides:
        rows = apply_sleep_overrides(rows, overrides)
        n_fixed = sum(1 for d in overrides if rows.get(d, {}).get("src") == "manual" and pd.Timestamp(d) in idx)
        if n_fixed:
            log(f"{n_fixed} night(s) use sleep times you corrected in symptoms.csv instead of Garmin's.")
    f["sleep_h"] = f["deep_h"] = f["rem_h"] = f["light_h"] = f["awake_h"] = f["sleep_score"] = np.nan
    f["bed_h"] = f["wake_h"] = np.nan
    f["bed"] = f["wake"] = f["sleep_src"] = ""
    for d, r in rows.items():
        k = pd.Timestamp(d)
        if k not in f.index:
            continue
        for col, key in (("sleep_h", "sleep_h"), ("deep_h", "deep_h"), ("rem_h", "rem_h"), ("light_h", "light_h"),
                         ("awake_h", "awake_h"), ("sleep_score", "score")):
            if r.get(key) is not None:
                f.loc[k, col] = r[key]
        f.loc[k, "bed"], f.loc[k, "wake"], f.loc[k, "sleep_src"] = hhmm(r["onset"]), hhmm(r["offset"]), r["src"]
        if isinstance(r.get("onset"), (dt.datetime, pd.Timestamp)) and isinstance(r.get("offset"), (dt.datetime, pd.Timestamp)):
            f.loc[k, "bed_h"] = (r["onset"].hour + r["onset"].minute / 60.0 - SLEEP_DAY_START) % 24      # hours after 6 PM, so a 1 AM bedtime is 7, not 1
            f.loc[k, "wake_h"] = r["offset"].hour + r["offset"].minute / 60.0
    f["awake_watch_h"], f["restless_h"] = f["awake_h"], 0.0         # the watch's own awake time, kept as it was; the add-on (when present) adds restless stretches on top
    f.attrs["usual_move"] = None
    if ADDON:
        try:
            _um = ADDON.usual_movement(raw.get("sleep"))
            f.attrs["usual_move"] = _um
            _record = []
            for d, r in rows.items():
                k = pd.Timestamp(d)
                sl_ = raw.get("sleep", {}).get(d) or {}
                _adj = f.attrs.get("sleep_fix", {}).get(k)         # a night whose end was moved earlier: restless stretches count only up to the new wake time
                if k in f.index and (r.get("src") == "garmin" or _adj) and not pd.isna(f.loc[k, "awake_h"]):
                    _lv = sl_.get("levels")
                    if _adj and _lv:
                        _lv = clip_night(_lv, None, _adj["bed_now"], _adj["now"])[0]
                    found = ADDON.restless_stretches(sl_.get("movement"), _lv, _um)
                    _record += [{"night_ending": d, "start": a_.strftime("%H:%M"), "end": b_.strftime("%H:%M"), "minutes_not_marked_by_watch": m_,
                                 "watch_awake_min": round((r.get("awake_h") or 0) * 60)} for a_, b_, m_ in found]
                    mins_ = sum(m_ for _, _, m_ in found)
                    if mins_:
                        f.loc[k, "restless_h"] = mins_ / 60.0
                        f.loc[k, "awake_h"] = f.loc[k, "awake_h"] + mins_ / 60.0
            ADDON.save_record(HERE / "restless_nights.csv", _record)
        except Exception as e:
            log(f"An add-on failed and was skipped: {type(e).__name__}: {e}")
            ADDON = None
            f["restless_h"], f["awake_h"] = 0.0, f["awake_watch_h"]
    mark_sleep_disruption(f)
    for _c in ("man_deep_h", "man_light_h", "man_rem_h", "man_awake_h"):          # for nights you marked yourself: the watch's own stages that fall inside the hours you marked
        f[_c] = np.nan
    for d, r in rows.items():
        k = pd.Timestamp(d)
        if k not in f.index or r.get("src") != "manual" or not r.get("onset") or not r.get("offset"):
            continue
        lv_ = (raw.get("sleep", {}).get(d) or {}).get("levels") or []
        tot_ = {"deep": 0.0, "light": 0.0, "rem": 0.0, "awake": 0.0}
        for a_, b_, st_ in lv_:
            try:
                a2, b2 = max(dt.datetime.fromisoformat(a_), r["onset"]), min(dt.datetime.fromisoformat(b_), r["offset"])
            except (ValueError, TypeError):
                continue
            if st_ in tot_ and b2 > a2:
                tot_[st_] += (b2 - a2).total_seconds() / 3600.0
        if tot_["deep"] + tot_["light"] + tot_["rem"] > 0.25:
            f.loc[k, ["man_deep_h", "man_light_h", "man_rem_h", "man_awake_h"]] = [tot_["deep"], tot_["light"], tot_["rem"], tot_["awake"]]
    if f["sleep_src"].isin(["est", "manual"]).any():     # stages unknown for estimated or corrected nights
        f.loc[f["sleep_src"].isin(["est", "manual"]), ["deep_h", "rem_h", "light_h"]] = np.nan
    # Nights you marked yourself: use the watch's own stages from inside the hours you marked (scaled down if the watch heard more sleep than you marked),
    # so the stage bars and the sleep score treat them like any other night. Nights with no usable watch stages stay without stages.
    _mn = (f["sleep_src"] == "manual") & f["man_deep_h"].notna()
    for k in f.index[_mn]:
        ssum = float(f.loc[k, ["man_deep_h", "man_light_h", "man_rem_h"]].sum())
        sc_ = min(1.0, f.loc[k, "sleep_h"] / ssum) if ssum > 0 and not pd.isna(f.loc[k, "sleep_h"]) else 1.0
        f.loc[k, "deep_h"], f.loc[k, "light_h"], f.loc[k, "rem_h"] = (f.loc[k, "man_deep_h"] * sc_, f.loc[k, "man_light_h"] * sc_, f.loc[k, "man_rem_h"] * sc_)
        f.loc[k, "awake_h"] = f.loc[k, "awake_watch_h"] = f.loc[k, "man_awake_h"]
        if k in f.attrs.get("sleep_fix", {}):                       # an adjusted night keeps the add-on's restless minutes on top of the watch's own awake time
            f.loc[k, "awake_h"] = f.loc[k, "man_awake_h"] + f.loc[k, "restless_h"]
    f.attrs["has_rem"] = bool((f["rem_h"].fillna(0) > 0).any())     # some watches (e.g. Forerunner 735XT) never report REM
    f["night_stress"] = f["night_move"] = np.nan                    # inputs to the dashboard's own sleep score
    for d, r in rows.items():
        k = pd.Timestamp(d)
        if k not in f.index or not r.get("onset") or not r.get("offset"):
            continue
        on, off = r["onset"], r["offset"]
        days = [(k - pd.Timedelta(days=1)).strftime("%Y-%m-%d"), d]
        st = [v for day in days for t, v in raw.get("stresstl", {}).get(day, []) if on <= dt.datetime.fromtimestamp(t / 1000) <= off]
        if len(st) >= 10:
            f.loc[k, "night_stress"] = float(np.mean(st))
        mv = [lv for _, lv in ((raw.get("sleep", {}).get(d) or {}).get("movement") or [])]
        if len(mv) >= 30:
            f.loc[k, "night_move"] = float(np.mean(mv))

    if f["hrv"].notna().sum() < 14:       # no usable HRV from the watch: build the best estimate from what we have
        windows = {d: (r["onset"], r["offset"]) for d, r in rows.items() if r.get("onset") and r.get("offset")}
        est, cdf = estimate_hrv(raw, windows, idx)
        f["hrv_c_stress"], f["hrv_c_steady"], f["hrv_c_low_hr"] = cdf["stress"], cdf["steady"], cdf["low_hr"]
        if est.notna().any():
            f["hrv"], f.attrs["hrv_src"] = est, "estimate"
            if not use_visible_hrv:
                log("Your watch did not provide overnight HRV, so the HRV panel shows an estimate (relative index, 50 = your typical night) "
                    "built from overnight stress, how steady your sleeping heart rate is, and how low it sits. It is not RMSSD in milliseconds.")
        elif not use_visible_hrv:
            log("No overnight HRV from Garmin and not enough overnight stress or heart-rate data to estimate it yet.")
    f["hrv_alt"], alt_src = f["hrv"], f.attrs["hrv_src"]      # the watch-based series (Garmin HRV or the estimate)
    f["hrv_filled"] = False
    if use_visible_hrv:
        f["hrv"], f.attrs["hrv_src"] = f["vis_hrv"], "visible"
        fill, r_ = fill_hrv_from_watch(f["vis_hrv"], f["hrv_alt"], log_alt=(alt_src == "garmin"))
        if fill is not None:
            gap = f["vis_hrv"].isna() & fill.notna()
            f["hrv"] = f["vis_hrv"].where(~gap, fill)
            f["hrv_filled"] = gap
            log(f"HRV is Visible's morning reading in ms ({int(f['vis_hrv'].notna().sum())} days in this window). On {int(gap.sum())} days with no Visible reading, "
                f"your overnight watch data was used to estimate it (scaled to your Visible readings; the two agreed with correlation {r_:.2f} on days you have both). "
                "Estimated days are drawn as hollow markers.")
        else:
            log(f"HRV is Visible's morning reading in ms ({int(f['vis_hrv'].notna().sum())} days in this window). Days without a Visible reading are left blank because "
                "the overnight watch data did not track your Visible readings closely enough to estimate from (needs at least 6 days with both and a clear match).")
    elif visible:
        log("The Visible file has fewer than %d HRV readings in this window, so Visible HRV was not used." % VISIBLE_MIN_HRV_DAYS)
    pace_windows = [(r["onset"], r["offset"], d) for d, r in rows.items() if r.get("onset") and r.get("offset")]
    pace = compute_pace(hr_pts, f["rhr"], pace_windows)
    pdf = pd.DataFrame.from_dict(pace, orient="index") if pace else pd.DataFrame(columns=["act", "over", "min_act", "min_over", "awake_min", "last", "avg_hr"])
    f.attrs["pace_hourly"] = _Shared({pd.Timestamp(k): v["hourly"] for k, v in pace.items()}) if pace else _Shared()
    _wake = {}
    for d_, r_ in rows.items():
        if not r_.get("offset"):
            continue
        nxt = rows.get((pd.Timestamp(d_) + pd.Timedelta(days=1)).strftime("%Y-%m-%d"))
        info = {"wake": r_["offset"], "bed": None, "sleep_h": None, "awake_per_hour": None}
        if nxt and nxt.get("onset") and nxt.get("offset"):
            info["bed"] = nxt["onset"]
            info["sleep_h"] = (nxt["offset"] - nxt["onset"]).total_seconds() / 3600.0
            lv_ = (raw["sleep"].get((pd.Timestamp(d_) + pd.Timedelta(days=1)).strftime("%Y-%m-%d")) or {}).get("levels") if nxt.get("src") == "garmin" else None
            if lv_:
                mins_ = {}
                for a_, b_, l_ in lv_:
                    if l_ != "awake":
                        continue
                    t_, e_ = dt.datetime.fromisoformat(a_), dt.datetime.fromisoformat(b_)
                    while t_ < e_:
                        nh = min(e_, t_.replace(minute=0, second=0, microsecond=0) + dt.timedelta(hours=1))
                        k_ = int((t_.replace(minute=0, second=0, microsecond=0) - nxt["onset"].replace(minute=0, second=0, microsecond=0)).total_seconds() // 3600)
                        mins_[k_] = mins_.get(k_, 0.0) + (nh - t_).total_seconds() / 60.0
                        t_ = nh
                info["awake_per_hour"] = mins_
        _wake[pd.Timestamp(d_)] = info
    f.attrs["pace_wake"] = _Shared(_wake)
    if "hourly" in pdf.columns:
        pdf = pdf.drop(columns=["hourly"])
    pdf.index = pd.to_datetime(pdf.index)
    pdf = pdf.reindex(idx)
    f["pace_asof"] = pdf["last"].fillna("")
    pdf = pdf.drop(columns=["last"]).astype(float)
    f["pace_act"], f["pace_over"], f["min_act"], f["min_over"], f["pace_awake_min"] = pdf["act"], pdf["over"], pdf["min_act"], pdf["min_over"], pdf["awake_min"]
    f["hr_avg"] = pdf["avg_hr"]
    f["spoons"] = f["pace_act"] + f["pace_over"]      # total pace points
    f.attrs["pace_src"] = "estimate"
    if visible and f["vis_pace"].notna().sum() >= VISIBLE_PACE_MIN_DAYS:        # Visible premium pace points replace the app's own estimate
        hv = f["vis_pace"].notna()
        f["pace_act"], f["pace_over"] = f["vis_pace"], pd.Series(np.where(hv, 0.0, np.nan), index=f.index)
        f["min_act"], f["min_over"], f["pace_asof"] = np.nan, np.nan, ""
        f["spoons"] = f["vis_pace"]
        f.attrs["pace_src"] = "visible"
        log(f"Pace points: using Visible's own numbers ({int(hv.sum())} days in this window, latest {f.index[hv][-1]:%b %d}); the app's heart-rate estimate is switched off.")
    elif visible and f["vis_pace"].notna().any():
        log(f"Visible pace points were found for only {int(f['vis_pace'].notna().sum())} days, so the app's own estimate is used.")
    wake_by_date = {d: r["offset"] for d, r in rows.items() if r.get("offset")}
    windows = [(r["onset"], r["offset"]) for r in rows.values() if r.get("onset") and r.get("offset")]
    det = detect_daytime_naps(hr_pts, f["rhr"], wake_by_date, raw.get("stresstl", {}), windows) if AUTO_NAP_DETECT else {}
    nap = pd.Series({pd.Timestamp(d): v["min"] for d, v in det.items()}, dtype=float).reindex(idx)
    g_nap = pd.Series({pd.Timestamp(d): (x.get("nap_s") or 0) / 60.0 for d, x in raw["sleep"].items() if x}, dtype=float).reindex(idx)
    nap = pd.concat([nap, g_nap.where(g_nap >= NAP_MIN_MINUTES)], axis=1).max(axis=1)
    if AUTO_NAP_DETECT:
        has_hr = pd.Series({pd.Timestamp(d): True for d in hr_pts}).reindex(idx).fillna(False).astype(bool)
        nap[nap.isna() & has_hr] = 0.0
    f["nap_min"] = nap
    f["nap_first"] = pd.Series({pd.Timestamp(d): v["first"] for d, v in det.items()}).reindex(idx).fillna("")
    f["p_mean"] = _series(raw["weather"], "mean", idx)
    f["p_change"] = f["p_mean"].diff()

    def put(key, z):
        f[key + "_base"], f[key + "_lo"], f[key + "_hi"], f[key + "_z"] = z["base"], z["lo"], z["hi"], z["z"]
        f[key + "_sd"] = (z["hi"] - z["lo"]) / (2 * BAND_SD)

    put("rhr", anchored_z(f["rhr"], 2.0, False, adapt=0.03))
    if f["steps"].notna().sum() >= 14:
        put("steps", anchored_z(f["steps"], 1500.0, True, robust=True, adapt=0.15))
        f["steps_lo"] = f["steps_lo"].clip(lower=0)     # the spread floor follows how much you actually walk, so a low-step day is not hidden inside a huge band
        f.loc[f.index[-1], "steps_z"] = np.nan         # today is only partly over
    if visible:                                           # Visible's morning resting HR only fills days Garmin has none
        vr = anchored_z(vd["vis_rhr"].reindex(wide), 2.0, False)["z"].reindex(idx)
        f["rhr_z"] = f["rhr_z"].fillna(vr)
    if f.attrs["hrv_src"] == "visible":
        put("hrv", anchored_z(vd["vis_hrv"].reindex(wide), 0.05, True, log=True).reindex(idx))
        alt_log = alt_src == "garmin"
        alt_z = anchored_z(f["hrv_alt"], 0.05 if alt_log else 4.0, True, log=alt_log)["z"]
        f["hrv_z"] = f["hrv_z"].fillna(0.6 * alt_z)       # watch-only estimate is a weaker signal, so it counts for less
    else:
        is_g = f.attrs["hrv_src"] == "garmin"
        put("hrv", anchored_z(f["hrv"], 0.05 if is_g else 4.0, True, log=is_g))
    put("stress", anchored_z(f["stress"], 4.0, False, adapt=0.12))
    f["sleep_z"] = anchored_z(f["sleep_score"], 5.0, True, adapt=0.06)["z"]

    # Strain starts from whichever signal looks most off today (higher resting HR, lower HRV, higher stress), plus a share of the others that
    # are also off. A normal signal can no longer cancel a bad one. It never goes below 0, so it cannot read as "room to do more".
    # Sudden HRV drop: today's real reading (not an estimate) against the middle of your last few real readings, in SD of your own HRV.
    real_z = f["hrv_z"].where(f["hrv"].notna() & ~f["hrv_filled"].astype(bool)) if f.attrs.get("hrv_src") in ("visible", "garmin") else pd.Series(np.nan, index=f.index)
    prior_z = real_z.shift(1).rolling(10, min_periods=2).median()
    last_z = real_z.ffill(limit=2).shift(1)              # the most recent reading in the last 2 days: a fall from yesterday counts even after a run of low days
    f["hrv_drop"] = pd.concat([prior_z - real_z, last_z - real_z], axis=1).max(axis=1).where(real_z.notna()).clip(lower=0)
    f["strain_raw"], f["strain_why"] = strain_from_signals(f["rhr_z"], f["hrv_z"].rolling(3, min_periods=1).mean(), f["stress_z"])   # HRV as a 3-day average so one noisy morning does not swing strain
    # A day with no resting heart rate, no sleep and no real HRV has nothing behind it: leave strain and stability blank so it can't read as a good day.
    nothing = f["rhr"].isna() & f["sleep_h"].isna() & f["hrv"].isna() if "sleep_h" in f else pd.Series(False, index=f.index)
    f["strain_raw"] = f["strain_raw"].mask(nothing)
    f["strain"] = f["strain_raw"]
    adv = adverse_score(f["hrv_z"], f["rhr_z"], f["stress_z"], f["sleep_z"])
    cuts, calibrated = DEFAULT_CUTS, False
    if visible and vd["vis_stab"].notna().any():          # learn Visible's scale from your own history
        zh_w = anchored_z(vd["vis_hrv"].reindex(wide), 0.05, True, log=True)["z"]
        zr_w = anchored_z(vd["vis_rhr"].reindex(wide), 2.0, False)["z"]
        cuts, calibrated = calibrate_cuts(adv if adv is not None else adverse_score(zh_w, zr_w), vd["vis_stab"].reindex(idx if adv is not None else wide))     # same score that is later cut, so the shares line up
    f["stab_est"] = to_stability(adv, cuts) if adv is not None else np.nan
    if calibrated and adv is not None:
        # Days with no HRV reading have only resting HR, stress and sleep behind them. Those run too "good" on Visible's scale (a low resting HR alone
        # read as stability 5), so for those days the cut points are learned from your own Visible days using the same limited signals.
        adv_lim = adverse_score(None, f["rhr_z"], f["stress_z"], f["sleep_z"])
        lim_src = adv_lim.reindex(idx) if adv_lim is not None else None
        if lim_src is not None:
            cuts_lim, ok_lim = calibrate_cuts(lim_src.reindex(wide), vd["vis_stab"].reindex(wide))
            if ok_lim:
                no_hrv = f["hrv_z"].isna()
                f.loc[no_hrv, "stab_est"] = to_stability(lim_src, cuts_lim)[no_hrv]
    has_v = f["vis_stab"].notna()
    f["stability"] = f["vis_stab"].where(has_v, f["stab_est"])
    f["stab_src"] = np.where(has_v, "visible", np.where(f["stab_est"].notna(), "estimate", ""))
    f["stability"] = f["stability"].mask(f["rhr"].isna() & f["sleep_h"].isna() & f["hrv"].isna() & ~has_v)
    ov = f["stab_est"].notna() & has_v
    f.attrs["stab_calibrated"] = calibrated
    f.attrs["stab_match"] = (int(((f["stab_est"] - f["vis_stab"]).abs() <= 1)[ov].sum()), int(ov.sum()))

    man = load_symptoms(idx)
    f["symptoms"] = man["symptoms"].combine_first(f["vis_burden"])
    f["pem"] = man["pem"].combine_first(f["vis_crash"])
    first = [idx[0]]
    if visible and len(vd):
        first.append(vd.index.min())
    ext = pd.date_range(min(first), idx[-1], freq="D")
    gm, gm_line = parse_menstrual(raw.get("menstrual") if TRACK_PERIOD else None, ext)
    if gm_line:
        log(gm_line)
    f.attrs["garmin_cycle"] = gm.attrs.get("summary")
    man_ext = load_symptoms(ext)
    txt_ext = load_symptom_text(ext)
    vis_p = (vd["vis_period"].reindex(ext) if visible and len(vd) else pd.Series(np.nan, index=ext))
    logged_ext = man_ext["period"].combine_first(gm["g_period"].reindex(ext)).combine_first(vis_p.where(vis_p == 1))
    disc_ext = txt_ext["discharge"].where(txt_ext["discharge"] != "", gm["g_discharge"].reindex(ext).fillna(""))
    if TRACK_PERIOD:
        cyc, cinfo = infer_cycle(ext, logged_ext, disc_ext, today=idx[-1])
    else:
        cyc, cinfo = infer_cycle(ext, pd.Series(np.nan, index=ext))
    for k_ in ("period", "period_est", "cycle_day", "phase", "cycle_id", "premens"):
        f[k_] = cyc[k_].reindex(idx)
    f["period_est"] = f["period_est"].fillna(False).astype(bool)
    f["premens"] = f["premens"].fillna(False).astype(bool)
    f["mood"] = man["mood"]
    f["discharge"] = disc_ext.reindex(idx).fillna("")
    sx = txt_ext["period_symptoms"].where(txt_ext["period_symptoms"] != "", gm["g_symptoms"].reindex(ext).fillna(""))
    f["period_symptoms"] = sx.reindex(idx).fillna("")
    f["g_mood"] = gm["g_mood"].reindex(idx)
    if not TRACK_PERIOD:                  # cycle tracking off: mood, discharge and cycle symptoms are cycle information too, so none of it reaches any chart, card or tooltip
        f["mood"], f["g_mood"] = np.nan, np.nan
        f["discharge"], f["period_symptoms"] = "", ""
    f.attrs["cycle"] = _Shared(cinfo)
    f["stand_hr_rise"], f["nap_logged"], f["flare_manual"] = man["stand_hr_rise"], man["nap"], man["flare"]
    sy = vd["vis_burden"].reindex(wide) if visible else f["symptoms"].copy()
    sy.update(f["symptoms"])
    f["symptom_z"] = anchored_z(sy, 0.7, False, adapt=0.15)["z"].reindex(idx)
    if visible and len(visible["symptoms"]):               # your most-logged, varying symptoms become columns for the correlations
        m = visible["symptoms"].reindex(idx)
        keep = [c for c in m.columns if m[c].notna().sum() >= 15 and m[c].std() > 0]
        for c in sorted(keep, key=lambda c: -m[c].mean())[:8]:
            f["sym_" + c] = m[c]
    f["flare_score"], f["flare_day"], f["flare_status"], f["flare_why"] = detect_flares(f)
    # "Easing": the flare window still holds flare days (so the status says Active), but today is NOT a flare day, nothing was reported today and
    # today has no flare signals at all (a score of 0, so a one-day uptick with HRV still down does not count) and is lower than the worst recent day. It only changes how the status is shown: the rolling status
    # itself, strain and the pace ceiling stay cautious until the flare days drop out of the window.
    _said = (f["flare_manual"] == 1).fillna(False)
    f["flare_easing"] = (f["flare_status"].isin(["active", "watch"]) & (~f["flare_day"].fillna(False).astype(bool)) & (~_said)
                         & (f["flare_score"] <= 0) & (f["flare_score"] < f["flare_score"].rolling(FLARE_WINDOW, min_periods=1).max())).fillna(False)
    eff_status = f["flare_status"].where(~f["flare_limited"], "watch")      # limited-data flare signals still count for strain and the pace ceiling
    floor = eff_status.map(STRAIN_FLARE_FLOOR)
    f["strain_flare_held"] = floor.notna()              # flags a flare day for the strain note only; strain itself is no longer lifted by flare status
    # Daily pace ceiling: the upper end of your recent NON-flare days, lowered while flare signals are showing.
    usable = f["spoons"].where((~f["flare_day"]) & (f["pace_awake_min"] >= MIN_AWAKE_MINUTES))
    base = usable.shift(1).rolling(BASELINE_DAYS, min_periods=CEILING_MIN_DAYS).quantile(CEILING_QUANTILE)
    f["spoons_base"] = base
    adj = pd.Series(np.select([f["strain"] >= t for t, _ in CEILING_ADJUST], [a for _, a in CEILING_ADJUST], 1.0), index=f.index)
    adj = np.minimum(adj, eff_status.map(FLARE_CEILING).fillna(1.0))
    f["pace_ceiling"] = base * adj
    if f.attrs.get("pace_src") == "visible" and f["vis_pace_limit"].notna().any():
        f["pace_ceiling"] = f["vis_pace_limit"].where(f["vis_pace_limit"].notna(), f["pace_ceiling"])
    f["tip"] = visible_tooltips(visible, idx) if visible else ""
    f["tip_full"] = visible_full_tips(visible, idx) if visible else ""
    return f


def latest(f, col, max_age=2):
    s = f[col].iloc[-(max_age + 1):].dropna()
    return (float(s.iloc[-1]), s.index[-1]) if len(s) else (np.nan, None)


INSIGHT_OUTCOMES = {   # key: (label, format, unit, which way is worse: +1 higher is worse, -1 lower is worse, 0 neutral)
    "rhr": ("resting heart rate", "{:.0f}", " bpm", 1), "hrv": ("HRV", "{:.0f}", "", -1), "strain": ("strain", "{:+.1f}", "", 1),
    "sleep_h": ("sleep", "{:.1f}", " h", -1), "spoons": ("pace points", "{:.0f}", "", 0), "stability": ("stability", "{:.1f}", "/5", -1),
    "flare": ("flare days", "{:.0f}", "%", 1),
}


def compute_insights(f):
    """Before-and-after comparisons: the average of a measure on days with a factor (a short night, a day over your ceiling, a pressure drop, a
    cycle phase) against all other days, same day or next day, with a rough Welch t-statistic. Returns (factor cards, factors with too few days, notes)."""
    n = len(f)
    known = f["flare_status"].ne("unknown")
    out_series = {k: f[k].astype(float) for k in ("rhr", "hrv", "strain", "sleep_h", "spoons", "stability")}
    flare = (f["flare_day"].fillna(False).astype(float) * 100.0).where(known)
    out_series["flare"] = flare
    notes = []
    if known.sum() < 15:
        out_series.pop("flare")
        notes.append(f"Flare-day comparisons are hidden: only {int(known.sum())} days have a known flare status. Import your Visible export and answer the daily flare question to unlock them.")
    if f["stab_src"].eq("visible").sum() < 15:
        out_series["stability"] = out_series["stability"].where(f["stab_src"] == "visible")
    over = (f["spoons"] > f["pace_ceiling"]).where(f["spoons"].notna() & f["pace_ceiling"].notna())
    short = (f["sleep_h"] < 6).where(f["sleep_h"].notna())
    drop = (f["p_change"] < PRESSURE_DROP_HPA).where(f["p_change"].notna())
    ph = f["phase"].where(f["phase"].notna())
    factors = [
        ("Days over your pace-point ceiling", over, (1,)),      # next day only: same-day heart rate would just restate the factor
        ("Short nights (under 6 hours)", short, (0, 1)),
        ("Pressure drops of 3+ hPa", drop, (0, 1)),
        ("Menstrual phase days", (ph == "Menstrual").where(ph.notna()), (0,)),
        ("Follicular phase days", (ph == "Follicular").where(ph.notna()), (0,)),
        ("Luteal phase days", (ph == "Luteal").where(ph.notna()), (0,)),
        ("Last 5 days before a period", f["premens"].astype(float).where(ph.notna()), (0,)),
    ]
    cards, thin = [], []
    for title, fac, lags in factors:
        if not TRACK_PERIOD and title.startswith(("Menstrual", "Follicular", "Luteal", "Last 5 days before a period")):
            continue                                            # cycle data is off: no cycle comparisons anywhere
        fac = fac.astype(float)
        npres = int((fac == 1).sum())
        if npres < 4 or int((fac == 0).sum()) < 10:
            thin.append(f"{title} ({npres} day{'s' if npres != 1 else ''})")
            continue
        rows, quiet = [], []
        for key, ser in out_series.items():
            for lag in lags:
                y = ser.shift(-lag)
                d = pd.concat([fac, y], axis=1).dropna()
                a_, b_ = d[d.iloc[:, 0] == 1].iloc[:, 1], d[d.iloc[:, 0] == 0].iloc[:, 1]
                if len(a_) < 4 or len(b_) < 10:
                    continue
                diff = float(a_.mean() - b_.mean())
                se = math.sqrt(a_.var(ddof=1) / len(a_) + b_.var(ddof=1) / len(b_)) if len(a_) > 1 else np.nan
                t = diff / se if se and not np.isnan(se) and se > 0 else 0.0
                lab, fmt, unit, worse = INSIGHT_OUTCOMES[key]
                if title.startswith("Short nights") and key == "sleep_h" and lag == 0:
                    continue                                            # the factor is defined by this measure
                if key == "sleep_h":
                    nm_ = "sleep the night before" if lag == 0 else ("sleep the next night" if title.startswith("Short nights") else "sleep that night")
                else:
                    nm_ = ("next-day " if lag == 1 else "") + lab
                if key == "flare" and abs(diff) < 15:
                    t = min(abs(t), 1.0) * np.sign(t)
                verdict = "pattern" if abs(t) >= 2.0 else "maybe" if abs(t) >= 1.3 else ""
                row = {"label": nm_, "a": fmt.format(a_.mean()) + unit, "b": fmt.format(b_.mean()) + unit,
                       "diff": diff, "unit": (" pts" if unit == "%" and key == "flare" else unit), "t": t, "verdict": verdict, "worse": worse, "na": len(a_)}
                (rows if verdict else quiet).append(row)
        rows.sort(key=lambda r: -abs(r["t"]))
        cards.append({"title": title, "n": npres, "rows": rows, "quiet": sorted({q["label"] for q in quiet}), "score": max([abs(r["t"]) for r in rows] or [0])})
    cards.sort(key=lambda c: -c["score"])
    return cards, thin, notes


# ----------------------------------------------------------------- figure
def range_buttons(n_days):
    return [dict(count=7, label="1 week", step="day", stepmode="backward"),
            dict(count=14, label="2 weeks", step="day", stepmode="backward"),
            dict(count=30, label="30 days", step="day", stepmode="backward"),
            dict(count=60, label="60 days", step="day", stepmode="backward"),
            dict(count=int(n_days) + 1, label="All", step="day", stepmode="backward")]


def x_range(f):
    """Fixed axis range that ends with today, so the range buttons count back from today and never show future dates."""
    return [(f.index[0] - pd.Timedelta(hours=12)).isoformat(), (f.index[-1] + pd.Timedelta(hours=12)).isoformat()]


def x_range_recent(f, days=14):
    """Same as x_range but opening on the last `days` days; the range buttons still go back further."""
    return [(f.index[-1] - pd.Timedelta(days=days) - pd.Timedelta(hours=12)).isoformat(), (f.index[-1] + pd.Timedelta(hours=12)).isoformat()]


def flare_episodes(f, join_gap=2):
    """Flare episodes as (first day, last day): runs of flare days, with a gap of up to `join_gap` quiet days still counted as one flare."""
    days = list(f.index[f["flare_day"].fillna(False).astype(bool)])
    eps = []
    for d in days:
        if eps and (d - eps[-1][1]).days <= join_gap + 1:
            eps[-1][1] = d
        else:
            eps.append([d, d])
    return [(a, b) for a, b in eps]


def _sleep_offset_chart(title, offs, vals, ns, usual, caption, zero_text="day 0", flare_side="after"):
    """Small SVG bar chart: mean hours of sleep by day offset. Dark blue = 9 h or more, orange = under 6 h, light blue = in between."""
    W, H, L, B = 440, 190, 34, 34
    ymax = max(11.0, np.nanmax([v for v in vals if not np.isnan(v)] + [LONG_SLEEP_H]) + 0.5)
    Y = lambda v: H - B - v / ymax * (H - B - 10)
    bw = (W - L - 8) / len(offs)
    out = [f"<svg viewBox='0 0 {W} {H}' role='img' aria-label='{title}' style='width:100%;max-width:{W}px;height:auto'>"]
    fi = [i for i, o in enumerate(offs) if (o >= 0 if flare_side == "after" else o <= 0)]
    if fi:                                              # tint the days that belong to the flare itself
        x0, x1 = L + fi[0] * bw, L + (fi[-1] + 1) * bw
        out.append(f"<rect x='{x0:.1f}' y='6' width='{x1 - x0:.1f}' height='{H - B - 6}' fill='{WARN}' opacity='.10'/>"
                   f"<text x='{(x0 + x1) / 2:.1f}' y='16' text-anchor='middle' fill='{WARN}' font-size='11' font-weight='600'>{'flare begins, then on' if flare_side == 'after' else 'during the flare'}</text>")
    for g in (0, 3, 6, 9):
        out.append(f"<line x1='{L}' x2='{W - 8}' y1='{Y(g):.1f}' y2='{Y(g):.1f}' stroke='#2a323d' stroke-width='1'/><text x='{L - 6}' y='{Y(g) + 4:.1f}' text-anchor='end' fill='#8d96a3' font-size='10'>{g}</text>")
    out.append(f"<line x1='{L}' x2='{W - 8}' y1='{Y(LONG_SLEEP_H):.1f}' y2='{Y(LONG_SLEEP_H):.1f}' stroke='{LONG_INBAND_COLOR}' stroke-width='1.2' stroke-dasharray='5 4'/>")
    if usual and abs(usual - LONG_SLEEP_H) >= 0.25:
        out.append(f"<line x1='{L}' x2='{W - 8}' y1='{Y(usual):.1f}' y2='{Y(usual):.1f}' stroke='#e6edf3' stroke-opacity='.55' stroke-width='1'/>")
    for i, (o, v, n) in enumerate(zip(offs, vals, ns)):
        x = L + i * bw
        if not np.isnan(v):
            col = LONG_INBAND_COLOR if v >= LONG_SLEEP_H else WARN if v < 6 else TYPICAL
            out.append(f"<rect x='{x + bw * 0.14:.1f}' y='{Y(v):.1f}' width='{bw * 0.72:.1f}' height='{max(1.0, Y(0) - Y(v)):.1f}' rx='2' fill='{col}'>"
                       f"<title>{o:+d} days: {v:.1f} h on average over {n} flare{'s' if n != 1 else ''}</title></rect>"
                       f"<text x='{x + bw / 2:.1f}' y='{Y(v) - 3:.1f}' text-anchor='middle' fill='#e6edf3' font-size='10'>{v:.1f}</text>")
        out.append(f"<text x='{x + bw / 2:.1f}' y='{H - B + 14}' text-anchor='middle' fill='{'#e6edf3' if o == 0 else '#8d96a3'}' font-size='11' font-weight='{'700' if o == 0 else '400'}'>{zero_text if o == 0 else f'{o:+d}'}</text>"
                   f"<text x='{x + bw / 2:.1f}' y='{H - B + 27}' text-anchor='middle' fill='#6f7884' font-size='9'>n={n}</text>")
    out.append("</svg>")
    return f"<div><div style='font-weight:600;margin-bottom:2px'>{title}</div><div class='muted' style='font-size:12.5px;margin-bottom:4px'>{caption}</div>" + "".join(out) + "</div>"


def pressure_flare_link(f):
    """Does a big pressure drop line up with flare starts in YOUR data? Same rule as the Patterns tab: flares that started on the day of a drop or the day after,
    against how often an ordinary day sits that close to a drop. Returns None when there is not enough history, else a dict (lean is True only when it clearly
    beats chance). An association from your own data, not proof."""
    try:
        if "flare_day" not in f or "p_change" not in f or f["p_change"].notna().sum() < 14:
            return None
        starts = [e["start"] for e in recovery_episodes(f)]
        flag = (f["p_change"] < PRESSURE_DROP_HPA).fillna(False)
        known = f["p_change"].notna()
        days = [d for d in f.index[flag & known]]
        if len(starts) < 3 or len(days) < 3:
            return None
        hit = sum(any(0 <= (sd - d).days <= 1 for d in days) for sd in starts)
        chance = float(np.mean([any(0 <= (d - x).days <= 1 for x in days) for d in f.index[known]]))
        return {"hit": hit, "flares": len(starts), "chance": chance, "days": len(days), "lean": bool(hit / len(starts) >= chance + 0.2 and hit >= 2)}
    except Exception as ex:
        log(f"Could not compare pressure drops with your flares: {ex}")
        return None


def triggers_html(f):
    """Patterns tab: for each possible trigger (a big pressure drop, a disrupted night), how often a flare started on that day or the next,
    and how often stability fell in the 2 days after, each next to how often that happens on ordinary days. Association only."""
    try:
        if "flare_day" not in f or not f["flare_day"].fillna(False).any():
            return ""
        starts = [e["start"] for e in recovery_episodes(f)]
        if len(starts) < 3:
            return ("<h2>What tends to set off a flare</h2><p class='sub'>Needs at least three flares in your data before this can compare triggers.</p>")
        st = f["stability"]
        trig = {}
        if "p_change" in f and f["p_change"].notna().sum() >= 14:
            trig["A big pressure drop"] = ((f["p_change"] < PRESSURE_DROP_HPA).fillna(False), f["p_change"].notna(),
                                           f"a drop of {abs(PRESSURE_DROP_HPA):.0f} hPa or more from the day before")
        if "sleep_disrupt" in f and f["sleep_h"].notna().sum() >= 14:
            trig["A disrupted night"] = (f["sleep_disrupt"].fillna(False).astype(bool), f["sleep_h"].notna(),
                                         f"under {SLEEP_SHORT_H:.0f} h asleep, or a bedtime far from your usual")
        if "steps_z" in f and f["steps_z"].notna().sum() >= 14:
            trig["A high-step day"] = ((f["steps_z"] >= 1.5).fillna(False), f["steps_z"].notna(), "steps well above your own usual (1.5 SD or more)")
        if "strain" in f and f["strain"].notna().sum() >= 14:
            trig["A high-strain day"] = ((f["strain"] >= 1.5).fillna(False), f["strain"].notna(), "strain 1.5 SD or more above your own usual")
        if not trig:
            return ""
        def worse(d):
            prev = st.get(d - pd.Timedelta(days=1))
            w = st.loc[d:d + pd.Timedelta(days=2)].dropna()
            return None if (prev is None or pd.isna(prev) or w.empty) else bool(w.min() <= prev - 1)
        rows, notes = "", []
        for name, (flag, known, what) in trig.items():
            days = [d for d in f.index[flag & known]]
            if len(days) < 3:
                continue
            hit = sum(any(0 <= (sd - d).days <= 1 for d in days) for sd in starts)
            chance = float(np.mean([any(0 <= (d - x).days <= 1 for x in days) for d in f.index[known]]))
            w_t = [w for w in (worse(d) for d in days) if w is not None]
            w_o = [w for w in (worse(d) for d in f.index[known & ~flag]) if w is not None]
            wt = np.mean(w_t) if w_t else np.nan
            wo = np.mean(w_o) if w_o else np.nan
            lean = hit / len(starts) >= chance + 0.2 and hit >= 2
            col = ALERT if lean else MUTED
            rows += (f"<tr><td><b>{name}</b><div class='muted' style='font-size:11.5px'>{what}; {len(days)} in your data</div></td>"
                     f"<td>{hit} of {len(starts)} flares<div class='muted' style='font-size:11.5px'>about {chance * 100:.0f}% of ordinary days sit this close to one</div></td>"
                     f"<td>{'-' if np.isnan(wt) else f'{wt * 100:.0f}%'}<div class='muted' style='font-size:11.5px'>{'' if np.isnan(wo) else f'other days {wo * 100:.0f}%'}</div></td>"
                     f"<td>{pat_chip('maybe', col) if lean else pat_chip('none', col)}</td></tr>")
            notes.append((name, lean))
        if not rows:
            return ""
        leaning = [n for n, l in notes if l]
        summ = (f"In your history, {' and '.join(n.lower() for n in leaning)} {'line' if len(leaning) > 1 else 'lines'} up with flare starts more often than chance would give."
                if leaning else "Nothing in your history lines up with flare starts clearly yet.")
        return ("<h2>What tends to set off a flare</h2>"
                "<p class='sub'>A trigger only has to happen at the start. It does not have to last through the flare, since the flare itself is your body. "
                "For each one: how many flares started on that day or the day after, and how often your stability fell by a point or more in the 2 days that followed.</p>"
                f"<div class='panel'><table class='pt'><tr><th>Trigger</th><th>Flare started on that day or the next</th><th>Stability fell within 2 days</th><th>How sure</th></tr>{rows}</table>"
                f"<div class='muted' style='margin-top:10px'><b style='color:var(--text)'>{summ}</b> This is a hint, not proof: you have {len(starts)} flares, so a few of them either way changes the picture. "
                "Triggers also pile up, so a flare can have none of these, or more than one. One caution: stability is partly estimated from the same watch data (sleep included), so "
                "a disrupted night can lower it on its own. Trust the flare-start column more than the stability column for that row.</div></div>")
    except Exception as ex:
        log(f"Could not build the triggers panel: {ex}")
        return ""


def crash_flare_html(f):
    """Patterns tab: the crashes you or Visible logged and what happened around them. Crashes do NOT count toward the flare rule."""
    if "pem" not in f.columns or "flare_day" not in f.columns:
        return ""
    crash = (f["pem"] == 1).fillna(False)
    n = int(crash.sum())
    if n == 0:
        return ""
    ok = f["flare_score"].notna()
    fd = f["flare_day"].fillna(False).astype(bool)
    c_ok = crash & ok
    n_c = int(c_ok.sum())
    after = fd.shift(-1, fill_value=False) | fd.shift(-2, fill_value=False)
    tile = lambda big, lab, sm="": f"<div class='rtile'><div class='rbig'>{big}</div><div class='rlab'>{lab}</div>" + (f"<div class='rsm'>{sm}</div>" if sm else "") + "</div>"
    tiles = tile(str(n), f"crash day{'s' if n != 1 else ''} logged")
    if n_c:
        a1, a2 = int((c_ok & fd).sum()), int((c_ok & after).sum())
        tiles += (tile(f"{a1} of {n_c}", "crash days that were also flare days", f"{a1 / n_c * 100:.0f}%")
                  + tile(f"{a2} of {n_c}", "crash days followed by a flare within 2 days", f"{a2 / n_c * 100:.0f}%"))
    tiles = f"<div class='rtiles'>{tiles}</div>"
    days = f.index[-42:]                                   # the last six weeks, one square per day
    cells = ""
    for d in days:
        is_c, is_f = bool(crash.get(d, False)), bool(fd.get(d, False))
        cls = ("cf" if is_f else "") + (" cc" if is_c else "")
        tip = f"{d:%a %b %d}" + (": crash" if is_c else "") + (" and flare day" if is_c and is_f else ": flare day" if is_f else "")
        cells += f"<i class='cd {cls}' title='{tip}'></i>"
    strip = (f"<div class='panel'><div class='ct'><b style='color:var(--text);font-size:14px'>{'Last 6 weeks' if len(days) >= 42 else f'Last {len(days)} days'}</b></div><div class='cstrip'>" + cells + "</div>"
             "<div class='rkey' style='padding-bottom:0'><span><i class='cd cf'></i>flare day</span><span><i class='cd cc'></i>crash day</span><span><i class='cd cf cc'></i>both</span><span><i class='cd'></i>neither</span></div></div>")
    recent = ""
    for d in [x for x in f.index[crash]][-6:][::-1]:
        chips = ("<span class='rch pd'>also a flare day</span>" if fd.get(d, False) else "<span class='rch dim'>not a flare day</span>")
        if bool(after.get(d, False)):
            chips += "<span class='rch pd'>flare within 2 days after</span>"
        recent += f"<div class='crow'><b>{d:%a, %b %d}</b><div class='rchips' style='margin:0'>{chips}</div></div>"
    return ("<h2>Crashes and flares</h2><p class='sub'>Crashes do not count toward flare status. They are tracked here to see how they line up with your flares.</p>"
            + tiles + strip + f"<div class='panel' style='margin-top:12px'><div class='ct'><b style='color:var(--text);font-size:14px'>Most recent crashes</b></div>{recent}</div>")


def sleep_timing_html(f, nights=60):
    """Sleep tab: when you went to bed and woke up, night by night (a bar from bedtime to wake time), with your usual bedtime and the nights that stood out.
    Below it, an honest check of whether disrupted nights came before your flares."""
    d = f[f["bed_h"].notna() & f["wake_h"].notna()].iloc[-nights:]
    if len(d) < 5:
        return ""
    W, H, L, R, T, B = 760.0, 300.0, 70.0, 12.0, 10.0, 28.0
    X = lambda i: L + (i + 0.5) / len(d) * (W - L - R)
    Y = lambda h: T + h / 24.0 * (H - T - B)          # h = hours after 6 PM (0 at top, 24 at bottom)
    out = [f"<svg viewBox='0 0 {W:.0f} {H:.0f}' style='width:100%;height:auto;display:block' role='img' aria-label='Bedtime and wake time by night'>"]
    for h in range(0, 25, 3):
        clock = (SLEEP_DAY_START + h) % 24
        lab = f"{int(clock) % 12 or 12} {'AM' if clock < 12 or clock == 24 else 'PM'}"
        out.append(f"<line x1='{L}' x2='{W - R}' y1='{Y(h):.1f}' y2='{Y(h):.1f}' stroke='#2a3140'/>"
                   f"<text x='{L - 8}' y='{Y(h) + 4:.1f}' text-anchor='end' font-size='11' fill='#8d96a3'>{lab}</text>")
    bw = max(3.0, min(13.0, (W - L - R) / len(d) * 0.7))
    fl = d["flare_day"].fillna(False).astype(bool) if "flare_day" in d.columns else pd.Series(False, index=d.index)
    for i, (day, r) in enumerate(d.iterrows()):
        top, bot = r["bed_h"], (r["wake_h"] - SLEEP_DAY_START) % 24
        if bot < top:
            bot = min(24.0, top + (r["sleep_h"] if not pd.isna(r["sleep_h"]) else 6.0) + (r["awake_h"] if not pd.isna(r["awake_h"]) else 0.0))
        col = ALERT if r["sleep_disrupt"] else BETTER
        tip = f"{day:%a %b %d}: bed {r['bed']}, up {r['wake']}" + ("" if pd.isna(r["sleep_h"]) else f", {r['sleep_h']:.1f} h asleep") + (f" | {r['sleep_disrupt_why']}" if r["sleep_disrupt_why"] else "") + (" | flare day" if fl.get(day, False) else "")
        out.append(f"<rect x='{X(i) - bw / 2:.1f}' y='{Y(top):.1f}' width='{bw:.1f}' height='{max(Y(bot) - Y(top), 2):.1f}' rx='2' fill='{col}' fill-opacity='.9'><title>{_esc(tip)}</title></rect>")
        if fl.get(day, False):
            out.append(f"<path d='M{X(i):.1f} {H - 22} l5 6 l-5 6 l-5 -6 z' fill='{WARN}'><title>{day:%b %d}: flare day</title></path>")
    ub = d["bed_usual"].dropna()
    if len(ub):
        out.append(f"<line x1='{L}' x2='{W - R}' y1='{Y(float(ub.iloc[-1])):.1f}' y2='{Y(float(ub.iloc[-1])):.1f}' stroke='#e6edf3' stroke-opacity='.6' stroke-dasharray='5 4'/>")
    step = max(1, len(d) // 7)
    for i in range(len(d) - 1, -1, -step):
        out.append(f"<text x='{min(max(X(i), L + 16), W - R - 16):.1f}' y='{H - 4}' text-anchor='middle' font-size='11' fill='#8d96a3'>{d.index[i]:%b %d}</text>")
    out.append("</svg>")
    usual = float(ub.iloc[-1]) if len(ub) else np.nan
    uc = (SLEEP_DAY_START + usual) % 24 if not pd.isna(usual) else None
    usual_txt = "" if uc is None else f" Your usual bedtime lately is about {int(uc) % 12 or 12}:{int(round((uc % 1) * 60)) % 60:02d} {'AM' if uc < 12 else 'PM'} (dashed line)."
    spread_ = d["bed_h"].std()
    sp_txt = "" if pd.isna(spread_) else f" Over these nights your bedtime moved around by about {spread_:.1f} hours either side of the middle."
    key = (f"<div class='spk' style='margin-top:6px'><span><i style='background:{BETTER}'></i>a usual night for you</span>"
           f"<span><i style='background:{ALERT}'></i>a disrupted night (under {SLEEP_SHORT_H:.0f} h asleep, or bedtime far from your usual)</span>"
           f"<span><i style='background:{WARN}'></i>a flare day (diamond)</span></div>")
    # does a disrupted night come before flares?
    check = ""
    try:
        fd = f["flare_day"].fillna(False).astype(bool)
        onset = fd & ~fd.shift(1, fill_value=False) & ~fd.shift(2, fill_value=False)
        ok = f["sleep_h"].notna()
        win = f["sleep_disrupt"].rolling(3, min_periods=1).max().astype(bool)
        n_on = int(onset[ok].sum())
        if n_on >= 3:
            hit = int((onset & win & ok).sum())
            base = float(win[ok].mean())
            verdict = ("Flares did start after a disrupted night more often than chance would give, but with this few flares that can still be luck."
                       if hit / n_on >= base + 0.2 else
                       "That is about what chance would give, so your history does not show disrupted nights leading into flares. It also cannot rule it out."
                       if hit / n_on <= base + 0.1 else
                       "That is a little above what chance would give, which is not enough to say.")
            check = (f"<div class='muted' style='margin-top:10px'><b style='color:var(--text)'>Do disrupted nights come before your flares?</b> "
                     f"{hit} of your {n_on} flare starts had a disrupted night in the 3 nights up to the first flare day. On any ordinary day, about {base * 100:.0f}% have one "
                     f"in that window. {verdict} Flare days in this history include days when the flare was already underway, so sleep loss caused by a flare and sleep loss that "
                     f"started one look the same here.</div>")
    except Exception as ex:
        log(f"Could not compare disrupted nights with flares: {ex}")
    return ("<h2>Sleep timing</h2><p class='sub'>Each bar is one night, from when you went to bed to when you woke up. Hover a night for the times.</p>"
            f"<div class='panel'>{''.join(out)}{key}<div class='muted' style='margin-top:8px'>{(usual_txt + sp_txt).strip()}</div>{check}</div>")


def sleep_flare_html(f):
    """Sleep tab panel: hours slept in the nights around each flare, for showing a doctor. Only your own data; association, not cause."""
    try:
        if "sleep_h" not in f or not f["sleep_h"].notna().any() or "flare_day" not in f:
            return ""
        eps = flare_episodes(f)
        head = "<h2>Sleep around your flares</h2>"
        if len(eps) < 2:
            return head + "<p class='sub'>Needs at least two flares in your data before this can show a pattern.</p>"
        sh = f["sleep_h"]
        usual = float(sh.dropna().iloc[-60:].median()) if sh.notna().any() else None
        def mean_at(anchor_idx, off):
            vs = []
            for a in anchor_idx:
                d = a + pd.Timedelta(days=off)
                if d in sh.index and not np.isnan(sh[d]):
                    vs.append(float(sh[d]))
            return (float(np.mean(vs)) if vs else np.nan), len(vs)
        starts, ends = [a for a, _ in eps], [b for _, b in eps]
        o1 = list(range(-4, 3)); r1 = [mean_at(starts, o) for o in o1]
        o2 = list(range(-2, 6)); r2 = [mean_at(ends, o) for o in o2]
        c1 = _sleep_offset_chart("Leading into a flare", o1, [v for v, _ in r1], [n for _, n in r1], usual, "Day 0 is the first day of the flare; the days before it are on the left. Each bar is the sleep that ended that morning.", "flare starts", "after")
        c2 = _sleep_offset_chart("Recovering from a flare", o2, [v for v, _ in r2], [n for _, n in r2], usual, "Day 0 is the last day of the flare; the days after it are on the right.", "flare ends", "before")
        rows = ""
        for a, b in eps:
            def avg(lo, hi):
                w = sh[(sh.index >= lo) & (sh.index <= hi)].dropna()
                return (f"{w.mean():.1f} h" if len(w) else "no data"), len(w)
            pre, _ = avg(a - pd.Timedelta(days=3), a - pd.Timedelta(days=1))
            dur, nd = avg(a, b)
            post, _ = avg(b + pd.Timedelta(days=1), b + pd.Timedelta(days=3))
            w = sh[(sh.index >= a) & (sh.index <= b + pd.Timedelta(days=3))].dropna()
            longn = int((w >= LONG_SLEEP_H).sum()); big = f"{w.max():.1f} h" if len(w) else "no data"
            rows += (f"<tr><td>{a:%b %d}" + (f" to {b:%b %d}" if b != a else "") + f"</td><td>{pre}</td><td>{dur}</td><td>{post}</td><td>{longn}</td><td>{big}</td></tr>")
        tbl = (f"<table class='tbl'><tr><th>Flare</th><th>3 nights before</th><th>During</th><th>3 nights after</th><th>Long nights ({LONG_SLEEP_H:g} h+), flare to 3 days after</th><th>Longest night</th></tr>" + rows + "</table>")
        pre_all = [v for v, n in (mean_at(starts, o) for o in (-3, -2, -1)) if not np.isnan(v)]
        post_all = [v for v, n in (mean_at(ends, o) for o in (1, 2, 3)) if not np.isnan(v)]
        line = ""
        if pre_all and post_all:
            line = (f"Across {len(eps)} flares, you averaged {np.mean(pre_all):.1f} h in the 3 nights before a flare started and {np.mean(post_all):.1f} h in the 3 nights after it ended"
                    + (f" (your usual is {usual:.1f} h)" if usual else "") + ". ")
        note = ("<p class='muted' style='font-size:12.5px;margin-top:10px'>" + line + "Hours are from Garmin, or your corrected times. A flare here is a run of flare days from the dashboard (quiet gaps of up to 2 days join). "
                "This shows what happened in your data, not what caused it; with only a few flares a pattern can be chance. Bring this page to your doctor if sleeping much more than usual is new for you.</p>")
        key = (f"<div class='legend' style='margin:6px 0 10px'><span><i style='background:{LONG_INBAND_COLOR}'></i>average of {LONG_SLEEP_H:g} h or more</span>"
               f"<span><i style='background:{TYPICAL}'></i>between 6 and {LONG_SLEEP_H:g} h</span><span><i style='background:{WARN}'></i>under 6 h</span>"
               f"<span>dashed line: {LONG_SLEEP_H:g} h, a long night</span>" + (f"<span>thin white line: your usual, {usual:.1f} h</span>" if usual and abs(usual - LONG_SLEEP_H) >= 0.25 else (f"<span>your usual, {usual:.1f} h, is about the same as the dashed line</span>" if usual else "")) + "</div>")
        return (head + "<p class='sub'>Hours slept in the nights before, during and after your flares, from your own data.</p>" + key
                + f"<div class='panel'><div style='display:grid;grid-template-columns:repeat(auto-fit,minmax(min(400px,100%),1fr));gap:22px'>{c1}{c2}</div></div>"
                + f"<div class='panel' style='margin-top:12px;overflow-x:auto'>{tbl}</div>" + note)
    except Exception as ex:
        log(f"Could not build the sleep and flare panel: {ex}")
        return ""


def build_sleep_figure(f):
    """Sleep history as its own chart: hours by stage (or estimated), dots colored by Garmin sleep score."""
    if not f["sleep_h"].notna().any():
        return None
    x = f.index
    fig = go.Figure()
    est = f["sleep_h"].where(f["deep_h"].isna())
    stages = [("deep_h", "Deep", DEEP)] + ([("rem_h", "REM", REM)] if f.attrs.get("has_rem") else []) + [("light_h", "Light", LIGHT), ("awake_h", "Awake", AWAKE)]
    for col, name, color in stages:
        fig.add_trace(go.Bar(x=x, y=f[col], name=name, marker_color=color, hovertemplate=name + " %{y:.1f}h"))
    fig.add_trace(go.Bar(x=x, y=est, name="Asleep (no stages)", marker_color=EST, hovertemplate="Asleep, estimated %{y:.1f}h"))
    tops = f[["sleep_h", "awake_h"]].fillna(0).sum(axis=1).where(f["sleep_h"].notna())
    tips = [f"Bed {b} to wake {w} | score {'' if pd.isna(sc) else int(sc)}{' (estimated)' if src == 'est' else ' (marked manually)' if src == 'manual' else ''}"
            + ("" if pd.isna(vs) else f" | Visible sleep rating {sleep_label(vs)}")
            for b, w, sc, src, vs in zip(f["bed"], f["wake"], f["sleep_score"], f["sleep_src"], f["vis_sleep"])]
    fig.add_trace(go.Scatter(x=x, y=tops + 0.5, mode="markers", name="Garmin sleep score",
                             marker=dict(size=8, color=f["sleep_score"], colorscale=[[0, WARN], [0.5, TYPICAL], [1, BETTER]],
                                         cmin=40, cmax=95, line=dict(width=0)),
                             customdata=tips, hovertemplate="%{customdata}", showlegend=False))
    lcls_ = long_sleep_class(f)
    for lv_, col_, ring_, nm_ in ((1, LONG_INBAND_COLOR, "#a9c4f0", f"Long sleep ({LONG_SLEEP_H:g} h or more)"),
                                  (2, LONG_SLEEP_COLOR, "#d9c2ee", f"Long sleep, above your usual range")):
        ix_ = f.index[lcls_ == lv_]
        if len(ix_):
            fig.add_trace(go.Scatter(x=ix_, y=(tops + 0.5).reindex(ix_), mode="markers", name=nm_,
                                     marker=dict(size=10, color=col_, line=dict(width=1, color=ring_)),
                                     hovertemplate="Long sleep: %{y:.1f} h in bed incl. awake time<extra></extra>"))
    fl_ = f.index[f["flare_day"].fillna(False)]
    if len(fl_):
        top_ = float(tops.max()) + 1.4 if tops.notna().any() else 10.0
        fig.add_trace(go.Scatter(x=fl_, y=[top_] * len(fl_), mode="markers", name="Flare day",
                                 marker=dict(symbol="diamond", size=10, color=WARN), hovertemplate="Flare day"))
    fig.update_layout(template="plotly_dark", paper_bgcolor=BG, plot_bgcolor=PANEL, font=dict(color=TEXT, size=12), height=340,
                      margin=dict(l=55, r=20, t=110, b=50), barmode="stack", bargap=0.25, hovermode="x unified",
                      hoverlabel=dict(bgcolor="#0e1217"), legend=dict(orientation="h", x=0, xanchor="left", y=1.03, yanchor="bottom", bgcolor="rgba(0,0,0,0)", font=dict(size=12)),
                      yaxis=dict(title="hours", rangemode="tozero", gridcolor=GRID, zerolinecolor=GRID))
    fig.update_xaxes(gridcolor=GRID, showspikes=True, spikemode="across", spikesnap="cursor", spikethickness=1, spikecolor=MUTED, spikedash="dot",
                     range=x_range_recent(f),
                     rangeselector=dict(bgcolor=PANEL, activecolor=GRID, font=dict(color=TEXT), x=1, xanchor="right", y=1 + 50 / 180, yanchor="bottom",
                                        buttons=range_buttons(len(f))))
    return fig


def pace_status(f):
    """Today's pace-point verdict: (level, headline, detail, color). level: over / near / room / none."""
    last = f.index[-1]
    v, d = latest(f, "spoons", 1)
    if pd.isna(v):
        return "none", "No activity data yet today", "Pace points need Garmin heart-rate data since you woke up.", MUTED
    ceil = f.loc[d, "pace_ceiling"]
    if pd.isna(ceil) or ceil <= 0:
        return "none", f"{v:.0f} pace points so far", "No ceiling yet: it needs about a week of ordinary, non-flare days to learn yours.", MUTED
    ratio, left = v / ceil, ceil - v
    vis_p = f.attrs.get("pace_src") == "visible"
    live = (" From Visible's own pace points." + ("" if d == last else f" Your latest Visible value is from {d:%b %d}; re-import your export for today's.")) if vis_p else \
           (f" Counted since you woke, as of {f.loc[d, 'pace_asof']}." if d == last and f.loc[d, "pace_asof"] else "")
    vis_lim = f.attrs.get("pace_src") == "visible" and not pd.isna(f.loc[d, "vis_pace_limit"])
    low = " Your ceiling is lowered today because of flare signals." if (f.loc[d, "flare_status"] in FLARE_CEILING and not vis_lim) else ""
    over_min = f.loc[d, "min_over"]
    ov_txt = f" About {over_min:.0f} minutes were in the over-exertion zone, which costs {OVEREXERT_MULT:.0f}x." if not pd.isna(over_min) and over_min >= 10 else ""
    if ratio > 1.0:
        return "over", "OVERDOING IT. REST!", f"{v:.0f} points used, {ratio * 100:.0f}% of today's ceiling of {ceil:.0f} (over by {-left:.0f}). Lie down or sit quietly for the rest of the day if you can.{ov_txt}{live}{low}", ALERT
    if ratio >= 0.8:
        return "near", "Close to your limit: slow down", f"{v:.0f} of {ceil:.0f} points ({ratio * 100:.0f}%), about {left:.0f} left. Pick one more thing at most, then rest.{ov_txt}{live}{low}", WATCH
    return "room", "Room left today", f"{v:.0f} of {ceil:.0f} points ({ratio * 100:.0f}%), about {left:.0f} left. Pace yourself and stop before the ceiling.{ov_txt}{live}{low}", BETTER


PACE3 = ["#B5F2E0", "#1FB890", "#00675F"]       # Pace tab: within your points / in the ceiling range (80 to 100%) / over the ceiling
PACE_RAMP = [(0.0, (0xCD, 0xBB, 0xF7)), (1.0, (0x9B, 0x6F, 0xD9)), (1.8, (0xB3, 0x26, 0x7F))]      # yesterday: light lavender -> purple -> deep red-purple, as an hour costs more
PACE_RAMP_TODAY = [(0.0, (0xCF, 0xE8, 0xFA)), (1.0, (0x56, 0xB4, 0xE9)), (1.8, (0x0B, 0x5C, 0xA8))]  # today: pale sky blue -> blue -> deep blue


def pace_ramp(r, today=False):
    """Color for an hour that cost r times the ceiling pace: the harder the hour, the darker the color (teal for today, purple for yesterday)."""
    r = 0.0 if pd.isna(r) else max(r, 0.0)
    ramp = PACE_RAMP_TODAY if today else PACE_RAMP
    for (a, ca), (b, cb) in zip(ramp, ramp[1:]):
        if r <= b:
            t = (r - a) / (b - a)
            return "#%02X%02X%02X" % tuple(round(x + (y - x) * t) for x, y in zip(ca, cb))
    return "#%02X%02X%02X" % ramp[-1][1]


def build_pace_daily_html(f):
    """Pace tab daily chart: one bar per day, colored by how the day went against its own ceiling (within / ceiling range / over), the dashed ceiling line, and range buttons."""
    d = f[f["spoons"].notna()] if "spoons" in f else f.iloc[0:0]
    if d.empty:
        return ""
    ranges = [("1 week", 7), ("2 weeks", 14), ("30 days", 30), ("60 days", 60), ("All", 0)]
    svgs = []
    W, H, L, B = 1200, 250, 44, 26
    for k, (_, n) in enumerate(ranges):
        dd = d.tail(n) if n else d
        m = len(dd)
        vals, ce = dd["spoons"].values.astype(float), dd["pace_ceiling"].values.astype(float)
        mx = max(np.nanmax(vals), np.nanmax(ce) if np.isfinite(ce).any() else 0, 1.0) * 1.08
        bw = (W - L) / m
        Y = lambda v_: H - B - (v_ / mx) * (H - B - 10)
        bars, pts = [], []
        for i, (day, v_, c_) in enumerate(zip(dd.index, vals, ce)):
            r_ = np.nan if pd.isna(c_) or c_ <= 0 else v_ / c_
            col = "#8D96A3" if pd.isna(r_) else PACE3[0] if r_ < 0.8 else PACE3[1] if r_ <= 1.0 else PACE3[2]
            tip_ = f"{day:%a %b %d}: {v_:.0f} points" + ("" if pd.isna(r_) else f", {r_ * 100:.0f}% of that day's ceiling of {c_:.0f}")
            gap = min(4, bw * 0.25)
            bars.append(f"<rect x='{L + i * bw + gap / 2:.1f}' y='{Y(v_):.1f}' width='{max(bw - gap, 1):.1f}' height='{max(H - B - Y(v_), 0.5):.1f}' fill='{col}' rx='2'><title>{tip_}</title></rect>")
            if not pd.isna(c_):
                pts.append(f"{L + i * bw + bw / 2:.1f},{Y(c_):.1f}")
        step = 25 if mx < 160 else 50
        grid = "".join(f"<line x1='{L}' x2='{W}' y1='{Y(g):.1f}' y2='{Y(g):.1f}' stroke='#232c39'/><text x='{L - 8}' y='{Y(g) + 4:.1f}' text-anchor='end' fill='#98a2b3' font-size='11'>{g}</text>" for g in range(0, int(mx), step))
        every = max(1, int(np.ceil(m / 8)))
        labs = "".join(f"<text x='{L + i * bw + bw / 2:.1f}' y='{H - 8}' text-anchor='middle' fill='#98a2b3' font-size='11'>{dd.index[i]:%b %d}</text>" for i in range(0, m, every))
        svgs.append(f"<svg class='pdc' data-r='{k}' viewBox='0 0 {W} {H}' width='100%' style='display:{'block' if k == 2 else 'none'}'>{grid}{''.join(bars)}"
                    f"<polyline points='{' '.join(pts)}' fill='none' stroke='#cfd6e0' stroke-width='1.5' stroke-dasharray='5 4'/>{labs}</svg>")
    btns = "".join(f"<button type='button' class='pdb{' on' if k == 2 else ''}' data-r='{k}' onclick=\"var p=this.closest('.pdwrap');p.querySelectorAll('.pdb').forEach(function(b){{b.classList.toggle('on',b===this)}},this);p.querySelectorAll('.pdc').forEach(function(s){{s.style.display=s.dataset.r===this.dataset.r?'block':'none'}},this)\">{lab}</button>" for k, (lab, _) in enumerate(ranges))
    return (f"<div class='panel pdwrap'><div class='phtop'><div><h3 style='margin:0 0 3px;font-size:16px'>Daily pace points</h3><div class='muted' style='font-size:12.5px'>"
            f"Each bar is a day, colored by how it went: light within your points, mid teal in the ceiling range (80 to 100%), deep teal over the ceiling. "
            f"The dashed line is each day's ceiling. Hover a bar for the day.</div></div><div class='pdbs'>{btns}</div></div>{''.join(svgs)}</div>")


def build_pace_hourly_html(f):
    """Pace tab card: the day as 24 hourly bars counted from waking (today above the line, yesterday hanging below it), sleep hours in purple.
    A purple bar is taller the more minutes you were awake that hour. Sleep never counts toward pace points."""
    hrs, info = f.attrs.get("pace_hourly", {}), f.attrs.get("pace_wake", {})
    if not hrs or "pace_ceiling" not in f:
        return ""
    days = [d for d in f.index if hrs.get(d)]
    if not days:
        return ""
    today = days[-1]
    ydays = [d for d in days if d < today and (today - d).days <= 2]
    yest = ydays[-1] if ydays else None
    SL_, SLR_ = "#5E4A9E", "#8465D6"
    SLT_, SLT_R = "#2F4B86", "#4A6FBF"
    ceil = f["pace_ceiling"].get(today, np.nan)
    prev = f["pace_awake_min"].iloc[:-1].dropna().tail(14) / 60.0
    prev = prev[(prev >= 8) & (prev <= 22)]
    day_len = float(prev.median()) if len(prev) >= 3 else 16.0

    def rate(d):
        h_ = f["pace_awake_min"].get(d, np.nan) / 60.0
        v_ = f["spoons"].get(d, np.nan)
        return v_ / h_ if (not pd.isna(h_) and not pd.isna(v_) and h_ >= 1.0) else np.nan

    cp_ = ceil / day_len if not pd.isna(ceil) and day_len > 0 else np.nan

    def row(d, up):
        vals = hrs[d]
        n_aw = min(len(vals), 24)
        cells, top = [], max(max(vals + [0.0]), (max(hrs[yest]) if yest is not None else 0), 3.0, 1.15 * (cp_ if not pd.isna(cp_) else 0))
        w = (info.get(d) or {}).get("wake")
        for i in range(24):
            rad = "2px 2px 0 0" if up else "0 0 2px 2px"
            if i < n_aw:
                v_ = vals[i]
                clk = f" (about {fmt12(w + dt.timedelta(hours=i))})" if w else ""
                tip_ = f"hour {i + 1} after waking{clk}: {v_:.1f} points"
                if v_ <= 0:
                    cells.append(f"<i style='height:2%;background:#2a3340' title=\"{tip_}\"></i>")
                else:
                    col = pace_ramp(v_ / cp_ if not pd.isna(cp_) else v_ / max(top * 0.5, 0.1), today=up)
                    cells.append(f"<i style='height:{max(v_ / top * 100, 3):.0f}%;background:{col};border-radius:{rad}' title=\"{tip_}\"></i>")
                continue
            sl = info.get(d) or {}
            k = i - n_aw
            if sl.get("sleep_h") and k < int(np.ceil(sl["sleep_h"])):
                ap = sl.get("awake_per_hour")
                m_ = ap.get(k, 0.0) if ap is not None else None
                hgt = 30 if m_ is None else 18 + min(m_, 60) / 60 * 82
                col = (SLT_R if (m_ or 0) >= 15 else SLT_) if up else (SLR_ if (m_ or 0) >= 15 else SL_)       # today's sleep is blue, yesterday's is purple
                tip_ = "asleep" + ("" if m_ is None else f", {m_:.0f} min awake this hour")
                cells.append(f"<i style='height:{hgt:.0f}%;background:{col};border-radius:{rad}' title=\"{tip_}\"></i>")
            elif up:
                cells.append("<i class='e'></i>")
            else:
                cells.append("<i></i>")
        cd_ = f["pace_ceiling"].get(d, np.nan) / day_len if day_len > 0 else np.nan
        line = ""
        if not pd.isna(cd_) and cd_ > 0:
            pos = min(cd_ / top * 100, 98)
            line = (f"<b class='cl' style='{'bottom' if up else 'top'}:{pos:.0f}%' title=\"that day's ceiling pace: {cd_:.1f} points an hour\">"
                    f"<em>{cd_:.1f}/h</em></b>")
        return f"<div class='phr{' up' if up else ''}'>{''.join(cells)}{line}</div>"

    def aw_h(d):
        a_ = f["pace_awake_min"].get(d, np.nan) / 60.0
        return "" if pd.isna(a_) else f" · {a_:.1f} h awake"
    t_val = f["spoons"].get(today, np.nan)
    y_val = f["spoons"].get(yest, np.nan) if yest is not None else np.nan
    slept = (info.get(yest) or {}).get("sleep_h") if yest is not None else None
    t_lab = f"{t_val:.1f}{aw_h(today)}" if not pd.isna(t_val) else ""
    y_lab = (f"{y_val:.0f}{aw_h(yest)}" if not pd.isna(y_val) else "") + (f" · slept {slept:.1f} h" if slept else "")
    r_t, r_y = rate(today), rate(yest) if yest is not None else np.nan
    cp = ceil / day_len if not pd.isna(ceil) and day_len > 0 else np.nan
    pph = "".join(f"<span>{lab} <b>{v_:.1f}</b></span>" for lab, v_ in (("today", r_t), ("yesterday", r_y), ("ceiling pace", cp)) if not pd.isna(v_))
    pph_html = f"<div class='pph2'><em>PACE PER HOUR</em>{pph}</div>" if pph else ""
    return (f"<div class='panel phc'><div class='phtop'><div><h3>Pace points by hour</h3><div class='muted' style='font-size:12.5px'>Each bar is one hour, "
            f"starting from when you woke up. The darker the color, the harder the hour. Deep purple is sleep: the taller the bar, the more minutes you were awake that hour. "
            f"<b style='color:var(--text);font-weight:600'>Sleep never counts toward your daily pace points.</b></div></div>{pph_html}</div>"
            f"<div class='phbox'><div class='phl'><div class='t1'><div class='muted'>{t_lab}</div><b>Today</b></div>"
            f"<div class='t2'><b>Yesterday</b><div class='muted'>{y_lab}</div></div></div>"
            f"<div>{row(today, True)}{row(yest, False) if yest is not None else ''}</div></div></div>")


def build_exertion_html(f):
    """Garmin's intensity minutes so far today against a usual and a heavy day, plus yesterday and the last 7 days.
    Garmin counts a moderate minute once and a vigorous minute twice. Today is partial and says so."""
    if "imin" not in f or not f["imin"].notna().any():
        return ("<div class='panel muted'>No intensity minutes saved yet. They come from the same Garmin summary as your steps and are filled in "
                "on your next Garmin pull.</div>")
    tv = f["imin"].iloc[-1]
    prev = f["imin"].iloc[:-1].dropna()
    if len(prev) >= 7 and float(prev.max()) == 0 and (pd.isna(tv) or tv == 0):
        return ("<div class='panel'><div style='font-size:16px;margin-bottom:8px'><b>No intensity minutes recorded</b> in the last "
                f"{len(prev)} days, including today.</div>"
                "<div class='muted' style='font-size:13px;line-height:1.5'>Garmin only counts a minute when your heart rate and movement stay in a moderate or vigorous range for a stretch, "
                "so on very low-step days a zero is expected. It can also mean your watch is not sending the number. To check, open Garmin Connect and look at the Intensity Minutes card "
                "on a day you were more active. If it shows a number there but this panel stays at zero, the app is not reading it from your watch: please report it on the project's GitHub page. "
                "Your pace points above are separate and still work from your heart rate.</div></div>")
    usual = float(prev.median()) if len(prev) >= 7 else np.nan
    heavy = float(prev.quantile(0.75)) if len(prev) >= 7 else np.nan
    yv = f["imin"].iloc[-2] if len(f) > 1 else np.nan
    wk = f["imin"].iloc[-8:-1].dropna()
    scale = max([x for x in (heavy * 1.6 if not pd.isna(heavy) else 0, (tv if not pd.isna(tv) else 0) + 5, 30) if not pd.isna(x)])
    head = ("<b>" + (f"{int(tv)}" if not pd.isna(tv) else "no data yet") + "</b> intensity minutes so far today")
    fill = "" if pd.isna(tv) else f"<i class='ex-fill' style='width:{min(tv / scale, 1) * 100:.0f}%;background:{SCORE_POOR if (not pd.isna(heavy) and tv > heavy) else '#7d6fd6'}'></i>"
    marks = ""
    if not pd.isna(usual):
        marks += f"<span class='ex-mk' style='left:{usual / scale * 100:.0f}%;border-color:#e4e2dc'></span>"
    if not pd.isna(heavy):
        marks += f"<span class='ex-mk' style='left:{heavy / scale * 100:.0f}%;border-color:{SCORE_POOR}'></span>"
    key = []
    if not pd.isna(usual):
        key.append(f"<span style='color:#e4e2dc'>|</span> a usual full day ({usual:.0f})")
    if not pd.isna(heavy):
        key.append(f"<span style='color:{SCORE_POOR}'>|</span> a heavy day ({heavy:.0f}+)")
    facts = []
    if not pd.isna(yv):
        facts.append(f"Yesterday: {int(yv)}")
    if len(wk):
        facts.append(f"Last 7 days average: {wk.mean():.0f}")
    return (f"<div class='panel'><div style='font-size:16px;margin-bottom:14px'>{head}</div>"
            f"<div class='ex-bar'>{fill}{marks}</div>"
            f"<div class='muted' style='margin-top:12px;font-size:13px'>{' &nbsp; '.join(key)}</div>"
            f"<div class='muted' style='margin-top:4px;font-size:13px'>{' &nbsp; '.join(facts)}</div>"
            f"<div class='muted' style='margin-top:12px;font-size:12px;line-height:1.5'>Garmin's own count of moderate and vigorous activity from your wrist heart rate and movement "
            f"(a vigorous minute counts twice). It is separate from the pace points above: pace points are measured against your resting heart rate, intensity minutes against fixed thresholds, "
            f"so the two can disagree. Today is not finished, and Garmin updates after your watch syncs. A usual day is your median day; a heavy day is heavier than three quarters of your days.</div></div>")


def build_pace_gauge(f):
    """Half-circle gauge of today's pace points against the ceiling: light under 80%, teal 80 to 100%, dark teal over. The needle sweeps in slowly."""
    v, d = latest(f, "spoons", 1)
    if pd.isna(v):
        return ""
    ceil = f.loc[d, "pace_ceiling"]
    if pd.isna(ceil) or ceil <= 0:
        return ""
    scale = max(ceil * 1.5, v * 1.08)
    cx, cy, r = 130, 124, 96

    def pt(val, rad=r):
        a = math.pi * (1 - min(max(val / scale, 0), 1))
        return cx + rad * math.cos(a), cy - rad * math.sin(a)

    def arc(a, b, col, w=18, op=1.0):
        if b <= a:
            return ""
        (x1, y1), (x2, y2) = pt(a), pt(b)
        large = 0
        return f"<path d='M{x1:.1f} {y1:.1f} A{r} {r} 0 {large} 1 {x2:.1f} {y2:.1f}' fill='none' stroke='{col}' stroke-width='{w}' stroke-opacity='{op}'/>"
    zones = [(0, 0.8 * ceil, PACE3[0]), (0.8 * ceil, ceil, PACE3[1]), (ceil, scale, PACE3[2])]
    track = "".join(arc(a, b, c) for a, b, c in zones)          # all three zones at full color, so the needle reads against what each zone is
    used = ""
    ang = 180 * min(v / scale, 1)
    tx, ty = pt(ceil, r + 16)
    ix, iy = pt(ceil, r - 14)
    pct = v / ceil * 100
    col = "#E6E9EE"
    return (f"<svg class='pgauge' viewBox='0 0 260 196' role='img' aria-label='Pace points {v:.0f} of {ceil:.0f}'>{track}{used}"
            f"<line x1='{ix:.1f}' y1='{iy:.1f}' x2='{tx:.1f}' y2='{ty:.1f}' stroke='#e4e2dc' stroke-width='2.5'/>"
            f"<g class='pg-needle' style='--a:{ang:.1f}deg'><line x1='{cx}' y1='{cy}' x2='{cx - r + 6}' y2='{cy}' stroke='#e4e2dc' stroke-width='3.5' stroke-linecap='round'/></g>"
            f"<circle cx='{cx}' cy='{cy}' r='7' fill='#e4e2dc'/>"
            f"<text x='{cx}' y='{cy + 42}' text-anchor='middle' font-size='30' font-weight='700' fill='{col}'>{v:.0f}</text>"
            f"<text x='{cx}' y='{cy + 62}' text-anchor='middle' font-size='12' fill='#9aa5b4'>of {ceil:.0f} points ({pct:.0f}%)</text>"
            f"<text x='{pt(0)[0]:.0f}' y='{cy + 18}' text-anchor='middle' font-size='11' fill='#9aa5b4'>0</text>"
            f"<text x='{tx:.0f}' y='{ty - 6:.0f}' text-anchor='middle' font-size='11' fill='#e4e2dc'>ceiling</text></svg>")


def build_pace_figure(f):
    """Pace points per day as stacked bars like the sleep chart: activity zone plus over-exertion, the daily ceiling, and a status dot above each bar."""
    if not f["spoons"].notna().any():
        return None
    x = f.index
    fig = go.Figure()
    if f.attrs.get("pace_src") == "visible":
        fig.add_trace(go.Bar(x=x, y=f["pace_act"], name="Pace points (Visible)", marker_color=BETTER, hovertemplate="Visible pace points %{y:.1f}"))
    else:
        fig.add_trace(go.Bar(x=x, y=f["pace_act"], name="Activity zone", marker_color=BETTER, customdata=f["min_act"],
                             hovertemplate="Activity %{y:.1f} pts (%{customdata:.0f} min)"))
    if f.attrs.get("pace_src") != "visible":
        fig.add_trace(go.Bar(x=x, y=f["pace_over"], name="Over-exertion (costs %dx)" % OVEREXERT_MULT, marker_color=ALERT, customdata=f["min_over"],
                             hovertemplate="Over-exertion %{y:.1f} pts (%{customdata:.0f} min)"))
    fig.add_trace(go.Scatter(x=x, y=f["pace_ceiling"], mode="lines+markers", name="Daily ceiling", line=dict(color=TEXT, width=1.5, dash="dash"),
                             marker=dict(size=4, color=TEXT), hovertemplate="ceiling %{y:.1f}"))
    tot = f["spoons"]
    ratio = tot / f["pace_ceiling"].where(f["pace_ceiling"] > 0)
    dot = [MUTED if pd.isna(r) else ALERT if r > 1.0 else WATCH if r >= 0.8 else BETTER for r in ratio]
    top = pd.concat([tot, f["pace_ceiling"]], axis=1).max(axis=1)
    tips = [("no ceiling yet" if pd.isna(r) else f"{r * 100:.0f}% of ceiling" + (": OVERDID IT" if r > 1.0 else ": close to limit" if r >= 0.8 else "")) for r in ratio]
    fig.add_trace(go.Scatter(x=x, y=top + max(float(top.max()) * 0.06, 1.5), mode="markers", name="Status", showlegend=False,
                             marker=dict(size=9, color=dot, line=dict(width=0)), customdata=tips, hovertemplate="%{customdata}"))
    lv = pace_status(f)
    if lv[0] == "over":
        fig.add_annotation(x=x[-1], y=float(top.iloc[-1]) + max(float(top.max()) * 0.2, 4), text="REST!", showarrow=False,
                           font=dict(color=ALERT, size=15, family="Segoe UI, sans-serif"))
    fig.update_layout(template="plotly_dark", paper_bgcolor=BG, plot_bgcolor=PANEL, font=dict(color=TEXT, size=12), height=340,
                      margin=dict(l=55, r=20, t=110, b=50), barmode="stack", bargap=0.25, hovermode="x unified",
                      hoverlabel=dict(bgcolor="#0e1217"), legend=dict(orientation="h", x=0, xanchor="left", y=1.03, yanchor="bottom", bgcolor="rgba(0,0,0,0)", font=dict(size=12)),
                      yaxis=dict(title="pace points", rangemode="tozero", gridcolor=GRID, zerolinecolor=GRID))
    fig.update_xaxes(gridcolor=GRID, showspikes=True, spikemode="across", spikesnap="cursor", spikethickness=1, spikecolor=MUTED, spikedash="dot",
                     range=x_range(f), rangeselector=dict(bgcolor=PANEL, activecolor=GRID, font=dict(color=TEXT), x=1, xanchor="right", y=1 + 50 / 180,
                                                          yanchor="bottom", buttons=range_buttons(len(f))))
    return fig


def sleep_label(v):
    v = int(v)
    return f"{SLEEP_LABELS[v]} ({v})" if v in SLEEP_LABELS else f"code {v}"


def build_figure(f):
    panels = []
    if f["strain"].notna().any():
        panels.append(("strain", "Daily strain: 0 is your usual; higher means your body is working harder (from your body signals only; flare status is shown separately). Orange bars are 1.5 or more (clearly off)"))
    if f["stability"].notna().any():
        panels.append(("stability", "Stability (1 to 5, higher is steadier). Solid = Visible's own score, striped = estimated by the app. Orange = 2 or lower"))
    ev_any = bool(f["flare_day"].any() or (TRACK_PERIOD and (f["period"] == 1).any()) or (f["p_change"] < PRESSURE_DROP_HPA).any())
    if ev_any:
        panels.append(("events", "Events: flare days, period days (open circle = estimated from your logs), pressure drops of 3 hPa or more"))
    if f["sleep_h"].notna().any():
        panels.append(("sleep", "Sleep: hours by stage (deep at the bottom of the sleep part, awake time under it; lighter yellow = restless minutes found from movement). Hover for the sleep score"))
    if f["bed_h"].notna().any() and f["wake_h"].notna().any():
        panels.append(("bedtime", "Sleep timing: each bar runs from bedtime to wake time"))
    if f["spoons"].notna().any():
        panels.append(("pace", "Pace points per day against your ceiling (dashed line). Red = over-exertion points"))
    if "symptoms" in f and f["symptoms"].notna().sum() >= 3:
        panels.append(("symptoms", "Symptoms (0 to 10, the average of what you logged that day; lower is better)"))
    if "mood" in f and f["mood"].notna().sum() >= 3:
        panels.append(("mood", "Mood (1 to 5, higher is better)"))
    if f["rhr"].notna().any():
        panels.append(("rhr", "Resting heart rate (bpm)" + (". Dot size = Garmin intensity minutes that day, amber = heavy day, ring = against your usual, hollow = today" if ("imin" in f and f["imin"].notna().sum() >= 7) else "")))
    if f["hrv"].notna().any():
        hs = f.attrs.get("hrv_src")
        panels.append(("hrv", {"estimate": "Overnight HRV estimate (index, 50 = your typical night, higher is better)",
                               "visible": "HRV from Visible (ms), higher is better. Hollow markers = estimated from overnight watch data on days with no Visible reading. Gray band = your flare-resistant normal range"}.get(hs, "Overnight HRV (ms), higher is better")))
    if f["stress"].notna().any():
        panels.append(("stress", "Average stress (0 to 100)"))
    if "resp" in f and f["resp"].notna().any():
        panels.append(("resp", "Breathing rate (breaths per minute, from the watch's sleep data)"))
    if f["steps"].notna().sum() >= 14 and "steps_z" in f:
        panels.append(("steps", "Steps per day (gray band = your usual range; a day far above it can be a flare trigger, so it is colored as a caution; today is only partly counted)"))

    if f["p_change"].notna().any():
        panels.append(("pressure", "Barometric pressure change from the day before (hPa)"))
    if f["stand_hr_rise"].notna().any():
        panels.append(("stand", "Standing test: heart-rate rise after 10 minutes standing (bpm). 30+ is the adult POTS threshold"))
    if not panels:
        return go.Figure()
    n = len(panels)
    fig = make_subplots(rows=n, cols=1, shared_xaxes=True, vertical_spacing=0.035,
                        subplot_titles=[t for _, t in panels],
                        row_heights=[1.3 if k in ("strain", "sleep", "bedtime") else 0.62 if k == "events" else 1 for k, _ in panels])
    for a in fig.layout.annotations:
        a.update(x=0, xanchor="left", font=dict(size=13, color=TEXT))
    fig.update_xaxes(gridcolor=GRID, showspikes=True, spikemode="across", spikesnap="cursor", spikethickness=1,
                     spikecolor=MUTED, spikedash="dot")
    fig.update_yaxes(gridcolor=GRID, zerolinecolor=GRID)
    x = f.index

    def add(tr, row):
        fig.add_trace(tr, row=row, col=1)

    def band(row, base, lo, hi, color="rgba(141,150,163,0.14)"):
        add(go.Scatter(x=x, y=hi, mode="lines", line=dict(width=0), hoverinfo="skip", showlegend=False), row)
        add(go.Scatter(x=x, y=lo, mode="lines", line=dict(width=0), fill="tonexty",
                       fillcolor=color, hoverinfo="skip", showlegend=False), row)
        add(go.Scatter(x=x, y=base, mode="lines", line=dict(color=MUTED, width=1.5, dash="dot"), name="your usual",
                       hovertemplate="%{y:.1f}", showlegend=False), row)

    for row, (key, _) in enumerate(panels, start=1):
        if key == "strain":
            cols = [MUTED if pd.isna(v) else ALERT if v >= 2.5 else WARN if v >= 1.5 else "#7F90A8" for v in f["strain"]]
            add(go.Bar(x=x, y=f["strain"], marker_color=cols, name="Strain", hovertemplate="%{y:+.1f} SD",
                       showlegend=False), row)
            fig.add_hline(y=1.5, line=dict(color=WARN, width=1, dash="dot"), row=row, col=1)
            fig.update_yaxes(zeroline=True, zerolinecolor=TEXT, zerolinewidth=1, row=row, col=1)
        elif key == "sleep":
            sc_all = f["sleep_score"].where(f["sleep_score"].notna(), estimate_sleep_scores(f))
            has_st = f["deep_h"].notna()
            tips = ["" if pd.isna(v) else f"sleep score {int(v)}" for v in sc_all]
            add(go.Bar(x=x, y=f["awake_watch_h"].where(has_st), marker_color=STAGE_COL["awake"], name="Awake", customdata=tips, hovertemplate="Awake %{y:.1f} h | %{customdata}", showlegend=False), row)
            add(go.Bar(x=x, y=f["restless_h"].where(has_st & (f["restless_h"] > 0)), marker=dict(color=STAGE_COL["awake"], opacity=0.4), name="Restless", hovertemplate="Restless %{y:.1f} h", showlegend=False), row)
            add(go.Bar(x=x, y=f["deep_h"], marker_color=STAGE_COL["deep"], name="Deep", hovertemplate="Deep %{y:.1f} h", showlegend=False), row)
            add(go.Bar(x=x, y=f["light_h"], marker_color=STAGE_COL["light"], name="Light", hovertemplate="Light %{y:.1f} h", showlegend=False), row)
            if f.attrs.get("has_rem"):
                add(go.Bar(x=x, y=f["rem_h"], marker_color=STAGE_COL["rem"], name="REM", hovertemplate="REM %{y:.1f} h", showlegend=False), row)
            add(go.Bar(x=x, y=f["sleep_h"].where(~has_st), marker_color=MUTED, name="Sleep (no stages)", customdata=tips,
                       hovertemplate="%{y:.1f} h, no stage data | %{customdata}", showlegend=False), row)
            fig.update_yaxes(title_text="hours", row=row, col=1)
        elif key == "bedtime":
            bed, wake = f["bed_h"], f["wake_h"] + (24 - SLEEP_DAY_START)
            ok_ = bed.notna() & wake.notna() & (wake > bed)
            add(go.Bar(x=x, y=bed.where(ok_), marker=dict(color="rgba(0,0,0,0)"), hoverinfo="skip", showlegend=False, name="before bed"), row)      # invisible spacer so the visible bar starts at bedtime
            add(go.Bar(x=x, y=(wake - bed).where(ok_), marker_color=STAGE_COL["light"], name="In bed", showlegend=False,
                       customdata=[("" if not o else f"{b_} to {w_}") for o, b_, w_ in zip(ok_, f["bed"], f["wake"])], hovertemplate="%{customdata}"), row)
            rec_ = ok_ & (f.index >= f.index[-1] - pd.Timedelta(days=60))      # sized to the last 60 days so one very long old night does not squash the rest
            if not rec_.any():
                rec_ = ok_
            lo_, hi_ = float(bed[rec_].min()) - 0.5, min(float(wake[rec_].max()) + 0.5, 24.0)
            ticks = [t for t in range(0, 25, 2) if lo_ <= t <= hi_]
            if len(ticks) > 5:
                ticks = ticks[::2]
            labs = [("%d %s" % ((18 + t - 1) % 12 + 1, "PM" if (18 + t) % 24 >= 12 else "AM")) for t in ticks]
            fig.update_yaxes(range=[hi_, lo_], tickvals=ticks, ticktext=labs, row=row, col=1)       # earlier times at the top, later at the bottom
        elif key == "pace":
            if f.attrs.get("pace_src") == "visible":
                add(go.Bar(x=x, y=f["pace_act"], marker_color=BETTER, name="Pace points", hovertemplate="%{y:.1f} pts", showlegend=False), row)
            else:
                add(go.Bar(x=x, y=f["pace_act"], marker_color=BETTER, name="Activity zone", hovertemplate="Activity %{y:.1f} pts", showlegend=False), row)
                add(go.Bar(x=x, y=f["pace_over"], marker_color=ALERT, name="Over-exertion", hovertemplate="Over-exertion %{y:.1f} pts", showlegend=False), row)
            add(go.Scatter(x=x, y=f["pace_ceiling"], mode="lines+markers", line=dict(color=TEXT, width=1.5, dash="dash"), marker=dict(size=4, color=TEXT),
                           name="Ceiling", hovertemplate="ceiling %{y:.1f}", showlegend=False), row)
        elif key == "symptoms":
            sy = f["symptoms"]
            add(go.Bar(x=x, y=sy, marker_color=[MUTED if pd.isna(v) else ALERT if v >= 7 else WARN if v >= 4 else "#7F90A8" for v in sy], name="Symptoms",
                       hovertemplate="%{y:.1f} / 10", showlegend=False), row)
            fig.update_yaxes(range=[0, 10], row=row, col=1)
        elif key == "mood":
            add(go.Scatter(x=x, y=f["mood"], mode="lines+markers", line=dict(color="#7F90A8", width=1.5), marker=dict(size=7, color=BETTER), connectgaps=False,
                           name="Mood", hovertemplate="%{y:.0f} / 5", showlegend=False), row)
            fig.update_yaxes(range=[0.5, 5.5], dtick=1, row=row, col=1)
        elif key == "resp":
            add(go.Scatter(x=x, y=f["resp"], mode="lines+markers", line=dict(color="#7F90A8", width=1.5), marker=dict(size=6, color=BETTER), connectgaps=False,
                           name="Breathing rate", hovertemplate="%{y:.1f} breaths/min", showlegend=False), row)
        elif key == "stability":
            stv = f["stability"]
            est_ = (f["stab_src"] != "visible").values
            cols = [MUTED if pd.isna(v) else WARN if v <= 2 else "#7F90A8" for v in stv]
            recent_ = np.arange(len(stv)) >= len(stv) - 30
            txt = [("" if pd.isna(v) or not r_ else f"{int(v)}") for v, r_ in zip(stv, recent_)]
            add(go.Bar(x=x, y=stv, marker=dict(color=cols, pattern=dict(shape=["/" if e_ else "" for e_ in est_], bgcolor=PANEL, size=5, solidity=0.45)),
                       text=txt, textposition="outside", textfont=dict(size=10, color=TEXT), cliponaxis=False,
                       customdata=["estimated by the app" if e_ else "Visible's score" for e_ in est_],
                       name="Stability", hovertemplate="%{y:.0f}/5 (%{customdata})", showlegend=False), row)
            fig.update_yaxes(range=[0, 5.9], dtick=1, row=row, col=1)
        elif key == "nap":
            add(go.Bar(x=x, y=f["nap_min"], marker_color=WARN, customdata=f["nap_first"],
                       hovertemplate="%{y:.0f} min, from about %{customdata}", name="Nap", showlegend=False), row)
        elif key in ("rhr", "hrv", "stress", "steps"):
            sign = -1 if key in ("hrv", "steps") else 1
            cols = [(zone(abs(v) if key == "steps" else sign * v)[1]) if not pd.isna(v) else MUTED for v in f[key + "_z"]]     # steps: a much bigger day than usual is a caution too, not a win
            band(row, f[key + "_base"], f[key + "_lo"], f[key + "_hi"])
            hollow = f["hrv_filled"].values if key == "hrv" and "hrv_filled" in f else np.zeros(len(f), dtype=bool)
            if key == "rhr" and "imin" in f and f["imin"].notna().sum() >= 7:
                # intensity overlay: dot size = Garmin intensity minutes, amber = a heavy day (top quarter of your days),
                # ring color = resting HR against your usual, hollow = today (not finished)
                im_ = f["imin"]
                heavy_ = float(im_.iloc[:-1].dropna().quantile(0.75))
                n_ = len(f)
                sizes = [7.0 if pd.isna(v) else float(np.clip(7 + v * 0.3, 7, 24)) for v in im_]
                fills = ["rgba(0,0,0,0)" if i == n_ - 1 else (MUTED if pd.isna(v) else "#e3b341" if v > heavy_ else "#7d6fd6") for i, v in enumerate(im_)]
                rings = ["#cfc8ff" if i == n_ - 1 else cols[i] for i in range(n_)]
                tips_ = ["" if pd.isna(v) else f"| {int(v)} intensity min" + (" so far (day not over)" if i == n_ - 1 else " (heavy day)" if v > heavy_ else "")
                         for i, v in enumerate(im_)]
                add(go.Scatter(x=x, y=f[key], mode="lines+markers", line=dict(color="rgba(228,226,220,0.35)", width=1),
                               marker=dict(size=sizes, color=fills, line=dict(width=[2.4 if i == n_ - 1 else 1.8 for i in range(n_)], color=rings)),
                               customdata=tips_, name="Resting HR", connectgaps=False, hovertemplate="%{y:.0f} bpm %{customdata}", showlegend=False), row)
            else:
                add(go.Scatter(x=x, y=f[key], mode="lines+markers", line=dict(color="rgba(228,226,220,0.35)", width=1),
                               marker=dict(size=7, color=[("rgba(0,0,0,0)" if h_ else c_) for c_, h_ in zip(cols, hollow)],
                                           line=dict(width=[1.6 if h_ else 0 for h_ in hollow], color=cols)),
                               customdata=["estimated from overnight data" if h_ else "Visible reading" if key == "hrv" else "" for h_ in hollow],
                               name={"rhr": "Resting HR", "hrv": "HRV", "stress": "Stress", "steps": "Steps"}[key],
                               connectgaps=False, hovertemplate="%{y:.0f} %{customdata}" if key == "hrv" else "%{y:.0f}", showlegend=False), row)
        elif key == "spoons":
            add(go.Bar(x=x, y=f["pace_act"], name="Activity zone", marker_color=WATCH, customdata=f["min_act"],
                       hovertemplate="Activity %{y:.1f} pts (%{customdata:.0f} min)", showlegend=False), row)
            add(go.Bar(x=x, y=f["pace_over"], name="Over-exertion", marker_color=ALERT, customdata=f["min_over"],
                       hovertemplate="Over-exertion %{y:.1f} pts (%{customdata:.0f} min)", showlegend=False), row)
            add(go.Scatter(x=x, y=f["pace_ceiling"], mode="lines", line=dict(color=TEXT, width=1.5, dash="dash"),
                           name="rough ceiling", hovertemplate="ceiling %{y:.1f}", showlegend=False), row)
        elif key == "events":
            rows_ = [("Flare", 3, "diamond", WARN, f["flare_day"].fillna(False).values, None),
                     ("Period", 2, "circle", PHASE_COLORS["Menstrual"], (f["period"] == 1).values, f["period_est"].values),
                     ("Pressure drop", 1, "triangle-down", "#AAB4C0", (f["p_change"] < PRESSURE_DROP_HPA).fillna(False).values, None)]
            if not TRACK_PERIOD:
                rows_ = [r_ for r_ in rows_ if r_[0] != "Period"]          # cycle tracking off: no period row in the events strip
            for name, yv, sym, col, mask, est_ in rows_:
                if not mask.any():
                    continue
                full = mask if est_ is None else mask & ~est_
                for sel, symbol, fill in ((full, sym, col), (mask & est_ if est_ is not None else np.zeros(len(mask), bool), sym + "-open", col)):
                    if not sel.any():
                        continue
                    tips_ = [f"{name}" + (f" ({f.loc[d, 'phase']}, cycle day {int(f.loc[d, 'cycle_day'])})" if name == "Period" and pd.notna(f.loc[d, 'cycle_day']) else "")
                             + (f": {f.loc[d, 'flare_why']}" if name == "Flare" and f.loc[d, 'flare_why'] else "")
                             + (f": {f.loc[d, 'p_change']:+.1f} hPa" if name == "Pressure drop" else "")
                             + (" (estimated)" if symbol.endswith("-open") else "") for d in f.index[sel]]
                    if name == "Period":                                   # a plain red circle (the emoji drop did not render on every system)
                        add(go.Scatter(x=x[sel], y=[yv] * int(sel.sum()), mode="markers", name=name, showlegend=False,
                                       marker=dict(symbol="circle", size=11, color=PERIOD_RED, line=dict(width=0)),
                                       opacity=0.45 if symbol.endswith("-open") else 1.0,
                                       customdata=tips_, hovertemplate="%{customdata}"), row)
                        continue
                    add(go.Scatter(x=x[sel], y=[yv] * int(sel.sum()), mode="markers", name=name, showlegend=False,
                                   marker=dict(symbol=symbol, size=11, color=fill, line=dict(width=2, color=fill)),
                                   customdata=tips_, hovertemplate="%{customdata}"), row)
            fig.update_yaxes(range=[0.4, 3.6], tickvals=[1, 2, 3], ticktext=["Pressure", "Period", "Flare"], showgrid=False, row=row, col=1)
        elif key == "pressure":
            cols = ["#E4E2DC" if v < PRESSURE_DROP_HPA else "#9AA5B4" if v < -2 else "#4a5666" for v in f["p_change"].fillna(0)]
            add(go.Bar(x=x, y=f["p_change"], marker_color=cols, name="Pressure change", hovertemplate="%{y:+.1f} hPa",
                       showlegend=False), row)

        elif key == "symptoms":
            cols = [MUTED if pd.isna(v) else BETTER if v <= 3 else WATCH if v <= 6 else ALERT for v in f["symptoms"]]
            add(go.Bar(x=x, y=f["symptoms"], marker_color=cols, name="Symptoms", customdata=f["tip"],
                       hovertemplate="%{y:.1f}/10 %{customdata}", showlegend=False), row)
            pem = f["pem"] == 1
            add(go.Scatter(x=x[pem], y=[10.8] * int(pem.sum()), mode="markers", marker=dict(symbol="diamond", size=9, color=ALERT),
                           name="PEM day", hovertemplate="PEM day", showlegend=False), row)
            fig.update_yaxes(range=[0, 11.5], row=row, col=1)
        elif key == "stand":
            add(go.Scatter(x=x, y=f["stand_hr_rise"], mode="lines+markers", line=dict(color="rgba(228,226,220,0.35)", width=1),
                           marker=dict(size=8, color=[WARN if v >= 30 else BETTER for v in f["stand_hr_rise"].fillna(0)]),
                           name="Standing HR rise", connectgaps=True, hovertemplate="+%{y:.0f} bpm", showlegend=False), row)
            fig.add_hline(y=30, line=dict(color=WARN, width=1, dash="dash"), row=row, col=1)

    fig.update_layout(template="plotly_dark", paper_bgcolor=BG, plot_bgcolor=PANEL, font=dict(color=TEXT, size=12),
                      height=140 * n + 220, margin=dict(l=55, r=20, t=120, b=40), barmode="stack", bargap=0.25,
                      hovermode="x unified", hoverlabel=dict(bgcolor="#0e1217"))
    fig.update_xaxes(range=[(f.index[-1] - pd.Timedelta(days=14) - pd.Timedelta(hours=12)).isoformat(), (f.index[-1] + pd.Timedelta(hours=12)).isoformat()])   # opens on the last 2 weeks; the range buttons go back further
    fig.update_xaxes(rangeselector=dict(bgcolor=PANEL, activecolor=GRID, font=dict(color=TEXT),
                     x=1, xanchor="right", y=1 + 60 / (140 * n + 60), yanchor="bottom", buttons=range_buttons(len(f))), row=1, col=1)
    return fig


# ----------------------------------------------------------------- html pieces
def _flare_col(a):
    """Flare score colors: 4 or more is a severe flare day (very dark red), 3 a strong one (red), 2 a flare day (orange), 1 is a sign (yellow), 0 is quiet (light blue, like every other normal day)."""
    return FLARE_SEVERE_COLOR if a >= 4 else ALERT if a >= 3 else WARN if a >= 2 else WATCH if a >= 1 else TYPICAL


def _spark_tip(series, k, a, base, flare=False):
    """Hover text for one day on a small Today-card graph: the date, that day's value and your usual."""
    try:
        ser = series if isinstance(series, pd.Series) else pd.Series(series)
        d_ = ser.iloc[-14:].index[k]
        day = f"{d_:%b %d}" if hasattr(d_, "strftime") else f"day {k + 1}"
    except Exception:
        day = f"day {k + 1}"
    fmt = (lambda v: f"{v:.0f}" if abs(v - round(v)) < 0.05 else f"{v:.1f}")
    if flare:
        return f"{day}: flare score {fmt(a)} of 5"
    return f"{day}: {fmt(a)} (your usual {fmt(base)})"


def _spark_data(series, fixed=None, base_to=None):
    ser = pd.Series(series, dtype=float) if not isinstance(series, pd.Series) else series.astype(float)
    t = ser.iloc[-14:]
    if t.notna().sum() < 2:
        return None
    if fixed:
        return t.to_numpy(), fixed[0], fixed[1]
    prior = ser.iloc[:-1].dropna().iloc[-30:]
    base = float(prior.median()) if len(prior) >= 3 else float(t.dropna().median())
    sd = float(prior.std()) if len(prior) >= 3 and prior.std() > 0 else (float(t.dropna().std()) or 1.0)
    if base_to is not None and not pd.isna(base_to):       # the card's own baseline, so the band, dots and hover agree with the card text
        base = float(base_to)
    return t.to_numpy(), base, sd


def long_sleep_class(f):
    """Per night: 0 = not a long night, 1 = long (LONG_SLEEP_H or more) but within or below your usual hours range (dark blue),
    2 = long AND above your usual hours range (purple). The usual range is the same one the Last sleep graph shades (30-day median, plus or minus one standard deviation)."""
    h = f["sleep_h"]
    long_ = (h >= LONG_SLEEP_H).fillna(False)
    out = long_.astype(int)
    try:
        d = _spark_data(h)
        if d is not None:
            _, base, sd = d
            out = out.where(~(long_ & (h > base + sd)), 2)
    except Exception:
        pass
    return out


def _spark_special(series, special):
    """Integer array for the same last-14 window the graphs use: 0 normal, 1 long night (dark blue), 2 long night above your usual range (purple).
    `special` is a Series on the same dates from long_sleep_class. None if there is none."""
    if special is None or not isinstance(series, pd.Series):
        return None
    try:
        sp = special.reindex(series.index).fillna(0).astype(int).iloc[-14:]
        return sp.to_numpy() if (sp > 0).any() else None
    except Exception:
        return None


def _spark_bars(series, color, hb=None, special=None, marks=None, cap_sd=2.0, tall=False, base_to=None):
    flare = hb == "flare"
    if flare:
        hb = False
    """Alternative style: bars grow away from a solid line (your usual). Up is better than usual and down is worse; for resting heart rate
    and stress (lower is better) the direction is flipped, so a bar going down always means a harder day. For HRV and sleep (hb == "both")
    near your usual is healthy, so up simply means higher and orange means far from usual either way. Light blue is within your normal range."""
    d = _spark_data(series, (1.0, 1.5) if flare else None, base_to)
    if d is None:
        return ""
    t, base, sd = d
    spec = _spark_special(series, special)
    W, H, cap = 230.0, 52.0, cap_sd     # flare score: quiet days stand up a little, flare days dip below the line, deeper the worse (a 5 reaches the bottom)
    mid, half = H / 2, H / 2 - 4
    w = W / len(t)
    out = [f"<svg viewBox='0 0 230 52' preserveAspectRatio='none' class='spark'" + (" style='height:84px'" if tall else "") + f"><title>Last 14 days. The line is your usual and the faint band your normal range. "
           + (f"Magenta bars are days that were far from usual, light periwinkle within your usual range" if hb == "strain" else f"Orange bars are days that were far from usual, teal better, light blue within your usual range") + (f", dark blue a long night ({LONG_SLEEP_H:g} h or more), purple a long night above your usual range" if spec is not None else "") + ". Today is outlined.</title>"
           + f"<rect x='0' y='{mid - half / cap:.1f}' width='{W:.0f}' height='{2 * half / cap:.1f}' rx='3' fill='#ffffff' opacity='.08'/>"]
    last = len(t) - 1
    for k, a in enumerate(t):
        if np.isnan(a):
            continue
        z = (a - base) / sd
        if flare or hb == "strain":      # resting HR and stress: a bar simply stands up when the value is high (red) and dips when low (teal)
            z = -z                                       # up = better for "lower is better" measures; for the flare score a worse day dips below the line
        zc = max(-cap, min(cap, z))
        h = max(1.5, abs(zc) / cap * half)
        inside = abs(a - base) <= sd or hb is None
        col = (TYPICAL if hb is not None else "#8d96a3") if inside else (WARN if hb in ("both", "strain") else (BETTER if ((a > base) == bool(hb)) else (ALERT if hb is False else WARN)))
        if hb == "strain":
            col = STRAIN_NEAR if inside else STRAIN_FAR
        if flare:
            col = _flare_col(a)
        longn = spec is not None and int(spec[k]) > 0
        if longn:
            col = LONG_SLEEP_COLOR if int(spec[k]) == 2 else LONG_INBAND_COLOR
        if marks is not None and marks[k]:
            col = marks[k]
        y = mid - h if zc >= 0 else mid
        out.append(f"<rect x='{k * w + w * 0.12:.1f}' y='{y:.1f}' width='{w * 0.76:.1f}' height='{h:.1f}' rx='1.5' fill='{col}'"
                   + ((" stroke='#d9c2ee' stroke-width='.8'" if int(spec[k]) == 2 else " stroke='#a9c4f0' stroke-width='.8'") if longn else "") + "/>")
        if k == last:
            out.append(f"<rect x='{k * w + w * 0.12 - 1.5:.1f}' y='{y - 1.5:.1f}' width='{w * 0.76 + 3:.1f}' height='{h + 3:.1f}' rx='2.5' fill='none' stroke='#e6edf3' stroke-width='1.3'/>")
        out.append(f"<rect x='{k * w:.1f}' y='0' width='{w:.1f}' height='{H:.0f}' fill='#000' fill-opacity='0'><title>{_esc(_spark_tip(series, k, a, base, flare))}</title></rect>")
    out.append(f"<line x1='0' x2='{W:.0f}' y1='{mid}' y2='{mid}' stroke='#e6edf3' stroke-opacity='.55' stroke-width='1' vector-effect='non-scaling-stroke'/></svg>")
    return "".join(out)


def _spark_dots(series, color, hb, special=None, marks=None, base_to=None):
    flare = hb == "flare"
    if flare:
        hb = False
    """Style C: each of the last 14 days as a dot on a shaded band of your usual range. Usual days are light blue,
    unusual days are colored (teal better, orange worse); today is the large dot."""
    d = _spark_data(series, (0.75, 0.75) if flare else None, base_to)       # flare score: the shaded zone is "below the flare-day line (2)"
    if d is None:
        return ""
    t, base, sd = d
    spec = _spark_special(series, special)
    v = t[~np.isnan(t)]
    lo = min(v.min(), base - sd) - 0.4 * sd
    hi = max(v.max(), base + sd) + 0.4 * sd
    r = (hi - lo) or 1.0
    H = 64.0
    Y = lambda a: H - 6 - (a - lo) / r * (H - 12)
    W = 320.0
    w = W / len(t)
    pts = [(k * w + w / 2, Y(a)) for k, a in enumerate(t) if not np.isnan(a)]
    dot_tip = ("Magenta dots are days far from your usual either way, light periwinkle within your usual range. The large dot is today." if hb == "strain" else """Teal dots are better than usual, light blue within your usual range, orange worse (for HRV and sleep, far from usual either way is orange). The large dot is today.""")
    out = [f"<svg viewBox='0 0 {W:.0f} {H:.0f}' class='spark spd'><title>Last 14 days. The shaded band is your usual range. {dot_tip}</title>"
           f"<rect x='0' y='{Y(base + sd):.1f}' width='{W:.0f}' height='{max(Y(base - sd) - Y(base + sd), 2):.1f}' rx='4' fill='#ffffff' opacity='.08'/>"]
    last = len(t) - 1
    for k, a in enumerate(t):
        if np.isnan(a):
            continue
        if flare:
            col = _flare_col(a)
        elif abs(a - base) <= sd or hb is None:
            col = (STRAIN_NEAR if hb == "strain" else TYPICAL) if hb is not None else "#c3cad3"       # light blue = within your usual range (gray would look like missing data)
        elif hb in ("both", "strain"):      # near your usual is the healthy place: far from it either way is orange
            col = STRAIN_FAR if hb == "strain" else WARN
        else:
            col = BETTER if ((a > base) == bool(hb)) else (ALERT if hb is False else WARN)     # lower-is-better measures (resting HR, stress): above usual is red
        longn = spec is not None and int(spec[k]) > 0
        if longn:
            col = LONG_SLEEP_COLOR if int(spec[k]) == 2 else LONG_INBAND_COLOR
        if marks is not None and marks[k]:
            col = marks[k]
        out.append(f"<circle cx='{k * w + w / 2:.1f}' cy='{Y(a):.1f}' r='{6.5 if k == last else 5.0}' "
                   + (f"fill='none' stroke='{col}' stroke-width='2.6'" if k == last else f"fill='{col}'" + ((" stroke='#d9c2ee' stroke-width='1'" if int(spec[k]) == 2 else " stroke='#a9c4f0' stroke-width='1'") if longn else "")) + "/>")
        out.append(f"<rect x='{k * w:.1f}' y='0' width='{w:.1f}' height='{H:.0f}' fill='#000' fill-opacity='0'><title>{_esc(_spark_tip(series, k, a, base, flare))}</title></rect>")
    return "".join(out) + "</svg>"


def spark(series, color, hb=None, special=None, marks=None, key_html="", tall=False, base_to=None):
    """Both graph styles are drawn; a Settings choice (saved in the browser) shows one: C (dots on your usual band) or A (bars).
    `special` (optional): long_sleep_class(f); long nights are drawn dark blue, and purple when also above your usual range."""
    a, c = _spark_bars(series, color, hb, special, marks, 1.4 if tall else 2.0, tall, base_to), _spark_dots(series, color, hb, special, marks, base_to)
    if not a:
        return ""
    purple = _spark_special(series, special) is not None
    mid = "shaded = no flare day" if hb == "flare" else "shaded = your usual"
    key = (f"<div class='spk'><span><i style='background:{LONG_INBAND_COLOR}'></i>{LONG_SLEEP_H:g} h or more</span>"
           f"<span><i style='background:{LONG_SLEEP_COLOR}'></i>{LONG_SLEEP_H:g} h+ and above your usual</span></div>") if purple else ""
    return (f"<span class='spA'>{a}</span><span class='spC'>{c}</span>"
            f"<div class='spc'><span>14 days ago</span><span>{mid}</span><span>today</span></div>{key}{key_html}")


HRV_TIP = ("Tip: take your HRV with the Visible app first thing after waking, before you move around much or take medicine, "
           "with a warm, dry finger on the camera. The same routine every day makes readings comparable.")


ALERT_LEVELS = {WATCH: (1, "\U0001F514", "CAUTION", 5), WARN: (2, "\u26A0\uFE0F", "WARNING", 8), ALERT: (3, "\U0001F6D1", "ALERT", 12)}


# Clicking a Today card opens the tab that shows that signal in detail.
CARD_TABS = [("Flare status", "timeline"), ("Pace points", "pace"), ("Sleep score", "sleep"), ("Last sleep", "sleep"),
             ("HRV drop", "timeline"), ("Resting heart rate", "timeline"), ("Overnight HRV", "timeline"), ("Visible HRV", "timeline"), ("HRV", "timeline"), ("Stability", "timeline"),
             ("Strain", "timeline"), ("Stress", "timeline"), ("Cycle", "cycle"), ("Period", "cycle"), ("Daytime", "sleep"),
             ("Symptom", "timeline"), ("Pressure", "timeline")]


def pace_burn_rate(f, last, used, ceil):
    """Compares today's pace points with how fast they are being used. Rate = points per awake hour since waking; the projection runs it over
    your usual awake day (median of recent days). Returns (text, color) or ("", None) when it is too early or there is nothing to project."""
    try:
        hrs = float(f.loc[last, "pace_awake_min"]) / 60.0
        asof = f.loc[last, "pace_asof"]
        if pd.isna(hrs) or hrs < 1.0 or used <= 0 or pd.isna(ceil) or ceil <= 0 or not asof:
            return "", None
        prev = f["pace_awake_min"].iloc[:-1].dropna().tail(14) / 60.0
        prev = prev[(prev >= 8) & (prev <= 22)]
        day_len = float(prev.median()) if len(prev) >= 3 else 15.0
        rate = used / hrs
        proj = rate * max(day_len, hrs)
        left = ceil - used
        if left <= 0:
            return f"Ceiling already reached after {hrs:.0f} h awake.", ALERT
        h_to = left / rate
        hit = dt.datetime.strptime(asof, "%I:%M %p") + dt.timedelta(hours=h_to)
        remaining_day = max(day_len - hrs, 0.0)
        if h_to < remaining_day:
            return (f"Using {rate:.1f} points an hour: at this rate you hit your ceiling around {fmt12(hit)}, "
                    f"about {remaining_day - h_to:.0f} h before your usual day ends."), (ALERT if h_to < remaining_day - 3 else WARN)
        return f"Using {rate:.1f} points an hour: on track to end around {proj / ceil * 100:.0f}% of your ceiling.", BETTER
    except Exception as ex:
        log(f"Could not work out the pace-point rate: {ex}")
        return "", None


def card(title, value, unit, sub, color, sp="", hint="", tip="", badge=None, mid="", compact=False, body="", foot="", vcolor=None):
    """Summary card. Short text stays on the card; explanations (tip and hint) appear when you hover, marked by an info symbol."""
    unit_html = f"<span class='unit'>{unit}</span>" if unit else ""
    tt = " ".join(x for x in (tip, hint) if x)
    tt_attr = f" title=\"{_esc(tt, quote=True)}\"" if tt else ""
    icon = f"<span class='ci'{tt_attr}>&#9432;</span>" if tt else ""      # the explanation shows only when you hover the info symbol, not the whole card
    lv = ((badge[0], badge[1], badge[2], 5) if badge else ALERT_LEVELS.get(color))
    small = ("" + (f"color:{vcolor or color};" if (lv or vcolor) else ""))
    small = f" style=\"{small}\"" if small else ""
    lvl_attr = f" data-lv='{lv[0]}'" if lv else ""
    bw = (4 if not lv else {1: 5, 2: 8, 3: 12}.get(lv[0], 5))      # border width grows clearly with the level
    go = next((t for k, t in CARD_TABS if str(title).startswith(k)), None)
    go_attr = f" data-go='{go}' tabindex='0' role='link'" if go else ""
    if lv:
        title = f"{title}<span class='lvt'>{lv[2]}</span>"
    return (f"<div class='card{'' if sp else ' nosp'}{' has-mid' if mid else ''}{' compact' if compact else ''}{' pace2' if body else ''}{' nowide' if str(title).startswith('Pressure change') else ''}'{lvl_attr}{go_attr} style='border-left:{bw}px solid {color};--lc:{color}'>"
            + ((f"<div class='ct'>{title}</div>" + body.replace("{ICON}", icon)) if body else
               f"<div class='ct'>{title}{icon}</div>"
               f"<div class='cv'{small}>{value}{unit_html}</div><div class='cs'>{sub}</div>" + (f"<div class='cmid'>{mid}</div>" if mid else "") + (f"<div class='csp'>{sp}</div>" if sp else "")) + (f"<div class='cfoot'>{foot}</div>" if foot else "") + "</div>")


def pace_card_body(f, d, last, v, ceil, ratio, c, sub, burn_, burn_c, vis_p, stale_):
    """Today-tab Pace points card: a dial of what is left, the title and total, an over-exertion pill, yesterday / typical day badges,
    the day in hourly bars (solid = so far, dashed = a typical day for the hours still to come) and the pace-rate line under them."""
    left = max(ceil - v, 0) if not pd.isna(ceil) else float("nan")
    frac = 0.0 if pd.isna(ratio) else 1.0 - min(max(ratio, 0.0), 1.0)      # the arc shows what is LEFT, to match the number inside
    dial_txt = "" if pd.isna(left) else f"{left:.0f}"
    # a game-style energy gauge: 28 blocks. Lit blocks run clockwise from 12 o'clock; as points are spent the gauge drains counterclockwise.
    SEG, lit = 28, int(round(frac * 28))
    step, gap = 2 * np.pi / SEG, np.radians(3.2)

    def _pt(r_, a_):
        return f"{100 + r_ * np.cos(a_):.1f},{100 + r_ * np.sin(a_):.1f}"
    blocks = []
    for k in range(SEG):
        a0, a1 = -np.pi / 2 + k * step + gap / 2, -np.pi / 2 + (k + 1) * step - gap / 2
        dd = f"M{_pt(88, a0)} A88,88 0 0 1 {_pt(88, a1)} L{_pt(66, a1)} A66,66 0 0 0 {_pt(66, a0)} Z"
        if k < lit:
            blocks.append(f"<path d='{dd}' fill='url(#pdg)' filter='url(#pdglow)'{' class=\'pd-edge\'' if k == lit - 1 else ''}/>")
        else:
            blocks.append(f"<path d='{dd}' fill='#1b2330' stroke='#2a3546' stroke-width='1'/>")
    ticks = "".join(f"<line x1='{100 + 60 * np.cos(t_):.1f}' y1='{100 + 60 * np.sin(t_):.1f}' x2='{100 + 56 * np.cos(t_):.1f}' y2='{100 + 56 * np.sin(t_):.1f}' stroke='#3b485c' stroke-width='1.5'/>"
                    for t_ in (n_ * 2 * np.pi / 60 for n_ in range(60)))
    _warn = not pd.isna(ratio) and ratio >= 0.8          # near the ceiling or over it: the whole gauge blinks slowly (can be turned off in Settings)
    dial = (f"<svg class='pdial{' pd-warn' if _warn else ''}' viewBox='0 0 200 200' role='img' aria-label='{dial_txt} points left today'>"
            f"<defs><linearGradient id='pdg' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{c}'/><stop offset='1' stop-color='{c}' stop-opacity='.72'/></linearGradient>"
            f"<radialGradient id='pddisc' cx='50%' cy='38%' r='70%'><stop offset='0' stop-color='#222c3b'/><stop offset='1' stop-color='#121821'/></radialGradient>"
            f"<filter id='pdglow' x='-20%' y='-20%' width='140%' height='140%'><feGaussianBlur stdDeviation='2.2' result='b'/><feMerge><feMergeNode in='b'/><feMergeNode in='SourceGraphic'/></feMerge></filter></defs>"
            f"<circle cx='100' cy='100' r='94' fill='none' stroke='#2f3b4e' stroke-width='2'/><circle cx='100' cy='100' r='62' fill='url(#pddisc)' stroke='#3b485c' stroke-width='2'/>"
            + "".join(blocks) + ticks
            + (f"<text x='100' y='104' text-anchor='middle' class='pd-n'>{dial_txt}</text><text x='100' y='126' text-anchor='middle' class='pd-l'>left today</text>" if dial_txt else
               f"<text x='100' y='110' text-anchor='middle' class='pd-l'>no ceiling yet</text>") + "</svg>")
    tot = f"{v:.1f}" + (f"<small> of {ceil:.0f}</small>" if not pd.isna(ceil) else "")
    mo = f["min_over"].get(d, np.nan) if "min_over" in f else np.nan
    pill = (f"<span class='ppill' style='color:{WARN};border-color:{WARN}'>{mo:.0f} min in the over-exertion zone &middot; costs {OVEREXERT_MULT:.0f}x</span>"
            if not pd.isna(mo) and mo >= 1 else "")
    prev = f["spoons"].shift(1).get(d, np.nan)
    typ_s = f["spoons"].loc[:d].iloc[-15:-1]
    typ = typ_s.median() if typ_s.notna().sum() >= 3 else np.nan
    bd = "".join(f"<span>{lab} <b>{val:.0f}</b></span>" for lab, val in (("yesterday", prev), ("typical day", typ)) if not pd.isna(val))
    # the day in hourly bars: today's bars on top of gray ghost bars of yesterday, hour for hour
    bars = ""
    hrs = f.attrs.get("pace_hourly", {})
    today_h = hrs.get(pd.Timestamp(d)) if not vis_p else None
    if today_h and not stale_:
        N = 16
        prev_keys = [k for k in sorted(hrs) if k < pd.Timestamp(d)]
        yest_h = hrs[prev_keys[-1]] if prev_keys and (pd.Timestamp(d) - prev_keys[-1]).days <= 2 else []
        yv = [float(yest_h[i]) if i < len(yest_h) else 0.0 for i in range(N)]
        cur = min(len(today_h), N) - 1
        tv = [float(today_h[i]) if i <= cur else 0.0 for i in range(N)]
        top = max(max(tv), max(yv), 0.01)
        # the box stays 34 px for ordinary hours and grows (up to 100 px) when one hour is much bigger than your ceiling pace, so the other bars keep their size
        pos_ = [x for x in tv + yv if x > 0]
        ref_ = (ceil / N) if not pd.isna(ceil) and ceil > 0 else (float(np.median(pos_)) if pos_ else top)
        ppp = 34.0 / (1.5 * max(ref_, 0.01))
        boxh = min(100.0, max(34.0, top * ppp))
        top = max(boxh / ppp, top)
        cells = []
        for i in range(N):
            ghost = (f"<u style='height:{max(yv[i] / top * 100, 2):.0f}%' title=\"yesterday, hour {i + 1} after waking: {yv[i]:.1f} points\"></u>" if yest_h else "")
            mine = ""
            if i <= cur:
                mine = (f"<i class='{'n' if i == cur else ''}' style='height:{max(tv[i] / top * 100, 3):.0f}%;background:{c}' "
                        f"title=\"hour {i + 1} after waking: {tv[i]:.1f} points\"></i>")
            cells.append(f"<b>{ghost}{mine}</b>")
        bars = f"<div class='phb' style='height:{boxh:.0f}px;grid-template-rows:{boxh:.0f}px;transition:height .6s ease'>{''.join(cells)}</div>"
    center = burn_ if burn_ else re.sub(r"<[^>]+>", " ", sub).strip()
    ccol = burn_c if burn_ else MUTED
    axis = (f"<div class='pax'><span>wake</span><b style='color:{ccol}'>{center}</b><span>bedtime</span></div>" if bars else
            f"<div class='pax'><b style='color:{ccol};width:100%;text-align:center'>{center}</b></div>")
    return (f"<div class='pwrap'>{dial}<div class='pmain'><div class='ptop'><div><div class='pttl'>PACE POINTS{{ICON}}</div><div class='ptot'>{tot}</div>{pill}</div>"
            f"<div class='pbdg'>{bd}</div></div>{bars}{axis}</div></div>")


CARD_GROUPS = [("Today's pace", ("Pace points",)),
               ("Right now", ("Flare status", "HRV drop", "Last sleep", "Sleep score")),
               ("Body", ("Stability", "Overnight HRV", "Visible HRV", "Resting heart rate", "Earlier HRV drop", "HRV", "Strain today", "Stress", "Symptom burden")),
               ("Cycle and other signals", ("Cycle phase", "Cycle flare", "Period", None))]
WIDE_CARDS = ()          # every card is the same size now


def group_cards(cards):
    """Sorts the summary cards under small headings (Right now, Body, Sleep, Cycle, then anything else). Flare status and the sleep score are drawn wide."""
    def title(c):
        m = re.search(r"<div class='ct'>(.*?)</div>", c)
        t = m.group(1) if m else ""
        return re.sub(r"<span class='lv[et]'>.*?</span>", "", t)
    left, out = list(cards), []
    groups = list(CARD_GROUPS)
    for name, prefixes in groups:
        picked = []
        for pre in prefixes or [None]:
            for c in list(left):
                t = title(c)
                if (pre is None) or t.startswith(pre):
                    picked.append(c)
                    left.remove(c)
        if not picked:
            continue
        if name.startswith("Cycle") and not any(title(c).startswith(("Cycle", "Period")) for c in picked):
            name = "Other signals"
        html = []
        for c in picked:
            if WIDE_CARDS and title(c).startswith(WIDE_CARDS):
                c = c.replace("<div class='card'", "<div class='card wide'", 1)
            html.append(c)
        out.append(f"<div class='tg'><div class='tgh'><h3>{name}</h3><i></i></div><div class='cards'>{''.join(html)}</div></div>")
    return "".join(out)


PACE_WARN_FRESH_H = 2.0       # the pace warning only shows while the newest heart-rate sample is this many hours old or less
HERO_BANNER = []     # long thin warning banners under the top header (pressure, luteal phase, period due soon) as (color, icon, title, text); filled by build_cards_and_story
HERO_BADGES = []     # filled by build_cards_and_story: game-style badges for the top banner (the matching sentences are not repeated as text)

_BADGE_ICONS = {
    "heart": ["01100110", "11111111", "11111111", "11111111", "01111110", "00111100", "00011000", "00000000"],
    "pulse": ["00010000", "00010000", "00111000", "00101000", "11101001", "00000101", "00000101", "00000010"],
    "moon": ["00111000", "01100000", "11000000", "11000000", "11000000", "01100010", "00111100", "00000000"],
    "battery": ["00111100", "01111110", "01000010", "01000010", "01000010", "01000010", "01111110", "00000000"],
    "zzz": ["11111100", "00001000", "00010000", "00100000", "01000000", "11111100", "00000000", "00000000"],
    "gauge": ["00111100", "01000010", "10000101", "10001001", "10110001", "10110001", "01000010", "00111100"],     # a dial with a needle: air pressure
    "cloud": ["00000000", "00111000", "01111100", "11111110", "11111111", "11111111", "01111110", "00000000"],
    "clock": ["00111100", "01000010", "10010001", "10010001", "10011001", "10000001", "01000010", "00111100"],
    "flame": ["00001000", "00011000", "01011100", "01111100", "11111110", "11111111", "11111111", "01111110"],
    "shield": ["111111111111", "100000000001", "100000000001", "100000001001", "100100010001", "100010100001", "100001000001", "010000000010", "001000000100", "000100001000", "000011110000", "000001100000"],
    "drop": ["00011000", "00011000", "00111100", "01111110", "11111111", "11111111", "01111110", "00111100"],
    "wave": ["00000000", "01100110", "10011001", "00000000", "01100110", "10011001", "00000000", "00000000"],
    "cross": ["00111100", "00111100", "11111111", "11111111", "11111111", "11111111", "00111100", "00111100"],
    "cal": ["10100101", "11111111", "10000001", "10110101", "10000001", "10101101", "10000001", "11111111"],
    "bolt": ["00001100", "00011000", "00110000", "01111110", "00001100", "00011000", "00110000", "00100000"],
}
_BADGE_ARROWS = {"up": ["0001000", "0011100", "0111110", "1111111", "0011100", "0011100", "0011100"],
                 "down": ["0011100", "0011100", "0011100", "1111111", "0111110", "0011100", "0001000"],
                 "flat": ["0000000", "0000000", "1111111", "0000000", "1111111", "0000000", "0000000"]}


_BADGE_MARKS = {   # wide corner marks that stand in for the arrow: tired (ZZ) and feeling best (++)
    "zz": (["00000000000", "11111011111", "00010000010", "00100000100", "01000001000", "11111011111", "00000000000"], "#BFC8FF"),
    "down2": (["11000110", "01101100", "00111000", "00000000", "11000110", "01101100", "00111000"], "#E0563C"),
    "egg": (["0000000000010000", "0000000000011000", "0000000000011000", "0000000000011000", "0001111110011110", "0011111111111111", "0111111111111111", "0111111111111110", "0111111111111000", "1111111111111000", "1111111111110000", "0111110000110000", "0011111000001000"], "#F5E9A0"),   # a rabbit in profile: ovulation and peak fertility
    "past": (["00011111000", "00100000100", "01000100010", "01000111010", "01000000010", "00100000100", "00011111000"], "#9AA5B4"),     # a clock: something that already happened
    "plus": (["00000000000", "00100000100", "00100000100", "11111011111", "00100000100", "00100000100", "00000000000"], "#5FD3A8"),
}


def _pixels(bits, cls):
    n = len(bits[0])
    rects = "".join(f"<rect x='{i}' y='{j}' width='1' height='1'/>" for j, row in enumerate(bits) for i, ch in enumerate(row) if ch == "1")
    return f"<svg class='{cls}' viewBox='0 0 {n} {len(bits)}' shape-rendering='crispEdges' fill='currentColor'>{rects}</svg>"


def badge_html(b):
    """One videogame-style badge: a framed pixel icon with an arrow in its corner, then a short label, value and plain-words line."""
    return (f"<li class='bdg' style='--bc:{b['tone']}'><span class='bdg-slot'>{_pixels(_BADGE_ICONS[b['icon']], 'bdg-ic')}"
            + (f"<span class='bdg-ar' style='--bc:{_BADGE_MARKS[b['mark']][1]};color:{_BADGE_MARKS[b['mark']][1]}'>{_pixels(_BADGE_MARKS[b['mark']][0], 'bdg-arw bdg-wide' + (' bdg-big' if b['mark'] == 'egg' else ''))}</span></span>"
               if b.get("mark") else "</span>" if b["dir"] == "flat" else f"<span class='bdg-ar'>{_pixels(_BADGE_ARROWS[b['dir']], 'bdg-arw')}</span></span>") +
            f"<span class='bdg-t'>{_esc(b['label'])}</span><span class='bdg-v'>{_esc(b['value'])}</span><span class='bdg-d'>{_esc(b['desc'])}</span></li>")


def _add_badge(icon, label, value, desc, direction, tone, note, mark=None):
    HERO_BADGES.append({"icon": icon, "label": label, "value": value, "desc": desc, "dir": direction, "tone": tone, "note": note, "mark": mark})


def build_cards_and_story(f):
    HERO_BADGES.clear()
    HERO_BANNER.clear()
    last = f.index[-1]
    strain, _ = latest(f, "strain", 1)
    label, zc = zone(strain)
    tail = f.iloc[-14:]
    cards, notes = [], []
    pressure_warn = ""

    s_txt = "no data" if pd.isna(strain) else f"{strain:+.1f}"
    why = str(f["strain_why"].iloc[-1]) if pd.notna(f["strain_why"].iloc[-1]) else ""
    if bool(f["strain_flare_held"].iloc[-1]):
        why = (why + "; " if why else "") + "flare signs are showing (tracked separately from strain)"
    sub = label + (f"<br><span style='color:var(--muted)'>{_esc(why)}</span>" if why else "")
    cards.append(card("Strain today", s_txt, "" if s_txt == "no data" else "SD", sub, zc, spark(f["strain"], zc, "strain"),
                      tip=f"How hard your body is working compared with your own usual (the previous {BASELINE_LONG} days). It starts from the signal that looks most off today (resting heart rate, HRV or stress), so one normal reading can't hide a bad one. 0 is your usual, and it never goes below 0. It comes from your body signals only; the flare status is shown separately. Orange starts at 1.5."))
    if not pd.isna(strain):
        _eff = ""
        if "imin" in f and not pd.isna(f["imin"].iloc[-1]):
            _tv, _pv = float(f["imin"].iloc[-1]), f["imin"].iloc[:-1].dropna()
            _us, _hv = (float(_pv.median()), float(_pv.quantile(0.75))) if len(_pv) >= 7 else (np.nan, np.nan)
            _w = ("heavy" if not pd.isna(_hv) and _hv > 0 and _tv > _hv else "usual" if not pd.isna(_us) and _us > 0 and _tv >= 0.5 * _us
                  else "none so far" if _tv == 0 else "light")
            _eff = f". Activity effort {_w} ({_tv:.0f} min)"
        _add_badge("bolt", "Strain", f"{strain:+.1f} SD", label.lower() + _eff, "up" if strain >= 0.5 else "down" if strain <= -0.5 else "flat", zc,
                   f"Strain is {strain:+.1f} SD, which is {label.lower()}.")
    fl = f["flare_status"].iloc[-1]
    easing = bool(fl in ("active", "watch") and f["flare_easing"].iloc[-1])
    # Easing days can still carry mild signals that fall short of a flare sign (a higher resting HR, a short night, a little strain, HRV or stability a touch low),
    # so the wording says "very few" instead of "no" flare signs when any of those are present.
    def _g(col):
        try:
            x = f[col].iloc[-1]
            return None if pd.isna(x) else float(x)
        except Exception:
            return None
    _mild = [(_g("rhr_z") or 0) >= 0.5, (_g("hrv_z") or 0) <= -0.5, (_g("stability") or 5) <= 3, (_g("strain") or 0) >= 0.5, (_g("p_change") or 0) < -2,
             (_g("sleep_h") is not None and _g("sleep_h") < 6), bool(f["nap_min"].iloc[-1] >= NAP_MIN_MINUTES) if "nap_min" in f and not pd.isna(f["nap_min"].iloc[-1]) else False]
    _few = "very few" if any(_mild) else "no"
    flc = {"active": ALERT, "watch": WARN, "clear": BETTER}.get(fl, MUTED)
    if easing:
        flc = TYPICAL         # easing is shown in the calm blue (the Today palette's blue), not a warning color
    watch_only = f["vis_stab"].iloc[-FLARE_WINDOW:].isna().all() and f["vis_hrv"].iloc[-FLARE_WINDOW:].isna().all() and f.attrs.get("hrv_src") != "garmin"
    why = ", ".join(dict.fromkeys(w for row in f["flare_why"].iloc[-FLARE_WINDOW:] for w in row.split(", ") if w))
    limited = bool(f["flare_limited"].iloc[-1]) and fl == "unknown"
    if limited:
        fl, flc = "watch", WARN
    nfd = int(f["flare_day"].fillna(False).astype(bool).iloc[-FLARE_WINDOW:].sum())      # flare days actually in the window
    today_why = f["flare_why"].iloc[-1]
    act_sub = (f"flare days on {nfd} of the last {FLARE_WINDOW} days" if nfd >= 2
               else "strong flare signals today" + (f": {today_why}" if today_why else ""))      # an active flare can also come from one day with 3+ points
    flsub = {"active": act_sub, "watch": f"a flare day in the last {FLARE_WINDOW} days",
             "clear": "no flare pattern right now",
             "unknown": "needs your Visible export or your answer"}.get(fl, "not enough data")
    if limited:
        flsub += " | limited data: no recent HRV reading"
    _lvh = f["vis_hrv"].last_valid_index()
    if f.attrs.get("hrv_src") == "visible" and _lvh is not None and (last - _lvh).days > 2 and fl != "unknown":
        flsub += f" | HRV reading is {(last - _lvh).days} days old"
    said = "you reported a flare" in f["flare_why"].iloc[-1]
    if fl == "active" and said:
        flsub, why = "you told the app you are in a flare", ""
    if easing:
        flsub, why = "looking better, don't push, take it easy. Your data shows you are recovering", ""
    fl_tip = ("A day counts as a flare day with 2 or more signals: low HRV, high resting HR, low stability, a nap, high symptoms, or you saying you are in a flare (3 points). "
              f"Active = flare days on 2 of the last {FLARE_WINDOW} days, or 3 or more signals on one day." + (f" Signals right now: {why}." if why and fl in ("active", "watch") else "")
              + (" Your watch has no HRV, so it can't see flares on its own: add your Visible export or answer the daily flare question." if fl == "unknown" else "")
              + (" These signals come from limited data (no recent HRV reading, Visible export or answer from you), so treat them as a hint." if limited else ""))
    cards.append(card("Flare status", {"active": "Easing: looking better" if easing else "Active flare", "watch": "Easing: looking better" if easing else "Flare signs", "clear": "Clear", "unknown": "Not enough data"}.get(fl, "No data"), "",
                      flsub, flc, spark(f["flare_score"], flc, "flare"), tip=fl_tip))
    _add_badge("flame", "Flare", {"active": "Easing" if easing else "Active", "watch": "Easing" if easing else "Signs", "clear": "Clear", "unknown": "No data"}.get(fl, "No data"),
               {"active": "looking better, don't push, take it easy. Your data shows you are recovering" if easing else "likely in a flare", "watch": f"looking better, go easy. Today shows {_few} flare signs" if easing else "flare signs showing", "clear": "no flare pattern", "unknown": "not enough data"}.get(fl, "not enough data"),
               ("up" if easing else "down") if fl in ("active", "watch") else "flat", flc, "")      # easing points up (getting better), a flare points down
    st, sd_ = latest(f, "stability", 1)
    if not pd.isna(st):
        sc_ = TYPICAL if st >= 4 else WATCH if st == 3 else WARN if st == 2 else ALERT
        src = f.loc[sd_, "stab_src"]
        sub = "from Visible" if src == "visible" else "estimated"
        if sd_ in MANUAL_DAYS["stab"]:
            sub = "marked manually"
        st_tip = ("Visible's own stability score." if src == "visible" else "Estimated by the app from your HR, HRV, stress and sleep, calibrated to your Visible history when you have one.")
        if src != "visible" and watch_only:
            sc_, sub = MUTED, "watch-only guess"
            st_tip = "A rough guess from watch data only, so it can miss flares. Import your Visible export for the real score."
        cards.append(card("Stability (1 to 5)", f"{st:.0f}", "/5", sub, sc_, spark(f["stability"], sc_, True), tip=st_tip))
        _add_badge("shield", "Stability", f"{st:.0f} / 5", sub, "flat" if st >= 4 else "down", sc_, "")

    v, d = latest(f, "rhr", 1)
    vv = f["vis_rhr"].iloc[-2:].dropna()
    vis_v, vis_d = (float(vv.iloc[-1]), vv.index[-1]) if len(vv) else (np.nan, None)
    avg_v = f["hr_avg"].iloc[-1] if "hr_avg" in f else np.nan
    if not pd.isna(v) or not pd.isna(vis_v):
        main = v if not pd.isna(v) else vis_v
        dd = d if not pd.isna(v) else vis_d
        base = f.loc[dd, "rhr_base"]
        diff = main - base if not pd.isna(base) else np.nan
        zz = f.loc[dd, "rhr_z"]
        c = zone(zz)[1] if not pd.isna(zz) else MUTED
        parts = []
        if not pd.isna(vis_v):
            parts.append(f"Visible morning {vis_v:.0f}" + ("" if vis_d == last else f" ({vis_d:%b %d})"))
        if not pd.isna(avg_v):
            parts.append(f"avg today {avg_v:.0f}")
        sub = " | ".join(parts) if parts else ("no baseline yet" if pd.isna(diff) else f"{abs(diff):.0f} bpm {'above' if diff > 0 else 'below'} usual")
        tip = ("Big number: Garmin's resting heart rate, its own all-day estimate (roughly your lowest sustained heart rate). Visible's is one reading taken when you wake. "
               "'Avg today' is the average of all Garmin heart-rate readings since you woke, so it is naturally higher than resting and reflects activity, posture and stress."
               + ("" if pd.isna(diff) else f" The big number is {abs(diff):.0f} bpm {'above' if diff > 0 else 'below'} your usual ({base:.0f})."))
        rhr_foot = ""
        if c in (WATCH, WARN, ALERT) and not pd.isna(base):       # the color uses a stricter yardstick than the shaded band: say so, small
            rhr_foot = f"Color compares with your {BASELINE_LONG}-day usual ({base:.0f}), stricter than the shaded band."
        cards.append(card("Resting heart rate" + ("" if not pd.isna(v) else " (Visible)"), f"{main:.0f}", "bpm", sub, c, spark(f["rhr"], c, False, base_to=base), tip=tip, foot=rhr_foot))
        if not pd.isna(diff):
            note_ = f"Resting heart rate is {main:.0f} bpm, {abs(diff):.0f} {'above' if diff > 0 else 'below'} your usual {base:.0f}."
            notes.append(note_)
            _z = f.loc[dd, "rhr_z"]
            _add_badge("heart", "Resting HR", f"{main:.0f} bpm", ("right at usual" if round(abs(diff)) == 0 else f"{abs(diff):.0f} {'above' if diff > 0 else 'below'} usual"),
                       "flat" if round(abs(diff)) == 0 else ("up" if diff > 0 else "down"), zone(_z)[1] if not pd.isna(_z) else MUTED, note_)

    v, d = latest(f, "hrv", 2)
    if not pd.isna(v):
        base = f.loc[d, "hrv_base"]
        diff = v - base if not pd.isna(base) else np.nan
        est_ = f.attrs.get("hrv_src") == "estimate"
        u = "pts" if est_ else "ms"
        if f.attrs.get("hrv_src") == "visible" and d != last:
            notes.append(f"Your latest Visible HRV reading is from {d:%b %d}.")
        c = zone(abs(f.loc[d, "hrv_z"]))[1] if not pd.isna(f.loc[d, "hrv_z"]) else MUTED     # far from your usual either way is worth noticing
        filled = bool(f.loc[d, "hrv_filled"]) if "hrv_filled" in f else False
        sub = "no baseline yet" if pd.isna(diff) else f"{abs(diff):.0f} {u} {'above' if diff > 0 else 'below'} usual ({base:.0f})"
        if filled:
            sub = "estimated from overnight data | " + sub
        _man = d in MANUAL_DAYS["hrv"] and not filled
        if _man:
            sub = "marked manually | " + sub
        hrv_name = "Visible HRV" if (f.attrs.get("hrv_src") == "visible" and not filled) else "Overnight HRV"      # watch or estimated = overnight; a real Visible reading = Visible
        cards.append(card(hrv_name, ("~" if filled else "") + f"{v:.0f}", u, sub, c, spark(f["hrv"], c, "both", base_to=base), hint=HRV_TIP,
                          tip=("A relative index (50 = your typical night), built from overnight stress and heart rate because the watch has no HRV." if est_ else
                               "No Visible reading for this day, so this is estimated from your overnight watch data and scaled to your own Visible readings. Take a Visible reading when you can for the real number." if filled else "")))
        if not pd.isna(diff):
            note_ = f"{hrv_name} is {'down' if diff < 0 else 'up'} {abs(diff):.0f} {u} from usual."
            notes.append(note_)
            _add_badge("pulse", "HRV", f"{v:.0f} {u}", f"{abs(diff):.0f} {'below' if diff < 0 else 'above'} usual", ("flat" if round(abs(diff)) == 0 else "down" if diff < 0 else "up"), c, note_)

    _recent = f["hrv_drop"].iloc[-3:].dropna()      # the last 3 days: a drop from yesterday still counts even if today's reading bounced back a little
    dv, dd = (float(_recent.max()), _recent.idxmax()) if len(_recent) else (np.nan, None)
    if not pd.isna(dv) and dv >= HRV_DROP_SUDDEN and f.attrs.get("hrv_src") in ("visible", "garmin"):
        major = dv >= HRV_DROP_MAJOR
        real = f["hrv"].where(~f["hrv_filled"].astype(bool))
        prior = real.shift(1).rolling(10, min_periods=2).median().get(dd, np.nan)
        now_ = real.get(dd, np.nan)
        ms = f"{now_:.0f} ms, down from about {prior:.0f} ms" if not (pd.isna(now_) or pd.isna(prior)) else "well below your recent readings"
        _age = (last - dd).days
        _hz_now = f["hrv_z"].iloc[-1] if "hrv_z" in f else np.nan
        _hrv_back = (not pd.isna(_hz_now)) and _hz_now >= -0.5      # today's HRV is back within half an SD of your usual
        _past = _age >= 1 and (easing or _hrv_back)                  # an earlier drop that has already recovered: history, not a current warning
        cards.append(card("Earlier HRV drop" if _past else "HRV drop", "Recovered" if _past else ("Major drop" if major else "Sudden drop"), "", (f"{dd:%b %d}: {ms}, since recovered" if _past else f"{dd:%b %d}: {ms}"),
                          MUTED if _past else ALERT,
                          tip="HRV fell sharply compared with your last few readings, measured in how much your own HRV normally varies. A fast fall is one of the strongest early signs that your body is under more strain, even if the number is not yet low.",
                          badge=(1, "\U0001F552", "EARLIER DROP") if _past else (3 if major else 2, "\U0001F4C9", "MAJOR DROP" if major else "SUDDEN DROP")))
        note_ = f"Your HRV dropped {'sharply' if major else 'noticeably'} on {dd:%b %d}: {ms}."
        notes.append(note_)
        _when = "today" if _age <= 0 else "yesterday" if _age == 1 else f"{_age} days ago"
        if _past:
            # a past drop that today's HRV has already recovered from: shown as history (a clock, muted color), not as a current warning
            _add_badge("pulse", "HRV drop", "Earlier", f"{dd:%b %d}, {_when}: HRV is back up now", "down", MUTED, f"HRV dropped on {dd:%b %d} ({_when}): {ms}.", mark="past")
        else:
            _add_badge("pulse", "HRV drop", "Major" if major else "Sudden",
                       (f"{_when} ({dd:%b %d})" + (": possible flare incoming" if _age <= 0 else ": HRV has not recovered fully yet")),
                       "down", ALERT, f"HRV dropped on {dd:%b %d} ({_when}): {ms}.")
            if _age <= 0:       # a drop that happened today also gets the thin banner under the header
                HERO_BANNER.append((ALERT, "pulse", "HRV drop today.",
                                    f"HRV fell {'sharply' if major else 'noticeably'} today: {ms}. This can be an early sign of a flare, so a harder day may be coming."))

    lvh = f["vis_hrv"].last_valid_index()
    if f.attrs.get("hrv_src") == "visible" and lvh is not None and (last - lvh).days > 2:
        age = (last - lvh).days
        note_ = f"Your latest Visible HRV reading is {age} days old ({lvh:%b %d}), so a recent drop would not show here."
        notes.append(note_)
        _add_badge("clock", "HRV reading", f"{age} days old", f"last was {lvh:%b %d}", "flat", WATCH, note_)

    cn = cycle_now(f) if TRACK_PERIOD else None
    if cn:
        _nx = cn.get("next")
        _dn = (_nx - last).days if _nx is not None else (((cn["range"][0] - last).days) if cn.get("range") else None)
        _cnext = ""
        if _nx is not None or cn.get("range"):          # the next estimated period, only when there is an estimate
            _when = (f"{_nx:%b %d}" if _nx is not None else f"{cn['range'][0]:%b %d}")
            _rng = (f"likely {cn['range'][0]:%b %d} to {cn['range'][1]:%b %d}" if cn.get("range") else "")
            _in = "" if _dn is None else ("due now" if _dn <= 0 else "in about 1 day" if _dn == 1 else f"in about {_dn} days")
            _cnext = (f"<div class='cnext'><span>Next period</span><b>{_when}</b><em>{_in}</em>"
                      + (f"<small>{_rng}</small>" if _rng else "") + "</div>")
        cards.append(card("Cycle phase", str(cn["phase"]), "", f"day {cn['day']} of about {cn['L']}", PHASE_COLORS.get(cn["phase"], TYPICAL), sp=_cnext,
                          tip=f"Next period expected {cn['range'][0]:%b %d} to {cn['range'][1]:%b %d}. A calendar estimate from your logged period starts, not measured hormones. See the Cycle tracker section for the wheel and what each phase usually means."))
        if _dn is not None:
            _add_badge("cal", "Next period", ("due now" if _dn <= 0 else f"~{_dn} days" if _dn != 1 else "~1 day"),
                       f"{cn['phase']}, day {cn['day']} of about {cn['L']}", "flat", PHASE_COLORS.get(str(cn["phase"]), PHASE_COLORS["Menstrual"]), "",
                       mark={"Luteal": "zz", "Follicular": "plus", "Menstrual": "down2", "Ovulation window": "egg"}.get(str(cn["phase"])))
        ol = cycle_outlook(f, cn)
        if ol and ol[0] in ("elevated", "soon"):
            cards.append(card("Cycle flare heads-up", "Higher risk" if ol[0] == "elevated" else "Coming up", "", "from your history by phase", ol[1], tip=ol[2]))
            _add_badge("flame", "Cycle risk", "Higher" if ol[0] == "elevated" else "Soon", "from your history by phase", "up", ol[1], "")
            notes.append(ol[2])
        _hist = ol[2] if (ol and ol[0] in ("elevated", "soon")) else ""      # only when YOUR history says this window is rough
        _period_soon = _dn is not None and 0 <= _dn <= 4
        if str(cn["phase"]) == "Luteal" and not _period_soon:         # the period-due banner replaces the luteal one when both would show
            HERO_BANNER.append((PHASE_COLORS["Luteal"], "moon", "Luteal phase.",
                                f"Day {cn['day']} of about {cn['L']}. " + (_hist or "General research shows resting heart rate tends to run higher, and HRV lower, in this phase, so a harder day is not unusual.")))
        if _period_soon:
            HERO_BANNER.append((PHASE_COLORS["Menstrual"], "cal", "Period due soon.",
                                (f"Expected {'today' if _dn == 0 else 'in about 1 day' if _dn == 1 else f'in about {_dn} days'} ({cn['range'][0]:%b %d} to {cn['range'][1]:%b %d}). " if cn.get("range") else "")
                                + (_hist or "The days just before a period are often harder.")))
    elif TRACK_PERIOD and f["period"].iloc[-1] == 1:
        cards.append(card("Period", "Today", "", "logged or carried forward from your last entry", PHASE_COLORS["Menstrual"]))

    v, d = latest(f, "sleep_h", 2)
    if not pd.isna(v):
        sc = f.loc[d, "sleep_score"]
        est = f.loc[d, "sleep_src"] == "est"
        c_fixed = BETTER if v >= 7 else WATCH if v >= 6 else WARN       # the plain 7 h / 6 h guide
        c = c_fixed
        sleep_foot = ""
        _sd = _spark_data(f["sleep_h"])
        if _sd is not None and v >= 6:                                # under 6 h always stays a warning; otherwise compare with your own usual hours
            _, _b, _s = _sd
            c = BETTER if v > _b + _s else WATCH if v < _b - _s else TYPICAL
            if c != c_fixed:
                sleep_foot = f"Color compares with your usual sleep ({_b:.1f} h), not a fixed 7 h target."
        long_ = v >= LONG_SLEEP_H
        if long_:
            c = WATCH
            sleep_foot = ""
        sub = (f"{f.loc[d, 'bed']} to {f.loc[d, 'wake']}" if f.loc[d, 'bed'] else "no bed or wake time") + ("" if pd.isna(sc) else f" | score {int(sc)}" + (" (est.)" if est else ""))
        _fixed = d in f.attrs.get("sleep_fix", {})
        if f.loc[d, "sleep_src"] == "manual":
            sub = ("wake time adjusted | " if _fixed else "marked manually | ") + sub
        if long_:
            sub = "you've been sleeping more than usual | " + sub
        cards.append(card("Last sleep", f"{v:.1f}", "h", sub, c, spark(f["sleep_h"], c, "both", special=long_sleep_class(f)), foot=sleep_foot,
                          tip=("Estimated from heart rate because Garmin had no sleep record for this night. " if est else "An add-on moved this night's wake time earlier than Garmin's because your heart rate showed you were up: " + f.attrs["sleep_fix"][d]["reason"] + ". " if _fixed else "You marked this night yourself in symptoms.csv, so it replaces the watch's number. " if f.loc[d, "sleep_src"] == "manual" else "") + "Hours asleep. Garmin's sleep times are not always right: you can correct them in the check-in popup."))
        note_ = f"You slept {v:.1f} hours" + ("." if pd.isna(sc) else f" (score {int(sc)}).") + (" That is more than usual." if long_ else "")
        notes.append(note_)
        if bool(f.loc[d, "sleep_disrupt"]) and (last - d).days <= 1:
            notes.append(f"Last night's sleep stood out: {f.loc[d, 'sleep_disrupt_why']}.")
        _add_badge("moon", "Sleep", f"{v:.1f} h", ("more than usual" if long_ else "less than usual" if v < 6 else "a little short" if v < 7
                                                    else ("score " + str(int(sc)) if not pd.isna(sc) else "last night")),
                   "up" if long_ else ("down" if v < 7 else "flat"), c, note_)
    try:
        tbl_ = sleep_score_table(f)
        okv = tbl_["total"].dropna()
        if len(okv) and okv.index[-1] >= last - pd.Timedelta(days=1):
            d_ = okv.index[-1]
            lab_, _, txtc_ = score_band(okv.iloc[-1])
            cards.append(card("Sleep score", ("~" if tbl_.loc[d_, "approx"] else "") + f"{int(okv.iloc[-1])}", "/100", f"{lab_} | the dashboard's estimate", txtc_,
                              spark(tbl_["total"], txtc_, True, special=long_sleep_class(f)),
                              compact=True, vcolor=txtc_,
                              tip="The dashboard's own estimate from sleep time, overnight stress and heart rate, movement and deep sleep. Your watch gives no sleep score. A ~ means a part had no data that night. Details on the Sleep tab."))
    except Exception as ex:
        log(f"Could not build the sleep score card: {ex}")

    v, d = latest(f, "stress", 1)
    if not pd.isna(v):
        c = zone(f.loc[d, "stress_z"])[1]
        cards.append(card("Stress", f"{v:.0f}", "/100", "daily average", c, spark(f["stress"], c, False), tip="Garmin's average stress for the day, derived from heartbeat timing. Lower is calmer."))
        _sz = f.loc[d, "stress_z"]
        _add_badge("wave", "Stress", f"{v:.0f} / 100", "daily average", "up" if not pd.isna(_sz) and _sz >= 0.5 else "down" if not pd.isna(_sz) and _sz <= -0.5 else "flat", c, "")

    v, d = latest(f, "spoons", 1)
    if not pd.isna(v):
        ceil = f.loc[d, "pace_ceiling"]
        ratio = v / ceil if not pd.isna(ceil) and ceil > 0 else np.nan
        c = MUTED if pd.isna(ratio) else BETTER if ratio < 0.8 else WATCH if ratio <= 1.0 else ALERT
        stale_ = False
        vis_p = f.attrs.get("pace_src") == "visible"
        live = d == last and f.loc[d, "pace_asof"]
        if pd.isna(ratio):
            sub, unit_ = "no ceiling yet", ""
            tip = "The ceiling needs about a week of ordinary, non-flare days to learn yours."
        else:
            left = ceil - v
            unit_ = f" / {ceil:.0f}"
            sub = f"{ratio * 100:.0f}% of ceiling | " + (f"about {left:.0f} left" if left > 0 else f"over by {-left:.0f}, rest")
            if d != last:      # today has no points yet, so this is an earlier day's total: say so and do not alert on it
                woke_ = f.loc[last, "wake"] if "wake" in f.columns else ""
                if isinstance(woke_, str) and woke_:     # today's sleep is in, so the day has begun: the watch just has not sent heart rate since waking
                    sub = f"no heart-rate data since you woke at {woke_} yet; sync your watch | showing {d:%b %d}: {ratio * 100:.0f}% of that day's ceiling"
                else:
                    sub = f"total from {d:%b %d}; today has not started | {ratio * 100:.0f}% of that day's ceiling"
                c = MUTED
                stale_ = True
            tip = ("Used so far / today's ceiling. " + ("Visible's own pace points. " if vis_p else "Estimated from time with your heart rate well above resting, counted since you woke"
                   + (f" (as of {f.loc[d, 'pace_asof']}). " if live else ". "))
                   + ("The ceiling is Visible's own limit." if vis_p and not pd.isna(f.loc[d, "vis_pace_limit"]) else
                      "The ceiling is the upper end of your usual non-flare days" + (", lowered today because of flare signals." if f.loc[d, "flare_status"] in FLARE_CEILING else ".")))
            if d != last:
                tip += f" Latest value is from {d:%b %d}."
        pbar = "" if pd.isna(ratio) else f"<div class='pbar'><i style='width:{min(ratio, 1.0) * 100:.0f}%;background:{c}'></i></div>"
        burn_, burn_c = pace_burn_rate(f, last, v, ceil) if (live and not vis_p and not stale_) else ("", None)
        _sub0 = sub
        if burn_:
            sub += f"<br><b style='color:{burn_c}'>{burn_}</b>"
            if burn_c in (WARN, ALERT):
                notes.append(burn_)
                _add_badge("battery", "Pace rate", "Too fast", burn_, "up", burn_c, burn_)
        if not pd.isna(ratio) and ratio > 1.0 and not stale_ and d == last:       # over today's ceiling: shown on every run for the rest of the day, no freshness limit
            HERO_BANNER.append((ALERT, "battery", "Over your pace points.",
                                f"You have used {v:.0f} of today's {ceil:.0f} points ({ratio * 100:.0f}% of your ceiling), so resting is reasonable."))
        try:       # rest banner: one of your last two hours ran above that day's ceiling pace
            _th = f.attrs.get("pace_hourly", {}).get(d)
            try:       # only worth showing while you can still act on it: the newest heart-rate sample must be less than 2 hours old
                _age = (dt.datetime.now() - dt.datetime.combine(dt.date.today(), dt.datetime.strptime(f.loc[d, "pace_asof"], "%I:%M %p").time())).total_seconds() / 3600.0
            except Exception:
                _age = 99.0
            if _th and live and not vis_p and not stale_ and not pd.isna(ceil) and 0 <= _age <= PACE_WARN_FRESH_H:
                _pv = f["pace_awake_min"].iloc[:-1].dropna().tail(14) / 60.0
                _pv = _pv[(_pv >= 8) & (_pv <= 22)]
                _cp = ceil / (float(_pv.median()) if len(_pv) >= 3 else 16.0)
                _hot = [(len(_th) - len(_th[-2:]) + i + 1, x) for i, x in enumerate(_th[-2:]) if x > _cp]
                if _hot:
                    _hn, _hx = max(_hot, key=lambda t_: t_[1])
                    _now_calm = _hn < len(_th) and _th[-1] <= _cp          # the newest hour is back under your ceiling pace: say so instead of "you are over-exerting"
                    HERO_BANNER.append(("#B3267F", "pulse", "Pace warning.",
                                        f"Hour {_hn} after waking cost {_hx:.1f} points, above your ceiling pace of {_cp:.1f} an hour (as of {f.loc[d, 'pace_asof']}). "
                                        + (f"The hour since has been calmer ({_th[-1]:.1f} points), so keep it easy." if _now_calm else "You are over-exerting: rest if you can.")))
        except Exception as ex:
            log(f"Could not check the pace warning: {ex}")
        cards.append(card("Pace points" + (" (Visible)" if vis_p else ""), f"{v:.1f}", unit_, _sub0, c, pbar or spark(f["spoons"], c), tip=tip,
                          body=pace_card_body(f, d, last, v, ceil, ratio, c, _sub0, burn_, burn_c, vis_p, stale_)))
        if not pd.isna(ratio) and ratio > 1.0 and not stale_:
            note_ = f"You have used {ratio * 100:.0f}% of today's pace-point ceiling, so resting is reasonable."
            notes.append(note_)
            _add_badge("battery", "Pace", f"{ratio * 100:.0f}%", "of today's ceiling used, rest is reasonable", "up", c, note_)

    # Daytime nap cards, notes and badges were removed: the watch does not pick naps up. A nap you log in symptoms.csv still counts as one flare signal.
    v, d = latest(f, "symptoms", 7)
    # "Also logged": what you typed into the check-in yourself over the last 14 days (symptom text, crash, flare, nap, mood), newest first, in a box that scrolls
    _rows = []
    for _d in list(f.index[-14:])[::-1]:
        _r, _bits = f.loc[_d], []
        _txt = str(_r["period_symptoms"]).strip() if "period_symptoms" in f and isinstance(_r["period_symptoms"], str) else ""
        if _txt:
            _bits.append(_esc(_txt))
        if "pem" in f and _r["pem"] == 1:
            _bits.append("<b>crash</b>")
        if "flare_manual" in f and _r["flare_manual"] == 1:
            _bits.append("<b>flare</b>")
        if "nap" in f and _r["nap"] == 1:
            _bits.append("nap")
        if "mood" in f and not pd.isna(_r["mood"]):
            _bits.append(f"mood {int(_r['mood'])}/5")
        if _bits and (_txt or len(_bits) > 1 or "crash" in _bits[0] or "flare" in _bits[0]):
            _rows.append(f"<div class='alog'><span>{_d:%b %d}</span><span>{' &middot; '.join(_bits)}</span></div>")
    _also = ("<div class='alsohd'>Also logged</div><div class='alsobox'>" + "".join(_rows) + "</div>") if _rows else ""
    if not pd.isna(v) or _also:
        _have = not pd.isna(v)
        c = (BETTER if v <= 3 else WATCH if v <= 6 else ALERT) if _have else MUTED
        _sage = (last - d).days if _have else 99
        if _sage > 1:
            c = MUTED          # an old entry is shown for reference only: nothing logged today, so it is not used for today
        _vb = f["vis_burden"].get(d, np.nan) if (_have and "vis_burden" in f) else np.nan
        _from_vis = _have and (not pd.isna(_vb)) and abs(_vb - v) < 1e-6
        _src = " from Visible" if _from_vis else " from your check-in"
        _tip0 = ("Average of the symptoms you logged in the Visible app's check-in that day (scaled 0 to 10; lower is better). "
                 "Visible check-ins are usually done in the evening, so today's number may not appear until you log it. " if _from_vis else
                 "Average of the symptoms you typed into the daily check-in or symptoms.csv (scaled 0 to 10; lower is better). ")
        cards.append(card("Symptom burden", f"{v:.1f}" if _have else "&ndash;", "/10" if _have else "",
                          ((f"logged {d:%b %d},{_src}" if _sage <= 1 else f"last logged {d:%b %d} ({_sage} days ago),{_src}, not used today") if _have else "no symptom score from Visible yet"),
                          c, spark(f["symptoms"], c, False) if _have else "", tip=(_tip0 + (f.loc[d, "tip"] or "")) if _have else _tip0, foot=_also))
        if _have and _sage <= 1:
            _add_badge("cross", "Symptoms", f"{v:.1f} / 10", f"logged {d:%b %d}", "up" if v > 3 else "flat", c, "")

    v, d = latest(f, "p_change", 1)
    if not pd.isna(v):
        c = ALERT if v < PRESSURE_DROP_HPA else WARN if v < -2 else TYPICAL
        _pm = f["p_mean"].iloc[-14:]
        _pc = f["p_change"].iloc[-14:]
        _marks = [ALERT if (not pd.isna(x) and x < PRESSURE_DROP_HPA) else WARN if (not pd.isna(x) and x < -2) else None for x in _pc]
        _pkey = (f"<div class='spk'><span><i style='background:{BETTER}'></i>above your usual</span><span><i style='background:{WARN}'></i>below, or falling 2+ hPa</span>"
                 f"<span><i style='background:{ALERT}'></i>sudden drop ({abs(PRESSURE_DROP_HPA):.0f}+ hPa)</span></div>")
        cards.append(card("Pressure change", f"{v:+.1f}", "hPa", f"{f.loc[d, 'p_mean']:.0f} hPa today", c, spark(f["p_mean"], c, True, marks=_marks, key_html=_pkey, tall=True),
                          tip="Today's change from yesterday. The graph shows each day's pressure against your usual (the shaded band): higher pressure is usually easier on POTS, "
                              "lower is orange, and a sudden drop of 3 hPa or more is red because some people with POTS are sensitive to those."))
        if v < -2:
            note_ = f"Barometric pressure fell {abs(v):.1f} hPa since yesterday, which some people with POTS notice."
            notes.append(note_)
            _add_badge("gauge", "Pressure", f"{v:+.1f} hPa", "fell since yesterday", "down", WATCH, note_)
        _pl = pressure_flare_link(f) if (v < PRESSURE_DROP_HPA and (last - d).days <= 1) else None
        if _pl and _pl["lean"]:
            pressure_warn = (f"Pressure fell {abs(v):.1f} hPa. In your own history, {_pl['hit']} of your {_pl['flares']} flares started on the day of a big drop or the day after "
                             f"(about {_pl['chance'] * 100:.0f}% of ordinary days sit that close to one), so tomorrow may be harder. A pattern in your data, not a certainty.")
            cards.append(card("Pressure warning", "Flare may follow", "", f"fell {abs(v):.1f} hPa; {_pl['hit']} of {_pl['flares']} past flares began near a drop", ALERT, "",
                              tip="This warning only appears when a big pressure drop lines up with your own flare starts more often than chance (see Patterns, 'What tends to set off a flare'). "
                                  "It is a lean from your history, not a prediction.",
                              badge=(3, "\u26A0", "PRESSURE WARNING")))
            HERO_BANNER.append(("#D1432C", "gauge", "Pressure warning.", f"Pressure fell {abs(v):.1f} hPa since yesterday. In your history, {_pl['hit']} of {_pl['flares']} flares began on the day of a big drop or the day after, so tomorrow may be harder."))
            notes.insert(0, pressure_warn)

    if not notes:
        notes = ["Not enough recent data yet to compare with your baseline."]
    headline = {"Typical for you": "Today looks typical for you.", "Better than usual": "Today looks better than usual.",
                "A little off": "Today is a little off your normal.", "Clearly off, go easy": "Today is clearly off your normal. Consider going easy.",
                "Danger zone: rest": "Today is in your danger zone. Resting is reasonable.",
                "No data": "No strain score yet."}[label]
    if fl == "unknown":
        headline, zc = "Not enough data to judge how you are doing today.", MUTED
        notes.insert(0, "Your watch can't measure HRV, so on its own it can't tell whether you are in a flare. "
                        "Add your Visible export, or tell the app how you feel, to get flare tracking.")
    elif fl in ("active", "watch") and easing:
        headline, zc = f"Looking better: today shows {_few} flare signs yet. Don't push, take it easy. Your data shows you are recovering.", TYPICAL
        notes.insert(0, "Flare days earlier this week, but none today and today's signals are lower. The flare rule still counts the last "
                        f"{FLARE_WINDOW} days, so it will keep showing for a day or two; strain and pace stay cautious until then.")
    elif fl == "active":
        headline, zc = "Your data points to an active flare. Resting is reasonable.", ALERT
        notes.insert(0, f"Flare signals: {why}." if why else f"Several flare signals have shown up over the last {FLARE_WINDOW} days.")
    elif fl == "watch":
        if zc not in (WARN, ALERT):
            zc = WARN                                       # a flare day in the last few days is at least orange, whatever strain says
        headline = "Flare signs are showing. Go easy today."
        notes.insert(0, f"Flare signals: {why}." if why else f"There was a flare day in the last {FLARE_WINDOW} days.")
    # the stripe on the left shows how TODAY is going, so a warning about tomorrow does not recolor it; the pressure warning banner carries that
    return headline, zc, " ".join(notes), group_cards(cards)


PAT_CHIP = {"pattern": "Clear pattern", "maybe": "Maybe", "none": "No clear difference"}


def pat_chip(kind, col):
    """The 'how sure' pill used on every Patterns card: the same three words and the same look everywhere."""
    return f"<span class='chip' style='border-color:{col};color:{col}'>{PAT_CHIP[kind]}</span>"


def pat_card(title, tag, intro, body, foot="", color=MUTED):
    """One Patterns card: title with its day count, a one-line plain-language result, a table, then an optional note."""
    return (f"<div class='card pc pat' style='border-top:3px solid {color}'><div class='ct'><b style='color:var(--text);font-size:14px'>{title}</b> "
            f"<span class='muted'>({tag})</span></div>" + (f"<div class='pint'>{intro}</div>" if intro else "") + body + foot + "</div>")


def signal_card(f, zcol, title, what, lit, color):
    """Do your own low-HRV days (z <= -1 against your usual) come before worse days? Outcomes are things HRV does not define: Visible's stability score
    (2 or lower) and the 'I'm in a flare' answers you give. Compared for the same day, the next day and two days later."""
    z = f[zcol]
    low = (z <= FLARE_HRV_Z).where(z.notna())
    n_low = int((low == 1).sum())
    outs = [("Visible stability of 2 or lower", (f["vis_stab"] <= 2).where(f["vis_stab"].notna())),
            ("You answered \"in a flare\"", (f["flare_manual"] == 1).where(f["flare_manual"].notna()))]
    rows, shown, worse, better = "", 0, 0, 0
    for label, y in outs:
        for lag, when in ((0, "same day"), (1, "next day"), (2, "two days later")):
            d = pd.concat([low, y.shift(-lag)], axis=1).dropna()
            a_, b_ = d[d.iloc[:, 0] == 1].iloc[:, 1], d[d.iloc[:, 0] == 0].iloc[:, 1]
            if len(a_) < 4 or len(b_) < 8:
                continue
            ra, rb = 100 * a_.mean(), 100 * b_.mean()
            se = math.sqrt(max(a_.var(ddof=1) / len(a_) + b_.var(ddof=1) / len(b_), 0)) if len(a_) > 1 else 0
            t = (a_.mean() - b_.mean()) / se if se > 0 else 0.0
            kind = "pattern" if abs(t) >= 2 else "maybe" if abs(t) >= 1.3 else "none"
            col = (WARN if ra > rb else BETTER) if abs(t) >= 1.3 else MUTED
            if abs(t) >= 1.3:
                worse, better = worse + (ra > rb), better + (ra <= rb)
            rows += (f"<tr><td>{label}, {when}</td><td><b>{ra:.0f}%</b> <span class='muted'>({len(a_)} days)</span></td><td>{rb:.0f}%</td><td>{pat_chip(kind, col)}</td></tr>")
            shown += 1
    if shown:
        intro = ("Some results point to worse days after these days." if worse and not better else "Some results point to better days after these days." if better and not worse
                 else "Mixed results so far." if worse and better else "No clear difference from your other days so far. That is a result, not missing data.")
        body = (f"<table class='pt'><tr><th>What was looked for</th><th>After {what} days</th><th>After other days</th><th>How sure</th></tr>{rows}</table>")
    else:
        intro = ""
        body = (f"<div class='msg'>You have {n_low} {what} day{'s' if n_low != 1 else ''} in this window. To compare them with your flares, the app needs at least 4 such days and 8 other days "
                "that have a Visible stability score or a flare answer. Keep importing your Visible export and answering the daily flare question, and the results will appear here.</div>")
    short = title.split(":")[0]
    return pat_card(short, f"{n_low} days at or below {FLARE_HRV_Z:+g} SD of your usual", intro, body,
                    f"<details class='lit'><summary>Why this matters</summary>{hl(lit)}</details>", color)


AUTOIMMUNE_LINK = ("Why this applies across your conditions: the signal here is the inflammation-to-autonomic link, which autoimmune conditions share. In lupus, lower HRV went with higher "
                   "inflammatory markers (sTNFRII, MIG; Thanou 2016, 53 patients with active disease), and in rheumatoid arthritis HRV shifted before CRP rose (preliminary preprint, 53 patients). "
                   "Autoimmune mechanisms are also being studied in POTS. Evidence from one disease is a reasonable guide for another, not proof for each. ")


def hrv_outlier_card(f):
    lit = (AUTOIMMUNE_LINK + "What it shows: lower HRV goes with more active lupus and follows disease activity over weeks. In POTS, HRV differs by subtype (Gibbons 2013). "
           "In Visible's 4,244 users with ME/CFS or long COVID, falling HRV and rising resting heart rate against a person's own baseline predicted crashes. "
           "This card checks the same idea against your own days.")
    return signal_card(f, "hrv_z", "Low HRV days: an autoimmune flare signal", "low-HRV", lit, BETTER)


def steps_outlier_card(f):
    if "steps_z" not in f or f["steps_z"].notna().sum() < 14:
        return ""
    lit = (AUTOIMMUNE_LINK + "What it shows: in the rheumatoid arthritis preprint (Apple Watch, Fitbit or Oura; not yet peer reviewed), step counts fell before and during symptomatic flares, and a model combining "
           "steps with heart rate flagged flares up to 28 days ahead. This card checks whether your own low-step days line up with your flares.")
    return signal_card(f, "steps_z", "Low step days: an autoimmune flare signal", "low-step", lit, BETTER)


def period_flare_card(f):
    """Do flare days gather around the start of your periods? Window = 2 days before to 3 days after each logged period start, compared with all other days that have a known flare status.
    Reports each period separately plus the overall rate, so you can see whether it repeats cycle after cycle."""
    if not TRACK_PERIOD or "cycle" not in f.attrs:
        return ""
    known = f["flare_status"].ne("unknown")
    flare = f["flare_day"].fillna(False).astype(bool)
    starts = [e["start"] for e in f.attrs["cycle"].get("episodes", []) if e["start"] >= f.index[0]]
    inwin = pd.Series(False, index=f.index)
    per, lines = [], ""
    for st in starts:
        w = f.index[(f.index >= st - pd.Timedelta(days=2)) & (f.index <= st + pd.Timedelta(days=3))]
        w = [d for d in w if known[d]]
        inwin[w] = True
        if len(w) >= 3:
            hit = [d for d in w if flare[d]]
            per.append((st, len(hit), len(w)))
            lines += (f"<tr><td>{st:%b %d}</td><td>" + (", ".join(f"{d:%b %d}" for d in hit) if hit else "<span class='muted'>none</span>") + f"</td><td>{len(w)} days</td><td>{pat_chip('maybe', WARN) if hit else pat_chip('none', MUTED)}</td></tr>")
    a_, b_ = flare[inwin & known].astype(float), flare[~inwin & known].astype(float)
    n_hit = sum(1 for _, h, _ in per if h)
    color = BETTER
    if not per:
        intro = ""
        body = ("<div class='msg'>No period start in this window has flare data around it yet. Log your period starts (daily check-in or Garmin cycle tracking) and answer the flare question or import "
                "Visible, and each period will be compared here.</div>")
    else:
        ra, rb = 100 * a_.mean(), (100 * b_.mean() if len(b_) else float("nan"))
        se = math.sqrt(a_.var(ddof=1) / len(a_) + b_.var(ddof=1) / len(b_)) if len(a_) > 1 and len(b_) > 1 else 0
        t = (a_.mean() - b_.mean()) / se if se > 0 else 0.0
        color = WARN if ra > rb and abs(t) >= 1.3 else BETTER if abs(t) >= 1.3 and ra < rb else MUTED
        kind = "pattern" if abs(t) >= 2 else "maybe" if abs(t) >= 1.3 else "none"
        intro = (f"A flare day showed up around the start of <b>{n_hit} of {len(per)}</b> logged period{'s' if len(per) != 1 else ''}. "
                 + (f"<b>{ra:.0f}%</b> of days in the window were flare days, against <b>{rb:.0f}%</b> on all other days." if len(b_) else ""))
        body = ("<table class='pt'><tr><th>Period began</th><th>Flare days around it</th><th>Days with flare data</th><th>How sure</th></tr>"
                + lines + f"<tr><td><b>All periods</b></td><td><b>{ra:.0f}%</b> vs <b>{rb:.0f}%</b> on other days</td><td>{len(a_)} days</td><td>{pat_chip(kind, color)}</td></tr></table>")
    lit = (" Many people with POTS, lupus and other autoimmune conditions report flares and symptoms that peak around menstruation. In POTS, lightheadedness was worst during menstruation (Peggs 2012), "
           "and resting heart rate and HRV shift with the cycle in wearable data (WHOOP; Schmalenberger 2020). This card checks your own history so you can see how consistent it is for you.")
    return pat_card("Period start and flares", "2 days before to 3 days after each period starts", intro if per else "", body,
                    f"<details class='lit'><summary>Why this matters</summary>{hl(lit)}</details>", color)


RECOVER_DAYS = 2             # consecutive "back to normal" days before an episode counts as recovered


def _recovery_ok(f):
    """True on days your own signals look back to baseline, False when they clearly do not, NaN when there is nothing to judge from.
    Uses 3-day averages so one noisy day does not reset recovery (HRV-guided training uses rolling averages against a personal normal range of about 0.75 SD).
    Back to baseline = no flare day, 3-day HRV not below 0.75 SD under usual, 3-day resting HR not 0.75 SD over usual, 3-day stability 3 or better."""
    sm = lambda s_: s_.rolling(3, min_periods=1).mean()
    hz, rz, st = sm(f["hrv_z"]), sm(f["rhr_z"]), sm(f["stability"])
    bad = (f["flare_day"].fillna(False) | (hz <= -0.75).fillna(False) | (rz >= 0.75).fillna(False) | (st < 3).fillna(False))
    known = f["hrv_z"].notna() | f["stability"].notna() | f["flare_day"].notna()
    ok = pd.Series(np.where(bad, 0.0, 1.0), index=f.index)
    return ok.where(known)


def _recovery_days(ok, start, stop=None):
    """Days from `start` until RECOVER_DAYS good days in a row (unknown days are skipped). Returns (days, date) or (None, None) if not yet."""
    run, first = 0, None
    for k in range(start, len(ok) if stop is None else min(stop, len(ok))):
        v = ok.iloc[k]
        if pd.isna(v):
            continue
        if v == 1.0:
            run += 1
            first = first or ok.index[k]
            if run >= RECOVER_DAYS:
                return (ok.index.get_loc(first) - start), first
        else:
            run, first = 0, None
    return None, None


def recovery_episodes(f):
    """Flare episodes (flare days no more than 2 days apart) with the exertion before them and how long it took to get back to baseline."""
    day = f["flare_day"].fillna(False).to_numpy()
    n = len(f)
    eps, k = [], 0
    while k < n:
        if not day[k]:
            k += 1
            continue
        s = e = k
        j = k + 1
        while j < n and j <= e + 3:          # gap of up to 2 quiet days stays in the same episode
            if day[j]:
                e = j
            j += 1
        eps.append((s, e))
        k = e + 1
    ok = _recovery_ok(f)
    merged = []                              # flares at most 4 quiet days apart with no real recovery between them, or up to 3 quiet days with no HRV at all, count as one flare
    for ep in eps:
        no_hrv = (merged and ep[0] - merged[-1][1] - 1 <= 3 and "hrv" in f
                  and not f["hrv"].iloc[merged[-1][1] + 1:ep[0]].notna().any())      # up to 3 quiet days with no HRV at all can not show recovery either way
        if merged and (no_hrv or (ep[0] - merged[-1][1] <= 5 and _recovery_days(ok, merged[-1][1] + 1, ep[0])[0] is None)):
            merged[-1] = (merged[-1][0], ep[1])
        else:
            merged.append(ep)
    eps = merged
    imin = f["imin"] if "imin" in f else pd.Series(np.nan, index=f.index)
    heavy = float(imin.dropna().quantile(0.75)) if imin.notna().sum() >= 7 and imin.dropna().quantile(0.75) > 0 else np.nan
    out = []
    for i, (s, e) in enumerate(eps):
        nxt = eps[i + 1][0] if i + 1 < len(eps) else None
        before = f.iloc[max(0, s - 3):s]
        trig = []
        if (before["pace_over"].fillna(0) > 0).any():
            trig.append("over your pace ceiling")
        if "steps_z" in before and (before["steps_z"] >= 1.5).any():
            trig.append("a big step day")
        if not pd.isna(heavy) and (imin.iloc[max(0, s - 3):s] > heavy).any():
            trig.append("heavy activity minutes")
        pc = f["p_change"] if "p_change" in f else pd.Series(np.nan, index=f.index)
        if (pc.iloc[max(0, s - 3):s + 1] < PRESSURE_DROP_HPA).any():
            trig.append("a pressure drop")
        d, when = _recovery_days(ok, e + 1, nxt)
        stop_ = (e + 1 + d + 1) if d is not None else (nxt if nxt is not None else n)
        pdrop = [f.index[q] for q in range(e + 1, min(stop_, n)) if pc.iloc[q] < PRESSURE_DROP_HPA]
        out.append({"pdrop": pdrop, "start": f.index[s], "end": f.index[e], "len": e - s + 1, "trig": trig, "days": d, "back": when,
                    "open": d is None and nxt is None, "relapse": d is None and nxt is not None, "span": (e - s + 1) + (d + 1 if d is not None else 0)})
    return out


def build_recovery_html(f):
    try:
        eps = recovery_episodes(f)
    except Exception as ex:
        log(f"Could not build the recovery section: {ex}")
        return ""
    head = ("<h2>Recovery after a flare</h2><p class='sub'>How many days it took to recover after each flare, and what came before it. "
            f"Recovered means {RECOVER_DAYS} days in a row with no flare day and your 3-day averages back in your normal range: HRV not clearly low, resting heart rate not high, stability 3 or better. Averages are used so one noisy day does not undo your recovery.</p>")
    if not eps:
        return head + "<div class='panel muted'>No flare days found in this window yet, so there is nothing to time.</div>"
    done = [e for e in eps if e["days"] is not None]
    rows = ""
    for e in eps[-8:][::-1]:
        when = f"{e['start']:%b %d}" + ("" if e["start"] == e["end"] else f" to {e['end']:%b %d}")
        rec_n = (e["days"] + 1) if e["days"] is not None else 0
        cells = "<i class='rf'></i>" * e["len"] + ("<i class='rr'></i>" * rec_n if not e["open"] and not e["relapse"] else "<i class='ro'></i>" * 2 if e["open"] else "")
        if e["open"]:
            word, col = "Still recovering", ALERT
        elif e["relapse"]:
            word, col = "Flared again before recovering", WARN
        else:
            word, col = f"{rec_n} day{'s' if rec_n != 1 else ''} to recover", (WARN if e["days"] >= 4 else TYPICAL)
        sub = (f"back to normal from {e['back']:%b %d}" if e.get("back") is not None and not e["open"] and not e["relapse"] else "")
        chips = "".join(f"<span class='rch'>{t}</span>" for t in e["trig"]) or "<span class='rch dim'>nothing standing out</span>"
        pd_ = (f"<span class='rch pd'>pressure drop while recovering: {', '.join(f'{d:%b %d}' for d in e['pdrop'])}</span>" if e["pdrop"] else "")
        rows += (f"<div class='rrow'><div class='rwhen'><b>{when}</b><span>{e['len']} flare day{'s' if e['len'] != 1 else ''}</span></div>"
                 f"<div class='rmid'><div class='rbar'>{cells}</div><div class='rchips'>{chips}{pd_}</div></div>"
                 f"<div class='rres'><b style='color:{col}'>{word}</b><span>{sub}</span></div></div>")
    tiles = ""
    if done:
        med = int(round(float(np.median([e["span"] for e in done]))))
        _ex = lambda e: any(t != "a pressure drop" for t in e["trig"])       # exertion = pace ceiling, big step day or heavy activity; a pressure drop is weather
        after_ex = [e["days"] + 1 for e in done if _ex(e)]
        after_no = [e["days"] + 1 for e in done if not _ex(e)]
        wp = [e["days"] + 1 for e in done if e["pdrop"]]
        wn = [e["days"] + 1 for e in done if not e["pdrop"]]
        md = lambda v: round(float(np.median(v)))
        tile = lambda big, lab, sm="": f"<div class='rtile'><div class='rbig'>{big}</div><div class='rlab'>{lab}</div>" + (f"<div class='rsm'>{sm}</div>" if sm else "") + "</div>"
        tiles = tile(f"{med} days", "typical flare, start to recovered", f"{len(done)} flare{'s' if len(done) != 1 else ''} timed")
        if after_ex and after_no:
            tiles += tile(f"{md(after_ex)} vs {md(after_no)} days", "to recover: after exertion vs otherwise", "median days after the flare ends")
        if wp and wn:
            tiles += tile(f"{md(wp)} vs {md(wn)} days", "to recover: pressure drop while recovering vs none", "median days after the flare ends")
        tiles = f"<div class='rtiles'>{tiles}</div>"
    else:
        tiles = "<div class='msg' style='margin-bottom:12px'>None of the flares in this window has fully recovered yet, so there is no typical time to show.</div>"
    key = ("<div class='rkey'><span><i class='rf'></i>flare days</span><span><i class='rr'></i>days to recover</span><span><i class='ro'></i>still recovering</span></div>")
    return head + tiles + "<div class='panel rpanel'>" + key + rows + (
        "<div class='muted' style='margin-top:10px;font-size:12.5px'>Days with no HRV, stability or flare information are skipped. The recovery days count from the end of the flare. "
        "&ldquo;Still recovering&rdquo; means your latest flare has not settled yet or is waiting on more readings. &ldquo;Flared again before recovering&rdquo; means the next flare began before you had two good days.</div></div>")


def _plain_label(t):
    t = t.capitalize()
    for w in ("hrv", "rhr"):
        t = re.sub(rf"\b{w}\b", w.upper(), t, flags=re.I)
    return t


def build_insights_html(f, parts=False):
    cards, thin, notes = compute_insights(f)
    try:
        sig = [hrv_outlier_card(f), steps_outlier_card(f), period_flare_card(f)]
    except Exception as ex:
        sig = []
        log(f"Could not build the low-HRV comparison: {ex}")
    sig_html = "".join(x for x in sig if x)
    CYC = ("Menstrual", "Follicular", "Luteal", "Last 5 days")
    finds, groups = [], {"life": "", "cycle": ""}
    low = lambda t: t if t[:2].isupper() else t[:1].lower() + t[1:]
    for c in cards:
        rows, worse_l, better_l = "", [], []
        for r in c["rows"][:6]:
            if r["worse"] == 0:
                col, word = MUTED, "higher" if r["diff"] > 0 else "lower"
            else:
                bad = (r["diff"] > 0) == (r["worse"] > 0)
                col, word = (WARN, "worse") if bad else (BETTER, "better")
            kind = r["verdict"] if r["verdict"] in ("pattern", "maybe") else "maybe"
            lab = _plain_label(r["label"])
            rows += (f"<tr><td>{lab}</td><td><b>{r['a']}</b></td><td>{r['b']}</td>"
                     f"<td style='color:{col}'><b>{word}</b> ({r['diff']:+.1f}{r['unit']})</td><td>{pat_chip(kind, col)}</td></tr>")
            if r["verdict"] in ("pattern", "maybe"):
                (worse_l if word == "worse" else better_l if word == "better" else []).append(low(lab))
                finds.append((0 if r["verdict"] == "pattern" else 1, -abs(r["t"]), col, c["title"], f"{low(lab)} was {word}", f"{r['a']} vs {r['b']}", r["verdict"]))
        if rows:
            bits = ([f"worse: {', '.join(worse_l)}"] if worse_l else []) + ([f"better: {', '.join(better_l)}"] if better_l else [])
            intro = ("On these days, " + "; ".join(bits) + ".") if bits else "No clear difference from your other days."
            body = ("<table class='pt'><tr><th>Measure</th><th>On these days</th><th>Other days</th><th>Difference</th><th>How sure</th></tr>" + rows + "</table>")
        else:
            if c["quiet"]:
                intro = "No clear difference from your other days. That is a result, not missing data."
                body = ("<table class='pt'><tr><th>Measure</th><th>How sure</th></tr>"
                        + "".join(f"<tr><td>{_plain_label(q)}</td><td>{pat_chip('none', MUTED)}</td></tr>" for q in c["quiet"]) + "</table>")
            else:
                intro = ""
                body = f"<div class='msg'>{c['n']} days with this factor are tracked, but there was not enough to compare yet.</div>"
        card = pat_card(c["title"], f"{c['n']} days", intro, body, "", MUTED)
        groups["cycle" if c["title"].startswith(CYC) else "life"] += card
    finds.sort(key=lambda x: (x[0], x[1]))
    if finds:
        items = "".join(f"<div class='sumrow'>{pat_chip(v, col)}<div><b>{t}</b>: {what}</div><div class='muted'>{vals}</div></div>"
                        for _, _, col, t, what, vals, v in finds[:6])
        summary = pat_card("What your data shows", "the clearest results from your other Patterns tabs", "", items, "", BETTER)
    else:
        summary = pat_card("What your data shows", "nothing yet", "", "<div class='msg'>Nothing stands out yet. That is normal early on: each comparison needs about 4 days with the factor and 10 without.</div>", "", MUTED)
    grid = "<div class='cards pgrid' style='grid-template-columns:repeat(auto-fill,minmax(min(460px,100%),1fr))'>"
    html = summary
    P = {"summary": summary, "life": "", "cycle": "", "early": ""}
    if groups["life"]:
        P["life"] = "<div class='tgh'><h3>Sleep, activity and weather</h3><i></i></div>" + grid + groups["life"] + "</div>"
    if groups["cycle"]:
        P["cycle"] = "<div class='tgh'><h3>Your cycle</h3><i></i></div>" + grid + groups["cycle"] + "</div>"
    if sig_html:
        P["early"] = "<div class='tgh'><h3>Early warning signs</h3><i></i></div>" + grid + sig_html + "</div>"
    html += P["life"] + P["cycle"] + P["early"]
    tail = ""
    if thin:
        tail += f"<p class='muted' style='margin-top:10px'>Too few days to compare yet: {'; '.join(thin)}.</p>"
    for n_ in notes:
        tail += f"<p class='muted'>{n_}</p>"
    legend = ("<div class='panel' style='margin:0 0 14px;font-size:13.5px;max-width:940px'><b>How to read these cards.</b> Each table compares days with that factor against all your other days. "
              f"{pat_chip('pattern', MUTED)} the difference is large compared with your normal day-to-day swings. {pat_chip('maybe', MUTED)} an early hint that firms up as you log more days. "
              f"{pat_chip('none', MUTED)} the days look about the same. Orange means worse for you, blue means better.</div>")
    if parts:
        P["summary"] = legend + "<div style='max-width:940px'>" + P["summary"] + "</div>" + tail
        return P
    return legend + html + tail


def pct_color(p):
    """Flare-share color, same scale as severity: gray under 20%, blue 20-39, yellow 40-59, orange 60-79, red 80+."""
    return TYPICAL if p < 20 else BETTER if p < 40 else WATCH if p < 60 else WARN if p < 80 else ALERT


def pct_html(p):
    return f"<b style='color:{pct_color(p)}'>{p:.0f}%</b>"


PHASE_COLORS = {"Menstrual": "#CC79A7", "Follicular": "#56B4E9", "Ovulation window": "#F0E442", "Luteal": "#E69F00"}
PHASE_ORDER = ["Menstrual", "Follicular", "Ovulation window", "Luteal"]
_STUDY_RE = re.compile(r"\b(?!(?:In|Since|By|On|Until|After|Before|From|During|Over|Between|Of|At|For|To|Early|Late)\b)"
                      r"([A-Z][A-Za-z\-]+(?: et al\.)? (?:19|20)\d\d(?: review| preprint| abstract)?|WHOOP|PMC\d+|Visible's study of [\d,]+ users)")


def hl(text):
    """Puts a light highlight on study names (for example Peggs 2012) so they stand out in the research text. Bold and a tinted background, not color alone."""
    return _STUDY_RE.sub(lambda m: f"<span class='study'>{m.group(1)}</span>", text)


PHASE_INFO = {
    "Menstrual": ("Estrogen and progesterone are at their lowest and the uterine lining sheds. Cramps come from prostaglandins, and blood loss can leave some people low on iron.",
                  "Often the hardest days. Your watch can look fine on a day you feel bad, because resting heart rate tends to be lowest and HRV highest around days 2 to 7. "
                  "Histamine may also play a part (see the histamine note below).",
                  "In the one POTS study I found (Peggs 2012), lightheadedness was worst during menstruation, in patients and in healthy controls. "
                  "Wearable data (WHOOP) shows resting heart rate lowest and HRV highest around days 2 to 7. "
                  "Estrogen makes mast cells more reactive, so more histamine can be released around your period."),
    "Follicular": ("Estrogen climbs toward ovulation as a follicle matures.",
                   "Many people feel more energy and a steadier mood. "
                   "A reasonable time to use more of your pace-point ceiling, as long as today's stability and strain agree.",
                   "In the same POTS study (Peggs 2012) this was the best phase, with the least lightheadedness."),
    "Ovulation window": ("A surge of LH triggers the egg's release roughly a day later. Estrogen peaks, then dips. Discharge is often clear and stretchy.",
                         "Some people feel a one-sided lower-belly twinge or ache (mittelschmerz) for hours to a day or two, plus a bump in libido. "
                         "Counting days can't pinpoint ovulation, and with cycles that vary it can be off by several days, so treat this as a window, not a date.",
                         ""),
    "Luteal": ("Progesterone takes over. Resting body temperature rises a few tenths of a degree, and if there is no pregnancy the hormones fall again before the period.",
               "Often the weaker, more sluggish phase. Sleep, mood and energy often dip, and PMS-type symptoms peak in the last days before the period. "
               "Some people with POTS or lupus report feeling worse premenstrually. Your own table below shows whether the pattern holds for you.",
               "In wearable data (WHOOP) resting heart rate runs about 2 to 3 bpm higher and HRV about 4 to 5 ms lower than in the follicular phase, "
               "and in lab studies higher-than-usual progesterone goes with lower HRV (Schmalenberger 2020). "
               "Histamine is one proposed reason: the enzyme that breaks it down (DAO) is higher in the luteal phase in one study, but estrogen also makes mast cells release more, "
               "and flushing, itching, headaches, hives or a racing heart before a period are the kind of symptoms people link to it (see the histamine note below)."),
}


def _pt(cx, cy, r, deg):
    a_ = math.radians(deg - 90)
    return cx + r * math.cos(a_), cy + r * math.sin(a_)


def _arc(cx, cy, ro, ri, a0, a1):
    a1 = min(a1, a0 + 359.99)
    big = 1 if a1 - a0 > 180 else 0
    p0, p1, p2, p3 = _pt(cx, cy, ro, a0), _pt(cx, cy, ro, a1), _pt(cx, cy, ri, a1), _pt(cx, cy, ri, a0)
    return (f"M{p0[0]:.1f},{p0[1]:.1f} A{ro},{ro} 0 {big} 1 {p1[0]:.1f},{p1[1]:.1f} L{p2[0]:.1f},{p2[1]:.1f} "
            f"A{ri},{ri} 0 {big} 0 {p3[0]:.1f},{p3[1]:.1f} Z")


def cycle_now(f):
    """Where today sits in the cycle, or None when there is no recent logged period start."""
    ci = f.attrs.get("cycle") or {}
    if not ci.get("starts") or pd.isna(f["cycle_day"].iloc[-1]):
        return None
    day, L, P = int(f["cycle_day"].iloc[-1]), int(ci["cycle_len"]), int(ci["period_len"])
    ov = int(ci["ov_day"] or max(L - LUTEAL_DAYS, P + 3))
    total = max(L, day + 2)
    return {"day": day, "phase": f["phase"].iloc[-1], "L": L, "P": P, "ov": ov, "total": total, "start": ci["starts"][-1],
            "ov_src": ci.get("ov_src", "calendar"), "range": ci.get("next_range"), "next": ci.get("next_start"), "stats": ci.get("stats")}


def _phase_bounds(cn):
    """[(phase, first_index, end_index)] in zero-based days of the cycle."""
    P, ov, tot = cn["P"], cn["ov"], float(cn["total"])
    return [("Menstrual", 0, P), ("Follicular", P, ov - 2), ("Ovulation window", ov - 2, ov + 1), ("Luteal", ov + 1, tot)]


def build_wheel_svg(cn):
    """A game-style cycle dial: one block per day, colored by phase. Days so far are bright, days to come are dim, today is outlined."""
    cx = cy = 130
    ro, ri = 118, 84
    T = int(cn["total"])
    deg = 360.0 / T
    gap = 1.6 if T <= 40 else 1.0
    P, ov = cn["P"], cn["ov"]
    bounds = _phase_bounds(cn)
    parts = ["<circle cx='130' cy='130' r='72' fill='none' stroke='#2a323d' stroke-width='2' stroke-dasharray='3 5'/>"]
    for k in range(T):
        ph = next((n for n, d0, d1 in bounds if d0 <= k < d1), "Luteal")
        col = PHASE_COLORS[ph]
        now = (k + 1 == cn["day"])
        past = (k + 1 <= cn["day"])
        d = _arc(cx, cy, ro, ri, k * deg + gap, (k + 1) * deg - gap)
        extra = " class='cy-now' stroke='#fff' stroke-width='3'" if now else ""
        parts.append(f"<path d='{d}' fill='{col}' fill-opacity='{1 if past else .34}'{extra}><title>Day {k + 1}: {ph}{' (today)' if now else ''}</title></path>")
    fs, fe = max(ov - 5, 0), ov + 1                       # fertile window: the 5 days before ovulation and the day of it
    parts.append(f"<path d='{_arc(cx, cy, ro + 9, ro + 4, fs * deg, fe * deg)}' fill='#E4E2DC'><title>Fertile window (estimated), days {int(fs) + 1} to {int(fe)}</title></path>")
    pc = PHASE_COLORS.get(cn["phase"], "#8d96a3")
    parts.append(f"<text x='{cx}' y='{cy - 44}' text-anchor='middle' class='cy-k' font-size='11' letter-spacing='2'>DAY</text>")
    parts.append(f"<text x='{cx}' y='{cy - 2}' text-anchor='middle' class='cy-n' font-size='52' font-weight='800'>{cn['day']}</text>")
    parts.append(f"<rect x='{cx - 52}' y='{cy + 10}' width='104' height='22' rx='3' fill='{pc}'/>")
    parts.append(f"<text x='{cx}' y='{cy + 25}' text-anchor='middle' fill='#0b0f15' font-size='12' font-weight='800' letter-spacing='.5'>{cn['phase'].upper()}</text>")
    parts.append(f"<text x='{cx}' y='{cy + 46}' text-anchor='middle' fill='#8d96a3' font-size='11'>of about {cn['L']}</text>")
    return f"<svg class='cywheel' viewBox='-14 -14 288 288' width='270' role='img' aria-label='Cycle wheel, day {cn['day']}, {cn['phase']}'>{''.join(parts)}</svg>"


def _days_word(n):
    return "today" if n == 0 else f"in {n} day{'s' if n != 1 else ''}" if n > 0 else f"{-n} day{'s' if n != -1 else ''} ago"


def cycle_quest_cards(f, cn):
    """Four 'next up' cards: next period, ovulation, fertile window, and progress through the current phase."""
    today = f.index[-1]
    rng, ovd = cn["range"], cn["start"] + pd.Timedelta(days=cn["ov"] - 1)
    fs, fe = cn["start"] + pd.Timedelta(days=max(cn["ov"] - 5, 0)), cn["start"] + pd.Timedelta(days=cn["ov"])
    out = []
    if rng:
        dn = (cn["next"] - today).days
        out.append(card("Next period", _days_word(dn) if dn >= -2 else "any day now", "", f"expected {rng[0]:%b %d} to {rng[1]:%b %d}", PHASE_COLORS["Menstrual"],
                        tip="The middle of the expected range, from your own logged cycle lengths. A range is shown because cycles vary."))
    do = (ovd - today).days
    out.append(card("Ovulation", _days_word(do), "", f"around {ovd:%b %d}", "#F0E441",
                    tip="An estimate counted back from your typical cycle length, or from your discharge entries when you log them. Not a measured hormone."))
    if today <= fe:
        df_ = (fs - today).days
        out.append(card("Fertile window", "open now" if df_ <= 0 else _days_word(df_), "", f"{fs:%b %d} to {fe:%b %d}", "#E4E2DC",
                        tip="The 5 days before ovulation and the day of it, estimated."))
    bounds = _phase_bounds(cn)
    cur = next(((n, d0, d1) for n, d0, d1 in bounds if d0 <= cn["day"] - 1 < d1), None)
    if cur:
        n, d0, d1 = cur
        left_ = int(round(d1 - cn["day"]))
        out.append(card("Phase progress", f"day {cn['day'] - int(d0)}", f" of {int(round(d1 - d0))}", f"{n}: {left_} day{'s' if left_ != 1 else ''} to go" if left_ > 0 else f"{n}: last day", ("#F0E441" if n == "Ovulation window" else PHASE_COLORS[n]),
                        tip="How far you are through the current phase, from the calendar estimate."))
    return "<div class='cards cycq'>" + "".join(out) + "</div>"


def _grp_stats(f):
    """Per-phase table values: days, cycles, flare share, symptoms, strain, mood. Plus a Premenstrual row (last 5 days before a period)."""
    ok = f["flare_status"].ne("unknown")
    groups = {ph: f["phase"] == ph for ph in PHASE_ORDER}
    groups["Premenstrual"] = f["premens"]
    res = {}
    for k, m in groups.items():
        sub = f[m & ok] if k != "Premenstrual" else f[m & ok]
        if sub.empty:
            continue
        res[k] = {"n": len(sub), "cycles": int(sub["cycle_id"].nunique()), "flare": 100.0 * sub["flare_day"].fillna(False).mean(),
                  "sym": sub["symptoms"].mean(), "strain": sub["strain"].mean(), "sub": sub}
    base_sub = f[f["phase"].notna() & ok]
    base = 100.0 * base_sub["flare_day"].fillna(False).mean() if len(base_sub) else np.nan
    return res, base, len(base_sub)


def cycle_outlook(f, cn, stats=None):
    """Plain-language heads-up about whether a harder window is here or coming, based on your own flare history by phase, with general research as the fallback."""
    if cn is None:
        return None
    res, base, nbase = stats if stats is not None else _grp_stats(f)
    risky = {k: v for k, v in res.items() if v["n"] >= 5 and v["cycles"] >= 2 and not np.isnan(base)
             and v["flare"] >= 1.5 * base and v["flare"] >= base + 10}
    today = f.index[-1]
    nr = cn["range"]
    days_to = (nr[0] - today).days if nr else None
    in_prem = days_to is not None and days_to <= 5 and cn["day"] >= cn["L"] - 7
    if cn["phase"] in risky or (in_prem and "Premenstrual" in risky):
        k = cn["phase"] if cn["phase"] in risky else "Premenstrual"
        return ("elevated", ALERT, f"Higher-risk window: on {risky[k]['n']} past {k.lower()} days across {risky[k]['cycles']} cycles you were in a flare {risky[k]['flare']:.0f}% of the time, "
                f"against {base:.0f}% overall. Consider a lighter day.")
    if "Premenstrual" in risky and days_to is not None and 0 < days_to <= 10:
        return ("soon", WARN, f"Heads-up: the days just before your period have been rough for you ({risky['Premenstrual']['flare']:.0f}% flare days vs {base:.0f}% overall). "
                f"Your period is expected between {nr[0]:%b %d} and {nr[1]:%b %d}, so that window starts in roughly {max(days_to - 5, 0)} days.")
    if nbase >= 40 and len(res) >= 3 and all(v["n"] >= 5 for k, v in res.items() if k in PHASE_ORDER):
        return ("none", TYPICAL, "Your logged history doesn't show a phase with clearly more flare days yet. Keep logging: patterns need several cycles.")
    gen = ("General research, not your data: lightheadedness in POTS was worst during menstruation and best in the follicular phase (Peggs 2012), and many people feel "
           "worse in the days before a period. Not enough of your own history yet to say whether that holds for you.")
    return ("general", MUTED, gen)


def phase_cards_html(res, base, keys, cols, top=None):
    """Your numbers by phase as one card per phase: the flare-day share as the big number (with the all-days share marked on its bar), then the other measures.
    cols = [(key, label, format)]; res comes from _grp_stats."""
    out = ""
    for k in keys:
        r_ = res[k]
        col = PHASE_COLORS.get(k, "#B07AA1")
        lab = k if k != "Premenstrual" else "Last 5 days before a period"
        fl = r_["flare"]
        mark = (" <span class='lvt' style='background:#E0645C;color:#0b0f15'>HIGHEST</span>" if (top == k and len(keys) > 1 and not np.isnan(fl) and fl > (0 if np.isnan(base) else base)) else "")
        pos = "" if np.isnan(base) else f"<i class='pmk' style='left:{min(max(base, 0), 100):.0f}%' title='{base:.0f}% across all days'></i>"
        stats = "".join(f"<div><span>{n}</span><b>{fmt_.format(r_['sub'][c_].mean()) if r_['sub'][c_].notna().any() else '-'}</b></div>" for c_, n, fmt_ in cols)
        out += (f"<div class='pcard' style='border-top:3px solid {col}'><div class='pch'><b>{lab}</b>{mark}</div>"
                f"<div class='pbig'>{'-' if np.isnan(fl) else f'{fl:.0f}%'}<span> of days were flare days</span></div>"
                f"<div class='pbar'><i style='width:{0 if np.isnan(fl) else min(max(fl, 0), 100):.0f}%;background:{col}'></i>{pos}</div>"
                f"<div class='psub'>{r_['n']} days over {r_['cycles']} cycle{'s' if r_['cycles'] != 1 else ''}</div>"
                f"<div class='pstats'>{stats}</div></div>")
    return "<div class='pcards'>" + out + "</div>"


def histamine_tab_html(f):
    """The Histamine and Mast Cells subtab of the Cycle tab: a plain-words explainer, your own premenstrual numbers, what the evidence does and does not show for the
    H1 + H2 blocker combination, and sources. Studies are paraphrased, never quoted. It is information to bring to a doctor, not medical advice."""
    link = lambda u, t: f"<a href='{u}' target='_blank' rel='noopener'>{t}</a>"
    head = ("<div class='tgh'><h3>Histamine and mast cells</h3><i></i></div><p class='sub'>Mast cells are immune cells that store histamine and release it when triggered. Estrogen and progesterone change how easily they release it, "
            "which is one reason some people with POTS or mast cell problems feel much worse in the days before a period.</p>")
    # your numbers: built from whatever you have logged, and it fills in as more cycles are recorded
    mine = ""
    try:
        res, base, _nb = _grp_stats(f)
        cn_ = cycle_now(f)
        ncyc = int(f["cycle_id"].nunique()) if "cycle_id" in f else 0
        lines = ""
        if cn_ is not None:
            dleft = (cn_["next"] - f.index[-1]).days
            lines += (f"<div style='margin-bottom:8px'>Today is day <b>{cn_['day']}</b> of about {cn_['L']}, in the <b>{cn_['phase'].lower()}</b> phase"
                      + (f", and your next period is expected in about <b>{dleft} day{'s' if dleft != 1 else ''}</b>." if dleft > 0 else ", and your period is due about now.") + "</div>")
        order = PHASE_ORDER + ["Premenstrual"]
        have = [k for k in order if k in res and res[k]["n"] >= 3]
        if have:
            cols = [("symptoms", "Symptoms", "{:.1f}"), ("hrv", "HRV", "{:.0f}"), ("rhr", "Resting HR", "{:.0f}"), ("strain", "Strain", "{:+.1f}"), ("sleep_h", "Sleep (h)", "{:.1f}")]
            cols = [c for c in cols if c[0] in f and f[c[0]].notna().sum() >= 5]
            top = max(have, key=lambda k: res[k]["flare"])
            lines += (phase_cards_html(res, base, have, cols, top)
                      + "<div class='muted' style='margin-top:10px'>"
                      + ("" if np.isnan(base) else f"Across every day with a known phase, {base:.0f}% were flare days. ")
                      + f"Built from {ncyc} logged cycle{'s' if ncyc != 1 else ''}. "
                      + ("With only one or two cycles, treat differences as hints, not patterns. " if ncyc < 3 else "")
                      + "The last-5-days card overlaps the luteal one, and it appears once a cycle has ended.</div>")
        else:
            lines += ("<div class='muted'>Once a few days are logged in each phase, this fills in with your flare days, symptoms and heart numbers by phase, "
                      "and it updates every time the dashboard runs.</div>")
        mine = "<div class='tgh'><h3>Your own numbers</h3><i></i></div><div class='panel' style='overflow-x:auto'>" + lines + "</div>"
    except Exception as ex:
        log(f"Could not build the histamine page numbers: {ex}")
    known = (
        "<div class='tgh'><h3>What the research supports</h3><i></i></div><div class='cards pgrid' style='grid-template-columns:repeat(auto-fill,minmax(min(460px,100%),1fr))'>"
        "<div class='card' style='display:block;border-top:3px solid #5FD3A8'><div class='ct'><b style='color:var(--text);font-size:14px'>Well supported</b></div>"
        "<ul class='bl'><li>Mast cells carry receptors for estrogen and progesterone, and those hormones change how readily they release histamine (reviewed by Zierau and colleagues, 2012, <i>Frontiers in Immunology</i>). "
        "Much of the underlying work is in animals and in allergy and asthma research.</li>"
        "<li>About a third to 40% of women with asthma report worse symptoms around their period in that same review, a sign that immune reactivity moves with the cycle.</li>"
        "<li>Some people with POTS have signs of mast cell activation, and H1 and H2 blockers are commonly used by doctors for mast cell activation and chronic hives.</li></ul></div>"
        "<div class='card' style='display:block;border-top:3px solid #E8B84B'><div class='ct'><b style='color:var(--text);font-size:14px'>Suggestive, still early</b></div>"
        "<ul class='bl'><li>In a study of 36 healthy young women, DAO, an enzyme that helps clear histamine, was higher in the luteal phase than in the follicular phase (<i>Clinical Biochemistry</i>, 2013). "
        "That suggests histamine handling shifts across the cycle, but it does not show that this causes symptoms.</li>"
        "<li>A small report of 13 people with mast cell activation and POTS or low blood pressure on standing found urinary histamine breakdown products about twice the normal level, and 2 of the 8 with POTS "
        "said they felt worse before their period. Patients improved on H1 and H2 blockers, a nerve-calming medicine, or both (Shibao and colleagues, 2005, <i>Hypertension</i>). The authors called it anecdotal: the group was small and there was no comparison group.</li>"
        "<li>A 2025 review of histamine intolerance and diet (Jackson and colleagues, <i>Int J Mol Sci</i>) notes that estrogen raises mast cell reactivity and repeats the finding that DAO is higher in the luteal phase.</li></ul></div>"
        "<div class='card' style='display:block;border-top:3px solid #9AA5B4'><div class='ct'><b style='color:var(--text);font-size:14px'>Not yet shown</b></div>"
        "<ul class='bl'><li>No controlled trial has tested an H1 plus H2 blocker for premenstrual symptoms or PMDD. What exists is personal reports and expert opinion.</li>"
        "<li>It is not known why it helps some people. It could be histamine, a sedating effect that improves sleep, or a mast cell or allergy condition that was there all along.</li>"
        "<li>Nobody has shown who is likely to benefit, so a good result for one person is not a promise for another.</li></ul></div></div>")
    combo = (
        "<div class='tgh'><h3>Something some people find helpful</h3><i></i></div><div class='panel'>"
        "<div style='margin-bottom:10px'>Many women say that taking an <b>H1 antihistamine</b> (such as cetirizine, loratadine or fexofenadine) together with an <b>H2 blocker</b> (famotidine) "
        "in the days around their period eased cramps, flushing, headaches, itching, stomach upset, anxiety and a racing heart. The two types work on histamine in different places, "
        "and doctors already pair them for hives and mast cell conditions, so the idea fits what is known about histamine.</div>"
        "<div class='msg'>It has helped some people a lot, and it has not been tested in a trial for periods yet. It is something to be aware of and to talk through with your doctor, "
        "not a recommendation to take anything.</div>"
        "<b class='bh'>Things you may want to ask your doctor or pharmacist about</b><ul class='bl'>"
        "<li>Whether it could suit you, and what dose and timing would be right for you. Doses of famotidine are adjusted when kidney function is lower, which can matter with lupus.</li>"
        "<li>How it fits with the other medicines you take, and whether drowsiness could be a problem.</li>"
        "<li>Other options for severe premenstrual mood symptoms (PMDD), so you hear about everything available.</li>"
        "<li>Whether testing for mast cell activation makes sense for you, and how to time it.</li></ul>"
        "<div class='muted' style='margin-top:10px'>Get urgent help for trouble breathing, swelling of the face or throat, fainting, or a sudden widespread rash.</div></div>")
    mcas = (
        "<div class='tgh'><h3>If you have mast cell activation syndrome (MCAS)</h3><i></i></div><div class='cards pgrid' style='grid-template-columns:repeat(auto-fill,minmax(min(460px,100%),1fr))'>"
        "<div class='card' style='display:block;border-top:3px solid #CC79A7'><div class='ct'><b style='color:var(--text);font-size:14px'>Common triggers</b></div>"
        "<ul class='bl'><li>Heat, hot showers and hot weather</li><li>Exercise and overexertion</li><li>Stress and poor sleep</li>"
        "<li>Alcohol, and some foods or additives for some people</li><li>Some medicines, including NSAIDs such as ibuprofen and aspirin, and some opioids, anesthetics and imaging contrast. Always tell a new clinician you have MCAS.</li>"
        "<li>Fever, infection and illness</li><li>Pressure or friction on the skin, and insect stings</li><li>Hormone shifts, including the days before a period</li></ul>"
        "<div class='muted' style='margin-top:8px'>Triggers differ a lot between people and can vary for one person over time. Your own Patterns tab (Triggers) shows which of these line up with your flare days.</div></div>"
        "<div class='card' style='display:block;border-top:3px solid #CC79A7'><div class='ct'><b style='color:var(--text);font-size:14px'>What people often discuss with their doctors</b></div>"
        "<ul class='bl'><li>Learning your own triggers and planning around them.</li>"
        "<li>H1 and H2 antihistamines, which many people with MCAS use, often together.</li>"
        "<li>Mast cell stabilizing medicines such as cromolyn or ketotifen, and montelukast.</li>"
        "<li>Some people also look at a low-histamine way of eating.</li>"
        "<li>An emergency plan, including an epinephrine auto-injector for people at risk of severe reactions.</li></ul>"
        "<div class='muted' style='margin-top:8px'>This is a list of what exists, not advice. What fits you is something to work out with your own doctor.</div></div>"
        "<div class='card' style='display:block;border-top:3px solid #CC79A7'><div class='ct'><b style='color:var(--text);font-size:14px'>About diagnosis and tests</b></div>"
        "<ul class='bl'><li>Diagnosis usually rests on typical episodes, a raised mast cell marker during an episode, and a good response to treatment. Experts have proposed two sets of criteria that differ in who qualifies (Afrin and colleagues, <i>Diagnosis</i>, 2020).</li>"
        "<li>The markers, such as blood tryptase or urine histamine and prostaglandin breakdown products, are only raised during or soon after an episode, so timing of the sample matters. Ask your doctor how to collect during a flare.</li>"
        "<li>The link between MCAS and POTS is not well understood, and many conditions share the same symptoms.</li></ul></div>"
        "<div class='card' style='display:block;border-top:3px solid #CC79A7'><div class='ct'><b style='color:var(--text);font-size:14px'>Using this dashboard with MCAS</b></div>"
        "<ul class='bl'><li>Log symptoms and any trigger you suspect in the same check-in each day, so flare days and triggers sit side by side.</li>"
        "<li>Watch the days around your period above: if flare days cluster there, bring the numbers to your appointment.</li>"
        "<li>Compare a hot or hard-exertion day with the next day's HRV, resting heart rate and symptom score on the Timeline tab.</li>"
        "<li>Note any new medicine, because a change in treatment can look like a change in your cycle.</li></ul></div></div>")
 
    supp = (
        "<div class='tgh'><h3>Supplements some people with MCAS look into</h3><i></i></div><div class='panel'>"
        "<div style='margin-bottom:10px'>Some MCAS specialists and patients say certain supplements have made a real difference for them, and many clinicians are sharing those experiences. "
        "That is worth knowing about. Most of these have not been studied in people with MCAS yet, so the honest picture is that they look promising for some individuals and are still unproven.</div>"
        "<table class='tbl'><tr><th>Supplement</th><th>What people have found</th><th>Good to know</th></tr>"
        "<tr><td>Quercetin (and luteolin)</td><td>Plant compounds that calmed mast cells in lab studies, in one study about as well as the medicine cromolyn. Studies in people with MCAS are still lacking.</td>"
        "<td>Food rarely contains enough to matter. Very high amounts of plant flavonoids may be hard on the liver.</td></tr>"
        "<tr><td>Vitamin D</td><td>Low vitamin D has been linked to more mast cell activity. Having a low level corrected is worthwhile in its own right.</td>"
        "<td>A simple blood test shows whether you are low. Too much can be harmful.</td></tr>"
        "<tr><td>Vitamin C</td><td>Often described as calming mast cells, though there is little human research behind it.</td>"
        "<td>Foods rich in it are an easy place to start. Some people react to certain forms or fillers.</td></tr>"
        "<tr><td>Palmitoylethanolamide (PEA)</td><td>A fat the body makes that may quiet mast cell signals and pain. It is still waiting for studies in people with MCAS.</td>"
        "<td>Its long-term safety is not well known.</td></tr>"
        "<tr><td>Omega-3 (fish or algae oil)</td><td>Gentle anti-inflammatory support in general. It comes up with MCAS mostly because low-histamine eating avoids oily fish.</td>"
        "<td>Some products also contain vitamin A, so it helps to read the label.</td></tr>"
        "<tr><td>Probiotics</td><td>Not studied in MCAS. Some strains make histamine, and fermented foods are high in it.</td>"
        "<td>They can make some people feel worse, so the strain matters.</td></tr></table>"
        "<div class='msg' style='margin-top:12px'>These have shown promise for some individuals and are worth bringing up with your doctor. "
        "As always, please do not start any new supplement without talking to a doctor or pharmacist first, since they can interact with medicines. "
        "Fillers, dyes and additives are a common cause of reactions in MCAS, so ask about products with few of them, and a plain capsule or liquid can be easier to tolerate. "
        "This is information to share at an appointment and is not intended as medical advice.</div></div>")
    signs = (
        "<div class='tgh'><h3>Signs people often connect with histamine</h3><i></i></div><div class='panel'>"
        "<div class='muted' style='margin-bottom:6px'>These overlap heavily with POTS, with lupus flares, and with ordinary premenstrual symptoms, so none of them proves a histamine cause.</div>"
        "<ul class='bl'><li>Flushing, itching, hives, or skin that welts when scratched</li><li>Headache or migraine that follows the cycle</li>"
        "<li>Nausea, cramping, loose stools or reflux</li><li>Stuffy nose, watery eyes, or a tight chest</li>"
        "<li>A faster heartbeat, lightheadedness, or feeling shaky after meals, heat, or a hot shower</li>"
        "<li>Symptoms that cluster in the days before a period and ease once it starts</li></ul></div>")
    src = (
        "<div class='tgh'><h3>Sources</h3><i></i></div><div class='panel'><ul class='bl'>"
        f"<li>Zierau O, Zenclussen AC, Jensen F. Role of female sex hormones, estradiol and progesterone, in mast cell behavior. <i>Front Immunol</i> 2012. {link('https://pubmed.ncbi.nlm.nih.gov/22723800/', 'PubMed')}</li>"
        f"<li>Effect of the menstrual cycle on serum diamine oxidase levels in healthy women. <i>Clin Biochem</i> 2013. {link('https://pubmed.ncbi.nlm.nih.gov/23099198/', 'PubMed')}</li>"
        f"<li>Afrin LB, et al. Diagnosis of mast cell activation syndrome: a global consensus-2. <i>Diagnosis</i> 2020. {link('https://pubmed.ncbi.nlm.nih.gov/32324159/', 'PubMed')}</li>"
        "<li>POTS UK, mast cell activation in POTS (patient information), and Mast Cell Action, supplements for MCAS (patient guide).</li>"
        f"<li>Shibao C, Arzubiaga C, Roberts LJ 2nd, Raj S, Black B, Harris P, Biaggioni I. Hyperadrenergic postural tachycardia syndrome in mast cell activation disorders. <i>Hypertension</i> 2005;45:385-390. {link('https://pubmed.ncbi.nlm.nih.gov/15710782', 'PubMed')}</li>"
        f"<li>Jackson K, Busse W, Gálvez-Martín P, Terradillos A, Martínez-Puig D. Evidence for dietary management of histamine intolerance. <i>Int J Mol Sci</i> 2025;26(18):9198. {link('https://www.mdpi.com/1422-0067/26/18/9198', 'Journal')}</li></ul>"
        "<div class='muted'>This page summarizes research in plain words and is not medical advice. Check anything you act on with your own doctor.</div></div>")
    return "<div class='info'>" + head + mine + known + combo + mcas + supp + signs + src + "</div>"


def build_cycle_html(f):
    if not TRACK_PERIOD:
        return ""
    ci = f.attrs.get("cycle") or {}
    head = ("<h2>Cycle tracker</h2><p class='sub'>Period days come from everything you have recorded: the daily check-in, <code>period</code> in symptoms.csv, Garmin's cycle tracking and "
            "Visible's Period tracker, all saved locally. A period is carried forward from its first logged day, and a \"no\" ends it. "
            "Phases are calendar estimates, not measured hormones.</p>")
    cn = cycle_now(f)
    if not ci.get("starts"):
        return head + ("<div class='panel'>No period dates yet. Answer the daily question when the app starts (say when it began), or put <code>1</code> in the "
                       "<code>period</code> column of symptoms.csv on the first day.</div>")
    st = ci.get("stats")
    gs = f.attrs.get("garmin_cycle")
    garmin_line = ""
    if gs and gs.get("cycleType"):
        garmin_line = (f"<div class='muted' style='margin:0 0 10px'>Garmin's own cycle tracking says: cycle type <b style='color:var(--text)'>{str(gs['cycleType']).lower()}</b>, "
                       f"predicted cycle length {gs.get('predictedCycleLength')} days, period length {gs.get('periodLength')} days, current cycle started {gs.get('startDate')}.</div>")
    if cn is None:
        last = ci["starts"][-1]
        top = (f"<div class='panel'>Your most recent logged period began {last:%b %d, %Y}, which is too long ago to place today in a cycle. "
               "Log your latest start (the daily question asks for the start date) and the wheel will appear.</div>")
    else:
        stats = _grp_stats(f)
        ol = cycle_outlook(f, cn, stats)
        fert = f"{(cn['start'] + pd.Timedelta(days=max(cn['ov'] - 5, 0))):%b %d} to {(cn['start'] + pd.Timedelta(days=cn['ov'])):%b %d}"
        ovd = cn["start"] + pd.Timedelta(days=cn["ov"] - 1)
        ov_note = ("from your discharge entries" if cn["ov_src"] == "discharge" else
                   ("a rough guess" if st is None or (st["recent_max"] - st["recent_min"]) > 7 else "an estimate") + " counted back from your typical cycle length")
        rng = cn["range"]
        right = (f"<div><div style='font-size:15px;margin-bottom:8px'><b>{cn['phase']}</b>, day {cn['day']} of about {cn['L']}</div>"
                 f"<div class='muted' style='margin-bottom:4px'>Next period expected: <b style='color:var(--text)'>{rng[0]:%b %d} to {rng[1]:%b %d}</b> (most likely about {cn['next']:%b %d}).</div>"
                 f"<div class='muted' style='margin-bottom:4px'>Ovulation, {ov_note}: around <b style='color:var(--text)'>{ovd:%b %d}</b>. Fertile window about {fert} (pale outer arc).</div>"
                 + (f"<div style='margin-top:10px;padding:10px 12px;border-left:4px solid {ol[1]};background:#1a2029;border-radius:4px;font-size:13.5px'>{ol[2]}</div>" if ol and ol[0] != "general" else "")
                 + "<div class='legend' style='margin-top:10px'>" + "".join(f"<span><i style='background:{PHASE_COLORS[p]}'></i>{p}</span>" for p in PHASE_ORDER) + "</div>"
                 + (f"<div class='lit'><b>Research</b>{hl(ol[2])}</div>" if ol and ol[0] == "general" else "") + "</div>")
        top = f"<div class='panel cyc'>{build_wheel_svg(cn)}{right}</div>" + cycle_quest_cards(f, cn)
    # how long between periods
    hist = ""
    if st:
        irregular = (st["max"] - st["min"]) > 9
        _st = ci["starts"]
        _pairs = [(a_, b_, (b_ - a_).days) for a_, b_ in zip(_st, _st[1:])][-8:]
        _now = ((_st[-1], f.index[-1], (f.index[-1] - _st[-1]).days + 1) if _st else None)
        _mx = max([d_ for _, _, d_ in _pairs] + ([_now[2]] if _now else []) + [1])
        _rows = ""
        for a_, b_, d_ in _pairs:                           # every logged period start, including the ones whose gap is too long to count
            ok_ = 18 <= d_ <= 60
            _rows += (f"<div class='hrow{'' if ok_ else ' skip'}'><div class='hwhen'><b>{a_:%b %d, %Y}</b><span>to {b_:%b %d, %Y}</span></div>"
                      f"<div class='hbar'><i style='width:{d_ / _mx * 100:.1f}%'></i></div>"
                      f"<div class='hres'><b>{d_} days</b>" + ("" if ok_ else "<span>not counted: a period was probably not logged</span>") + "</div></div>")
        if _now:
            _rows += (f"<div class='hrow now'><div class='hwhen'><b>{_now[0]:%b %d, %Y}</b><span>latest logged period</span></div>"
                      f"<div class='hbar'><i style='width:{_now[2] / _mx * 100:.1f}%'></i></div><div class='hres'><b>day {_now[2]} so far</b></div></div>")
        _tile = lambda big, lab: f"<div class='rtile'><div class='rbig'>{big}</div><div class='rlab'>{lab}</div></div>"
        tiles_ = ("<div class='rtiles'>" + _tile(f"{st['median']:.0f} days", f"usual cycle ({st['n']} logged cycle{'s' if st['n'] != 1 else ''})")
                  + _tile(f"{st['min']} to {st['max']}", f"shortest to longest, average {st['mean']:.0f}")
                  + (_tile(f"day {_now[2]}", "of the current cycle") if _now else "") + "</div>")
        hist = ("<div class='tgh' style='margin-top:18px'><h3>Time between periods</h3><i></i></div>" + tiles_
                + "<div class='panel hpanel'>"
                + ("<div class='muted' style='margin:6px 0 4px'>Your cycle length varies by more than about 9 days, which is generally considered irregular, so predictions are shown as ranges and "
                   "the ovulation estimate is rough. Worth mentioning to your doctor, especially with lupus.</div>" if irregular else "")
                + _rows + "<div class='muted' style='margin-top:10px;font-size:12.5px'>Gaps over 60 days are left out of your usual length because a period was probably not logged. Bar length is the number of days.</div></div>")
    # phase descriptions
    res, base, _nb = _grp_stats(f)
    cards = ""
    def _bul(t):
        parts = [x for x in re.split(r"(?<=[.!?])\s+(?=[A-Z])", t.strip()) if x]
        return "<ul class='bl'>" + "".join(f"<li>{x}</li>" for x in parts) + "</ul>"
    for ph in PHASE_ORDER:
        what, feel, study = PHASE_INFO[ph]
        mine = ""
        if ph in res and res[ph]["n"] >= 3:
            r_ = res[ph]
            mine = (f"<div class='ch' style='border-top:0;font-size:12.5px'>Your data: {r_['n']} days over {r_['cycles']} cycle{'s' if r_['cycles'] != 1 else ''}, in a flare {pct_html(r_['flare'])} of days"
                    + ("" if np.isnan(r_["sym"]) else f", symptoms {r_['sym']:.1f}/10") + ".</div>")
        here = cn is not None and cn["phase"] == ph
        blocks_ = ""
        if cn is not None:
            _b = next(((d0, d1) for n, d0, d1 in _phase_bounds(cn) if n == ph), None)
            if _b and _b[1] > _b[0]:
                nb_ = int(round(_b[1] - _b[0]))
                lit_ = max(0, min(nb_, cn["day"] - int(_b[0]))) if here else (nb_ if cn["day"] - 1 >= _b[1] else 0)
                blocks_ = ("<div class='phb2' aria-label='days in this phase'>" + "".join(
                    f"<i style='background:{PHASE_COLORS[ph]};opacity:{1 if k < lit_ else .28}'></i>" for k in range(nb_)) + "</div>")
        cards += (f"<div class='card pc' style='border-top:3px solid {PHASE_COLORS[ph]};{'box-shadow:0 0 0 2px #fff inset;' if here else ''}'>"
                  f"<div class='ct'><b style='color:var(--text);font-size:14px'>{ph}</b>{'<span class=\'lvt\' style=\'background:'+PHASE_COLORS[ph]+';color:#0b0f15\'>YOU ARE HERE</span>' if here else ''}</div>"
                  f"{blocks_}{mine}"
                  f"<div style='margin-top:10px'><b class='bh'>What happens</b>{_bul(what)}</div>"
                  f"<div style='margin-top:10px'><b class='bh'>How it may feel</b>{_bul(feel)}</div>"
                  + (f"<details class='lit'><summary>Research behind this</summary>{_bul(hl(study))}</details>" if study else "") + "</div>")
    phases = ("<div class='tgh' style='margin-top:18px'><h3>What each phase usually means</h3><i></i></div><div class='cards' style='align-items:stretch'>" + cards + "</div>")
    # by phase table
    cols = [("symptoms", "Symptoms", "{:.1f}"), ("strain", "Strain", "{:+.1f} SD"), ("mood", "Mood (1-5)", "{:.1f}"), ("hrv", "HRV", "{:.0f}"),
            ("rhr", "Resting HR", "{:.0f}"), ("spoons", "Pace points", "{:.1f}"), ("sleep_h", "Sleep (h)", "{:.1f}")]
    cols = [c for c in cols if f[c[0]].notna().sum() >= 5]
    keys_ = [k for k in PHASE_ORDER + ["Premenstrual"] if k in res]
    tbl = ""
    if keys_:
        top_ = max(keys_, key=lambda k: -1 if np.isnan(res[k]["flare"]) else res[k]["flare"])
        tbl = ("<div class='tgh' style='margin-top:18px'><h3>Your numbers by phase</h3><i></i></div>"
               + phase_cards_html(res, base, keys_, cols, top_)
               + "<div class='muted' style='margin:10px 2px 0'>The thin mark on each bar is the share of flare days across all days with a known phase"
               + ("" if np.isnan(base) else f" ({base:.0f}%)") + ". The last-5-days card overlaps the luteal one. Early cycles are few, so treat gaps as noise until several cycles are logged.</div>")
    starts_ = ci["starts"]
    longg = [(a_, b_, (b_ - a_).days) for a_, b_ in zip(starts_, starts_[1:]) if (b_ - a_).days > 60]
    if longg:
        hist += ("<div class='muted' style='margin-top:8px'>Gaps over 60 days are not counted in your typical cycle length: "
                 + "; ".join(f"{d_} days ({a_:%b %d, %Y} to {b_:%b %d, %Y})" for a_, b_, d_ in longg[-4:])
                 + ". If you really had no period in those stretches (rather than not logging it), that is worth telling your doctor. "
                 "Long gaps can come from many causes, and menstrual changes are common in lupus.</div>")
    return build_subtabs("cycle", [("now", "Where You Are", "s-pin", 0, head + garmin_line + top), ("history", "Period History", "s-histo", 0, hist),
                                   ("phases", "Phases", "s-moonph", 0, phases), ("numbers", "My Numbers", "s-grid", 0, tbl),
                                   ("histamine", "Histamine and Mast Cells", "s-cal", 0, histamine_tab_html(f))])


def drop_svg(est=False, size=12):
    """Red teardrop for period days. Outlined instead of filled when the day is estimated."""
    fill = "none" if est else PERIOD_RED
    return (f"<svg class='drop' viewBox='0 0 10 14' width='{size}' height='{round(size * 1.4)}' aria-label='period day'>"
            f"<path d='M5 .6C5 .6 .9 6 .9 9a4.1 4.1 0 0 0 8.2 0C9.1 6 5 .6 5 .6Z' fill='{fill}' stroke='{PERIOD_RED}' stroke-width='1.3' stroke-linejoin='round'/></svg>")


def build_calendar_html(f):
    """Last 8 weeks. Each flare is drawn as one orange strip from its first to its last day (the same span the Recovery tab uses),
    each day is shaded and given a bar by Visible's (or the estimated) stability, and a 3 inside a flare turns yellow."""
    last = f.index[-1]
    start = last - timedelta(days=last.weekday()) - timedelta(weeks=7)
    try:
        spans = [(e["start"], e["end"]) for e in recovery_episodes(f)]
    except Exception:
        spans = []
    head = "".join(f"<div class='dow'>{d}</div>" for d in ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"])
    cells, d = "", start
    while d <= last + timedelta(days=6 - last.weekday()):
        if d > last or d not in f.index:
            cells += "<div class='day empty'></div>"
        else:
            r = f.loc[d]
            stab, strain = r["stability"], r["strain"]
            flare = bool(r["flare_day"])
            span = next((sp for sp in spans if sp[0] <= d <= sp[1]), None)
            in_flare = span is not None or flare
            drop = (not pd.isna(r["p_change"])) and r["p_change"] < PRESSURE_DROP_HPA
            est = r["stab_src"] != "visible"
            st = None if pd.isna(stab) else int(stab)
            if st is None:
                c, fill = MUTED, "transparent"
            elif st == 3 and in_flare:
                c, fill = WATCH, WATCH + "30"
            elif st <= 1:
                c, fill = ALERT, ALERT + "70"
            elif st == 2:
                c, fill = WARN, WARN + "50"
            elif st == 3:
                c, fill = TYPICAL, TYPICAL + "22"
            else:
                c, fill = BETTER, "transparent"
            bits = [f"{d:%a %b %d}", "Stability " + ("no data" if pd.isna(stab) else f"{int(stab)}/5 ({'estimated' if est else 'Visible'})")]
            if not pd.isna(strain): bits.append(f"strain {strain:+.1f} SD")
            if flare: bits.append(f"FLARE DAY ({r['flare_why']})")
            for nm, col, fm in (("HRV", "hrv", "{:.0f}"), ("resting HR", "rhr", "{:.0f}"), ("sleep h", "sleep_h", "{:.1f}"), ("symptoms", "symptoms", "{:.1f}/10"), ("mood", "mood", "{:.0f}/5")):
                if not pd.isna(r[col]): bits.append(f"{nm} {fm.format(r[col])}")
            if not pd.isna(r["p_change"]): bits.append(f"pressure {r['p_change']:+.1f} hPa")
            if TRACK_PERIOD and not pd.isna(r["cycle_day"]): bits.append(f"cycle day {int(r['cycle_day'])} ({r['phase']})")
            if TRACK_PERIOD and r["period"] == 1: bits.append("period day" + (" (estimated)" if r["period_est"] else ""))
            if TRACK_PERIOD and r["discharge"]: bits.append(f"discharge {r['discharge']}")
            if TRACK_PERIOD and r["period_symptoms"]: bits.append(f"cycle symptoms: {r['period_symptoms']}")
            if r["tip_full"]: bits.append(r["tip_full"])
            tip = " | ".join(bits).replace("'", "&#39;")
            band = ""
            if span:
                pf, nf = d > span[0] and d.weekday() != 0, d < span[1] and d.weekday() != 6
                band = f"<i class='fband' style='left:{'-5px' if pf else '0'};right:{'-5px' if nf else '0'}'></i>"
            tags = ((drop_svg(bool(r["period_est"]), 12) + " ") if TRACK_PERIOD and r["period"] == 1 else "") + ("<span class='pdrop' title='large pressure drop'>&#9660;</span>" if drop else "")
            lab = f"{d:%b} {d.day}" if (d.day == 1 or d == start) else str(d.day)
            val = ""
            if st is not None:
                val = (f"<b class='sbar' style='height:{6 + (5 - st) * 6}px;background:{c};opacity:{.5 if est else 1}'></b>"
                       f"<span class='sn' style='color:{c}'>{'~' if est else ''}{st}</span>")
            today = " today" if d == last else ""
            cells += (f"<div class='day{today}' title='{tip}' style='background:{fill}'>{band}"
                      f"<span class='dn'>{lab}</span><span class='dp'>{tags.strip()}</span>{val}</div>")
        d += timedelta(days=1)
    key = "".join(f"<span class='lv'><i style='background:{col};height:{6 + (5 - k) * 6}px'></i><b style='color:{col}'>{k}</b> {w}</span>"
                  for k, col, w in ((5, BETTER, "great"), (4, BETTER, "good"), (3, TYPICAL, "ok"), (2, WARN, "low"), (1, ALERT, "lowest")))
    key += f"<span class='lv'><i style='background:{WATCH};height:18px'></i><b style='color:{WATCH}'>3</b> ok, but during a flare</span>"
    return (f"<div class='calwrap'><div class='cal'>{head}{cells}</div><div class='calside'><div class='calkey'><b>Stability</b>{key}</div>"
            "<p class='muted' style='margin-top:14px'>The orange strip is one flare from its first to its last day, including better days in between. "
            "Number and bar = stability (lower is taller and redder); ~ and a faded bar mean estimated.</p>"
            "<div class='calkey' style='margin-top:10px'>"
            + (f"<span class='lv2'>{drop_svg(False, 11)} period day</span>" if TRACK_PERIOD else "")
            + "<span class='lv2'><span class='pdrop'>&#9660;</span> large pressure drop (often ahead of a crash)</span></div>"
            "<p class='muted' style='margin-top:10px'>Hover a day for the details.</p></div></div>")


CSS = """
:root{--bg:#12161c;--panel:#1a2029;--line:#2a323d;--text:#e4e2dc;--muted:#8d96a3}
*{box-sizing:border-box}body{background:var(--bg);color:var(--text);margin:0;padding:24px 16px 60px;
font-family:'Segoe UI',system-ui,sans-serif;line-height:1.5}
.tabs{display:flex;gap:6px;flex-wrap:nowrap;overflow-x:auto;scrollbar-width:thin;margin:8px 0 6px;position:sticky;top:0;z-index:5;background:var(--bg);padding:10px 0;border-bottom:2px solid var(--line)}
.tabs button{display:inline-flex;align-items:center;gap:8px;background:#161c26;color:var(--muted);border:2px solid #2f3b4a;border-radius:4px;padding:7px 10px 7px 9px;font-size:12px;white-space:nowrap;flex:1 0 auto;justify-content:center;font-family:Consolas,'Cascadia Mono','Courier New',monospace;letter-spacing:.07em;text-transform:uppercase;cursor:pointer;box-shadow:0 3px 0 #0b0f15}
.tabs button .ti{width:15px;height:15px}
.tabs button:hover{color:var(--text);border-color:#56B4E9}
.tabs button.on{background:#56B4E9;color:#0b1018;border-color:#9bd6f5;font-weight:700;box-shadow:0 3px 0 #2c7fae;transform:translateY(1px)}
.tabs button.on::before{content:"\\25B6";font-size:9px;margin-right:-2px}
.subtabs{display:flex;gap:6px;flex-wrap:nowrap;overflow-x:auto;scrollbar-width:thin;margin:-6px 0 10px;position:sticky;top:calc(var(--navh,56px) - 1px);z-index:4;background:var(--bg);padding:6px 0 8px;border-bottom:2px solid var(--line)}
.subtabs button{display:inline-flex;align-items:center;gap:7px;background:#161c26;color:var(--muted);border:2px solid #2f3b4a;border-radius:4px;padding:5px 10px 5px 8px;font-size:11px;white-space:nowrap;flex:1 0 auto;justify-content:center;font-family:Consolas,'Cascadia Mono','Courier New',monospace;letter-spacing:.07em;text-transform:uppercase;cursor:pointer;box-shadow:0 2px 0 #0b0f15}
.subtabs button .ti{width:13px;height:13px}
.subtabs button:hover{color:var(--text);border-color:#56B4E9}
.subtabs button.on{background:#56B4E9;color:#0b1018;border-color:#9bd6f5;font-weight:700;box-shadow:0 2px 0 #2c7fae;transform:translateY(1px)}
.subtabs button .bd{background:#e0645c;color:#fff;border-radius:3px;font-size:10px;padding:0 5px}
.subpanel>h2:first-child{margin-top:14px}
html{scroll-padding-top:110px}
section.tab h2:first-child{margin-top:26px}
.wrap{max-width:1240px;margin:0 auto}h2{font-size:24px;font-weight:600;letter-spacing:-.01em;margin:52px 0 6px;padding-bottom:8px;border-bottom:1px solid var(--line)}
.sub{color:var(--muted);font-size:14px;line-height:1.55;margin:10px 0 16px}.muted{color:var(--muted);font-size:12.5px}
.hero{background:linear-gradient(135deg,var(--panel),#161b22);border:1px solid var(--line);border-left:5px solid var(--hc);border-radius:12px;padding:14px 20px 12px;margin:0 0 12px}
.pwarn{display:flex;align-items:center;gap:12px;background:var(--panel);border:1px solid var(--pc,#D1432C);border-left:5px solid var(--pc,#D1432C);border-radius:8px;padding:3px 12px;margin:0 0 5px;font-size:12.5px;line-height:1.25;color:var(--muted);font-family:Consolas,'Cascadia Mono','Courier New',monospace}.pwarn b{color:var(--text)}
.pw-ic{display:inline-flex;width:16px;height:16px;color:var(--pc,#D1432C);flex:none}.pw-ic svg{width:100%;height:100%}
a.tb-v{color:inherit;text-decoration:none}a.tb-v:hover{text-decoration:underline}
.tb{display:flex;flex-wrap:wrap;align-items:center;gap:6px 22px;background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:8px 16px;margin:12px 0 10px;font-size:12.5px;color:var(--muted)}.tb-d{font-size:14px;font-weight:700;color:var(--text)}.tb-s{display:inline-flex;align-items:center;white-space:normal}.tb-s i{width:8px;height:8px;border-radius:2px;margin-right:7px;flex:none}.tb-s em{font-style:normal;font-weight:700;letter-spacing:.06em;text-transform:uppercase;font-size:11px;margin-right:6px;color:var(--text)}.tb-v{margin-left:auto;font-size:11px}.hero-top{display:flex;flex-wrap:wrap;align-items:center;gap:8px}.topbar{margin:14px 0 4px}
.pill{background:rgba(255,255,255,.06);border:1px solid var(--line);border-radius:999px;padding:3px 12px;font-size:12.5px;color:var(--muted)}
.pill.big{color:var(--text);font-weight:600;font-size:13px}
.ver{margin-left:auto;font-size:12px;color:var(--muted);opacity:.8}
.hero-main{display:flex;gap:22px;align-items:center;margin-top:16px}
.dot{flex:none;width:14px;height:14px;border-radius:50%;background:var(--hc);margin-top:15px;box-shadow:0 0 0 5px color-mix(in srgb,var(--hc) 25%,transparent)}
.hero h1{font-family:'Segoe UI',system-ui,sans-serif;font-weight:600;font-size:25px;letter-spacing:-.01em;line-height:1.3;margin:0;color:var(--text)}
.hero p.lead{font-size:15.5px;color:var(--muted);margin:4px 0 0;max-width:70ch}
.badges{list-style:none;display:flex;flex-wrap:wrap;justify-content:center;gap:6px;margin:8px 0 0;padding:0}
.bdg{display:flex;flex-direction:column;align-items:center;width:104px;text-align:center;color:var(--bc);font-family:Consolas,'Cascadia Mono','Courier New',monospace}
.bdg-slot{position:relative;display:inline-flex;align-items:center;justify-content:center;width:40px;height:40px;background:#161c26;border:2px solid var(--bc);border-radius:4px;box-shadow:0 3px 0 #0b0f15,inset 0 0 0 2px #0b0f15}
.bdg-ic{width:21px;height:21px}.bdg-ar{position:absolute;right:-8px;bottom:-8px;display:inline-flex;background:#0b0f15;border:2px solid var(--bc);border-radius:3px;padding:1px}.bdg-arw{width:17px;height:14px}
.bdg-t{margin-top:7px;font-size:10px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}.bdg-v{font-size:14px;font-weight:700;color:var(--text);margin-top:1px}.bdg-d{font-size:10px;line-height:1.25;color:var(--muted);margin-top:1px}
.pill-old{border:1px solid #F0E442;color:#F0E442}.pill-new{border:1px solid #5FD3A8;color:#5FD3A8}
.facts{list-style:none;display:flex;flex-wrap:wrap;gap:8px;margin:16px 0 0;padding:0}
.facts li{background:rgba(255,255,255,.05);border-radius:8px;padding:6px 12px;font-size:13.5px;line-height:1.35}
.cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}@media(max-width:760px){.cards{grid-template-columns:1fr}}

.tg{margin-top:22px}.tg:first-child{margin-top:20px}.tgh{display:flex;align-items:center;gap:12px;margin-bottom:10px}.tgh h3{margin:0;font-size:12.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);font-weight:600}.tgh i{flex:1;height:1px;background:var(--line)}
.pbar{height:9px;background:#232c39;border-radius:6px;margin-top:8px;overflow:hidden}.pbar i{display:block;height:100%;border-radius:6px}

.card{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:12px 16px;position:relative;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);grid-template-rows:auto auto 1fr;column-gap:18px;align-items:start}.card .ct,.card .cv,.card .cs{grid-column:1}.card .csp{grid-column:2;grid-row:1 / span 3;align-self:center}
.cards>.card.compact:last-child:nth-child(odd){grid-column:auto}
.card.pace2{display:block}.card.pace2>.ct{display:none}.ptop{display:flex;justify-content:space-between;align-items:flex-start;gap:16px;margin-bottom:10px;flex-wrap:wrap}.prow{display:flex;gap:44px;align-items:center}
.pwrap{display:flex;gap:56px;align-items:center;padding:10px 26px 10px 30px}.pmain{flex:1;min-width:0}.pwrap .ptop{margin-bottom:8px}.pdial{width:168px;height:168px;flex:none}.pdial text{fill:var(--muted)}.pdial .pd-n{fill:var(--text);font:800 44px 'Trebuchet MS',Impact,sans-serif;}html:not(.noshadow) .pdial .pd-n{paint-order:stroke;stroke:#0b0f15;stroke-width:4px}.pdial .pd-l{font-size:11px;font-weight:600;letter-spacing:.5px}.pdial .pd-edge{animation:pdbreathe 3.2s ease-in-out infinite}@keyframes pdbreathe{50%{opacity:.55}}html:not(.noblink) .pdial.pd-warn{animation:pdwarn 2.8s ease-in-out infinite}@keyframes pdwarn{0%,100%{opacity:1}50%{opacity:.3}}html.noanim .pdial.pd-warn{animation:none}@media (prefers-reduced-motion:reduce){.pdial .pd-edge,.pdial.pd-warn{animation:none!important}}
.pttl{font-family:Consolas,'Courier New',monospace;font-size:15px;letter-spacing:.1em;color:var(--text);font-weight:600}.ptot{font-size:22px;font-weight:600;margin:2px 0 6px}.ptot small{font-size:12px;color:var(--muted);font-weight:400}
.ppill{display:inline-block;border:1px solid;border-radius:12px;padding:3px 10px;font-size:11px;font-weight:600}
.pbdg{display:flex;gap:6px}.pbdg span{font-family:Consolas,'Courier New',monospace;font-size:10px;color:var(--muted);border:1px solid var(--line);border-radius:4px;padding:2px 7px;letter-spacing:.03em;text-transform:uppercase;white-space:nowrap}.pbdg b{color:var(--text);margin-left:4px}
.phb{display:grid;grid-template-columns:repeat(16,1fr);gap:4px;grid-template-rows:34px;height:34px;border-bottom:1px solid var(--line)}.phb b{position:relative;display:block;height:100%}.phb u{position:absolute;left:0;right:0;bottom:0;background:#8d96a3;opacity:.30;border-radius:2px 2px 0 0;text-decoration:none}.phb i{position:absolute;left:0;right:0;bottom:0;border-radius:2px 2px 0 0;display:block}.phb i.n{outline:2px solid var(--text);outline-offset:1px}
.pdbs{display:flex;gap:6px;flex-wrap:wrap}.pdb{background:var(--panel);border:1px solid var(--line);color:var(--muted);border-radius:6px;padding:3px 10px;font-size:12px;cursor:pointer;font-family:inherit}.pdb.on{color:var(--text);border-color:#1FB890}.pdwrap{margin-bottom:12px}.phc{margin-bottom:12px}.phc h3{margin:0 0 3px;font-size:16px}.phtop{display:flex;justify-content:space-between;gap:20px;align-items:flex-start;flex-wrap:wrap}.pph2{display:flex;gap:14px;align-items:baseline;font-size:12.5px;color:var(--muted)}.pph2 em{font-style:normal;font-size:10.5px;letter-spacing:.06em}.pph2 b{color:var(--text);font-size:14px;margin-left:3px}.phbox{display:grid;grid-template-columns:130px 1fr;gap:10px;margin-top:12px}.phbox>div:last-child{padding-right:18px}.phl{display:grid;grid-template-rows:84px 84px}.phl>div{display:flex;flex-direction:column;align-items:flex-end;text-align:right}.phl .t1{justify-content:flex-end;padding-bottom:6px}.phl .t2{justify-content:flex-start;padding-top:6px}.phl b{font-size:15px}.phr{position:relative;height:84px;display:grid;grid-template-columns:repeat(24,1fr);gap:4px}.phr.up{align-items:end}.phr.up::after{content:"";position:absolute;left:-140px;right:-18px;bottom:0;height:2px;background:#fff;pointer-events:none}.phr:not(.up){align-items:start}.phr i{display:block}.phr .cl{position:absolute;left:0;right:0;height:0;border-top:1px dashed #98a2b3;opacity:.85;pointer-events:auto}.phr .cl em{position:absolute;right:0;font-style:normal;font-size:10px;color:var(--muted);background:var(--panel);padding:0 3px}.phr.up .cl em{bottom:2px}.phr:not(.up) .cl em{top:2px}.phr i.e{height:6%;border:1px dashed #3a4656;border-bottom:0;border-radius:2px 2px 0 0}.pax{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-top:5px;font-size:11.5px;color:var(--muted)}.pax b{font-size:12px;font-weight:600;text-align:center}
.card.has-mid{grid-template-columns:minmax(0,1fr) minmax(0,1.9fr);grid-template-rows:auto auto auto auto;column-gap:18px}
.cmid{grid-column:2;grid-row:1 / span 3;align-self:center;padding:0}.card.has-mid .csp{grid-column:1 / -1;grid-row:4;padding:8px 0 0}
.card.has-mid .ms{grid-template-columns:repeat(4,minmax(0,1fr))}
.ms{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px 16px}.ms b{display:block;font-size:17px;font-weight:600;color:var(--text)}.ms span{font-size:11px;color:var(--muted)}
.mts{display:grid;gap:7px}.mt{display:grid;grid-template-columns:76px 1fr 40px;gap:8px;align-items:center;font-size:11.5px;color:var(--muted)}.mt i{display:block;height:7px;background:#232c39;border-radius:4px;overflow:hidden}.mt u{display:block;height:100%;border-radius:4px}.mt em{font-style:normal;text-align:right}
@media(max-width:900px){.cmid{display:none}.card.has-mid{grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);grid-template-rows:auto auto 1fr}.card.has-mid .csp{grid-column:2;grid-row:1 / span 3;padding:0}}.card.nosp .ct,.card.nosp .cv,.card.nosp .cs{grid-column:1 / span 2}.card[data-go]{cursor:pointer}.card[data-go]:hover,.card[data-go]:focus-visible{border-color:var(--muted);outline:none}.ci{color:var(--muted);font-size:13px;cursor:help;margin-left:8px}.ct{color:var(--text);font-size:15.5px;font-weight:600;letter-spacing:.01em}
.spc{display:flex;justify-content:space-between;gap:8px;font-size:11.5px;color:var(--muted);margin-top:3px}.spc span{white-space:nowrap}.spc span:nth-child(2){flex:1;text-align:center;overflow:hidden;text-overflow:ellipsis}
.cnext{text-align:right;line-height:1.35;align-self:center}.cnext span{display:block;font-size:11px;color:var(--muted);text-transform:uppercase;letter-spacing:.06em}.cnext b{display:block;font-size:20px;color:var(--text)}.cnext em{display:block;font-style:normal;font-size:12px;color:var(--muted)}.cnext small{display:block;font-size:10.5px;color:var(--muted)}.cfoot{grid-column:1 / -1;grid-row:5;font-size:10.5px;color:var(--muted);margin:6px 0 -4px;padding-top:6px;border-top:1px solid var(--line)}.spk{display:flex;flex-wrap:wrap;gap:3px 14px;font-size:11.5px;color:var(--muted);margin-top:5px}.spk i{display:inline-block;width:9px;height:9px;border-radius:2px;margin-right:5px;vertical-align:-1px}
.cards>.card:last-child:nth-child(odd){grid-column:1 / -1}.cards>.card.nowide:last-child:nth-child(odd){grid-column:auto}
.lvt{font-size:10px;letter-spacing:.08em;border:1px solid currentColor;border-radius:4px;padding:1px 5px;margin-left:6px;vertical-align:1px}
html.nolv .lve{display:none}
.cv{font-size:26px;font-weight:600;margin-top:2px}.unit{font-size:13px;color:var(--muted);margin-left:4px;font-weight:400}
.cs{color:var(--muted);font-size:12px;min-height:18px}.spark{width:100%;height:52px;margin-top:0;display:block}.spark.spd{height:auto}
html.spA-on .spC{display:none}html:not(.spA-on) .spA{display:none}
.panel{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:16px 18px}
.howbar{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:10px;margin-bottom:12px}
.howbar button{background:rgba(255,255,255,.06);color:var(--text);border:1px solid var(--line);border-radius:999px;padding:4px 14px;margin-left:6px;font-size:12.5px;cursor:pointer;font-family:inherit}
.howbar button:hover{border-color:#56B4E9;color:#56B4E9}
.howlist{display:grid;gap:8px}
details.how{background:rgba(255,255,255,.03);border:1px solid var(--line);border-radius:10px;overflow:hidden}
details.how[open]{border-color:#56B4E9;background:rgba(86,180,233,.05)}
details.how summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:12px;padding:11px 14px;font-size:15px;font-weight:600}
details.how summary::-webkit-details-marker{display:none}
details.how summary::after{content:"+";margin-left:auto;color:#56B4E9;font-size:20px;font-weight:400}
details.how[open] summary::after{content:"\\2212"}
.hn{font-family:Consolas,monospace;font-size:12px;color:#56B4E9;background:rgba(86,180,233,.12);border-radius:6px;padding:2px 7px}
.hb{padding:2px 16px 14px 52px;font-size:14px;line-height:1.6;color:var(--muted)}.hb b{color:var(--text)}
.legend{display:flex;flex-wrap:wrap;gap:6px 18px;font-size:13px;color:var(--muted);margin:6px 0 10px}
.legend i{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:6px;vertical-align:-1px}
.ins{display:grid;grid-template-columns:minmax(0,1.3fr) 120px minmax(0,1.5fr);gap:14px;align-items:center;padding:8px 0;border-bottom:1px solid var(--line);font-size:14px}
.bar{background:var(--line);height:8px;border-radius:4px}.bar span{display:block;height:8px;border-radius:4px}
.calwrap{display:flex;gap:30px;align-items:flex-start;flex-wrap:wrap}.cal{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:4px;flex:0 1 700px;min-width:420px}.calside{flex:1 1 240px;min-width:220px;padding-top:26px}.dow{text-align:center;color:var(--muted);font-size:12px}
.drop{vertical-align:-2px}.day{position:relative;height:58px;border:1px solid var(--line);border-radius:8px}.day .dn{position:absolute;top:5px;left:9px;font-size:12px;color:#c8ced6}.day .dp{position:absolute;top:5px;right:8px;display:flex;gap:5px;align-items:center;font-size:12px;white-space:nowrap}.pdrop{color:#E6EDF3;font-size:13px;line-height:1}.fband{position:absolute;bottom:0;height:6px;background:#E08A00}.sbar{position:absolute;right:38px;bottom:10px;width:11px;border-radius:3px}.sn{position:absolute;right:11px;bottom:8px;font-size:19px;font-weight:800;line-height:1}.calkey{display:flex;flex-direction:column;gap:9px;align-items:flex-start;margin-top:0;color:var(--muted);font-size:12.5px}.calkey b:first-child{color:var(--text)}.lv{display:flex;align-items:flex-end;gap:8px}.lv2{display:flex;align-items:center;gap:8px}.lv i{width:11px;border-radius:2px;display:block}
.day.empty{border:none}.day.today{outline:2px solid #e6edf3}.dn{font-size:11px;color:var(--muted)}.dv{font-size:18px;font-weight:600}.dw{font-size:10px;font-weight:400;color:var(--muted);margin-left:4px;white-space:nowrap}
.msg{font-size:14px;line-height:1.5;color:var(--text);margin-top:8px}.rsl .rs{margin:10px 0 0 18px;line-height:1.5;color:var(--muted);font-size:12.5px}.rsl .rs b{color:var(--text);font-size:13px}.rsl .rsh{margin:16px 0 2px;font-weight:700;color:var(--text);font-size:14px}.rsl .rsh:first-child{margin-top:4px}.study{color:var(--text);font-weight:600;background:rgba(86,180,233,.16);border-radius:3px;padding:0 3px}.bl{margin:4px 0 0;padding-left:18px;font-size:13.5px;color:#b9c3d1}.bl li{margin:0 0 5px;line-height:1.5}.bh{display:block;color:var(--text);font-size:12px;letter-spacing:.04em;text-transform:uppercase}.card.pc{display:block}.pt .chip{white-space:nowrap}.pt{width:100%;border-collapse:collapse;font-size:13px;margin-top:8px}.pt{table-layout:auto}.pt td:last-child,.pt th:last-child{white-space:nowrap;width:1%}.pt td:first-child{width:34%}.pint{font-size:13.5px;margin:6px 0 4px;line-height:1.4}.cards.pgrid>.card:last-child:nth-child(odd){grid-column:auto}.cards.pgrid{align-items:stretch}.sumrow .chip{justify-self:start;margin-left:0}.pt td:nth-child(4){white-space:nowrap}.sumrow{display:grid;grid-template-columns:128px 1fr auto;column-gap:24px;gap:10px;align-items:baseline;padding:6px 0;border-bottom:1px solid var(--line);font-size:13.5px}.sumrow:last-child{border-bottom:0}.pt th{text-align:left;font-size:11px;color:var(--muted);font-weight:600;padding:3px 6px;border-bottom:1px solid var(--line)}.pt td{padding:5px 6px;border-bottom:1px solid var(--line)}.ph{margin:18px 0 8px;font-size:15px}details.lit summary{cursor:pointer;color:var(--text);font-weight:600}details.lit[open] summary{margin-bottom:4px}.lit{font-size:12.5px;line-height:1.5;color:var(--muted);margin-top:12px;padding-left:10px;border-left:3px solid var(--line)}.lit b{display:block;color:var(--text);font-size:12.5px;margin-bottom:2px}.chip{font-size:10.5px;border:1px solid;border-radius:9px;padding:0 6px;margin-left:4px}.cyc{display:flex;gap:26px;flex-wrap:wrap;align-items:center}.cyc>div{flex:1;min-width:260px}.cyc>svg{flex:none}
.dp{font-size:10px;color:#CC79A7}.ch{color:#8d96a3;font-size:11.5px;margin-top:6px;line-height:1.35;border-top:1px solid #2a323d;padding-top:5px}.slL{display:flex;flex-direction:column}.slL>.wkbox{margin-top:auto}.sl{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.4fr);gap:22px}
.big{font-size:40px;font-weight:600;line-height:1.1}.pill{display:inline-block;padding:2px 10px;border-radius:12px;font-size:13px;font-weight:600;margin-left:8px;vertical-align:6px}
.st{display:grid;grid-template-columns:62px 1fr 150px;gap:10px;align-items:center;margin:9px 0;font-size:13.5px}
.track{position:relative;background:var(--line);height:10px;border-radius:5px}.track .rng{position:absolute;top:-2px;height:14px;background:rgba(228,226,220,.18);border-radius:3px}
.track .fill{position:absolute;top:0;height:10px;border-radius:5px}.hyp{width:100%;height:auto;margin-top:6px}
.week{display:flex;gap:8px;align-items:flex-end;margin-top:8px}.wk .b.stk{display:flex;flex-direction:column;overflow:hidden;border-radius:4px 4px 0 0}.wk{flex:1;text-align:center;font-size:11.5px;color:var(--muted)}
.wk .b{border-radius:3px 3px 0 0;margin:2px auto 3px;width:70%}.notes li{margin:6px 0}.notes{font-size:13.5px;padding-left:18px}
@media(max-width:760px){.sl{grid-template-columns:1fr}.st{grid-template-columns:50px 1fr}.st div:last-child{grid-column:1/3}}
.tbl{border-collapse:collapse;width:100%;font-size:13.5px}.tbl th,.tbl td{text-align:left;padding:6px 12px;border-bottom:1px solid var(--line)}.tbl th{color:var(--muted);font-weight:500}
.foot{margin-top:30px;color:var(--muted);font-size:12.5px}
@media(max-width:640px){.ins{grid-template-columns:1fr}.hero h1{font-size:28px}.dp{display:none}}
"""


BENCH = {"deep": (13, 23), "rem": (20, 25), "light": (50, 60)}   # approximate typical adult share of sleep time
STAGE_COL = {"deep": DEEP, "light": LIGHT, "rem": REM, "awake": AWAKE}


SCORE_WEIGHTS = {"dur": 35, "recov": 30, "rest": 25, "depth": 10}
SCORE_GOOD, SCORE_FAIR, SCORE_POOR, SCORE_GOOD_TXT = "#3a73d1", "#4b3a9e", "#e3b341", "#6fa0ee"


def score_band(v):
    """(label, bar color, text color) for a 0-100 score or a part's share of its points."""
    return (("Excellent", SCORE_GOOD, SCORE_GOOD_TXT) if v >= 90 else ("Good", SCORE_GOOD, SCORE_GOOD_TXT) if v >= 80
            else ("Fair", SCORE_FAIR, "#a79bf0") if v >= 60 else ("Poor", SCORE_POOR, SCORE_POOR))


def sleep_score_table(f, use_plugin=None):
    """The dashboard's own 0-100 sleep score, for watches that give none. It blends Fitbit's duration-first layout with the
    factors Garmin says it uses. Parts: duration 35 (full at 8 h, easing off after 9 h), recovery 30 (overnight stress, resting heart rate and
    Visible HRV against your own usual), restfulness 25 (movement and time awake), sleep depth 10 (deep-sleep share against your own usual, since a wrist watch's stage split is rough).
    A part with no data is left out of the total (the rest is scaled up to 100) and the night is flagged approx. It never feeds the flare score.
    Returns a DataFrame: points per part (dur, recov, rest, depth), total, approx, and the fractions behind them."""
    n = len(f)
    out = pd.DataFrame(index=f.index, columns=["dur", "recov", "rest", "depth", "total", "approx", "f_stress", "f_hr", "f_hrv", "f_move", "f_awake", "f_depth"], dtype=float)
    out["approx"] = False
    if n == 0 or "sleep_h" not in f:
        return out

    def z_of(col, minn=10):
        x = f[col] if col in f else pd.Series(np.nan, index=f.index)
        return ((x - x.mean()) / x.std()) if x.notna().sum() >= minn and x.std() > 0 else pd.Series(np.nan, index=f.index)
    z_stress = z_of("night_stress")
    z_hrv = z_of("vis_hrv", 8)
    share = f["deep_h"] / f["sleep_h"] if "deep_h" in f else pd.Series(np.nan, index=f.index)
    z_deep = ((share - share.mean()) / share.std()) if share.notna().sum() >= 10 and share.std() > 0 else pd.Series(np.nan, index=f.index)
    mv = f["night_move"] if "night_move" in f else pd.Series(np.nan, index=f.index)
    # With an add-on that supplies restless minutes, restfulness is the share of time in bed spent awake or restless (watch + restless),
    # judged against your own usual share. The movement average is then left out, since the restless minutes come from the same movement line.
    # Without an add-on the original formula is used unchanged.
    plugin_on = (ADDON is not None) if use_plugin is None else bool(use_plugin)
    plugin_on = plugin_on and "restless_h" in f and "awake_h" in f
    bed_share = pd.Series(np.nan, index=f.index)
    if plugin_on:
        ok_ = (f["sleep_src"].eq("est") | (f["sleep_src"].eq("manual") & f["deep_h"].isna())) if "sleep_src" in f else pd.Series(False, index=f.index)
        bed_share = (f["awake_h"] / (f["sleep_h"] + f["awake_h"])).where(~ok_ & (f["sleep_h"] > 0))
    share_usual = max(0.03, float(bed_share.median())) if bed_share.notna().sum() >= 10 else np.nan
    mv_med = mv.median() if mv.notna().sum() >= 10 else np.nan
    base = f["rhr"].rolling(30, min_periods=10).mean() if "rhr" in f else pd.Series(np.nan, index=f.index)
    for d, r in f.iterrows():
        h = r["sleep_h"]
        if pd.isna(h) or h <= 0:
            continue
        fr = {"dur": min(1.0, h / 8.0) if h <= LONG_SLEEP_H else max(0.5, 1.0 - 0.5 * (h - LONG_SLEEP_H) / 3.0)}
        rec = {}
        if not pd.isna(z_stress.get(d, np.nan)):
            rec["f_stress"] = float(np.clip(0.7 - 0.25 * z_stress[d], 0, 1))
        if "rhr" in f and not pd.isna(r["rhr"]) and not pd.isna(base.get(d, np.nan)):
            rec["f_hr"] = float(np.clip(0.6 + (base[d] - r["rhr"]) / 12.0, 0, 1))
        if not pd.isna(z_hrv.get(d, np.nan)):
            rec["f_hrv"] = float(np.clip(0.6 + 0.2 * z_hrv[d], 0, 1))
        if rec:
            fr["recov"] = float(np.mean(list(rec.values())))
        res = {}
        new_rest = plugin_on and not pd.isna(bed_share.get(d, np.nan)) and not pd.isna(share_usual)
        if new_rest:
            res["f_awake"] = float(np.clip(1 - 0.35 * bed_share[d] / share_usual, 0, 1))      # your usual share = 0.65, none = 1.0, about three times usual = 0
        elif not pd.isna(r.get("awake_h")):
            res["f_awake"] = 1 - min(1.0, r["awake_h"] / 0.75)
        if (not new_rest) and not pd.isna(mv.get(d, np.nan)) and not pd.isna(mv_med) and mv_med > 0:
            res["f_move"] = float(np.clip(1 - 0.5 * (mv[d] / mv_med - 0.5), 0, 1))
        if res:
            fr["rest"] = float(np.mean(list(res.values())))
        if not pd.isna(r.get("deep_h")):
            ds = r["deep_h"] / h
            if not pd.isna(z_deep.get(d, np.nan)):          # a wrist watch's stage split is rough, so deep sleep is judged against your own usual share
                out.loc[d, "f_depth"] = float(np.clip(0.75 + 0.25 * z_deep[d], 0, 1))
            else:
                out.loc[d, "f_depth"] = (1.0 if 0.13 <= ds <= 0.30 else max(0.0, 1 - (0.13 - ds) / 0.10) if ds < 0.13 else max(0.0, 1 - (ds - 0.30) / 0.20))
            fr["depth"] = out.loc[d, "f_depth"]
        for k, v in {**rec, **res}.items():
            out.loc[d, k] = v
        got = sum(SCORE_WEIGHTS[k] for k in fr)
        out.loc[d, "total"] = round(100 * sum(SCORE_WEIGHTS[k] * v for k, v in fr.items()) / got)
        for k, v in fr.items():
            out.loc[d, k] = SCORE_WEIGHTS[k] * v                    # points out of the part's own maximum
        out.loc[d, "approx"] = got < 100 or "f_stress" not in rec or ("f_move" not in res and not new_rest)
    return out


def estimate_sleep_scores(f):
    return sleep_score_table(f)["total"]


def _uc(t):
    return t[:1].upper() + t[1:]


def sleep_score_card_html(f):
    """Ring, four colored part bars and the last 7 nights. Bars are colored by how much of their own points they earned."""
    tbl = sleep_score_table(f)
    ok = tbl["total"].dropna()
    if ok.empty:
        return ""
    d = ok.index[-1]
    r, row = tbl.loc[d], f.loc[d]
    tot = int(r["total"])
    label, col, txt = score_band(tot)
    circ = 2 * 3.14159 * 52
    h = row["sleep_h"]

    def part(name, key, why, miss):
        mx = SCORE_WEIGHTS[key]
        v = r[key]
        if pd.isna(v):
            return (f"<div class='sc-part'><div class='sc-pt'><b>{name}</b><span>not measured</span></div><div class='sc-tr'></div><div class='sc-pd'>{miss}</div></div>")
        c = score_band(v / mx * 100)[1]
        return (f"<div class='sc-part'><div class='sc-pt'><b>{name}</b><span>{v:.0f}/{mx}</span></div>"
                f"<div class='sc-tr'><i style='width:{v / mx * 100:.0f}%;background:{c}'></i></div><div class='sc-pd'>{why}</div></div>")
    bits = []
    if not pd.isna(r["f_stress"]):
        bits.append("overnight stress " + ("lower than" if r["f_stress"] >= 0.7 else "about the same as" if r["f_stress"] >= 0.55 else "higher than") + " usual")
    if not pd.isna(r["f_hr"]):
        bits.append("sleeping heart rate " + ("below" if r["f_hr"] >= 0.65 else "near" if r["f_hr"] >= 0.5 else "above") + " your usual")
    if not pd.isna(r["f_hrv"]):
        bits.append("Visible HRV " + ("above" if r["f_hrv"] >= 0.65 else "near" if r["f_hrv"] >= 0.5 else "below") + " usual")
    rbits = []
    if not pd.isna(row.get("awake_h")):
        rbits.append(f"{int(round(row['awake_h'] * 60))} min awake" + (f" ({int(round(row['restless_h'] * 60))} restless)" if row.get("restless_h", 0) > 0 else ""))
    if not pd.isna(r["f_move"]):
        rbits.append("movement " + ("lighter than" if r["f_move"] >= 0.8 else "about like" if r["f_move"] >= 0.55 else "heavier than") + " usual")
    deep = ""
    if not pd.isna(row.get("deep_h")) and h:
        ds = row["deep_h"] / h * 100
        fd = r["f_depth"]
        deep = f"deep sleep {ds:.0f}% of the night, " + ("above" if fd >= 0.85 else "near" if fd >= 0.6 else "below") + " your usual"
    parts = (part("Duration", "dur", f"{int(h)} h {int(round((h % 1) * 60)):02d} m asleep, " + ("full marks at about 8 h" if h <= LONG_SLEEP_H else f"longer than about {LONG_SLEEP_H:.0f} h, so the duration points ease off"), "")
             + part("Recovery", "recov", _uc("; ".join(bits)) if bits else "", "needs overnight stress or heart-rate data")
             + part("Restfulness", "rest", _uc(", ".join(rbits)) if rbits else "", "needs movement or awake time")
             + part("Sleep depth", "depth", _uc(deep), "this watch gave no stages for the night"))
    wk = ""
    for day, v in tbl["total"].iloc[-7:].items():
        if pd.isna(v):
            wk += f"<div class='sc-d'><div class='sc-n'>&nbsp;</div><div class='sc-b'></div><div>{day:%a}</div></div>"
            continue
        c = score_band(v)[1]
        wk += (f"<div class='sc-d'><div class='sc-n'>{'~' if tbl.loc[day, 'approx'] else ''}{int(v)}</div>"
               f"<div class='sc-b'><i style='height:{v:.0f}%;background:{c}'></i></div><div>{day:%a}</div></div>")
    miss = []
    if f["night_move"].notna().sum() == 0:
        miss.append("movement (it is saved from the next Garmin pull)")
    if f["night_stress"].notna().sum() == 0:
        miss.append("overnight stress")
    note = ("A part with no data is left out and the rest scaled to 100; those nights show a ~. "
            + (f"Not yet available: {' and '.join(miss)}. " if miss else "")
            + "This is the dashboard's own estimate, not a Garmin number, and the weights are a judgment call, not a validated formula.")
    # four-quadrant stat wheel: each part gets its own quarter (Duration top right, Recovery bottom right, Restfulness bottom left, Sleep depth top left),
    # filled by the share of that part's own points; a part with no data stays empty
    wheel, per = [], 7
    for q, (nm_, key_) in enumerate((("Duration", "dur"), ("Recovery", "recov"), ("Restfulness", "rest"), ("Sleep depth", "depth"))):
        v_ = r[key_]
        sh_ = 0.0 if pd.isna(v_) else v_ / SCORE_WEIGHTS[key_]
        col_ = score_band(sh_ * 100)[2]
        lit_ = int(round(sh_ * per))
        for k in range(per):
            a0 = -np.pi / 2 + q * np.pi / 2 + k * (np.pi / 2) / per + np.radians(2)
            a1 = -np.pi / 2 + q * np.pi / 2 + (k + 1) * (np.pi / 2) / per - np.radians(2)
            pt = lambda rr, aa: f"{110 + rr * np.cos(aa):.1f},{110 + rr * np.sin(aa):.1f}"
            dd = f"M{pt(88, a0)} A88,88 0 0 1 {pt(88, a1)} L{pt(62, a1)} A62,62 0 0 0 {pt(62, a0)} Z"
            wheel.append(f"<path d='{dd}' fill='{col_}'/>" if k < lit_ else f"<path d='{dd}' fill='#1b2330' stroke='#2a3546' stroke-width='1'/>")
    wlab = "".join(f"<text x='{x}' y='{y}' text-anchor='{an}' class='sc-wl'>{nm}</text>" for nm, x, y, an in
                   (("Sleep depth", 4, 14, "start"), ("Duration", 216, 14, "end"), ("Restfulness", 4, 218, "start"), ("Recovery", 216, 218, "end")))
    wring = (f"<svg width='215' height='219' viewBox='0 0 220 224' role='img' aria-label='sleep score {tot} of 100, one quarter per part'>"
             f"<circle cx='110' cy='110' r='57' fill='#151c27' stroke='#3b485c' stroke-width='2'/>{''.join(wheel)}"
             + "".join(f"<line x1='{110 + 56 * np.cos(a_):.1f}' y1='{110 + 56 * np.sin(a_):.1f}' x2='{110 + 94 * np.cos(a_):.1f}' y2='{110 + 94 * np.sin(a_):.1f}' stroke='#0e131b' stroke-width='3'/>"
                       for a_ in (-np.pi / 2, 0, np.pi / 2, np.pi)) + f"{wlab}</svg>")
    return (f"<div class='panel sc'><div class='sc-top'><div class='sc-ring'>{wring}"
            f"<div class='sc-v'><b>{tot}</b><span style='color:{txt}'>{label}</span></div></div>"
            f"<div class='sc-parts'>{parts}</div></div>"
            f"<div class='sc-week'><div class='sc-wt'><b>Last 7 nights</b><span>Night ending {d:%a, %b %d} is the latest</span></div><div class='sc-wk'>{wk}</div>"
            f"<div class='sc-key'><span><i style='background:{score_band(95)[1]}'></i>80+ part earned most of its points</span>"
            f"<span><i style='background:{score_band(70)[1]}'></i>60 to 79%</span><span><i style='background:{score_band(40)[1]}'></i>under 60%</span></div></div>"
            f"<details class='sc-note'><summary>How the score is worked out</summary>90+ Excellent, 80 to 89 Good, 60 to 79 Fair, under 60 Poor. "
            f"Bar color shows how much of that part's points a night earned. {note}</details></div>")


SCORE_CSS = """
.sc-top{display:flex;gap:44px;align-items:center;flex-wrap:wrap}
.sc-ring{position:relative;width:215px;height:219px;flex:none;margin-left:14px}.sc-wl{font-size:14.5px;font-weight:700;fill:#a9b4c4}
.sc-v{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center}
.sc-v b{font-size:44px;line-height:1;font-family:'Trebuchet MS',Impact,sans-serif;font-weight:800}.sc-v span{font-weight:600;margin-top:4px;font-size:14px}.sc-v em{font-style:normal;color:var(--muted);font-size:11px;margin-top:2px}
.sc-parts{flex:1;min-width:260px}.sc-part{margin-bottom:11px}
.sc-pt{display:flex;justify-content:space-between;font-size:14px}.sc-pt span{color:var(--muted)}
.sc-tr{height:8px;background:#232c39;border-radius:5px;margin:5px 0 3px;overflow:hidden}.sc-tr i{display:block;height:100%;border-radius:5px}
.sc-pd{font-size:11.5px;color:var(--muted)}
.sc-week{display:flex;align-items:flex-end;gap:22px;flex-wrap:wrap;margin-top:16px;padding-top:12px;border-top:1px solid var(--line)}
.sc-wt{display:flex;flex-direction:column;gap:2px;min-width:130px;align-self:center}.sc-wt b{font-size:14px}.sc-wt span{font-size:11.5px;color:var(--muted)}
.sc-wk{display:flex;gap:8px}.sc-d{width:50px;text-align:center;font-size:11.5px;color:var(--muted)}
.sc-b{height:40px;background:#202835;border-radius:5px;display:flex;align-items:flex-end;margin:2px 0}.sc-b i{display:block;width:100%;border-radius:5px}
.sc-n{color:var(--text);font-weight:600;min-height:15px;font-size:12px}
.sc-key{display:flex;gap:14px;flex-wrap:wrap;font-size:11.5px;color:var(--muted);align-self:center;margin-left:auto}.sc-key i{display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:5px;vertical-align:-1px}
.sc-note{margin-top:10px;font-size:12px;line-height:1.5;color:var(--muted)}.sc-note summary{cursor:pointer;color:var(--muted)}
.pgp{display:flex;gap:20px;align-items:center;flex-wrap:wrap}.pgt{flex:1;min-width:260px}.pgauge{width:300px;max-width:100%;flex:none}.pg-needle{transform-origin:130px 124px;animation:pgsweep 2.6s ease-out both}@keyframes pgsweep{from{transform:rotate(0deg)}to{transform:rotate(var(--a))}}@media (prefers-reduced-motion:reduce){.pg-needle{animation:none;transform:rotate(var(--a))}}.ex-bar{position:relative;height:14px;background:#232c39;border-radius:8px}.ex-fill{position:absolute;left:0;top:0;height:100%;border-radius:8px}
.ex-mk{position:absolute;top:-4px;height:22px;border-left:2px solid}
"""


def hypnogram(levels, has_rem=True, movement=None, usual=None, marks=None, lines=None):
    segs = [(dt.datetime.fromisoformat(a), dt.datetime.fromisoformat(b), st) for a, b, st in levels]
    t0, t1 = min(a for a, _, _ in segs), max(b for _, b, _ in segs)
    span = (t1 - t0).total_seconds() or 1.0
    rows, x0, x1 = ["awake", "rem", "light", "deep"] if has_rem else ["awake", "light", "deep"], 46, 636
    segs = [x for x in segs if x[2] in rows]
    if not segs:
        return ""
    height = 26 + len(rows) * 28 + (14 if movement else 0)
    axis_y = height - 4 - (14 if movement else 0)
    out = [f"<svg viewBox='0 0 640 {height}' class='hyp'>"]
    for i, name in enumerate(rows):
        y = 6 + i * 28
        out.append(f"<text x='0' y='{y + 15}' fill='{MUTED}' font-size='11'>{'REM' if name == 'rem' else name.title()}</text>"
                   f"<line x1='{x0}' x2='{x1}' y1='{y + 10}' y2='{y + 10}' stroke='#2a323d' stroke-width='1'/>")
    for a, b, st in segs:
        x = x0 + (a - t0).total_seconds() / span * (x1 - x0)
        w = max(1.5, (b - a).total_seconds() / span * (x1 - x0))
        out.append(f"<rect x='{x:.1f}' y='{6 + rows.index(st) * 28}' width='{w:.1f}' height='20' rx='2' fill='{STAGE_COL[st]}'/>")
    for a_, b_, col_, lab_ in (marks or []):                                      # shaded stretches (for example a long high heart rate), drawn behind the stages
        xa, xb = x0 + (max(a_, t0) - t0).total_seconds() / span * (x1 - x0), x0 + (min(b_, t1) - t0).total_seconds() / span * (x1 - x0)
        if xb > xa:
            out.append(f"<rect x='{xa:.1f}' y='0' width='{xb - xa:.1f}' height='{axis_y - 8}' fill='{col_}' fill-opacity='0.16'><title>{lab_}</title></rect>")
    for t_, col_, lab_ in (lines or []):                                          # dashed vertical markers (a proposed bed or wake time)
        if t0 <= t_ <= t1:
            xl = x0 + (t_ - t0).total_seconds() / span * (x1 - x0)
            out.append(f"<line x1='{xl:.1f}' x2='{xl:.1f}' y1='0' y2='{axis_y - 8}' stroke='{col_}' stroke-width='1.6' stroke-dasharray='5 3'/>"
                       f"<text x='{xl + (-4 if xl > (x0 + x1) / 2 else 4):.1f}' y='10' fill='{col_}' font-size='10' text-anchor='{'end' if xl > (x0 + x1) / 2 else 'start'}'>{lab_}</text>")
    _rest = [x for x in ADDON.restless_stretches(movement, levels, usual) if x[2] > 0] if ADDON and usual else []      # only stretches the watch did not already mark awake
    for a, b, _ in _rest:                                                         # restless stretches: the awake color, lighter and with no outline, in the Awake row
        x = x0 + (a - t0).total_seconds() / span * (x1 - x0)
        w = max(3.0, (b - a).total_seconds() / span * (x1 - x0))
        out.append(f"<rect x='{x:.1f}' y='6' width='{w:.1f}' height='20' rx='2' fill='{STAGE_COL['awake']}' fill-opacity='0.22'>"
                   f"<title>Restless {a:%I:%M %p} to {b:%I:%M %p}: movement well above your usual</title></rect>")
    if movement:                                                                  # white movement line over the stages, like Garmin's
        mv = []
        for ts, lv in movement:
            try:
                mv.append((dt.datetime.fromisoformat(ts), float(lv)))
            except ValueError:
                pass
        mv = [m for m in mv if t0 <= m[0] <= t1]
        if len(mv) > 2:
            top = max(1.0, max(v for _, v in mv))
            y_top, y_bot = 6, 6 + (len(rows) - 1) * 28 + 20
            pts = " ".join(f"{x0 + (a - t0).total_seconds() / span * (x1 - x0):.1f},{y_bot - min(v / top, 1) * (y_bot - y_top):.1f}" for a, v in mv)
            out.append(f"<polyline fill='none' stroke='#ffffff' stroke-width='1.4' stroke-linejoin='round' opacity='0.85' points='{pts}'/>")
            _bar = ADDON.restless_bar(usual) if (ADDON and usual and hasattr(ADDON, "restless_bar")) else None
            if _bar and _bar < top:                                               # the level the add-on counts as restless, so a small bump can be read against it
                yb = y_bot - (_bar / top) * (y_bot - y_top)
                out.append(f"<line x1='{x0}' x2='{x1}' y1='{yb:.1f}' y2='{yb:.1f}' stroke='{STAGE_COL['awake']}' stroke-width='1' stroke-dasharray='4 4' opacity='0.55'/>"
                           f"<text x='{x1 - 2}' y='{yb - 3:.1f}' fill='{STAGE_COL['awake']}' font-size='9' text-anchor='end' opacity='0.8'>restless level</text>")
            for a_, b_, _ in _rest:                                               # the restless stretches drawn on the movement line itself, in the awake color
                seg = " ".join(f"{x0 + (t_ - t0).total_seconds() / span * (x1 - x0):.1f},{y_bot - min(v_ / top, 1) * (y_bot - y_top):.1f}" for t_, v_ in mv if a_ <= t_ <= b_)
                if seg.count(",") >= 2:
                    out.append(f"<polyline fill='none' stroke='{STAGE_COL['awake']}' stroke-width='2.6' stroke-linejoin='round' points='{seg}'><title>Restless {a_:%I:%M %p} to {b_:%I:%M %p}</title></polyline>")
            out.append(f"<line x1='{x1 - 74}' x2='{x1 - 56}' y1='{height - 8}' y2='{height - 8}' stroke='#ffffff' stroke-width='1.6'/>"
                       f"<text x='{x1 - 52}' y='{height - 4}' fill='{MUTED}' font-size='10'>Movement</text>")
    t = t0.replace(minute=0, second=0, microsecond=0) + timedelta(hours=1)
    while t < t1:
        x = x0 + (t - t0).total_seconds() / span * (x1 - x0)
        out.append(f"<text x='{x:.1f}' y='{axis_y}' fill='{MUTED}' font-size='10' text-anchor='middle'>{t.hour % 12 or 12} {'AM' if t.hour < 12 else 'PM'}</text>")
        t += timedelta(hours=2 if span > 6 * 3600 else 1)
    return "".join(out) + "</svg>"


def clip_night(levels, movement, a, b):
    """The stage list and movement line cut to the hours between a and b (datetimes), for a night whose bed or wake time was adjusted."""
    ca, cb = a.isoformat(), b.isoformat()
    lv = [[max(x_, ca), min(y_, cb), st_] for x_, y_, st_ in (levels or []) if y_ > ca and x_ < cb]
    mv = [m_ for m_ in (movement or []) if ca <= m_[0] <= cb]
    return lv, mv


def _plugin_sections(f, raw_sleep, tab):
    """Sections from plugins for one tab ("sleep" or "patterns"), in file-name order. Empty when there are none."""
    out = ""

    def night_chart(day, marks=None, lines=None):
        """The stage and movement chart for one night (day = 'YYYY-MM-DD'), whole Garmin window, with optional shaded marks and dashed lines. Plugins get it as helpers['night_chart']."""
        sl_ = (raw_sleep or {}).get(day) or {}
        lv_ = sl_.get("levels")
        return hypnogram(lv_, bool(f.attrs.get("has_rem")), sl_.get("movement"), f.attrs.get("usual_move"), marks, lines) if lv_ else ""
    for mod in PLUGINS:
        if getattr(mod, "TAB", "patterns") != tab or not hasattr(mod, "section_html"):
            continue
        try:
            try:
                out += mod.section_html(f, raw_sleep, helpers={"night_chart": night_chart}) or ""
            except TypeError:                      # an older plugin that takes no helpers
                out += mod.section_html(f, raw_sleep) or ""
        except Exception as e:
            log(f"A plugin could not draw its section: {type(e).__name__}: {e}")
    return out


def _plugin_subsections(f, raw_sleep, tab):
    """Subtabs that plugins supply for one tab: [{key, title, icon, badge, html}]. A plugin without `subsections` but with section_html is not included here."""
    def night_chart(day, marks=None, lines=None):
        sl_ = (raw_sleep or {}).get(day) or {}
        lv_ = sl_.get("levels")
        return hypnogram(lv_, bool(f.attrs.get("has_rem")), sl_.get("movement"), f.attrs.get("usual_move"), marks, lines) if lv_ else ""
    out = []
    for mod in PLUGINS:
        if getattr(mod, "TAB", "patterns") != tab or not hasattr(mod, "subsections"):
            continue
        try:
            out += list(mod.subsections(f, raw_sleep, helpers={"night_chart": night_chart}) or [])
        except Exception as e:
            log(f"A plugin could not draw its subtabs: {type(e).__name__}: {e}")
    return out


def _plugin_sections_plain(f, raw_sleep, tab):
    """Sections from plugins that have no subtabs (they just add a section)."""
    out = ""
    for mod in PLUGINS:
        if getattr(mod, "TAB", "patterns") != tab or hasattr(mod, "subsections") or not hasattr(mod, "section_html"):
            continue
        try:
            out += mod.section_html(f, raw_sleep) or ""
        except Exception as e:
            log(f"A plugin could not draw its section: {type(e).__name__}: {e}")
    return out


def build_subtabs(tab, parts):
    """parts = [(key, title, icon_key, badge, html)]. A second row of buttons under the main tabs; each button shows one part. Parts with no html are left out."""
    parts = [x for x in parts if x[4] and x[4].strip()]
    if len(parts) < 2:
        return "".join(x[4] for x in parts)
    btns = "".join(f"<button type='button' data-sub='{k}'>{tab_icon(ic)}{_esc(t)}" + (f"<span class='bd'>{b}</span>" if b else "") + "</button>" for k, t, ic, b, _ in parts)
    _arrow = lambda h: re.sub(r"^((?:\s*<(?:script|style)[^>]*>.*?</(?:script|style)>)*)\s*<h2[^>]*>(.*?)</h2>", r"\1<div class='tgh'><h3>\2</h3><i></i></div>", h, count=1, flags=re.S)       # the title at the top of each subtab body is the arrow tab
    panels = "".join(f"<div class='subpanel' data-sub='{k}' hidden>{_arrow(h)}</div>" for k, _, _, _, h in parts)
    return f"<nav class='subtabs' data-for='{tab}'>{btns}</nav>{panels}"


def build_sleep_panel(f, raw_sleep):
    s = f["sleep_h"].dropna()
    if s.empty:
        return "<div class='panel muted'>No sleep data yet.</div>"
    d = s.index[-1]
    r = f.loc[d]
    hrs = r["sleep_h"]
    sc = r["sleep_score"]
    est = r["sleep_src"] == "est"
    manual = r["sleep_src"] == "manual"
    has_rem = bool(f.attrs.get("has_rem"))
    est_sc = estimate_sleep_scores(f)
    guessed = pd.isna(sc) and not pd.isna(est_sc.get(d, np.nan))
    if guessed:
        sc = est_sc[d]
    scol = MUTED if pd.isna(sc) else BETTER if sc >= 80 else WATCH if sc >= 60 else WARN
    pill = "" if pd.isna(sc) else (f"<span class='pill' style='background:{scol}33;color:{scol}' title='The dashboard's own estimate from your sleep time, deep sleep, time awake and resting heart rate. Your watch does not give a sleep score.'>"
                                   f"{int(sc)}{' est.' if (est or guessed) else ''}</span>")
    left = (f"<div class='muted'>Night ending {d:%A, %b %d}</div><div class='big'>{int(hrs)}h {int(round((hrs % 1) * 60)):02d}m{pill}</div>"
            f"<div class='muted'>{(r['bed'] + ' to ' + r['wake']) if r['bed'] else 'no bed or wake time'}"
            f"{' | estimated from heart rate only, no stages' if est else (' | ' + ('wake time adjusted' if d in f.attrs.get('sleep_fix', {}) else 'marked manually') + (', stages from the watch inside your hours' if not pd.isna(r['deep_h']) else ', no stages')) if manual else ''}</div>")
    stages = ""
    if not pd.isna(r["deep_h"]) and hrs > 0:
        for key, col in (("deep", "deep_h"), ("rem", "rem_h"), ("light", "light_h")):
            if key == "rem" and not has_rem:
                continue
            pct = r[col] / hrs * 100
            lo, hi = BENCH[key]
            verdict = "within typical range" if lo <= pct <= hi else ("below typical" if pct < lo else "above typical")
            stages += (f"<div class='st'><div>{'REM' if key == 'rem' else key.title()}</div><div class='track'>"
                       f"<div class='rng' style='left:{lo}%;width:{hi - lo}%'></div>"
                       f"<div class='fill' style='width:{min(pct, 100):.0f}%;background:{STAGE_COL[key]}'></div></div>"
                       f"<div class='muted'>{int(r[col])}h {int(round((r[col] % 1) * 60)):02d}m, {pct:.0f}% ({verdict})</div></div>")
        _aw = r["awake_h"] / hrs * 100 if not pd.isna(r["awake_h"]) else 0.0
        stages += (f"<div class='st'><div>Awake</div><div class='track'><div class='fill' style='width:{min(_aw, 100):.0f}%;background:{STAGE_COL['awake']}'></div></div>"
                   f"<div class='muted'>{int(round(r['awake_h'] * 60))} min in bed awake ({_aw:.0f}%)"
                   + (f": watch {int(round(r['awake_watch_h'] * 60))} + restless {int(round(r['restless_h'] * 60))} (lighter blocks, from movement)" if r["restless_h"] > 0 else "") + "</div></div>"
                   "<div class='muted'>Shaded band = approximate typical adult range.</div>")
    levels = (raw_sleep.get(d.strftime("%Y-%m-%d")) or {}).get("levels")
    _mv = (raw_sleep.get(d.strftime('%Y-%m-%d')) or {}).get('movement')
    _adj = f.attrs.get("sleep_fix", {}).get(d)
    if _adj and levels:                                 # a night whose end was moved earlier: the chart stops at the adjusted wake time
        levels, _mv = clip_night(levels, _mv, _adj["bed_now"], _adj["now"])
    hyp = hypnogram(levels, has_rem, _mv, f.attrs.get('usual_move')) if levels else ""
    if hyp and _adj:
        _bits = []
        if _adj["now"] < _adj["was"]:
            _bits.append(f"Garmin kept logging sleep until {_adj['was']:%I:%M %p}".replace(" 0", " "))
        if _adj["bed_now"] > _adj["bed_was"]:
            _bits.append(f"Garmin started the night at {_adj['bed_was']:%I:%M %p}".replace(" 0", " "))
        hyp += f"<div class='muted' style='font-size:12px;margin-top:4px'>{'; '.join(_bits)}; this chart shows only the adjusted hours.</div>"
    right = stages + hyp
    wk = f.iloc[-7:]
    bars = ""
    WK_PX = 80.0   # pixels for 12 hours

    def _wkbar(row, c, has_rem):
        # Stacked by stage: awake at the bottom (the watch's own awake time in full yellow, an add-on's extra minutes in a lighter
        # yellow when it is installed), then deep, light and REM. One plain bar when the night has no stage data.
        man_ = row.get("sleep_src") == "manual" and not pd.isna(row.get("man_deep_h", np.nan))
        parts = []
        if (not pd.isna(row.get("deep_h", np.nan)) or man_) and row["sleep_h"] > 0:
            st_ = []
            for key, col in (("deep", "man_deep_h" if man_ else "deep_h"), ("light", "man_light_h" if man_ else "light_h"), ("rem", "man_rem_h" if man_ else "rem_h")):
                v = row.get(col, np.nan)
                if key == "rem" and not has_rem:
                    continue
                if not pd.isna(v) and v > 0:
                    st_.append([STAGE_COL[key], float(v), key])
            ssum = sum(v for _, v, _ in st_)
            if man_ and ssum > row["sleep_h"]:       # the watch heard more sleep than the hours you marked: scale to your hours
                for x in st_:
                    x[1] *= row["sleep_h"] / ssum
            aw_w = row.get("man_awake_h", np.nan) if man_ else row.get("awake_watch_h", np.nan)
            aw_r = 0.0 if man_ else row.get("restless_h", 0.0)
            aw_w = 0.0 if pd.isna(aw_w) else float(aw_w)
            aw_r = 0.0 if pd.isna(aw_r) else float(aw_r)
            if aw_w > 0:
                parts.append((STAGE_COL["awake"], aw_w, "awake (watch)", 1))
            if aw_r > 0:
                parts.append((STAGE_COL["awake"], aw_r, "restless (from movement)", .4))
            parts += [(col, v, k, 1) for col, v, k in st_]
            if man_ and sum(v for _, v, _ in st_) < row["sleep_h"]:       # marked hours the watch recorded no stages for: a plain gray block at the top
                parts.append(("#4a5563", row["sleep_h"] - sum(v for _, v, _ in st_), "marked, no watch stages", 1))
        if parts:
            tot = sum(v for _, v, _, _ in parts)
            h = max(2.0, min(tot, 13.0) / 13.0 * WK_PX)
            segs = "".join(f"<div style='height:{v / tot * 100:.1f}%;background:{col};opacity:{op}' title='{k} {int(v)}h {int(round((v % 1) * 60)):02d}m'></div>"
                           for col, v, k, op in reversed(parts))
            return f"<div class='b stk' style='height:{h:.0f}px'>{segs}</div>"
        return f"<div class='b' style='height:{max(2.0, min(row['sleep_h'], 13.0) / 13.0 * WK_PX):.0f}px;background:{c}'></div>"
    for day, row in wk.iterrows():
        if pd.isna(row["sleep_h"]):
            bars += f"<div class='wk'><div style='height:2px'></div>{day:%a}<br><small>&nbsp;</small></div>"
            continue
        c = BETTER if row["sleep_h"] >= 7 else WATCH if row["sleep_h"] >= 6 else WARN
        wsc = row["sleep_score"] if not pd.isna(row["sleep_score"]) else est_sc.get(day, np.nan)
        _mk = ("<br><small>adjusted</small>" if day in f.attrs.get("sleep_fix", {}) else "<br><small>manual</small>") if row["sleep_src"] == "manual" else "<br><small>&nbsp;</small>"
        bars += (f"<div class='wk'>{'' if pd.isna(wsc) else ('~' if pd.isna(row['sleep_score']) else '') + str(int(wsc))}"
                 f"{_wkbar(row, c, has_rem)}{row['sleep_h']:.1f}h<br>{day:%a}{_mk}</div>")
    avg = wk["sleep_h"].mean()
    week = (f"<div class='wkbox'><div class='muted' style='margin-top:14px'>Last 7 nights, average "
            f"{'n/a' if pd.isna(avg) else f'{avg:.1f}h'} (number above each bar is the sleep score; ~ means the dashboard's estimate; manual means you marked that night yourself; yellow at the bottom is time awake in bed, so a bar is time in bed and the label is hours asleep)</div><div class='week'>{bars}</div></div>")
    return f"<div class='panel'><div class='sl'><div class='slL'>{left}{week}</div><div>{right}</div></div></div>"


def research_used_li():
    """The "Research used" list for How it works: one short paragraph per study, grouped. Cycle studies only show when cycle tracking is on."""
    def P(authors, title, *body):
        body = " ".join(body)
        t_ = title if title.rstrip(".") in ("Use in this dashboard", "Lupus and the cycle", "H1 plus H2 blockers and periods") else "(" + title + ")"
        head = (f"<b>{authors}{'' if authors.endswith('.') else '.'}</b><br>" if authors else "") + f"<b>{t_}</b>"
        return f"<p class='rs'>{head}<br>{body}</p>"
    def G(name):
        return f"<p class='rsh'>{name}</p>"
    out = []
    if TRACK_PERIOD:
        out += [G("Cycle"),
            P("Peggs KJ, Nguyen H, Enayat D, Keller NR, Al-Hendy A, Raj SR", "Gynecologic disorders and menstrual cycle lightheadedness in postural tachycardia syndrome. Int J Gynaecol Obstet, 2012.",
              "A questionnaire study at the Vanderbilt Autonomic Dysfunction Center of 65 women with POTS and a group of healthy control women. Lightheadedness changed across the cycle in both groups, highest during menses, lower in the follicular phase, lowest in the mid-luteal phase and rising again in the late-luteal phase. "
              "Women with POTS reported more lightheadedness than controls in every phase. The authors propose that estrogen's effects on blood volume and the renin-angiotensin-aldosterone system may contribute."),
            P("Schmalenberger KM and colleagues", "Menstrual cycle changes in vagally-mediated heart rate variability are associated with progesterone: evidence from two within-person studies. 2020.",
              "Two studies that followed the same women across their cycles found that vagally mediated HRV changed with the cycle and that the change was associated with progesterone."),
            P("WHOOP researchers", "Menstrual cycle and cardiovascular amplitude. Nature Portfolio npj journal, 2025.",
              "An analysis of wearable data from more than 11,000 WHOOP members and over 45,000 menstrual cycles (about 1.2 million days). Resting heart rate was lowest during menstruation and peaked in the luteal phase, rising on average 2.7 bpm from the follicular to the luteal phase. "
              "HRV followed the opposite pattern, falling on average 4.7 ms. The authors introduce \"cardiovascular amplitude\", the size of this cyclical swing, which was smaller with older age and on hormonal birth control."),
            P("Visible", "Menstrual cycle phase and symptoms in long COVID and ME/CFS. medRxiv preprint, 2025.",
              "A retrospective analysis of app data collected between September 2022 and March 2024 from 948 users with regular cycles and long COVID, ME/CFS or both (70 on combined hormonal contraception, 786 on none), using mixed-effects models. "
              "Symptoms were modestly but significantly better in the follicular, early-luteal and late-luteal phases than during menstruation, and crashes were more frequent during menstruation. Combined hormonal contraception users had lower symptom scores and fewer crashes. "
              ""),
            P("Imperial College London and Visible", "Long COVID studies announced in July 2023.",
              "Two app-based studies, one on how the menstrual cycle affects long COVID symptoms and one on the condition's epidemiology and economic impact. No published results were found."),
            P(None, "Lupus and the cycle.", "No study was found that tested menstrual cycle phase directly in lupus.")]
    out += [G("HRV, lupus and other autoimmune conditions"),
        P("Thanou A, Stavrakis S, Dyer JW, Munroe ME, James JA, Merrill JT", "Impact of heart rate variability, a marker for cardiac health, on lupus disease activity. Arthritis Res Ther, 2016.",
          "A prospective exploratory cohort of 53 patients with active lupus (52 women), seen at two visits a median of 1.8 months apart. HRV came from 5-minute ECG recordings. Lower pNN50, high-frequency power and LF/HF ratio went with higher BILAG scores, and changes in RMSSD between visits were inversely related to changes in SLEDAI (p = 0.007). "
          "Lower HRV also went with higher soluble TNF receptor II and MIG (an interferon-gamma-induced chemokine). Age, caffeine, tobacco and medication did not meaningfully affect HRV."),
        P("Thanou A, Stavrakis S, Dyer J, Kamp S, Munroe ME, Albert D, James JA, Merrill JT", "Heart rate variability is associated with SLE flare and with TNF and IFN mediated signaling. ACR/ARHP Annual Meeting abstract, 2015.",
          "The same group's earlier report on 53 patients and 106 visits. In univariate analysis the SELENA flare index was associated with high-frequency power (p = 0.047) and LF/HF ratio (p = 0.008), but the flare association was not significant in the multivariate models. TNF receptor II stayed independently associated with lower HRV."),
        P("Martinez-Rosales E, Sola-Rodriguez S, Vargas-Hitos JA, et al.", "Heart rate variability in women with systemic lupus erythematosus: association with health-related parameters and effects of aerobic exercise. Int J Environ Res Public Health, 2020.",
          "A cross-sectional analysis of 55 women with mild or inactive lupus, plus a non-randomized comparison of 12 weeks of supervised treadmill training (two 75-minute sessions a week) with usual care. HRV was recorded for 10 minutes lying down with a chest strap. "
          "No HRV measure was associated with SLEDAI or damage scores, and the exercise program produced no significant between-group change in any HRV measure."),
        P("Sharma P, Danieletto M, Whang JK, Landell K, Helmus D, Sands BE, Suarez-Farinas M, Gulko PS, Hirten RP", "Wearable devices detect physiological changes that precede and are associated with symptomatic and inflammatory rheumatoid arthritis flares. medRxiv preprint, 2025; a peer-reviewed version is listed in Scientific Reports.",
          "The RA Forecast Study, a prospective cohort of 53 participants (88.7% female, mean age 51) who wore an Apple Watch, Fitbit or Oura ring, answered daily disease-activity surveys and shared CRP results. During inflammatory flares, daily, daytime and night-time heart rate and resting heart rate were higher and HRV circadian features differed. "
          "During symptomatic flares, step counts were lower and night-time heart rate was higher. Changes appeared up to 4 weeks before flares."),
        P("Jupe ER, Lushington GH, Purushothaman M, Pautasso F, Armstrong G, Sorathia A, Crawley J, Nadipelli VR, Rubin B, Newhardt R, Munroe ME, Adelman B", "Tracking of Systemic Lupus Erythematosus (SLE) Longitudinally Using Biosensor and Patient-Reported Data: A Report on the Fully Decentralized Mobile Study to Measure and Predict Lupus Disease Activity Using Digital Signals, the OASIS Study. BioTech, 2023;12(4):62.",
          "A fully remote pilot in which 550 people with self-reported lupus completed digital surveys and 144 agreed to wear a Withings Steel HR smartwatch (steps, heart rate, sleep), with a two-minute phone-camera HRV reading; medical records were analyzed for 68 participants. "
          "A 26-feature model separated participants by flare risk from their medical records, and a 25-feature Bayesian model predicted self-reported possible flares with reported probabilities above 0.85 for flare cases and above 0.83 for non-flare cases. "
          "Biometric sleep data were among the most informative inputs, with average nighttime wakefulness a key factor in the model. Quality of life, skin lesions, Raynaud's symptoms, steroid use variability and caregiving responsibilities also contributed. Heart rate, HRV and step results were not reported separately."),
        P("Gibbons CH and colleagues", "Structural and functional small fiber abnormalities in the neuropathic postural tachycardia syndrome. PLoS ONE, 2013.",
          "A comparison of 24 people with POTS and 10 healthy controls, nine of whom had the neuropathic form. Those with neuropathic POTS had lower resting and tilted heart rates, reduced parasympathetic function and a smaller Valsalva phase 4 overshoot than the non-neuropathic group, with less anxiety and depression and better self-rated quality of life. "
          ""),
        P(None, "Use in this dashboard.", "Inflammation is the shared thread in autoimmune conditions, so low HRV and falling steps are treated as flare warning signs for all of them. Each is compared with your own usual and tested on your own days in the linked-to-what section.")]
    out += [G("ME/CFS, long COVID and Visible"),
        P("Aitken A, Sawyer A, Iwasaki A, Krumholz HM, Preston R, Calcraft P, Leeming H, Tosto-Mancuso J, Proal A, Osborne M, Putrino D", "Digital physiological biomarkers predict within-person symptom changes in complex chronic illness. npj Digital Medicine, 2026.",
          "A peer-reviewed prospective cohort of 4,244 Visible users with an average of 125 observations each. Each morning users took a 60-second light-based (photoplethysmography) reading of heart rate, HRV and respiratory rate, and each evening rated crash, fatigue and brain fog. "
          "Higher morning heart rate and lower HRV than the person's own baseline went with worse symptoms that evening. Adding the morning readings to the previous day's symptoms improved forecasting under walk-forward cross-validation (AUC 0.82 to 0.85, up from 0.73 to 0.83). "
          ""),
        P("Sawyer A, Preston R, Leeming H, Martin-Fuller L, Proal A, Putrino D", "Wearable technology in the management of complex chronic illness: preliminary survey results on self-reported outcomes. Front Digit Health, 2025.",
          "A descriptive survey of Visible subscribers who used a Polar Verity Sense heart rate armband, 1,301 of 2,636 invited (49.3%). Among users with at least 30 days of data, 94% reported understanding their energy budget better, 85% felt more in control of their illness, 61% reported fewer post-exertional malaise episodes and 60% less severe ones. "
          ""),
        P("Clague-Baker N, Davenport TE, Wickens B, Leeming H, Dickinson K, McBurney E, Leslie K, Bull M, Hilliard N", "Pacing with a heart rate monitor for people with ME/CFS and long COVID: a feasibility study. Fatigue, 2025.",
          "A mixed-methods randomized feasibility study of 47 people (32 with ME/CFS, 15 with long COVID). One group used a heart rate monitor with weekly heart-rate pacing advice, using Visible's software with a Polar or Garmin band; the other received general pacing advice and a monitor after eight weeks. "
          "The procedures were acceptable, there were no serious adverse events, 89% of the monitor group planned to keep using it, and 66% of interviewees still did at six months. The 10-minute stand test and accelerometry did not change. "
          ""),
        P("Goosen A, Foster-Bonds R, Vogel JM", "Wearable devices enable long COVID patients to decrease symptom severity: a case series from pilot user testing. Cardiopulmonary Physical Therapy Journal, 2025;36(2):99-104.",
          "A pilot user test from the Scripps Research Translational Institute ahead of the Long COVID Wearable Study. Eleven people with long COVID chose a Garmin vivosmart 4, Venu or Forerunner (all with Body Battery) and received symptom surveys and pacing education materials for a two-week test, followed by feedback surveys and interviews. "
          "Nine completed the final survey. Eight of the nine (89%) said the information helped them manage their symptoms, four (44%) had never used a wearable before, and none reported trouble setting up the device. "
          "It was designed to inform a planned 1,000-person randomized trial."),
        P("Clague-Baker N, Davenport TE, Madi M, et al", "An international survey of experiences and attitudes towards pacing using a heart rate monitor for people with myalgic encephalomyelitis/chronic fatigue syndrome. Work, 2023;74(4):1225-1234.",
          "A survey of 488 people with ME/CFS about heart rate monitoring. More than 100 devices were in use, the most popular being the Apple Watch, followed by Garmin. Seventy-two percent said their monitor helped them better understand their post-exertional malaise triggers, and 31% said it improved their ability to complete self-care. "
          "Details are taken from the way this survey is described in the Goosen 2025 pilot; the survey itself was not reviewed.")]
    hl_ = []
    if TRACK_PERIOD:
        hl_.append(P("Hugon-Rodin J, Lebegue G, Becourt S, Hamonet C, Gompel A", "Gynecologic symptoms and the influence on reproductive life in 386 women with hypermobility type Ehlers-Danlos syndrome: a cohort study. Orphanet J Rare Dis, 2016;11:124.",
          "A questionnaire and gynecologic examination of 386 consecutive women with hEDS at a French expert centre (mean age 37.8). Menorrhagia was reported by 76% and dysmenorrhea by 72%. Puberty worsened symptoms for 52% of those with pre-pubertal symptoms; symptoms worsened during pregnancy for 26% and postpartum for 37.6%. "
          "A third of the women (133) had symptoms worsen in every perimenstrual period. Symptom improvement was reported by 13.6% on combined hormonal contraceptives and 25.4% on progestin-only contraceptives (p = 0.03), and 22% of postmenopausal women reported improvement after menopause. "
          "The authors suggest hormonal modulation may suit a subset of women with hEDS."))
    hl_ += [
        P("Alauddin W, Radke PM, Janardhana N, Singh I, Sharma A, Arora S, Prajesh BR, Shree R, Shaikh Z", "Heart rate variability and intrinsic autonomic coupling in Ehlers-Danlos syndrome. Cureus, 2025;17(12):e98693.",
          "A cross-sectional study of 30 people with EDS and 30 age- and sex-matched controls using 5-minute supine ECG HRV and head-up tilt. Resting heart rate was higher in EDS (87.3 vs 75.2 bpm); SDNN was 35.4 vs 49.1 ms, RMSSD 20.7 vs 31.6 ms, HF power 174 vs 272 ms\u00b2 and LF/HF 3.7 vs 1.8. "
          "Orthostatic intolerance was seen in 53.3% of the EDS group and 10% of controls. In EDS, resting heart rate correlated negatively with SDNN (r = -0.45), RMSSD (r = -0.52) and HF power (r = -0.39) and positively with LF/HF (r = 0.58). The authors describe sympathetic predominance with reduced vagal modulation."),
        P("Wilson D, Shilling M, Nowak T, Wo JM, Francomano CA, Everett T, Steinhubl S, Ward M", "Multimodal wearable and survey data reveal distinct physiologic profiles in hypermobile Ehlers-Danlos syndrome for screening advancements. medRxiv preprint, 2026.",
          "Thirty women with hEDS and 28 to 30 healthy controls (mean age about 31) wore a Corsano CardioWatch 287-2B for 30 days. Steps per 30-minute window were lower in hEDS (73.6 vs 150.4, p = 0.001), as was step-count variability. LF/HF variability was higher in hEDS (0.68 vs 0.58, p = 0.044), and systolic and diastolic blood pressure variability were higher. "
          "Overnight (1 to 3 AM) LF and LF/HF trended higher and HF, pNN50 and RMSSD trended lower, which the authors describe as more sympathetic and less parasympathetic activity during sleep. COMPASS-31 averaged 48.5 in hEDS vs 10.8 in controls."),
        P("Mathena SA, Allen RM, Laukaitis C, Andrews JG", "Tracking changes in autonomic function by coupled analysis of wavelet-based dispersion of heart rate variability and gastrointestinal symptom severity in individuals with hypermobile Ehlers-Danlos syndrome. Front Neurol, 2025;15:1499582.",
          "A pilot in which 26 people with hEDS (92.3% female, mean age 44.6, none with POTS) wore WHOOP straps and rated gastrointestinal symptoms daily for six months. Using wavelet decomposition of heart-rate-derived intervals, ultra-low and very-low frequency HRV signals differed significantly on high-symptom days versus low-symptom days (92% of ULF and 76% of VLF signals), while overall HRV mean and variance did not. "
          "The authors conclude that HRV changes on a flare day for a single body system."),
        P("Watson M, Wilson D", "Postural autonomic profiling in hEDS-POTS with wearable technology. Physiology, 2025 (American Physiology Summit abstract).",
          "Heart rate variability, sleep times, heart rate and temperature were recorded for 30 days on a Corsano CardioWatch. The time of getting out of bed each morning was treated as a supine-to-standing change, found from sleep data and tri-axial accelerometer data and checked against step counts, and heart rate was assessed for 10 minutes afterward. "
          "In the first four people (two hEDS-POTS, two hEDS without POTS), the two with POTS had heart rate rises of 9.1 to 34.3 and 11.7 to 42.3 bpm and met POTS criteria on 12.5% and 85.7% of days; the two without POTS met them on 0% and 6.25% of days. The authors report large day-to-day variation within each patient."),
        P("Watson M, Wilson D, Ward M", "Utilizing wearable technology to improve POTS diagnostic testing. Purdue Discovery Undergraduate Interdisciplinary Research Internship, 2025.",
          "The same Corsano CardioWatch method in seven people with hEDS and eight healthy controls analyzed so far. Mean heart rate increases on standing from bed ranged from 6.6 to 27.0 bpm in controls and 8.2 to 27.7 bpm in hEDS. Steps in that window averaged 27 in hEDS and 64 in controls, which the authors suggest means activity may contribute to the rises in controls.")]
    if TRACK_PERIOD:
        out += [G("Histamine, mast cells and the cycle"),
            P("Zierau O, Zenclussen AC, Jensen F", "Role of female sex hormones, estradiol and progesterone, in mast cell behavior. Front Immunol, 2012.",
              "A review of how estradiol and progesterone act on mast cells, which carry receptors for both. Much of the evidence is from animals: allergic female mice have higher IgE than males, and in rats removing the ovaries reduced airway inflammation while estrogen replacement restored it. "
              "In women, asthma is more common in the reproductive years, and about 30 to 40% of women with asthma report worse symptoms around their period. Uterine mast cells in mice change with the estrous cycle.",
              "Used here for the statement that estrogen and progesterone change how readily mast cells release histamine."),
            P(None, "Effect of the menstrual cycle on serum diamine oxidase levels in healthy women. Clin Biochem, 2013.",
              "An observational comparison of 36 healthy Japanese women aged 20 to 29, measured in the follicular and the luteal phase. Almost all blood markers were the same in both phases, but diamine oxidase (DAO), an enzyme that helps clear histamine, was significantly higher in the luteal phase. "
              "The authors advise caution when reading DAO results in women who still have periods.",
              "Used here as a hint that histamine handling shifts across the cycle. It does not show that this causes symptoms. The author names were not on the page reviewed."),
            P("Shibao C, Arzubiaga C, Roberts LJ II, Raj S, Black B, Harris P, Biaggioni I", "Hyperadrenergic postural tachycardia syndrome in mast cell activation disorders. Hypertension, 2005.",
              "Thirteen patients with mast cell activation: eight with POTS and five with low blood pressure on standing. Their urinary N-methylhistamine averaged about 327 and 348 micrograms per gram of creatinine against about 163 in healthy controls. "
              "Two of the eight with POTS and one of the five with low blood pressure reported worsening before their period. Patients improved on H1 and H2 blockers, on the nerve-calming medicine alpha-methyldopa, or on both, and beta-blockers set off acute mast cell episodes in two.",
              "The authors call the treatment results anecdotal because the group was small and had no comparison group. Used here for the premenstrual trigger and the use of H1 and H2 blockers."),
            P("Jackson K, Busse W, Gálvez-Martín P, Terradillos A, Martínez-Puig D", "Evidence for dietary management of histamine intolerance. Int J Mol Sci, 2025;26(18):9198.",
              "A narrative review of histamine intolerance, which is linked to low DAO activity in the gut. It states that estrogen increases mast cell reactivity and that serum DAO in women who have periods is higher in the luteal phase than the follicular phase, and concludes that low-histamine diets and DAO supplements may help but the evidence is limited.",
              "Used here as a recent review pointing to the same two findings."),
            P("Afrin LB, Ackerley MB, Molderings GJ and colleagues", "Diagnosis of mast cell activation syndrome: a global \"consensus-2\". Diagnosis (Berlin), 2020;8(2).",
              "A review of the \"consensus-2\" proposal for diagnosing mast cell activation syndrome, set against the earlier \"consensus-1\" proposal. The two qualify different numbers of patients, and the authors argue that either is reasonable until more research is done. Diagnosis usually rests on typical episodes, a raised mast cell marker during an episode, and a good response to treatment.",
              "Only the abstract was reviewed."),
            P(None, "H1 plus H2 blockers and periods.",
              "No controlled trial was found that tested an H1 antihistamine together with famotidine for premenstrual symptoms, PMDD or perimenopause. Clinician summaries describe the evidence as anecdotal and hypothesis-generating, and describe the likely reasons it helps some people as unknown. "
              "The pairing is, however, an established approach for chronic hives and mast cell conditions.",
              "Based on clinician and patient-education summaries, not on trial data."),
            P("POTS UK and Mast Cell Action", "Patient information on mast cell activation in POTS, and a patient guide to supplements for MCAS.",
              "Charity guides listing common MCAS triggers (heat, exercise, alcohol, some medicines, infection, stress and the menstrual cycle), the usual treatment steps, and the supplements people ask about. The supplements guide states that evidence for many of them in MCAS is limited and that quercetin research is partly supplier-funded.",
              "Used for the triggers list and the supplements table. These are patient-information sources, not trials.")]
    out += [G("Hypermobile Ehlers-Danlos syndrome (hEDS)")] + hl_
    out += [G("WHOOP"),
        P("Miller DJ, Capodilupo JV, Lastella M, Sargent C, Roach GD, Lee VH, Capodilupo ER", "Analyzing changes in respiratory rate to predict the risk of COVID-19 infection. PLoS ONE, 2020.",
          "A retrospective analysis of WHOOP strap data from 271 adults who reported COVID-like symptoms (81 tested positive, 190 negative). A model built on nightly respiratory rate flagged about 20% of positive cases in the two days before symptoms and about 80% by the third day of symptoms. "
          "Sensitivity was 41% in the training data and 17 to 37% in the validation sets, with specificity of 95 to 98.5%."),
        P("Renteria LI, Greenwalt CE, Johnson S, Kviatkovsky SA, Dupuit M, Angeles E, Narayanan S, Zeleny T, Ormsbee MJ", "Early detection of COVID-19 in female athletes using wearable technology. Sports Health, 2023.",
          "A retrospective cohort of 113 NCAA Division I female athletes wearing WHOOP bands, of whom 33 tested positive and 14 wore the band consistently enough to analyze. Respiratory rate rose three days before a positive test (p = 0.02), ahead of other measures. "
          "The day before, resting heart rate and respiratory rate were up and HRV was down."),
        P(None, "A validation study of the WHOOP strap against polysomnography to assess sleep.",
          "A published comparison of WHOOP sleep estimates with laboratory polysomnography. Full text was not reviewed."),
        P(None, "Validation of six wearable devices for estimating sleep, heart rate and heart rate variability in healthy adults. Sensors, 2022.",
          "Fifty-three adults slept one night in a laboratory with polysomnography and ECG as references. WHOOP 3.0 agreed with polysomnography 86% for sleep versus wake and 60% for sleep stages (kappa 0.44 for both), similar to the other five devices. "
          "The authors conclude all six are valid for sleep timing and duration but need improvement for sleep stages."),
        P("Dial MB, Hollander ME, Vatne EA, Emerson AM, Edwards NA, Hagen JA", "Validation of nocturnal resting heart rate and heart rate variability in consumer wearables. Physiol Rep, 2025.",
          "Thirteen healthy adults (536 nights) wore consumer devices against a Polar H10 ECG chest strap during home sleep. WHOOP 4.0 had a mean error of 1.8 bpm for resting heart rate (agreement 0.91) and 4.2 ms for HRV (agreement 0.94), the closest of the wrist devices tested. "
          "")]
    return "<li><b>Research used.</b> <div class='rsl'>" + "".join(out) + "</div></li>"


def build_evidence_html(f):
    """Turns the explanation list into collapsible cards so the page is easy to scan."""
    raw_html = _evidence_ul(f)
    items = re.findall(r"<li>(.*?)</li>", raw_html, flags=re.S)
    items = [x for x in items if not re.match(r"\s*<b>Research used", x)] + [x for x in items if re.match(r"\s*<b>Research used", x)]   # the studies come last
    cards = ""
    for n, it in enumerate(items, 1):
        m = re.match(r"\s*<b>(.*?)</b>(.*)", it, flags=re.S)
        title, body = (m.group(1).strip().rstrip("."), m.group(2).strip()) if m else (f"Note {n}", it)
        cards += (f"<details class='how'><summary><span class='hn'>{n:02d}</span><span class='ht'>{title}</span></summary>"
                  f"<div class='hb'>{body if 'class=\'rsl\'' in body else hl(body)}</div></details>")
    if not cards:
        return raw_html
    return ("<div class='howbar'><span class='muted'>How each number is worked out, and the research behind it.</span>"
            "<span><button type='button' onclick=\"document.querySelectorAll('details.how').forEach(d=>d.open=true)\">Expand all</button>"
            "<button type='button' onclick=\"document.querySelectorAll('details.how').forEach(d=>d.open=false)\">Collapse all</button></span></div>"
            f"<div class='howlist'>{cards}</div>")


def _evidence_ul(f):
    return ("<ul class='notes'>"
            "<li><b>Colors.</b> The palette is checked against the common kinds of color blindness (the red is a deep, dark red that stays distinct from the orange): on the Today tab teal means better than usual and light blue is typical for you (inside your usual range); on the other tabs "
            "blue means better and gray is typical. On every tab yellow, orange and red mean progressively worse. Flags always have words too (card labels and hover text). "
            "Stability bars in blue are estimates; the other colors are Visible's own score.</li>"
            f"<li><b>Your normal.</b> Every baseline is built from your previous {BASELINE_LONG} days (today excluded) at the "
            f"{int(ANCHOR_Q * 100)}th percentile for higher-is-better measures (HRV, sleep score) and the {int((1 - ANCHOR_Q) * 100)}th for "
            "lower-is-better ones (resting HR, stress). That keeps a multi-day flare from turning into your new normal, which is what made "
            "v2 read 5/5 while you felt awful. HRV is log-transformed first (lnRMSSD), the usual scale in HRV research. The window and "
            "percentile are a design choice, not a published standard, and are set at the top of the script.</li>"
            "<li><b>Strain</b> compares resting heart rate, overnight HRV (as a 3-day average) and stress with that baseline. It starts from the signal that is "
            "most off and adds 0.35 times each of the others that are also off, and it never goes below 0. 0 is your normal; higher means your body is working harder than usual. "
            "It does not depend on the flare status, which is tracked separately.</li>"
            "<li><b>Stability (1 to 5)</b> is Visible's own score on days you have one. Otherwise it is estimated: worse-than-usual HRV (0.45), "
            "resting HR (0.35), stress (0.10) and sleep score (0.10) raise a strain-like number, while better-than-usual readings only lower it a little. "
            + ("The cut-offs between 1 to 5 are matched to the spread of your own Visible stability history. " if f.attrs.get("stab_calibrated")
               else "No Visible history was imported, so generic cut-offs are used. ")
            + (f"On the {f.attrs['stab_match'][1]} recent days with both, the estimate landed within 1 point of Visible on {f.attrs['stab_match'][0]}. "
               if f.attrs.get("stab_match", (0, 0))[1] else "") + "</li>"
            f"<li><b>Flare status</b> adds up yes/no signals per day: a body signal (stability at or below {FLARE_STABILITY}, HRV z at or below {FLARE_HRV_Z}, "
            f"or resting-HR z at or above {FLARE_RHR_Z}; a second point if two agree), a daytime nap, and symptom burden "
            f"{FLARE_SYMPTOM_Z} SD above your usual. {FLARE_DAY_POINTS}+ points (or a stability of {FLARE_SOLO_STABILITY}) is a flare day; flare days on 2 of the last {FLARE_WINDOW} days is an active flare. "
            "These thresholds are my starting guesses, not clinical cut-offs. It is a pacing and discussion aid, not a lupus diagnosis.</li>"
            + (f"<li><b>Daytime rest</b> (heart-rate guess is on): {NAP_MIN_MINUTES}+ minutes with heart rate within {NAP_HR_OFFSET} bpm of your resting rate "
               f"between {NAP_HOURS[0]:.0f}:00 and {NAP_HOURS[1]:.0f}:30, outside Garmin's recorded sleep. Quiet sitting can look the same.</li>"
               if AUTO_NAP_DETECT else
               "<li><b>Naps</b> come from Garmin's own nap total when the watch reports one, and from <code>nap</code> in symptoms.csv (1 = napped). "
               "A heart-rate-only nap guess exists but is off by default (AUTO_NAP_DETECT at the top of the script) because it was not reliable on "
               "irregular sleep schedules.</li>")
            + 
            f"<li><b>Visible import</b> reads HRV, resting HR, stability, crash, {'period, ' if TRACK_PERIOD else ''}infection, sleep rating, functional capacity and every "
            "symptom tracker in the file. Symptom burden is the average of the symptoms logged that day, scaled to 0 to 10. Visible's sleep rating "
            "is shown as the raw code because the scale direction is not documented.</li>"
            f"<li><b>Pace points</b> count time above your own resting heart rate: activity zone from +{ACTIVITY_OFFSET} bpm, "
            f"over-exertion from +{OVEREXERT_OFFSET} bpm at {OVEREXERT_MULT:.0f}x the cost. The offsets follow user-reported descriptions of "
            "Visible and the Workwell resting-HR-plus-15 guideline, and you can change them at the top of the script. "
            "Your day starts when you wake (from Garmin's sleep record), so it works for any sleep schedule, and time recorded as sleep is not counted. "
            f"The ceiling is the {int(CEILING_QUANTILE * 100)}th percentile of your recent days that were not flare days and had enough heart-rate data "
            f"(a median would be passed on half of ordinary days), kept to {int(FLARE_CEILING['active'] * 100)}% while the flare status is Active and "
            f"{int(FLARE_CEILING['watch'] * 100)}% on Flare signs, and also lowered on high-strain days. These percentages are my starting guesses. "
            "This is an approximation of Visible-style pacing, not Visible's own formula, and a watch cannot tell whether a high heart rate came from "
            "activity or from sitting up or standing, which in POTS can raise it by itself.</li>"
            + ("<li><b>HRV estimate.</b> HRV is the variation in time between heartbeats. The Garmin feed has no beat-to-beat intervals, so this is a relative "
               "index (50 = your typical night, about 10 points per standard deviation) built from overnight stress (0.6), how steady your sleeping heart rate is (0.2) "
               "and how low it sits (0.2). Garmin derives stress from heartbeat timing, which is why it is the main input. "
               "Use it for your own trend, not to compare with milliseconds from another app.</li>"
               if f.attrs.get("hrv_src") == "estimate" else
               "<li><b>HRV</b> here is Garmin's overnight average, so it is a different measurement from a morning spot reading in another app.</li>")
            +
            "<li><b>Taking your HRV.</b> Take it first thing after waking, in the Visible app, before you have moved around much or taken medicine, with a warm, dry "
            "finger fully covering the camera. A cold or damp finger gives noisy readings, and measuring at a different time each day makes the numbers less comparable.</li>"
            + ("<li><b>Cycle tracking.</b> Period days come from everything recorded: your daily check-in and symptoms.csv, Garmin's cycle tracking (pulled when you log in and saved raw in "
            "<code>garmin_cache/menstrual.json</code>) and Visible's Period tracker. A period is carried forward from its first logged day for your usual length, or through today while you keep "
            "answering yes, until you answer no. Cycle length is the median of your last 6 gaps between logged starts (gaps over 60 days are ignored as missed logs); the next period is shown as a range "
            "because irregular cycles can't be pinned to a day. Ovulation is placed about 14 days before the next period starts (using the cycle's real length once it is over), or at the last "
            "stretchy or egg-white discharge day if you log it. Phases: menstrual = the period; follicular = until 2 days before ovulation; ovulation window = ovulation &plusmn;1 day; luteal = after. "
            "These are calendar guesses, not measured hormones. The flare heads-up only fires when your own history shows a phase with at least 1.5 times your usual flare rate "
            "over 5 or more days in 2 or more cycles; otherwise it shows general research. Garmin's cycle data layout is not documented, so it is read by field name; "
            "if something is missing, the saved menstrual.json shows what Garmin sent. Periods are also saved to period_cycles.csv. Set TRACK_PERIOD = False to turn all this off.</li>" if TRACK_PERIOD else "") +
            research_used_li() +
            "<li><b>Garmin activity.</b> The dashboard uses Garmin heart-rate samples (for pace points), daily steps (timeline and the low-step comparison), sleep, stress, HRV and resting heart rate. "
            "Intensity minutes are saved in the cache but not used, and workouts and Body Battery are not used.</li>"
            "<li><b>Heart rate and posture:</b> a watch can't tell posture, so sitting up or standing counts as activity if it raises your heart rate.</li>"
            "<li><b>symptoms.csv</b> (next to the script): one line a day with <code>date, symptoms (0-10), pem (0 or 1), stand_hr_rise (bpm), "
            "nap (1 or 0), bed and wake (like 10:30 PM or 6:15 AM), sleep_h (hours actually asleep)" + (", mood (1-5), period (1 on flow days), discharge, period_symptoms" if TRACK_PERIOD else "") + "</code>. Leave any column empty when you have "
            "nothing to enter. <b>Sleep corrections:</b> Garmin's sleep times are sometimes wrong. If you enter bed and wake (or just sleep_h) on the row for "
            "the day you woke up, those replace Garmin's for that night everywhere: sleep hours, the sleep chart, and where your pace-point day starts. "
            "The app also offers to fix your most recent night when it starts. Corrected nights show no sleep stages or score.</li>"
            "<li><b>Saved Visible data.</b> Every Visible file you import is merged into <code>garmin_cache/visible_history.csv</code> (a newer export "
            "wins for any date it covers), so you can skip the file picker later and still see all of it. That file includes your Visible notes, "
            "so keep it private.</li></ul>")


# ----------------------------------------------------------------- flare-prediction backtest
def _fit_logit(X, y, l2=1.0, iters=40):
    Xb = np.column_stack([np.ones(len(X)), X])
    w = np.zeros(Xb.shape[1])
    reg = l2 * np.eye(Xb.shape[1]); reg[0, 0] = 0
    for _ in range(iters):
        p = 1 / (1 + np.exp(-np.clip(Xb @ w, -30, 30)))
        W = p * (1 - p) + 1e-6
        step = np.linalg.solve(Xb.T @ (Xb * W[:, None]) + reg + 1e-9 * np.eye(len(w)), Xb.T @ (y - p) - reg @ w)
        w = w + step
        if np.abs(step).max() < 1e-6:
            break
    return w


def _predict_logit(w, X):
    return 1 / (1 + np.exp(-np.clip(np.column_stack([np.ones(len(X)), X]) @ w, -30, 30)))


def _auc(y, p):
    y, p = np.asarray(y), np.asarray(p)
    pos, neg = (y == 1).sum(), (y == 0).sum()
    if pos == 0 or neg == 0:
        return np.nan
    r = pd.Series(p).rank().values
    return float((r[y == 1].sum() - pos * (pos + 1) / 2) / (pos * neg))


def backtest_flares(f, horizon=None):
    """Walk-forward test of a small step + heart-rate model, in the spirit of the RA wearable preprint: from a day you were NOT in a flare, will one start within the
    next `horizon` days? Features use only data up to that day (7-day mean steps and resting-HR z-scores, plus HRV z when you have it). Labels are what you reported
    (the daily flare question) or Visible's stability score (2 or lower = bad day). For every test day the model is refit on days that ended before the
    prediction window began, so nothing from the future leaks in. Returns a dict of counts and, when there is enough data, accuracy figures."""
    H = horizon or BACKTEST_HORIZON
    lab = (f["flare_manual"].where(f["flare_manual"].notna())).combine_first((f["vis_stab"] <= 2).astype(float).where(f["vis_stab"].notna()))
    res = {"H": H, "labeled": int(lab.notna().sum()), "flare_days": int((lab == 1).sum()), "steps_days": int(f["steps"].notna().sum()) if "steps" in f else 0}
    feats = {}
    if "steps_z" in f and f["steps_z"].notna().sum() >= 14:
        feats["steps (7-day average vs your usual)"] = f["steps_z"].rolling(7, min_periods=4).mean()
    feats["resting heart rate (7-day average vs your usual)"] = f["rhr_z"].rolling(7, min_periods=4).mean()
    if f["hrv_z"].notna().sum() >= 20:
        feats["HRV (7-day average vs your usual)"] = f["hrv_z"].rolling(7, min_periods=4).mean()
    res["features"] = list(feats)
    X = pd.DataFrame(feats)
    fut = pd.concat([lab.shift(-k) for k in range(1, H + 1)], axis=1)
    known = fut.notna().sum(axis=1)
    y = pd.Series(np.nan, index=f.index)
    y[(fut == 1).any(axis=1)] = 1.0
    y[(known >= max(3, H // 2)) & ~(fut == 1).any(axis=1)] = 0.0
    last_ok = f.index[-1] - pd.Timedelta(days=H)
    y[y.index > last_ok] = np.where(y[y.index > last_ok] == 1, 1.0, np.nan)      # recent days whose window is incomplete count only if a flare already happened
    eligible = X.notna().all(axis=1) & y.notna() & (lab != 1)                      # start from a non-flare day
    onset = (lab == 1) & (lab.shift(1) != 1)
    res["eligible"], res["eligible_flares"] = int(eligible.sum()), int(onset.sum())
    res["flare_windows"] = int((y[eligible] == 1).sum())
    res["ready"] = res["labeled"] >= BACKTEST_MIN_LABELED and res["eligible_flares"] >= BACKTEST_MIN_FLARES and len(feats) >= 2
    if not res["ready"]:
        return res
    idx = list(f.index[eligible])
    Xs, ys = X[eligible], y[eligible]
    preds, truth, warn_thr = [], [], []
    for i, t in enumerate(idx):
        tr = [d for d in idx if d <= t - pd.Timedelta(days=H)]
        if len(tr) < 30 or int((ys[tr] == 1).sum()) < 4 or int((ys[tr] == 0).sum()) < 4:
            continue
        mu, sd = Xs.loc[tr].mean(), Xs.loc[tr].std().replace(0, 1)
        w = _fit_logit(((Xs.loc[tr] - mu) / sd).values, ys[tr].values)
        ptr = _predict_logit(w, ((Xs.loc[tr] - mu) / sd).values)
        best_j, thr = -1, 0.5
        for c in np.unique(np.round(ptr, 3)):                       # threshold that best separates the training days
            tp = ((ptr >= c) & (ys[tr].values == 1)).sum(); fn = ((ptr < c) & (ys[tr].values == 1)).sum()
            tn = ((ptr < c) & (ys[tr].values == 0)).sum(); fp = ((ptr >= c) & (ys[tr].values == 0)).sum()
            j = tp / max(tp + fn, 1) + tn / max(tn + fp, 1) - 1
            if j > best_j:
                best_j, thr = j, c
        pt = float(_predict_logit(w, ((Xs.loc[[t]] - mu) / sd).values)[0])
        preds.append(pt); truth.append(float(ys[t])); warn_thr.append(thr)
    if len(preds) < 20 or sum(truth) < 5 or len(preds) - sum(truth) < 5:
        res["ready"] = False
        res["note"] = "Not enough test days yet after holding back the training days."
        return res
    p, t_, th = np.array(preds), np.array(truth), np.array(warn_thr)
    warn = p >= th
    tp, fn = int((warn & (t_ == 1)).sum()), int((~warn & (t_ == 1)).sum())
    tn, fp = int((~warn & (t_ == 0)).sum()), int((warn & (t_ == 0)).sum())
    res.update(n_test=len(p), pos=int(t_.sum()), auc=_auc(t_, p), sens=tp / max(tp + fn, 1), spec=tn / max(tn + fp, 1), ppv=tp / max(tp + fp, 1),
               warnings=int(warn.sum()), base_rate=float(t_.mean()), tp=tp, fn=fn, tn=tn, fp=fp)
    rng_ = np.random.default_rng(0)
    aucs = []
    for _ in range(300):
        b_ = rng_.integers(0, len(p), len(p))
        a_ = _auc(t_[b_], p[b_])
        if not np.isnan(a_):
            aucs.append(a_)
    res["auc_lo"], res["auc_hi"] = (float(np.percentile(aucs, 5)), float(np.percentile(aucs, 95))) if aucs else (np.nan, np.nan)
    # today's reading, from a model fit on everything that has a known outcome
    try:
        tr = idx
        mu, sd = Xs.loc[tr].mean(), Xs.loc[tr].std().replace(0, 1)
        w = _fit_logit(((Xs.loc[tr] - mu) / sd).values, ys[tr].values)
        xl = X.iloc[[-1]]
        if xl.notna().all(axis=1).iloc[0]:
            res["today"] = float(_predict_logit(w, ((xl - mu) / sd).values)[0])
    except Exception:
        pass
    return res


def build_backtest_html(f):
    r = backtest_flares(f)
    H = r["H"]
    intro = (f"<h2>Can your data predict a flare?</h2><details class='lit'><summary>How this test works</summary><p class='sub'>Modeled on the rheumatoid arthritis wearable preprint, which used steps and heart rate to predict flares ahead of time. "
             f"Here the same idea is tested honestly on you: for each past day, a small model sees only your steps, resting heart rate and HRV up to that day (as 7-day averages against your usual) and "
             f"guesses whether a flare starts in the next {H} days. It is refit as time goes on using only days that were already over, then scored against what really happened. "
             "That is called a walk-forward test, and it is why the numbers can be trusted more than the ones a model reports about the data it learned from.</p></details>")
    def row(k, v): return f"<tr><td>{k}</td><td>{v}</td></tr>"
    if not r["ready"]:
        need = []
        if r["labeled"] < BACKTEST_MIN_LABELED:
            need.append(f"{BACKTEST_MIN_LABELED - r['labeled']} more labeled days (days with a flare answer from the daily check-in, or a Visible stability score)")
        if r["eligible_flares"] < BACKTEST_MIN_FLARES:
            need.append(f"{BACKTEST_MIN_FLARES - r['eligible_flares']} more separate flares")
        if r["steps_days"] < 14:
            need.append(f"daily steps (the next login with Garmin fills these in for the last {DAYS} days)")
        if len(r["features"]) < 2:
            need.append("at least two signals with enough history")
        tbl = ("<table class='tbl'>" + row("Days with a known label (flare answer or Visible stability)", f"{r['labeled']} of {BACKTEST_MIN_LABELED} needed")
               + row("Of those, flare or bad days", r["flare_days"])
               + row("Separate flares that began after a non-flare day", f"{r['eligible_flares']} of {BACKTEST_MIN_FLARES} needed")
               + row("Days of Garmin steps", r["steps_days"])
               + row("Signals available", ", ".join(r["features"]) or "none yet") + "</table>")
        return (intro + "<div class='panel'><div style='font-size:15px;margin-bottom:8px'><b>Not enough of your own history to test yet.</b> "
                "A backtest on a handful of flares would just be noise, so it waits." + (" Still needed: " + "; ".join(need) + "." if need else "") + "</div>" + tbl
                + "<div class='muted' style='margin-top:8px'>The fastest way to get there is answering the daily flare question every day and importing your Visible export regularly. "
                  + (r.get("note", "") or "") + "</div></div>")
    auc = r["auc"]
    lo, hi = r["auc_lo"], r["auc_hi"]
    good = lo > 0.55
    verdict = ("better than chance" if good else "a hint, but not reliable yet" if auc >= 0.62 else "not better than chance yet")
    col = BETTER if good else WATCH if auc >= 0.62 else MUTED
    tbl = ("<table class='tbl'>" + row("Test days (each scored out-of-sample)", r["n_test"])
           + row(f"Test days with a flare starting within {H} days", f"{r['pos']} of {r['n_test']} ({100 * r['base_rate']:.0f}%)")
           + row("Ranking score (AUC): 0.5 = coin flip, 1.0 = perfect", f"{auc:.2f} (plausible range {lo:.2f} to {hi:.2f} given how few days there are)")
           + row("Flares it warned about (sensitivity)", f"{r['tp']} of {r['tp'] + r['fn']} ({100 * r['sens']:.0f}%)")
           + row("Calm stretches it left alone (specificity)", f"{r['tn']} of {r['tn'] + r['fp']} ({100 * r['spec']:.0f}%)")
           + row("When it warned, a flare followed (precision)", f"{100 * r['ppv']:.0f}% of {r['warnings']} warnings (a no-skill guess would be {100 * r['base_rate']:.0f}%)")
           + row("Signals used", ", ".join(r["features"])) + "</table>")
    today = ""
    if "today" in r and good:
        today = (f"<div style='margin-top:10px;padding:10px 12px;border-left:4px solid {col};background:#1a2029;border-radius:4px'>Today's reading: the model puts the chance of a flare "
                 f"starting within {H} days at <b>{100 * r['today']:.0f}%</b> (your usual is {100 * r['base_rate']:.0f}%).</div>")
    return (intro + f"<div class='panel'><div style='font-size:16px;margin-bottom:8px;color:{col}'><b>On your own data so far: {verdict}</b></div>{tbl}{today}"
            "<div class='muted' style='margin-top:8px'>For comparison, the RA preprint reported 96 to 97% sensitivity and specificity, but on the same data it was built on, so expect real-world numbers to be lower. "
            "Your flare labels come from your own answers and Visible's stability score, which is itself partly based on HRV and resting heart rate, so the HRV signal can look better than it is. "
            "A flare you were already in is excluded: this only counts new flares starting from a day you were not in one. Small numbers swing a lot, so watch whether the result holds as more days come in.</div></div>")


# ----------------------------------------------------------------- mascot
PERIOD_RED = "#D9344F"        # period days: a red teardrop in the calendar, a plain red circle in the timeline strip
PET_BODY = "#8793A8"          # the mascot's main color (change this to recolor him)
PET_N = 32                    # the sprite is drawn on a 32 x 32 grid


def _hex(c):
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def _dk(c, f):
    return tuple(int(v * f) for v in c)


def _lt(c, f):
    return tuple(min(255, int(v + (255 - v) * f)) for v in c)


def _ellipse(x0, y0, x1, y1):
    yy, xx = np.mgrid[0:PET_N, 0:PET_N]
    cx, cy, rx, ry = (x0 + x1) / 2.0, (y0 + y1) / 2.0, (x1 - x0 + 1) / 2.0, (y1 - y0 + 1) / 2.0
    return ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1.0


class _Sprite:
    def __init__(self):
        self.px = {}
        self.alpha = np.zeros((PET_N, PET_N), dtype=bool)

    def shape(self, mask, col, shade=True):
        col = _hex(col) if isinstance(col, str) else col
        sh, hi = _dk(col, 0.80), _lt(col, 0.28)
        out = lambda x, y: not (0 <= x < PET_N and 0 <= y < PET_N and mask[y, x])
        for y, x in zip(*np.nonzero(mask)):
            c = col
            if shade:
                if out(x + 1, y + 1) or out(x, y + 2) or out(x + 2, y):
                    c = sh
                if out(x - 1, y - 1) and not out(x + 1, y + 1):
                    c = hi
            self.px[(int(x), int(y))] = c
        self.alpha |= mask

    def put(self, x, y, c):
        if 0 <= x < PET_N and 0 <= y < PET_N:
            self.px[(x, y)] = _hex(c) if isinstance(c, str) else c
            self.alpha[y, x] = True

    def finish(self):
        src = dict(self.px)
        for y in range(PET_N):
            for x in range(PET_N):
                if (x, y) in src:
                    continue
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    n = src.get((x + dx, y + dy))
                    if n:
                        self.px[(x, y)] = _dk(n, 0.40)
                        break
        return self.px


def _svg(px, extra="", cls=""):
    """Merges horizontal runs of one color into rectangles."""
    rows = {}
    for (x, y), c in px.items():
        rows.setdefault((y, c), []).append(x)
    parts = []
    for (y, c), xs in sorted(rows.items()):
        xs.sort()
        start = prev = xs[0]
        for x in xs[1:] + [None]:
            if x is not None and x == prev + 1:
                prev = x
                continue
            parts.append(f"<rect x='{start}' y='{y}' width='{prev - start + 1}' height='1' fill='#{c[0]:02x}{c[1]:02x}{c[2]:02x}'/>")
            if x is not None:
                start = prev = x
    return f"<svg class='{cls}' viewBox='0 0 {PET_N} {PET_N}' shape-rendering='crispEdges' xmlns='http://www.w3.org/2000/svg'>{''.join(parts)}{extra}</svg>"


INK, WHITE, CHEEK = "#26303b", "#ffffff", "#f4b08a"


def _pet_px(state, frame=0):
    """One pose of the mascot: a derpy little T-rex-style dinosaur, side view facing right, as {(x, y): color}.
    States: walk (frame 0 or 1), rest, blanket, strain, happy."""
    body = _hex(PET_BODY)
    belly, spike, foot, tooth = _hex("#ddd5c2"), _hex("#f2b134"), _dk(body, 0.88), _hex("#ffffff")
    s = _Sprite()
    lying = state in ("rest", "blanket")
    oy = -2 if state == "happy" else (3 if lying else 0)
    lift = 1 if (state == "walk" and frame == 1) else 0
    # tail, body, neck
    s.shape(_ellipse(0, 19 + oy, 8, 24 + oy), body)
    s.shape(_ellipse(4, 16 + oy, 13, 25 + oy), body)
    s.shape(_ellipse(7, 11 + oy, 22, 27 + oy), body)
    s.shape(_ellipse(14, 7 + oy, 24, 19 + oy), body)
    # back spikes: tall upright points along the spine, tail to neck
    tops = {}
    for (xx, yy) in s.px:
        tops[xx] = min(tops.get(xx, 99), yy)
    for x, h in ((2, 2), (6, 3), (10, 4), (14, 4), (18, 3)):
        if x not in tops:
            continue
        base = min(tops.get(x + d, 99) for d in (-1, 0, 1))
        for dx in (-1, 0, 1):
            col_top = tops.get(x + dx, tops[x])
            peak = base - h + (0 if dx == 0 else max(1, h - 1))
            for y in range(peak, col_top):
                s.put(x + dx, y, spike)
    s.shape(_ellipse(9, 19 + oy, 21, 27 + oy), belly, False)                                          # belly
    if not lying:                                                                                       # thick legs with forward feet
        for lx, ly in ((7 + lift, 0), (15 - lift, 0)):
            s.shape(_ellipse(lx, 22, lx + 7, 29), body)
            s.shape(_ellipse(lx - 1, 28 - lift * (lx < 12), lx + 8, 31 - lift * (lx < 12)), foot)
    s.shape(_ellipse(20, 17 + oy, 24, 20 + oy), body)                                                   # tiny T-rex arm
    s.put(24, 19 + oy, tooth); s.put(24, 20 + oy, tooth)                                                # claws
    s.shape(_ellipse(15, 1 + oy, 31, 14 + oy), body)                                                    # big derpy head
    s.put(30, 6 + oy, _dk(body, 0.5))                                                                   # nostril
    ex, ey = 23, 5 + oy                                                                                  # eye
    if state == "walk":
        for dy in range(3):
            for dx in range(3):
                s.put(ex + dx, ey + dy, WHITE)
        s.put(ex + 2, ey + 1, INK); s.put(ex + 2, ey + 2, INK)                                          # pupil drifting off to the side
    elif state == "strain":                                                                             # eyes squeezed shut: > <
        s.put(ex, ey, INK); s.put(ex + 1, ey + 1, INK); s.put(ex, ey + 2, INK)
        s.put(ex + 3, ey, INK); s.put(ex + 2, ey + 1, INK); s.put(ex + 3, ey + 2, INK)
    elif state == "happy":
        s.put(ex, ey + 2, INK); s.put(ex + 1, ey + 1, INK); s.put(ex + 2, ey + 1, INK); s.put(ex + 3, ey + 2, INK)
    elif state == "blanket":                                                                            # awake and miserable: big teary eyes, worried brows
        for dy in range(4):
            for dx in range(4):
                s.put(ex + dx, ey + dy, WHITE)
        s.put(ex + 2, ey, INK); s.put(ex + 3, ey, INK); s.put(ex + 2, ey + 1, INK); s.put(ex + 3, ey + 1, INK)   # looking up, pleading
        s.put(ex, ey - 3, INK); s.put(ex + 1, ey - 3, INK); s.put(ex + 2, ey - 2, INK); s.put(ex + 3, ey - 2, INK)
        for dy in (4, 5):
            s.put(ex + 1, ey + dy, "#7cc8ff")
    else:                                                                                               # asleep
        for dx in range(4):
            s.put(ex + dx, ey + 2, INK)
    my = 10 + oy
    if state == "strain":                                                                               # gritted teeth
        for x in range(24, 30):
            s.put(x, my, INK); s.put(x, my + 2, INK)
            s.put(x, my + 1, tooth if x % 2 == 0 else INK)
    elif state == "happy":
        for x in range(24, 30):
            s.put(x, my, INK)
        for x in range(26, 29):
            s.put(x, my + 1, "#e0585f"); s.put(x, my + 2, "#e0585f")                                    # tongue out
        s.put(25, my - 1, tooth); s.put(28, my - 1, tooth)
    elif state == "blanket":                                                                            # wobbly frown
        for x in range(25, 29):
            s.put(x, my + 1, INK)
        s.put(24, my + 2, INK); s.put(29, my + 2, INK)
    else:
        for x in range(24, 30):
            s.put(x, my + 1, INK)
        if state == "walk":
            s.put(25, my, tooth); s.put(28, my, tooth)
    if state == "strain":                                                                               # red-faced, and something coming out the back
        for x in range(20, 24):
            s.put(x, 9 + oy, "#e0585f"); s.put(x, 8 + oy, "#e0585f")
        brown, brown2 = _hex("#7a4a2a"), _hex("#9a643a")
        for x, y, c in ((1, 25, brown), (2, 25, brown), (1, 26, brown), (2, 26, brown2), (3, 26, brown), (0, 27, brown), (1, 27, brown2), (2, 27, brown), (3, 27, brown2), (4, 27, brown)):
            s.put(x, y, c)
    elif state != "blanket":
        s.put(21, 9 + oy, CHEEK); s.put(22, 9 + oy, CHEEK)
    if state == "blanket":
        b, b2, b3 = _hex("#6f93d8"), _hex("#93b4ee"), _hex("#4c6fb5")
        for y in range(21, 31):
            for x in range(4, 27):
                s.px[(x, y)] = b2 if ((x + y) // 3) % 2 == 0 else b
                s.alpha[y, x] = True
        for x in range(4, 27):
            s.px[(x, 21)] = _lt(b2, 0.3)
            s.px[(x, 30)] = b3
    return s.finish()


_Z = ["11111", "00010", "00100", "01000", "11111"]
_BANG = ["010", "010", "010", "010", "000", "010"]


def _glyph(bits, x, y, color, cls=""):
    rects = "".join(f"<rect x='{x + i}' y='{y + j}' width='1' height='1'/>" for j, row in enumerate(bits) for i, ch in enumerate(row) if ch == "1")
    return f"<g class='{cls}' fill='{color}'>{rects}</g>"


def pet_html(state, caption):
    """state: walk, rest, blanket, strain, happy. Returns the stage (animated with CSS only) plus a caption."""
    if state == "walk":
        inner = (f"<div class='pet-walker'><div class='bob'>"
                 f"<div class='fa'>{_svg(_pet_px('walk', 0))}</div><div class='fb'>{_svg(_pet_px('walk', 1))}</div></div></div>")
    elif state == "blanket":
        sweat = "".join(f"<i class='sw s{i}'></i>" for i in (1, 2))
        meteors = "".join(f"<i class='met mt{i}'></i><i class='imp ip{i}'></i>" for i in (1, 2, 3))
        inner = f"{meteors}<div class='pet-still shiver'>{_svg(_pet_px('blanket'))}{sweat}<i class='tear'></i></div>"
    elif state == "rest":
        zs = "".join(f"<svg class='zz z{i}' viewBox='0 0 5 5' shape-rendering='crispEdges'>{_glyph(_Z, 0, 0, '#b9c4ff')}</svg>" for i in (1, 2, 3))
        inner = f"<div class='pet-still breathe'>{_svg(_pet_px(state))}{zs}</div>"
    elif state == "strain":
        sweat = "".join(f"<i class='sw s{i}'></i>" for i in (1, 2))
        bang = f"<svg class='bang' viewBox='-1 -1 5 8' shape-rendering='crispEdges'><rect x='-1' y='-1' width='5' height='8' fill='#fff' opacity='0'/>{_glyph(_BANG, 0, 0, '#ffd84d')}</svg>"
        inner = f"<div class='pet-still shock'>{_svg(_pet_px('strain'))}{bang}{sweat}</div>"
    else:
        inner = f"<div class='pet-still hopper'>{_svg(_pet_px('happy'))}<i class='sp sa'></i><i class='sp sb'></i></div>"
    return (f"<div class='mascot m-{state}' role='img' aria-label='{_esc(caption)}'><div class='stage'>{inner}<div class='ground'></div></div>"
            f"<div class='mcap'>{_esc(caption)}</div></div>")


def pet_state(f):
    """Picks the mascot's pose and a caption from today's data. Rest comes first, then strain, then a good day, otherwise he walks."""
    last = f.index[-1]
    fl = f["flare_status"].iloc[-1] if "flare_status" in f else "unknown"
    if fl == "unknown" and "flare_limited" in f and bool(f["flare_limited"].iloc[-1]):
        fl = "watch"
    ceil = f["pace_ceiling"].iloc[-1] if "pace_ceiling" in f else np.nan
    sp = f["spoons"].iloc[-1] if "spoons" in f else np.nan
    over = (not pd.isna(sp)) and (not pd.isna(ceil)) and ceil > 0 and sp > ceil
    sl = f["sleep_h"].dropna()
    short = len(sl) > 0 and sl.index[-1] >= last - pd.Timedelta(days=1) and sl.iloc[-1] < 6
    strain = f["strain"].dropna()
    st = float(strain.iloc[-1]) if len(strain) and strain.index[-1] >= last - pd.Timedelta(days=1) else np.nan
    stab = f["stability"].dropna()
    sb = float(stab.iloc[-1]) if len(stab) and stab.index[-1] >= last - pd.Timedelta(days=1) else np.nan
    _ez = f["flare_easing"].iloc[-2:] if "flare_easing" in f else None
    easing2 = _ez is not None and len(_ez) == 2 and bool(_ez.all())       # two days running with no flare signs at all
    calm_n = 0
    if "flare_easing" in f:
        for _v in f["flare_easing"].iloc[::-1]:                              # how many days in a row, counting back from today
            if bool(_v):
                calm_n += 1
            else:
                break
    if fl in ("active", "watch") and "flare_easing" in f and bool(f["flare_easing"].iloc[-1]) and not easing2:
        return "rest", "Looking better: take it easy, you are recovering"
    if fl == "active" and not easing2:
        return "blanket", "Flare signals: time to rest"
    if over:                                                   # only outside an active flare: in a flare the blanket and meteors take over
        return "rest", "Over today's pace ceiling: rest"
    if short:
        return "rest", "Short night: take it easy"
    if easing2 and fl in ("active", "watch"):
        _w = {2: "Two", 3: "Three", 4: "Four", 5: "Five", 6: "Six", 7: "Seven"}.get(calm_n, str(calm_n))
        return "walk", f"{_w} calm days: out for a gentle stroll"
    if fl == "watch" or (not pd.isna(st) and st >= 1.5):
        return "strain", "Feeling the strain"
    if (not pd.isna(sb) and sb >= 4) and (pd.isna(st) or st < 0.3):
        return "happy", "Good day so far"
    return "walk", "Steady: out for a stroll"


CARD_CSS = """
.card[data-lv]{--tint:color-mix(in srgb,var(--lc,#888) 15%,transparent)}
html.nolv .card[data-lv]{--tint:transparent}
.card{background-image:linear-gradient(var(--tint,transparent),var(--tint,transparent))}
.lvt{animation:lvtblink 3.2s ease-in-out infinite}@keyframes lvtblink{50%{opacity:.55}}@media (prefers-reduced-motion:reduce){.lvt{animation:none}}html.noanim .lvt,html.noanim .pdial .pd-edge{animation:none}.cy-now{animation:cynow 3.2s ease-in-out infinite}@keyframes cynow{50%{stroke-opacity:.35}}html.noanim .cy-now{animation:none}@media (prefers-reduced-motion:reduce){.cy-now{animation:none}}
.cywheel .cy-k{fill:#8d96a3;font-family:Consolas,monospace}.cywheel .cy-n{fill:#eef3f8;font-family:Trebuchet MS,Segoe UI,sans-serif}
html:not(.noshadow) .cywheel .cy-n{paint-order:stroke;stroke:#0b0f15;stroke-width:4px}
.panel.cyc{background:linear-gradient(180deg,#171f2a,#121820);border:2px solid #2a3442;border-radius:6px;box-shadow:inset 0 0 0 2px #0c1118,0 3px 0 #0b0f15}
.cycq{margin-top:12px;grid-template-columns:repeat(auto-fit,minmax(210px,1fr))!important}.cycq .card{min-height:0!important}.cards.cycq>.card:last-child:nth-child(odd){grid-column:auto}
.phb2{display:flex;gap:3px;margin:8px 0 2px}.phb2 i{flex:1;height:8px;border-radius:2px;max-width:22px}
.card.pc .lvt{margin-left:8px;padding:1px 7px;border-radius:3px;font-size:10px;font-weight:800;letter-spacing:.8px}
.card{background:linear-gradient(var(--tint,transparent),var(--tint,transparent)),linear-gradient(180deg,#1c2433,#141a25);border:2px solid #2b3648;border-radius:6px;box-shadow:inset 0 0 0 2px #0c1118,inset 0 4px 0 rgba(255,255,255,.04),0 3px 0 #090d13}
.card::after,.hero::after{content:"";position:absolute;inset:4px;pointer-events:none;background:
 radial-gradient(circle at 3px 3px,#46556d 1.6px,transparent 2.4px) 0 0/100% 100% no-repeat,
 radial-gradient(circle at calc(100% - 3px) 3px,#46556d 1.6px,transparent 2.4px) 0 0/100% 100% no-repeat,
 radial-gradient(circle at 3px calc(100% - 3px),#46556d 1.6px,transparent 2.4px) 0 0/100% 100% no-repeat,
 radial-gradient(circle at calc(100% - 3px) calc(100% - 3px),#46556d 1.6px,transparent 2.4px) 0 0/100% 100% no-repeat}
.ct{font-family:Consolas,'Cascadia Mono','Courier New',monospace;font-size:12.5px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#cdd5e1}
.cv{font-family:'Trebuchet MS',Impact,sans-serif;font-weight:800;font-size:30px;}
html.noshadow .card,html.noshadow .hero{box-shadow:inset 0 0 0 2px #0c1118}
html.uniformbar .card{border-left-width:4px!important}
html:not(.noshadow) .cv{text-shadow:-1px -1px 0 #0b0f15,1px -1px 0 #0b0f15,-1px 1px 0 #0b0f15,1px 1px 0 #0b0f15,0 3px 0 #0b0f15}
.cards>.card:not(.pace2){min-height:150px}
.tgh h3{background:#232c3d;border:2px solid #323f54;border-right:0;padding:4px 22px 4px 12px;color:#d7dde8;letter-spacing:.16em;font-family:Consolas,'Cascadia Mono',monospace;clip-path:polygon(0 0,calc(100% - 12px) 0,100% 50%,calc(100% - 12px) 100%,0 100%)}
.tgh i{height:4px;background:repeating-linear-gradient(90deg,#2b3648 0 8px,transparent 8px 12px)}
.tgh+p.sub{margin-top:0}.alsohd{font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);margin:8px 0 4px}.alsobox{max-height:96px;overflow-y:auto;border-top:1px solid var(--line);padding-top:4px;scrollbar-width:thin}.alog{display:grid;grid-template-columns:56px 1fr;gap:8px;font-size:12.5px;color:#b9c3d1;padding:2px 0}.alog span:first-child{color:var(--muted)}.info .panel,.info .card,.info .tbl{font-size:13.5px;color:#b9c3d1}.info .panel b,.info .card b,.info .tbl b{color:var(--text)}.info .tbl th{font-size:12px}.cstrip{display:grid;grid-template-columns:repeat(21,1fr);gap:4px;margin:12px 0 4px;max-width:760px}.cd{display:block;aspect-ratio:1;border-radius:4px;background:#232b38;min-width:12px}.cd.cf{background:#D55E00}.cd.cc{box-shadow:inset 0 0 0 2px #fff}.rkey .cd{width:14px;height:14px;aspect-ratio:auto;min-width:0;display:inline-block}.crow{display:flex;align-items:center;gap:18px;padding:10px 0;border-top:1px solid var(--line)}.crow:first-of-type{margin-top:8px}.crow b{width:110px;font-size:14px;color:var(--text)}.pcards{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:12px}.pcard{background:var(--panel,#1a2029);border:1px solid var(--line);border-radius:10px;padding:14px 18px 16px}.pch{display:flex;align-items:center;gap:8px;flex-wrap:wrap}.pch b{font-size:14px;color:var(--text)}.pbig{font-size:30px;font-weight:700;color:var(--text);line-height:1.1;margin-top:10px}.pbig span{font-size:12.5px;font-weight:400;color:var(--muted);margin-left:6px}.pbar{position:relative;height:8px;background:#232b38;border-radius:4px;margin:10px 0 6px}.pbar>i:first-child{display:block;height:100%;border-radius:4px}.pbar .pmk{position:absolute;top:-4px;bottom:-4px;width:2px;background:#fff;opacity:.85}.psub{font-size:12px;color:var(--muted)}.pstats{display:grid;grid-template-columns:1fr 1fr;gap:8px 16px;margin-top:12px;padding-top:12px;border-top:1px solid var(--line)}.pstats div{display:flex;justify-content:space-between;font-size:13px;color:var(--muted)}.pstats b{color:var(--text);font-weight:600}.hpanel{padding:8px 20px 16px}.hrow{display:grid;grid-template-columns:190px 1fr 280px;gap:18px;align-items:center;padding:10px 0;border-top:1px solid var(--line)}.hrow:first-of-type{border-top:0}.hwhen b{display:block;font-size:14px;color:var(--text)}.hwhen span,.hres span{display:block;font-size:12px;color:var(--muted);margin-top:2px}.hres b{font-size:14px;color:var(--text)}.hbar{height:14px;background:#1f2733;border-radius:4px;overflow:hidden}.hbar i{display:block;height:100%;background:#CC79A7;border-radius:4px}.hrow.skip .hbar i{background:repeating-linear-gradient(45deg,#6b7585 0 4px,transparent 4px 8px)}.hrow.skip .hres b,.hrow.skip .hwhen b{color:var(--muted)}.hrow.now .hbar i{background:repeating-linear-gradient(45deg,#CC79A7 0 4px,#a35f86 4px 8px)}@media(max-width:820px){.hrow{grid-template-columns:1fr;gap:6px}}.rtiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;margin:0 0 14px}.rtile{background:var(--panel,#1a2029);border:1px solid var(--line);border-radius:10px;padding:14px 18px}.rbig{font-size:26px;font-weight:700;color:var(--text);line-height:1.1}.rlab{font-size:13px;color:#b9c3d1;margin-top:6px}.rsm{font-size:12px;color:var(--muted);margin-top:2px}.rpanel{padding:8px 20px 16px}.rkey{display:flex;gap:18px;flex-wrap:wrap;font-size:12px;color:var(--muted);padding:8px 0 6px}.rkey span{display:flex;align-items:center;gap:6px}.rbar i,.rkey i{display:inline-block;width:16px;height:14px;border-radius:3px;margin-right:2px}.rkey i{margin:0}.rf{background:#D55E00}.rr{background:#009E73}.ro{background:repeating-linear-gradient(45deg,#8d96a3 0 3px,transparent 3px 6px);outline:1px dashed #8d96a3;outline-offset:-1px}.rrow{display:grid;grid-template-columns:150px 1fr 230px;gap:18px;align-items:center;padding:12px 0;border-top:1px solid var(--line)}.rwhen b{display:block;color:var(--text);font-size:14px}.rwhen span,.rres span{display:block;font-size:12px;color:var(--muted);margin-top:2px}.rbar{display:flex;gap:2px;flex-wrap:wrap}.rchips{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}.rch{font-size:11.5px;color:#b9c3d1;border:1px solid var(--line);border-radius:999px;padding:1px 9px}.rch.dim{color:var(--muted)}.rch.pd{color:#e6b450;border-color:#6b5a2a}.rres b{font-size:14px}@media(max-width:820px){.rrow{grid-template-columns:1fr;gap:8px}}.info a,.info a:visited{color:#9fb4cc;text-decoration:underline;text-decoration-color:#4a5a70;text-underline-offset:2px}.info a:hover{color:#fff}.info .tbl td:first-child{color:#fff;font-weight:500}.info .msg{font-size:13.5px;color:#d0d8e4;margin-bottom:12px}.info .ct b{font-size:12.5px!important;letter-spacing:.1em;text-transform:uppercase}.tab .tgh{margin-top:22px}.tab .tg .tgh,.tab .tgh:first-child{margin-top:0}
.pttl{letter-spacing:.14em}.ptot{font-family:'Trebuchet MS',Impact,sans-serif;font-weight:800}
.hero{position:relative;background:linear-gradient(180deg,#1c2433,#141a25);border:2px solid #2b3648;border-left:5px solid var(--hc);border-radius:6px;box-shadow:inset 0 0 0 2px #0c1118,inset 0 4px 0 rgba(255,255,255,.04),0 3px 0 #090d13}
"""


MASCOT_CSS = """
.mascot{display:flex;flex-direction:column;align-items:center;flex:none;width:250px}
.stage{position:relative;width:250px;height:132px;overflow:hidden;border-radius:10px;background:linear-gradient(#10151d,#171e29);border:1px solid var(--line)}
.ground{position:absolute;left:0;right:0;bottom:0;height:14px;background:repeating-linear-gradient(90deg,#26323f 0 8px,#202a36 8px 16px);border-top:2px solid #35455a}
.stage svg{display:block;width:100px;height:100px}
.pet-walker{position:absolute;left:8px;bottom:10px;width:100px;height:100px;animation:stroll 11s linear infinite}
.pet-walker .bob{position:relative;width:100px;height:100px;animation:bob .8s steps(1) infinite}
.pet-walker .fa,.pet-walker .fb{position:absolute;inset:0}
.pet-walker .fa{animation:fa .8s steps(1) infinite}.pet-walker .fb{animation:fb .8s steps(1) infinite}
.pet-still{position:absolute;left:75px;bottom:10px;width:100px;height:100px}
@keyframes fa{0%{opacity:1}50%{opacity:0}}@keyframes fb{0%{opacity:0}50%{opacity:1}}
@keyframes bob{0%{transform:translateY(0)}50%{transform:translateY(-3px)}}
@keyframes stroll{0%{transform:translateX(0) scaleX(1)}46%{transform:translateX(134px) scaleX(1)}50%{transform:translateX(134px) scaleX(-1)}96%{transform:translateX(0) scaleX(-1)}100%{transform:translateX(0) scaleX(1)}}
.met{position:absolute;width:8px;height:8px;background:#ffd84d;opacity:0;animation:meteor 8s linear infinite;
 box-shadow:3px -5px 0 -1px #f0a030,6px -10px 0 -1.5px #d1612c,9px -15px 0 -2px #7a2a1c}
.mt1{left:70px;top:-14px;--dx:-36px;animation-delay:.6s}.mt2{left:104px;top:-14px;--dx:-46px;animation-delay:3.2s}.mt3{left:46px;top:-14px;--dx:-24px;animation-delay:5.8s}
@keyframes meteor{0%{opacity:0;transform:translate(0,0)}2%{opacity:1}13%{opacity:1;transform:translate(var(--dx),122px)}14%,100%{opacity:0;transform:translate(var(--dx),122px)}}
.imp{position:absolute;bottom:13px;width:28px;height:12px;border-radius:50%;background:radial-gradient(#ffd84d 0,#e08a3c 38%,rgba(224,138,60,0) 72%);opacity:0;animation:impact 8s ease-out infinite}
.ip1{left:24px;animation-delay:.6s}.ip2{left:48px;animation-delay:3.2s}.ip3{left:14px;animation-delay:5.8s}
@keyframes impact{0%,12%{opacity:0;transform:scale(.4)}16%{opacity:.95;transform:scale(1)}34%{opacity:0;transform:scale(2)}100%{opacity:0}}
.shiver{animation:shiver 1.8s ease-in-out infinite}
@keyframes shiver{0%,100%{transform:translateX(-1px)}50%{transform:translateX(1px)}}
.tear{position:absolute;left:61px;top:36px;width:6px;height:9px;background:#7cc8ff;border-radius:50% 50% 50% 50%/60% 60% 40% 40%;animation:tear 1.1s ease-in infinite;opacity:0}
@keyframes tear{0%{transform:translateY(0);opacity:0}20%{opacity:1}100%{transform:translateY(34px);opacity:0}}
.breathe{animation:breathe 3.2s ease-in-out infinite;transform-origin:50% 100%}
@keyframes breathe{0%,100%{transform:scaleY(1)}50%{transform:scaleY(1.035)}}
.zz{position:absolute;width:20px!important;height:20px!important;right:-4px;top:6px;opacity:0;animation:zfloat 3.6s ease-in infinite}
.z2{animation-delay:1.2s;right:6px}.z3{animation-delay:2.4s;right:-14px}
@keyframes zfloat{0%{transform:translate(0,14px) scale(.6);opacity:0}15%{opacity:1}100%{transform:translate(12px,-36px) scale(1.3);opacity:0}}
.shock{animation:shock 4s ease-in-out infinite}
@keyframes shock{0%,40%,100%{transform:translate(0,0)}6%{transform:translateY(-16px)}14%{transform:translateY(0)}50%{transform:translateX(-2px)}62%{transform:translateX(2px)}74%{transform:translateX(-2px)}86%{transform:translateX(0)}}
.bang{position:absolute;width:22px!important;height:34px!important;right:-6px;top:-2px;animation:bangpop 4s infinite;transform-origin:50% 100%}
@keyframes bangpop{0%{opacity:0;transform:scale(.2)}6%{opacity:1;transform:scale(1.3)}14%,70%{opacity:1;transform:scale(1)}80%,100%{opacity:0;transform:scale(.6)}}
.sw{position:absolute;top:18px;width:8px;height:11px;background:#7cc8ff;border-radius:50% 50% 50% 50%/60% 60% 40% 40%;animation:sweat 1.3s ease-in infinite;opacity:0}
.s1{left:6px}.s2{left:84px;animation-delay:.6s}
@keyframes sweat{0%{transform:translate(0,0);opacity:0}20%{opacity:1}100%{transform:translate(-8px,26px);opacity:0}}
.hopper{animation:hop 1.1s ease-in-out infinite}
@keyframes hop{0%,100%{transform:translateY(0)}40%{transform:translateY(-14px)}}
.sp{position:absolute;width:8px;height:8px;background:#ffe27a;clip-path:polygon(50% 0,62% 38%,100% 50%,62% 62%,50% 100%,38% 62%,0 50%,38% 38%);animation:twinkle 1.1s steps(2) infinite}
.sa{left:4px;top:10px}.sb{right:2px;top:2px;animation-delay:.5s}
@keyframes twinkle{0%{opacity:1;transform:scale(1)}50%{opacity:.2;transform:scale(.6)}}
.mcap{margin-top:8px;font-family:Consolas,'Cascadia Mono','Courier New',monospace;font-size:12.5px;letter-spacing:.04em;color:var(--muted);text-align:center;text-transform:uppercase}
.noanim .mascot *{animation:none!important}
@media(max-width:700px){.mascot,.stage{width:100%}.hero-main{flex-wrap:wrap}}
"""

_TAB_ICONS = {
    "today": ["00011000", "00111100", "01111110", "11111111", "01100110", "01100110", "01100110", "01111110"],
    "cycle": ["00111100", "01110000", "11100000", "11100000", "11100000", "11100000", "01110000", "00111100"],
    "sleep": ["11111110", "00000110", "00001100", "00011000", "00110000", "01100000", "11111110", "00000000"],
    "pace": ["00001110", "00011100", "00111000", "01111110", "00011100", "00111000", "01110000", "11100000"],
    "timeline": ["00000000", "00000010", "00000101", "10001000", "01010000", "00100000", "11111111", "00000000"],
    "patterns": ["11100111", "10000001", "10000001", "11100111", "11100111", "10000001", "10000001", "11100111"],
    "visible": ["01111100", "01000110", "01000111", "01000001", "01011101", "01000001", "01011101", "01111111"],
    "recovery": ["00011000", "00011000", "00011000", "11111111", "11111111", "00011000", "00011000", "00011000"],
    "notes": ["01111110", "11000011", "11011011", "11011011", "11011011", "11011011", "11000011", "01111110"],
    "settings": ["00100100", "01111110", "11000011", "10011001", "10011001", "11000011", "01111110", "00100100"],
    "s-now": ["00011000", "00111100", "01111110", "11111111", "11111111", "01111110", "00111100", "00011000"],
    "s-heart": ["01100110", "11111111", "11111111", "11111111", "01111110", "00111100", "00011000", "00000000"],
    "s-moon": ["00111000", "01100000", "11000000", "11000000", "11000000", "01100010", "00111100", "00000000"],
    "s-cal": ["10100101", "11111111", "10000001", "10110101", "10000001", "10101101", "10000001", "11111111"],
    "s-dial": ["00111100", "01000010", "10000101", "10001001", "10110001", "10110001", "01000010", "00111100"],
    "s-drop": ["00011000", "00011000", "00111100", "01111110", "11111111", "11111111", "01111110", "00111100"],
    "s-list": ["11011111", "11011111", "00000000", "11011111", "11011111", "00000000", "11011111", "11011111"],
    "s-grid": ["11101110", "11101110", "11101110", "00000000", "11101110", "11101110", "11101110", "00000000"],
    "s-pin": ["00111100", "01111110", "01100110", "01100110", "01111110", "00111100", "00011000", "00011000"],
    "s-pulse": ["00000000", "00000100", "00000100", "00001010", "11110010", "00000101", "00000101", "00000000"],
    "s-body": ["00011000", "00111100", "00011000", "01111110", "10011001", "00011000", "00100100", "01000010"],
    "s-moonph": ["00111100", "01111010", "11111001", "11111001", "11111001", "11111001", "01111010", "00111100"],
    "s-loop": ["00111100", "01000010", "10000001", "10000001", "10000101", "10000011", "01000111", "00111110"],
    "s-bolt": ["00001100", "00011000", "00110000", "01111110", "00001100", "00011000", "00110000", "00100000"],
    "s-wind": ["00000000", "01111100", "00000010", "11111110", "00000000", "00111110", "01000000", "00111100"],
    "s-hbeat": ["000000000000", "011100001110", "111110011111", "111111111111", "111111011111", "111110101111", "000001110000", "011111111110", "001111111100", "000111111000", "000011110000", "000000000000"],
    "s-radar": ["00111100", "01000010", "10011001", "10100101", "10100101", "10011001", "01000010", "00111100"],
    "s-bell": ["00011000", "00111100", "00111100", "01111110", "01111110", "11111111", "11111111", "00011000"],
    "s-histo": ["00011000", "00011000", "00111100", "01111110", "11111111", "11111111", "01111110", "00111100"],
    "s-bed": ["00000000", "10000000", "10000000", "10111100", "11111111", "11111111", "10000001", "00000000"],
    "s-star": ["00011000", "00011000", "11111111", "01111110", "00111100", "00111100", "01100110", "01000010"],
    "s-clock": ["00111100", "01000010", "10010001", "10010001", "10011101", "10000001", "01000010", "00111100"],
    "s-warn": ["00011000", "00011000", "00100100", "00100100", "01011010", "01011010", "10000001", "11111111"],
    "s-wave": ["00000000", "00001000", "00001000", "00010100", "11010010", "00100011", "00000000", "00000000"],
    "s-bars": ["00000000", "00000010", "00000010", "00100010", "00101010", "10101010", "10101010", "11111111"],
    "s-flame": ["00001000", "00011000", "00011100", "01011110", "01111110", "11110111", "11100111", "01111110"],
}


def tab_icon(key):
    bits = _TAB_ICONS.get(key)
    if not bits:
        return ""
    rects = "".join(f"<rect x='{i}' y='{j}' width='1' height='1'/>" for j, row in enumerate(bits) for i, ch in enumerate(row) if ch == "1")
    return f"<svg class='ti' viewBox='0 0 {len(bits[0])} {len(bits)}' shape-rendering='crispEdges' fill='currentColor'>{rects}</svg>"


def build_settings_html():
    state = "ON" if TRACK_PERIOD else "OFF"
    anim = ("<div class='panel' style='margin-bottom:12px'><label style='font-size:15px;cursor:pointer'><input type='checkbox' id='anim-toggle' checked style='margin-right:8px'>"
            "Animate the mascot and the slow blinks</label><div class='muted' style='margin-top:4px'>Turn this off for a still picture, still tags and a still pace gauge. "
            "This setting is remembered in this browser only.</div>"
            "<div style='margin-top:12px'><label style='font-size:15px;cursor:pointer'><input type='checkbox' id='stripe-toggle' checked style='margin-right:8px'>Thicker left stripe for higher alert levels</label>"
            "<div class='muted' style='margin-top:4px'>On: CAUTION cards get a 5 px stripe, WARNING 8 px and ALERT 12 px. Off: every card has the same 4 px stripe. Remembered in this browser only.</div></div>"
            "<div style='margin-top:12px'><label style='font-size:15px;cursor:pointer'><input type='checkbox' id='shadow-toggle' checked style='margin-right:8px'>Shadows on cards and big numbers</label>"
            "<div class='muted' style='margin-top:4px'>Turn this off for plain numbers with no dark outline and cards with no drop shadow, which can be easier to read on a hard vision day. The corner rivets stay. Remembered in this browser only.</div></div>"
            "<div style='margin-top:12px'><label style='font-size:15px;cursor:pointer'><input type='checkbox' id='lv-toggle' checked style='margin-right:8px'>Tint on alert cards</label>"
            "<div class='muted' style='margin-top:4px'>Turn this off to keep only the CAUTION / WARNING / ALERT word tag and the thicker border, with no tint behind the card. Remembered in this browser only.</div></div>"
            "<div style='margin-top:12px'><label style='font-size:15px;cursor:pointer'><input type='checkbox' id='blink-toggle' checked style='margin-right:8px'>Slow blink on the pace gauge as a warning</label>"
            "<div class='muted' style='margin-top:4px'>When you are close to your pace-point ceiling (80% or more) or over it, the whole gauge on the Today tab fades slowly in and out. Turn this off to keep it still. Also off when animation is off above. Remembered in this browser only.</div></div>"
            "<div style='margin-top:12px'><label style='font-size:15px'>Graph on the Today cards: <select id='sp-style' style='margin-left:6px'><option value='C'>Dots on your usual range</option><option value='A'>Bars from your usual (up is better, down is worse)</option></select></label>"
            "<div class='muted' style='margin-top:4px'>Remembered in this browser only.</div></div></div>")
    return (f"<h2>Settings</h2>{anim}<p class='sub'>A web page cannot change settings or delete files on your computer, so the controls live in the PotsZilla app window. "
            f"Open the app and click <b>Settings</b> on the first window (or start it with <code>--settings</code>).</p>"
            f"<div class='panel'><div class='msg'>Cycle data is currently <b>{state}</b>.</div>"
            f"<div class='lit'><b>In the app's Settings window</b>"
            f"<b style='display:inline;font-weight:600;color:var(--text)'>Change an earlier day</b>: missed a few days? Open the app, click <b>Settings</b>, then <b>Change an earlier day...</b> "
            f"to fix the flare, sleep times, {'period, mood' if TRACK_PERIOD else 'HRV'}{' or HRV' if TRACK_PERIOD else ''} for any of the last 7 days. Each section shows what Garmin has for that day, with a <b>Use Garmin data</b> button.<br><br>"
            f"<b style='display:inline;font-weight:600;color:var(--text)'>Turn off cycle data</b>: for people who do not have periods or do not want them tracked. When it is on, nothing about periods is requested from Garmin, "
            f"read from saved files, asked in the daily check-in or shown here.<br><br>"
            f"<b style='display:inline;font-weight:600;color:var(--text)'>Delete period data</b>: permanently erases the period, cycle, mood, discharge and cycle-symptom information this app saved on your computer "
            f"(garmin_cache/menstrual.json, period_cycles.csv, the cycle columns in symptoms.csv, period rows in the saved Visible history, and the generated page and CSV). "
            f"It is not sent to the recycle bin and cannot be undone unless you pull the data from its sources again. You must type <i>delete</i> to confirm. "
            f"It does not touch your Garmin account, original Visible export files you downloaded, or any backups or synced copies.</div></div>")


TAB_JS = """
(function(){
  var btns=[].slice.call(document.querySelectorAll('.tabs button')), secs=[].slice.call(document.querySelectorAll('section.tab'));
  function show(k,push){
    if(!secs.some(function(s){return s.id==='tab-'+k;})) k='today';
    secs.forEach(function(s){s.style.display=(s.id==='tab-'+k)?'block':'none';});
    btns.forEach(function(b){b.classList.toggle('on',b.dataset.tab===k);});
    try{if(push&&location.hash!=='#'+k)history.pushState(null,'','#'+k);else if(!push)history.replaceState(null,'','#'+k);}catch(e){}
    setTimeout(function(){
      if(window.Plotly){[].slice.call(document.querySelectorAll('#tab-'+k+' .js-plotly-plot')).forEach(function(g){try{Plotly.Plots.resize(g);}catch(e){}});}
      window.dispatchEvent(new Event('resize'));
    },30);
  }
  btns.forEach(function(b){b.addEventListener('click',function(){show(b.dataset.tab,true);window.scrollTo(0,0);});});
  function setNavH(){var n=document.querySelector('.tabs'); if(n) document.documentElement.style.setProperty('--navh',n.offsetHeight+'px');}
  setNavH(); window.addEventListener('resize',setNavH); window.addEventListener('load',setNavH);
  try{var mn=document.querySelector('.tabs'); if(mn&&window.ResizeObserver) new ResizeObserver(setNavH).observe(mn); if(document.fonts&&document.fonts.ready) document.fonts.ready.then(setNavH);}catch(e){}
  [].slice.call(document.querySelectorAll('.tabs button')).forEach(function(b){b.addEventListener('click',function(){setTimeout(setNavH,0);});});
  [].slice.call(document.querySelectorAll('nav.subtabs')).forEach(function(nav){
    var key='pz_sub_'+nav.dataset.for, bs=[].slice.call(nav.querySelectorAll('button')), host=nav.parentNode;
    var panels=[].slice.call(host.querySelectorAll(':scope > .subpanel'));
    function pick(k,user){
      if(!bs.some(function(b){return b.dataset.sub===k;})) k=bs[0].dataset.sub;
      bs.forEach(function(b){b.classList.toggle('on',b.dataset.sub===k);});
      panels.forEach(function(p){p.hidden=(p.dataset.sub!==k);});
      var shown=panels.filter(function(x){return !x.hidden;})[0], mt=document.querySelector('.tabs');
      if(shown&&mt){var y=shown.getBoundingClientRect().top+window.pageYOffset-mt.offsetHeight-nav.offsetHeight-4; if(window.pageYOffset>y) window.scrollTo(0,Math.max(0,y));}
      setTimeout(function(){
        if(window.Plotly){[].slice.call(host.querySelectorAll('.subpanel:not([hidden]) .js-plotly-plot')).forEach(function(g){try{Plotly.Plots.resize(g);}catch(e){}});}
        window.dispatchEvent(new Event('resize'));
      },30);
    }
    bs.forEach(function(b){b.addEventListener('click',function(){pick(b.dataset.sub,true);});});
    try{localStorage.removeItem(key);}catch(e){}          // older builds remembered the last subtab; a new page always opens on the first one
    pick(bs[0].dataset.sub,false);
  });
  [].slice.call(document.querySelectorAll('.card[data-go]')).forEach(function(c){
    var k=c.dataset.go;
    if(!secs.some(function(s){return s.id==='tab-'+k;})){c.removeAttribute('data-go');c.removeAttribute('tabindex');c.removeAttribute('role');return;}
    function go(){show(k,true);window.scrollTo(0,0);}
    c.addEventListener('click',go);
    c.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();go();}});
  });
  var at=document.getElementById('anim-toggle');
  function setAnim(on){document.documentElement.classList.toggle('noanim',!on);if(at)at.checked=on;}
  try{if(localStorage.getItem('pz_anim')==='off')setAnim(false);}catch(e){}
  if(at)at.addEventListener('change',function(){setAnim(at.checked);try{localStorage.setItem('pz_anim',at.checked?'on':'off');}catch(e){}});
  var ss=document.getElementById('sp-style');
  function setSp(v){document.documentElement.classList.toggle('spA-on',v==='A');if(ss)ss.value=v;}
  try{var sv=localStorage.getItem('pz_sp');if(sv==='A')setSp('A');}catch(e){}
  if(ss)ss.addEventListener('change',function(){setSp(ss.value);try{localStorage.setItem('pz_sp',ss.value);}catch(e){}});
  var st_=document.getElementById('stripe-toggle');
  function setStripe(on){document.documentElement.classList.toggle('uniformbar',!on);if(st_)st_.checked=on;}
  try{if(localStorage.getItem('pz_stripe')==='off')setStripe(false);}catch(e){}
  if(st_)st_.addEventListener('change',function(){setStripe(st_.checked);try{localStorage.setItem('pz_stripe',st_.checked?'on':'off');}catch(e){}});
  var gt=document.getElementById('shadow-toggle');
  function setShadow(on){document.documentElement.classList.toggle('noshadow',!on);if(gt)gt.checked=on;}
  try{if(localStorage.getItem('pz_shadow')==='off')setShadow(false);}catch(e){}
  if(gt)gt.addEventListener('change',function(){setShadow(gt.checked);try{localStorage.setItem('pz_shadow',gt.checked?'on':'off');}catch(e){}});
  var lt=document.getElementById('lv-toggle');
  function setLv(on){document.documentElement.classList.toggle('nolv',!on);if(lt)lt.checked=on;}
  try{if(localStorage.getItem('pz_lv')==='off')setLv(false);}catch(e){}
  if(lt)lt.addEventListener('change',function(){setLv(lt.checked);try{localStorage.setItem('pz_lv',lt.checked?'on':'off');}catch(e){}});
  var bt=document.getElementById('blink-toggle');
  function setBlink(on){document.documentElement.classList.toggle('noblink',!on);if(bt)bt.checked=on;}
  try{if(localStorage.getItem('pz_blink')==='off')setBlink(false);}catch(e){}
  if(bt)bt.addEventListener('change',function(){setBlink(bt.checked);try{localStorage.setItem('pz_blink',bt.checked?'on':'off');}catch(e){}});
  window.addEventListener('popstate',function(){show((location.hash||'#today').slice(1));});
  show('today');                                          // a freshly built page always opens on Today
})();
"""


@contextlib.contextmanager
def today_palette():
    """While the Today tab is being built, BETTER and TYPICAL are the Today colors (teal and light blue). Every other tab keeps the original ones."""
    global BETTER, TYPICAL
    saved = (BETTER, TYPICAL)
    BETTER, TYPICAL = TODAY_BETTER, TODAY_TYPICAL
    try:
        yield
    finally:
        BETTER, TYPICAL = saved


def _sleep_tab_html(f, raw_sleep, history_html):
    """The Sleep tab as subtabs: Last Night, Sleep Score (an add-on section can merge into it), add-on subtabs, Timing, History, Sleep and Flares."""
    last = f"<h2>Last night's sleep</h2><p class='sub'>Stages, score and the last week at a glance.</p>{build_sleep_panel(f, raw_sleep)}"
    score = (f"<h2>Sleep score</h2><p class='sub'>The dashboard's own 0 to 100 estimate, built like Fitbit's from duration, recovery, restfulness and depth. "
             f"Your watch does not give a score.</p>{sleep_score_card_html(f)}")
    plug = _plugin_subsections(f, raw_sleep, "sleep")
    merged = "".join(x["html"] for x in plug if x.get("merge") == "score")          # an add-on section that belongs with the score ("merge": "score")
    parts = [("last", "Last Night", "s-bed", 0, last), ("score", "Sleep Score", "s-star", 0, score + merged)]
    parts += [(x["key"], x["title"], f"s-{x.get('icon', 'star')}", x.get("badge", 0), x["html"] if "<h2" in x["html"][:400] else f"<h2>{_esc(x['title'])}</h2>" + x["html"])
              for x in plug if not x.get("merge")]
    parts += [("timing", "Timing", "s-clock", 0, sleep_timing_html(f)), ("history", "History", "s-bars", 0, history_html),
              ("flares", "Sleep and Flares", "s-flame", 0, sleep_flare_html(f))]
    return build_subtabs("sleep", parts) + _plugin_sections_plain(f, raw_sleep, "sleep")


def _today_tab_html(hero_html, cards, cal_html):
    """The Today tab as subtabs: Overview (hero + pace), Right Now, Body, Cycle and Signals (just Signals when cycle tracking is off), Last 8 Weeks."""
    blocks = [b for b in re.split(r"(?=<div class='tg'>)", cards) if b.startswith("<div class='tg'>")]
    def pick(*names):
        got = [b for b in blocks if any(f"<h3>{n}</h3>" in b for n in names)]
        for b in got:
            blocks.remove(b)
        return "".join(got)
    pace, now, body, cyc = pick("Today's pace"), pick("Right now"), pick("Body"), pick("Cycle and other signals", "Other signals")
    other = "".join(blocks)
    parts = [("overview", "Overview", "s-dial", 0, hero_html + pace), ("now", "Right Now", "s-bell", 0, now), ("body", "Body", "s-hbeat", 0, body),
             ("signals", "Cycle and Signals" if TRACK_PERIOD else "Signals", "s-wind", 0, cyc + other),
             ("weeks", "Last 8 Weeks", "s-cal", 0,
              "<div class='tgh'><h3>Last 8 weeks</h3><i></i></div><p class='sub' style='margin-top:0'>Each flare is one orange strip, and each day is shaded by its stability. Hover a day for details.</p>"
              f"<div class='panel'>{cal_html}</div>")]
    return build_subtabs("today", parts)


def _patterns_tab_html(f, raw_sleep, backtest_html):
    """The Patterns tab as subtabs: Summary, Sleep and Activity, Cycle (if tracked), Early Warning, Triggers, Crashes and Flares."""
    P = build_insights_html(f, parts=True)
    intro = ("<h2>What seems linked to what</h2><p class='sub'>Before-and-after comparisons from your own days: what tends to be different after a short night, a day over your ceiling, a pressure drop"
             + (", or in a cycle phase" if TRACK_PERIOD else "") + ".</p>")
    parts = [("sum", "Summary", "s-list", 0, intro + P["summary"]),
             ("life", "Sleep and Activity", "s-moon", 0, P["life"]),
             ("cyc", "Cycle", "s-loop", 0, P["cycle"]),
             ("early", "Early Warning", "s-warn", 0, P["early"] + backtest_html),
             ("trig", "Triggers", "s-bolt", 0, triggers_html(f) + _plugin_sections(f, raw_sleep, "patterns")),
             ("crash", "Crashes and Flares", "s-wave", 0, crash_flare_html(f))]
    return build_subtabs("patterns", parts)


def build_page(f, fig, loc, raw_sleep, sleep_fig=None, pace_fig=None):
    with today_palette():
        headline, zc, story, cards = build_cards_and_story(f)
        cal_html = build_calendar_html(f)
    place = f"{loc['city']}, {loc['state']}" if loc else ""
    cfg = {"displayModeBar": False, "responsive": True}
    sleep_html = ""
    pace_html = ""
    first_js = {"v": True}

    def inc():
        r = "cdn" if first_js["v"] else False
        first_js["v"] = False
        return r
    if sleep_fig is not None:                      # first chart on the page carries the plotly script
        sleep_html = (f"<h2>Sleep history</h2><p class='sub'>Hours slept each night, split by stage when Garmin has stages. The dot above each bar is "
                      f"the Garmin sleep score when your watch has one (blue is better, orange is worse). Hover for bed and wake times. Orange diamonds mark flare days.</p>"
                      f"<div class='legend' style='margin:-4px 0 10px'><span><i style='background:{TYPICAL}'></i>gray: within your usual range</span><span><i style='background:{LONG_INBAND_COLOR}'></i>dark blue: a long night ({LONG_SLEEP_H:g} h or more)</span>"
                      f"<span><i style='background:{LONG_SLEEP_COLOR}'></i>purple: a long night that is also above your usual range</span></div>"
                      f"<div class='panel'>{sleep_fig.to_html(full_html=False, include_plotlyjs=inc(), config=cfg)}</div>")
    if pace_fig is not None:
        _lvl, head_, det_, col_ = pace_status(f)
        _om = f["min_over"].iloc[-1] if "min_over" in f else np.nan
        _ov_sentence = f" About {_om:.0f} minutes were in the over-exertion zone, which costs {OVEREXERT_MULT:.0f}x." if not pd.isna(_om) and _om >= 10 else ""
        det_ = det_.replace(_ov_sentence, "") if _ov_sentence else det_
        ov_line_ = (f"<div style='font-size:19px;font-weight:700;margin-top:8px;color:{WARN}'>About <span style='font-size:24px'>{_om:.0f} minutes</span> "
                    f"in the over-exertion zone <span style='color:{ALERT}'>(costs {OVEREXERT_MULT:.0f}x)</span></div>") if _ov_sentence else ""
        _pc = {BETTER: PACE3[0], WATCH: PACE3[1], ALERT: PACE3[2]}.get(col_, col_)       # the gauge card's color follows the teal scale
        ov_line_ = ov_line_.replace(WARN, PACE3[1]).replace(ALERT, PACE3[1])
        pace_intro = ("These are the pace points from your Visible export, which replace the app's own heart-rate estimate. " if f.attrs.get("pace_src") == "visible" else
                      "Your activity budget, counted from when you wake: time with your heart rate well above your resting rate, similar in spirit to Visible's pacing. ")
        _today = (f"<h2>Pace points</h2><p class='sub'>{pace_intro}The ceiling is the upper end of your usual non-flare days, lowered during flares.</p>"
                  f"<div class='panel pgp' style='border-left:6px solid {_pc};margin-bottom:12px'>{build_pace_gauge(f)}<div class='pgt'><div style='font-size:22px;font-weight:700;color:var(--text)'>{head_}</div>"
                  f"{ov_line_}<div style='font-size:14px;margin-top:8px'>{det_}</div></div></div>"
                  f"{build_pace_hourly_html(f)}")
        pace_html = build_subtabs("pace", [("today", "Today's Pace", "s-radar", 0, _today),
                                           ("daily", "Daily Points", "s-bars", 0, "<h2>Daily pace points</h2>" + build_pace_daily_html(f)),
                                           ("exert", "Exertion", "s-flame", 0, f"<h2>How much you actually exerted</h2>{build_exertion_html(f)}")])
    fig_html = fig.to_html(full_html=False, include_plotlyjs=inc(), config=cfg)
    try:
        backtest_html = build_backtest_html(f)
    except Exception as ex:
        backtest_html = ""
        log(f"Could not run the flare backtest: {ex}")
    legend = (f"<div class='legend'><span><i style='background:{BETTER}'></i>better than usual</span>"
              f"<span><i style='background:{TYPICAL}'></i>typical for you</span>"
              f"<span><i style='background:{WATCH}'></i>a little off</span><span><i style='background:{WARN}'></i>clearly off</span>"
              f"<span><i style='background:{ALERT}'></i>far from usual: rest</span>"
              f"<span><i style='background:rgba(141,150,163,0.35)'></i>gray band = your normal range</span>"
              f"<span>&#9670; flare day &nbsp; " + (f"{drop_svg(False, 10)} period day (outlined = estimated) &nbsp; " if TRACK_PERIOD else "") + f"&#9660; pressure drop of 3+ hPa: see the Events strip</span>"
              f"<span>Better to worse: blue, gray (typical), yellow, orange, red. Hover or read the card text for exact values.</span></div>")
    vl = f["vis_hrv"].last_valid_index() or f["vis_stab"].last_valid_index()
    vis_stale = vl is not None and (f.index[-1] - vl).days >= 2
    pt = last_pull_time()
    gcols = [c for c in ("rhr", "steps", "stress") if c in f]
    gday = f[gcols].notna().any(axis=1)
    gsleep = f["sleep_h"].where(f["sleep_src"] != "est") if "sleep_src" in f else f["sleep_h"]
    g_last = gday[gday].index.max() if gday.any() else None
    s_last = gsleep.last_valid_index()
    bits = []
    if pt:
        bits.append(f"pulled {pt:%b %d}, {fmt12(pt)}")
    if g_last is not None:
        bits.append(f"newest data {g_last:%b %d}" + (f", sleep {s_last:%b %d}" if s_last is not None and s_last != g_last else ""))
    stale_pull = bool(pt) and (dt.datetime.now() - pt).total_seconds() > 24 * 3600
    if stale_pull:
        _d = (dt.datetime.now() - pt).days
        bits[0] += f" ({_d} day{'s' if _d != 1 else ''} ago)"
    tabs = [("today", "Today"), ("cycle", "Cycle"), ("sleep", "Sleep")]
    if pace_html:
        tabs.append(("pace", "Pace"))
    tabs += [("timeline", "Timeline"), ("patterns", "Patterns"), ("recovery", "Recovery"), ("notes", "How it works"), ("settings", "Settings")]
    if not TRACK_PERIOD:
        tabs = [t for t in tabs if t[0] != "cycle"]
    vis_reports = collect_visible_reports()
    vis_charts = build_visible_charts(f)
    if vis_reports or vis_charts:
        tabs.insert([k for k, _ in tabs].index("patterns") + 1, ("visible", "Visible"))
    tab_bar = "<nav class='tabs'>" + "".join(f"<button type='button' data-tab='{k}'>{tab_icon(k)}<span>{n}</span></button>" for k, n in tabs) + "</nav>"
    pace_tab = f"<section class='tab' id='tab-pace'>{pace_html}</section>" if pace_html else ""
    facts = [x.strip() for x in re.split(r"(?<=\.)\s+(?=[A-Z])", story) if x.strip()]
    lead = facts[0] if facts else ""
    _ord = ["Flare", "HRV", "HRV drop", "HRV reading", "Resting HR", "Stability", "Strain", "Cycle risk", "Stress", "Symptoms", "Sleep", "Next period"]
    HERO_BADGES.sort(key=lambda b: _ord.index(b["label"]) if b["label"] in _ord else len(_ord) - 1)
    HERO_BADGES[:] = [b for b in HERO_BADGES if b["label"] in ("Sleep", "Next period") or (b["tone"] in (WATCH, WARN, ALERT) and b["dir"] != "flat") or b.get("mark") == "past" or b["label"] == "Flare"]     # warnings only, plus sleep and cycle timing
    _top = ["Flare", "Sleep", "Next period"]
    badges = "".join(badge_html(b) for t_ in _top for b in HERO_BADGES if b["label"] == t_) + "".join(badge_html(b) for b in HERO_BADGES if b["label"] not in _top)   # one row: flare, sleep, period first, then the rest; it wraps when there are too many
    badges2 = ""
    _vdot = MUTED if vl is None else (WATCH if vis_stale else "#5FD3A8")
    _gdot = MUTED if not bits else (WATCH if stale_pull else "#5FD3A8")
    _caut = lambda on: ("<span class='lvt' style='margin-left:6px'>CAUTION</span>" if on else "")
    _vtxt = f"latest reading {vl:%b %d}" if vl is not None else "no data loaded"
    _gl = " &middot; ".join(_esc(b_) for b_ in bits) or "no data yet"
    top_html = ("<header class='tb'>"
                f"<b class='tb-d'>{f.index[-1]:%A, %B %d, %Y}</b>" + (f"<span class='tb-p'>&#128205; {_esc(place)}</span>" if place else "")
                + f"<span class='tb-s'><i style='background:{_vdot}'></i><em>Visible</em> {_esc(_vtxt)}{_caut(vis_stale)}</span>"
                f"<span class='tb-s'><i style='background:{_gdot}'></i><em>Garmin</em> {_gl}{_caut(stale_pull)}</span>"
                f"<a class='tb-v' href='https://github.com/axlekitty/POTSzilla' target='_blank' rel='noopener' title='Open the PotsZilla page on GitHub'>PotsZilla v{VERSION}</a></header>")
    for _bc, _bi, _bt, _bx in HERO_BANNER:
        top_html += (f"<div class='pwarn' role='alert' style='--pc:{_bc}'><span class='pw-ic'>{_pixels(_BADGE_ICONS[_bi], 'bdg-ic')}</span>"
                     f"<span><b>{_esc(_bt)}</b> {_esc(_bx)}</span></div>")
    if zc not in (WATCH, WARN, ALERT) and any(b_[2] == "Over your pace points." for b_ in HERO_BANNER):      # over today's pace ceiling: the bar beside the dinosaur turns yellow, unless it is already yellow, orange or red
        zc = WATCH
    hero_html = (f"<div class='hero' style='--hc:{zc}'>"
                 f"<div class='hero-main'>{pet_html(*pet_state(f))}<div><h1>{headline}</h1>"
                 + (f"<p class='lead'>{_esc(lead)}</p>" if lead else "") + "</div></div>"
                 + (f"<ul class='badges'>{badges}</ul>" if badges else "")
                 + (f"<ul class='badges'>{badges2}</ul>" if badges2 else "")
                 + "</div>")
    warn = ("<div class='foot'><b>Data notes:</b><br>" + "<br>".join(LOG[:8]) + "</div>") if LOG else ""
    page = (f"<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
            f"<title>POTS dashboard v{VERSION}</title><style>{CSS}{MASCOT_CSS}{SCORE_CSS}{CARD_CSS}</style></head><body><div class='wrap'>"
            f"{top_html}{tab_bar}"
            f"<section class='tab' id='tab-today'>{_today_tab_html(hero_html, cards, cal_html)}</section>"
            + (f"<section class='tab' id='tab-cycle'>{build_cycle_html(f)}</section>" if TRACK_PERIOD else "") +
            f"<section class='tab' id='tab-sleep'>{_sleep_tab_html(f, raw_sleep, sleep_html)}</section>"
            f"{pace_tab}"
            f"<section class='tab' id='tab-timeline'><h2>Everything on one timeline</h2><p class='sub'>Every panel shares the same dates. Hover anywhere to see all metrics for that day. "
            f"Strain combines resting heart rate, HRV and stress compared with your own previous {BASELINE_LONG} days.</p>{legend}"
            f"<div class='panel'>{fig_html}</div></section>"
            f"<section class='tab' id='tab-patterns'>{_patterns_tab_html(f, raw_sleep, backtest_html)}</section>"
            + (f"<section class='tab' id='tab-visible'>{build_visible_html(vis_reports, vis_charts)}</section>" if (vis_reports or vis_charts) else "") +
            f"<section class='tab' id='tab-recovery'>{build_recovery_html(f)}</section>"
            f"<section class='tab' id='tab-settings'>{build_settings_html()}</section>"
            f"<section class='tab' id='tab-notes'><h2>How the numbers are calculated</h2><div class='panel'>{build_evidence_html(f)}</div></section>"
            f"<div class='foot'><b>A friendly note:</b> PotsZilla is a personal tracking tool. It is not designed to diagnose, treat or manage any medical condition, "
            f"and it is not a substitute for advice from your doctor or other healthcare provider. Flare flags, pace points" + (" and cycle phases" if TRACK_PERIOD else "") + " are patterns found in your own data and estimates, not medical findings. "
            f"Please talk with your healthcare team before changing any medication, supplement or treatment plan. The CSV exports may be useful to share with them. "
            f"If you feel seriously unwell, seek medical care. Nights marked estimated come from heart rate alone, and pace points are a heart-rate estimate inspired by Visible, not a Garmin or Visible metric.</div>{warn}"
            f"</div><script>{TAB_JS}</script></body></html>")
    # the title at the top of every tab is the arrow tab (tabs with subtabs already have it inside their panels)
    page = re.sub(r"(<section class='tab' id='tab-\w+'>)\s*<h2[^>]*>(.*?)</h2>", r"\1<div class='tgh'><h3>\2</h3><i></i></div>", page, flags=re.S)
    return page


def write_exports(f, loc):
    cols = ["rhr", "rhr_z", "stress", "stress_z", "hrv", "hrv_z", "resp", "sleep_h", "deep_h", "rem_h", "light_h",
            "awake_h", "sleep_score", "sleep_src", "bed", "wake", "spoons", "pace_act", "pace_over", "min_act", "min_over", "pace_ceiling",
            "period", "period_est", "cycle_day", "phase", "mood", "discharge", "period_symptoms", "hrv_c_stress", "hrv_c_steady", "hrv_c_low_hr", "p_mean", "p_change", "strain", "stability", "symptoms", "pem", "stand_hr_rise",
            "stab_src", "stab_est", "vis_hrv", "vis_rhr", "vis_stab", "vis_sleep", "vis_infection", "vis_funcap", "nap_min", "flare_score", "flare_status", "flare_why"]
    cols = [c for c in cols if c in f.columns]
    if not TRACK_PERIOD:
        cols = [c for c in cols if c not in ("period", "period_est", "cycle_day", "phase", "mood", "discharge", "period_symptoms")]
    f[cols].round(2).to_csv(EXPORT_CSV)
    try:
        ci = f.attrs.get("cycle") or {}
        if TRACK_PERIOD and ci.get("episodes"):
            st = [e["start"] for e in ci["episodes"]]
            rows = []
            for i, e in enumerate(ci["episodes"]):
                gap = (st[i + 1] - st[i]).days if i + 1 < len(st) else ""
                rows.append({"period_start": e["start"].date(), "period_end_estimated": e["end"].date(), "length_days_used": e["length"], "days_you_logged": e["logged_days"],
                             "cycle_length_days": gap,
                             "note": ("" if gap == "" or gap <= 60 else "gap over 60 days: a period was probably not logged, so this gap is not used for your typical cycle length")
                                     + ("; length is carried forward from the first logged day, not measured" if e["logged_days"] < e["length"] else "")})
            pd.DataFrame(rows).to_csv(PERIOD_EXPORT, index=False)
    except Exception as ex:
        log(f"Could not write period_cycles.csv: {ex}")
    last30 = f.iloc[-30:]
    lines = ["POTS DASHBOARD - DOCTOR SUMMARY", "=" * 40, f"Generated: {date.today()}", ""]
    if loc:
        lines.append(f"Location for pressure data: {loc['city']}, {loc['state']}")
    for name, col, fmt in (("Resting HR (bpm)", "rhr", "{:.0f}"), ("HRV (" + ("estimate index" if f.attrs.get("hrv_src") == "estimate" else "ms") + ")", "hrv", "{:.0f}"), ("Stress", "stress", "{:.0f}"),
                           ("Sleep (h)", "sleep_h", "{:.1f}")):
        s = last30[col].dropna()
        if len(s):
            lines.append(f"Last 30 days {name}: avg {fmt.format(s.mean())}, range {fmt.format(s.min())} to {fmt.format(s.max())}")
    lines.append(f"Days with strain above 1.5 (last {len(f)} days): {int((f['strain'] > 1.5).sum())}")
    lines.append(f"Flare days flagged (last {len(f)} days): {int(f['flare_day'].sum())}; current status: {f['flare_status'].iloc[-1]}")
    lines.append(f"Days with a possible daytime nap: {int((f['nap_min'] >= NAP_MIN_MINUTES).sum())}")
    if f["vis_stab"].notna().any():
        lines.append(f"Visible data in this window: {int(f['vis_hrv'].notna().sum())} HRV readings, {int(f['vis_stab'].notna().sum())} stability scores")
    lines.append(f"Days with pressure drop of 3+ hPa: {int((f['p_change'] < PRESSURE_DROP_HPA).sum())}")
    lines += ["", "Sleep stages and HRV: Garmin, when the watch provides them. Nights flagged 'est' in the CSV were estimated from heart rate only.",
              f"Strain compares each day with the person's previous {BASELINE_LONG} days. Flare flags combine HRV, resting HR, stability, naps and symptoms. Crashes are tracked separately and do not count toward flares. "
              "Personal tracking only, not a medical evaluation."]
    EXPORT_TXT.write_text("\n".join(lines))


def build_report(raw, start, end, visible=None):
    f = build_frame(raw, start, end, visible)
    if f[["rhr", "hrv", "stress", "sleep_h"]].notna().sum().sum() == 0:
        return None, f
    return build_page(f, build_figure(f), raw.get("loc"), raw["sleep"], build_sleep_figure(f), build_pace_figure(f)), f


# ----------------------------------------------------------------- GUI
def dino_icon(win):
    """Puts the mascot dino in a window's title-bar/taskbar icon (replaces Tk's default feather). Never stops the app if it fails."""
    try:
        px = _pet_px("walk", 0)
        xs, ys = [k[0] for k in px], [k[1] for k in px]
        x0, y0 = min(xs), min(ys)
        img = tk.PhotoImage(width=max(xs) - x0 + 1, height=max(ys) - y0 + 1)
        for (x, y), c in px.items():
            img.put("#%02x%02x%02x" % tuple(int(v) for v in c[:3]), (x - x0, y - y0))
        img = img.zoom(2)
        win.iconphoto(True, img)
        win._dino_icon = img            # keep a reference, or Tk drops the image
    except Exception:
        pass


def show_error(title, text):
    """Errors go to the console, to garmin_error_log.txt, and to a window whose text you can select and copy."""
    print(text, file=sys.stderr)
    try:
        ERROR_LOG.write_text(text, encoding="utf-8")
    except OSError:
        pass
    if not tk:
        return
    w = tk.Tk()
    dino_icon(w)
    show_centered(w)
    w.title(title)
    box = tk.Text(w, width=100, height=26, wrap="word")
    box.insert("1.0", text + f"\n\n(Also saved to {ERROR_LOG})")
    box.pack(padx=10, pady=10)

    def copy():
        w.clipboard_clear()
        w.clipboard_append(text)
        w.update()
    tk.Button(w, text="Copy to clipboard", command=copy).pack(side="left", padx=10, pady=(0, 10))
    tk.Button(w, text="Close", command=w.destroy).pack(side="left", pady=(0, 10))
    w.mainloop()



def run_while_showing_progress(progress, fn, *args):
    """Runs a long step on a worker thread while the progress window keeps redrawing, so the window never looks frozen ("not responding") during the build.
    Shows how many seconds the step has taken. Anything the step raises is raised here, as if it had run directly."""
    import threading as _th
    box = {}

    def work():
        try:
            box["v"] = fn(*args)
        except BaseException as ex:          # handed back to the caller below
            box["e"] = ex
    t0 = time.time()
    th = _th.Thread(target=work, daemon=True)
    th.start()
    k = 0
    while th.is_alive():
        try:
            progress.bar.config(mode="indeterminate")
            progress.bar.step(2) if k % 2 == 0 else None
            progress.update("Analyzing...", None, f"{time.time() - t0:.0f} seconds so far (building the charts and tables)")
        except Exception:
            pass
        k += 1
        th.join(0.08)
    if "e" in box:
        raise box["e"]
    return box["v"]


class Progress:
    def __init__(self):
        self.root = tk.Tk()
        dino_icon(self.root)
        self.root.title(f"POTS dashboard v{VERSION}")
        self.root.configure(bg="#12161c")
        center_now(self.root, 380, 170)
        self.status = tk.Label(self.root, text="Starting...", font=("Segoe UI", 11), bg="#12161c", fg="white")
        self.status.pack(pady=(25, 10))
        self.bar = ttk.Progressbar(self.root, length=320, mode="determinate")
        self.bar.pack(pady=5)
        self.detail = tk.Label(self.root, text="", font=("Segoe UI", 9), bg="#12161c", fg="#8d96a3")
        self.detail.pack(pady=5)
        self.root.update()

    def update(self, status, pct=None, detail=""):
        self.status.config(text=status)
        if pct is not None:
            self.bar.config(value=pct)
        self.detail.config(text=detail)
        self.root.update()

    def destroy(self):
        try:
            self.root.destroy()
        except Exception:
            pass


def settings_window(parent=None):
    """Settings: turn cycle data off, or permanently delete everything period-related stored by this app."""
    if not tk:
        return
    BG_, FG_, MU_ = "#12161c", "white", "#8d96a3"
    own = parent is None
    top = tk.Tk() if own else tk.Toplevel(parent)
    dino_icon(top)
    show_centered(top)
    top.title("PotsZilla settings")
    top.configure(bg=BG_)
    top.resizable(False, False)
    win, footer = scroll_body(top, BG_)          # scrolls when the window is taller than the screen; Close stays visible
    tk.Label(win, text="Settings", font=("Segoe UI", 15, "bold"), bg=BG_, fg=FG_).pack(padx=24, pady=(18, 4), anchor="w")
    off_v = tk.BooleanVar(value=not apply_settings() if TRACK_PERIOD_DEFAULT else True)
    note = tk.Label(win, text="", bg=BG_, fg=MU_, font=("Segoe UI", 9), justify="left", wraplength=430)

    def refresh_note():
        note.config(text=("Cycle data is OFF. Nothing about periods is requested from Garmin, read from saved files, asked in the daily check-in or shown on the dashboard."
                          if off_v.get() else "Cycle data is ON."))

    def toggle():
        d = load_settings()
        d["track_period"] = not off_v.get()
        try:
            if not off_v.get():
                PERIOD_OFF.unlink(missing_ok=True)          # turning cycle data back on also clears "Don't ask about periods again"
            save_settings(d)
        except OSError as ex:
            messagebox.showerror("Settings", f"Could not save the setting: {ex}", parent=win)
        apply_settings()
        refresh_note()

    def delete_clicked():
        confirm_delete_period_data(win)
    upd_v = tk.BooleanVar(value=bool(load_settings().get("check_updates", True)))

    def toggle_upd():
        d = load_settings()
        d["check_updates"] = bool(upd_v.get())
        if upd_v.get():
            d.pop("skip_update_version", None)
        try:
            save_settings(d)
        except OSError as ex:
            messagebox.showerror("Settings", f"Could not save the setting: {ex}", parent=win)
    tk.Checkbutton(win, text="Check for new versions when the app starts", variable=upd_v, command=toggle_upd, bg=BG_, fg=FG_, selectcolor="#1a2029",
                   activebackground=BG_, activeforeground=FG_, font=("Segoe UI", 11)).pack(padx=24, anchor="w")
    tk.Label(win, text="Asks GitHub for the newest version number only. Nothing about you is sent. You choose whether to download.",
             bg=BG_, fg=MU_, font=("Segoe UI", 9), justify="left", wraplength=430).pack(padx=46, pady=(0, 4), anchor="w")
    tk.Frame(win, bg="#2a323d", height=1).pack(fill="x", padx=24, pady=6)
    tk.Label(win, text="Today's check-in", font=("Segoe UI", 11, "bold"), bg=BG_, fg=FG_).pack(padx=24, anchor="w")
    tk.Label(win, text="Already answered the flare or period question today and want to change it? Your answers are shown and can be edited. "
                       "The dashboard picks up the change the next time you run it.", bg=BG_, fg=MU_, font=("Segoe UI", 9), justify="left",
             wraplength=430).pack(padx=24, pady=(0, 8), anchor="w")

    def change_today():
        try:
            ask_flare_checkin(win, force=True)
        except Exception as ex:
            messagebox.showerror("Check-in", f"Could not open the check-in: {ex}", parent=win)
    tk.Button(win, text="Change today's answers...", command=change_today, font=("Segoe UI", 10, "bold"), padx=14, pady=5).pack(padx=24, pady=(0, 10), anchor="w")

    def change_earlier():
        try:
            edit_past_day(win)
        except Exception as ex:
            messagebox.showerror("Change an earlier day", f"Could not open this: {ex}", parent=win)
    tk.Button(win, text="Change an earlier day...", command=change_earlier, font=("Segoe UI", 10, "bold"), padx=14, pady=5).pack(padx=24, pady=(0, 10), anchor="w")
    tk.Frame(win, bg="#2a323d", height=1).pack(fill="x", padx=24, pady=6)
    tk.Label(win, text="Correct a night's sleep", font=("Segoe UI", 11, "bold"), bg=BG_, fg=FG_).pack(padx=24, anchor="w")
    tk.Label(win, text="The watch sometimes counts lying awake in bed as sleep, or misses a night. Pick any of the last 7 nights Garmin recorded and "
                       "give the times or hours that are right. The dashboard picks the change up the next time you run it.",
             bg=BG_, fg=MU_, font=("Segoe UI", 9), justify="left", wraplength=430).pack(padx=24, pady=(0, 8), anchor="w")

    def correct_night():
        try:
            nights = []
            sp = CACHES["sleep"]
            raw_s = json.loads(sp.read_text(encoding="utf-8")) if sp.exists() else {}
            for dk in sorted(raw_s)[-7:]:
                r_ = raw_s[dk]
                if r_ and r_.get("onset_ms") and r_.get("offset_ms"):
                    nights.append((dk, r_))
            if not nights:
                messagebox.showinfo("Correct a night's sleep", "No saved Garmin sleep yet. Run the dashboard once first.", parent=win)
                return
            nights.reverse()
            names = []
            for dk, r_ in nights:
                a_ = dt.datetime.fromtimestamp(r_["onset_ms"] / 1000, tz=dt.timezone.utc).replace(tzinfo=None)
                b_ = dt.datetime.fromtimestamp(r_["offset_ms"] / 1000, tz=dt.timezone.utc).replace(tzinfo=None)
                names.append(f"{b_:%a %b %d}: {fmt12(a_)} to {fmt12(b_)} ({(r_.get('asleep_s') or 0) / 3600.0:.1f} h asleep)")
            pick = tk.Toplevel(win)
            show_centered(pick)
            pick.title("Correct a night's sleep")
            pick.configure(bg=BG_)
            pick.resizable(False, False)
            tk.Label(pick, text="Which night?", bg=BG_, fg=FG_, font=("Segoe UI", 10, "bold")).pack(padx=20, pady=(14, 4), anchor="w")
            sel = tk.StringVar(value=names[0])
            tk.OptionMenu(pick, sel, *names).pack(padx=20, anchor="w")

            def go():
                i_ = names.index(sel.get())
                pick.destroy()
                sleep_popup(win, nights[i_][0], nights[i_][1], later=False)
            tk.Button(pick, text="Next", command=go, font=("Segoe UI", 10, "bold"), padx=14, pady=4).pack(padx=20, pady=14, anchor="w")
            pick.transient(win)
            grab_when_visible(pick)
            win.wait_window(pick)
        except Exception as ex:
            messagebox.showerror("Correct a night's sleep", f"Could not open this: {ex}", parent=win)
    tk.Button(win, text="Correct a night...", command=correct_night, font=("Segoe UI", 10, "bold"), padx=14, pady=5).pack(padx=24, pady=(0, 10), anchor="w")
    tk.Frame(win, bg="#2a323d", height=1).pack(fill="x", padx=24, pady=6)
    tk.Label(win, text="Re-pull recent days from Garmin", font=("Segoe UI", 11, "bold"), bg=BG_, fg=FG_).pack(padx=24, anchor="w")
    tk.Label(win, text="If recent days look wrong or empty here but fine in the Garmin app, choose how many days to ask Garmin for again. "
                       "It happens the next time you run the dashboard and needs your login.", bg=BG_, fg=MU_, font=("Segoe UI", 9),
             justify="left", wraplength=430).pack(padx=24, pady=(0, 8), anchor="w")
    rp = tk.Frame(win, bg=BG_)
    rp.pack(padx=24, pady=(0, 10), anchor="w")
    rp_v = tk.StringVar(value="7")
    for n in ("3", "7", "14"):
        tk.Radiobutton(rp, text=f"{n} days", variable=rp_v, value=n, bg=BG_, fg=FG_, selectcolor="#1a2029", activebackground=BG_,
                       activeforeground=FG_, font=("Segoe UI", 10)).pack(side="left", padx=(0, 10))

    def queue_repull():
        try:
            CACHE_DIR.mkdir(exist_ok=True)
            REPULL_FILE.write_text(rp_v.get())
            messagebox.showinfo("Re-pull", f"Done. The last {rp_v.get()} days will be pulled from Garmin again the next time you run the dashboard.", parent=win)
        except OSError as ex:
            messagebox.showerror("Re-pull", f"Could not save the request: {ex}", parent=win)
    tk.Button(win, text="Re-pull on next run", command=queue_repull, font=("Segoe UI", 10, "bold"), padx=14, pady=5).pack(padx=24, pady=(0, 10), anchor="w")
    tk.Frame(win, bg="#2a323d", height=1).pack(fill="x", padx=24, pady=6)
    tk.Checkbutton(win, text="Turn off cycle data", variable=off_v, command=toggle, bg=BG_, fg=FG_, selectcolor="#1a2029", activebackground=BG_,
                   activeforeground=FG_, font=("Segoe UI", 11)).pack(padx=24, pady=(10, 0), anchor="w")
    tk.Label(win, text="For anyone who does not have periods or would rather not track them. If you have ovaries, you may want to leave this on: it shows how your hormones may be affecting your flares. Data already saved stays on this computer until you delete it below; it is just not used.",
             bg=BG_, fg=MU_, font=("Segoe UI", 9), justify="left", wraplength=430).pack(padx=46, pady=(0, 4), anchor="w")
    note.pack(padx=46, pady=(0, 10), anchor="w")
    refresh_note()
    tk.Label(win, text="Delete period data", font=("Segoe UI", 11, "bold"), bg=BG_, fg=FG_).pack(padx=24, anchor="w")
    tk.Label(win, text="Permanently erases the period, cycle, mood, discharge and cycle-symptom information this app has saved on this computer. "
                       "Your other data is kept.", bg=BG_, fg=MU_, font=("Segoe UI", 9), justify="left", wraplength=430).pack(padx=24, pady=(0, 8), anchor="w")
    tk.Button(win, text="Delete period data...", command=delete_clicked, bg="#b3261e", fg="white", relief="flat", font=("Segoe UI", 10, "bold"),
              padx=14, pady=5).pack(padx=24, pady=(0, 6), anchor="w")
    tk.Button(footer, text="Close", command=top.destroy, font=("Segoe UI", 10), padx=14).pack(padx=24, pady=(8, 14), anchor="e")
    if own:
        top.mainloop()
    else:
        top.transient(parent)
        grab_when_visible(top)
        parent.wait_window(top)


def confirm_delete_period_data(parent):
    """Warning plus a typed 'delete' before anything is erased."""
    BG_, FG_, MU_ = "#12161c", "white", "#8d96a3"
    win = tk.Toplevel(parent)
    win.title("Delete period data")
    win.configure(bg=BG_)
    win.resizable(False, False)
    center_now(win, 600, 600)
    win.minsize(560, 520)
    # the typing box and the buttons are packed first, at the bottom, so they can never be pushed off the window
    row = tk.Frame(win, bg=BG_)
    row.pack(side="bottom", padx=24, pady=(6, 16), fill="x")
    v = tk.StringVar()
    ent = tk.Entry(win, textvariable=v, width=24, font=("Segoe UI", 13))
    ent.pack(side="bottom", padx=24, pady=(2, 8), anchor="w")
    folder = {"p": str(HERE)}
    folder_lbl = tk.Label(win, text="", bg=BG_, fg=MU_, font=("Segoe UI", 9), justify="left", wraplength=540)

    def show_folder():
        folder_lbl.config(text=f"Will look for the app's files in:  {folder['p']}")

    def choose_folder():
        d = filedialog.askdirectory(parent=win, title="Choose the folder that holds garmin_cache and symptoms.csv", initialdir=folder["p"])
        if d:
            folder["p"] = d
            show_folder()
    show_folder()
    tk.Button(win, text="Look in a different folder...", command=choose_folder, font=("Segoe UI", 9)).pack(side="bottom", padx=24, pady=(0, 6), anchor="w")
    folder_lbl.pack(side="bottom", padx=24, anchor="w")
    tk.Label(win, text="Type  delete  to confirm:", bg=BG_, fg=FG_, font=("Segoe UI", 11, "bold")).pack(side="bottom", padx=24, anchor="w")
    tk.Label(win, text="Permanently delete period data?", font=("Segoe UI", 14, "bold"), bg=BG_, fg="#ff8a80").pack(side="top", padx=24, pady=(18, 6), anchor="w")
    msg = ("This is a PERMANENT delete. It does not go to the recycle bin and it cannot be undone. The only way to get any of it back is to pull it from "
           "its sources again (your Garmin account, a Visible export, or by logging it again).\n\n"
           "Your other data is kept: before anything is deleted, the app writes period-free copies of symptoms.csv, your saved Visible history and any "
           "Visible export files kept in the app folder, checks each copy against the original, and only then deletes the file that held period data. "
           "If a copy does not check out, that original is left as it was.\n\n"
           "What will be erased on this computer:\n"
           "  - Garmin cycle-tracking data saved by this app (menstrual.json)\n"
           "  - period_cycles.csv\n"
           "  - symptoms.csv, replaced by a copy without the period, mood, discharge and period-symptom entries\n"
           "  - your saved Visible history, replaced by a copy without period and cycle rows\n"
           "  - Visible export files in the app folder (including 'Visible exports (imported)'), replaced by '(period-free)' copies\n"
           "  - the last dashboard page and garmin_export.csv (they contain cycle information; the next run recreates them)\n\n"
           "What this does NOT touch: your Garmin Connect account, Visible export files you downloaded to other folders (such as Downloads), "
           "and any copies, backups or cloud-synced folders. Remove period data there yourself if you want it gone everywhere.\n\n"
           "Cycle data will stay ON unless you also tick \"Turn off cycle data\"; otherwise the next run fetches it again.")
    box = tk.Text(win, wrap="word", height=14, bg="#1a2029", fg=FG_, relief="flat", font=("Segoe UI", 10), padx=10, pady=8)
    box.insert("1.0", msg)
    box.config(state="disabled")
    sb = tk.Scrollbar(win, command=box.yview)
    box.config(yscrollcommand=sb.set)
    sb.pack(side="right", fill="y", padx=(0, 12), pady=(0, 8))
    box.pack(side="top", fill="both", expand=True, padx=(24, 0), pady=(0, 8))

    def do_delete():
        res = erase_period_data(folder["p"])
        win.destroy()
        messagebox.showinfo("Period data deleted", "Done.\n\n" + "\n".join(res), parent=parent)
    btn = tk.Button(row, text="Delete permanently", command=do_delete, state="disabled", bg="#b3261e", fg="white", relief="flat",
                    font=("Segoe UI", 10, "bold"), padx=14, pady=5, disabledforeground="#777777")
    btn.pack(side="right")
    tk.Button(row, text="Cancel", command=win.destroy, font=("Segoe UI", 10), padx=14, pady=4).pack(side="right", padx=8)
    v.trace_add("write", lambda *a: btn.config(state="normal" if v.get().strip().lower() == "delete" else "disabled"))
    win.transient(parent)
    grab_when_visible(win)
    ent.focus_set()
    parent.wait_window(win)


VISIBLE_IMPORTED = CACHE_DIR / "visible_last_import.txt"      # name and size of the last Visible_Data_Export file taken from the script's folder


def _visible_export_sig(path):
    return f"{path.name}|{path.stat().st_size}"


def visible_outside_folders():
    """Folders outside the app folder where a Visible export or report is likely to turn up: the Phone Link folder inside the current Windows
    user's own Downloads folder (found from whoever is logged in, so it works for any user name) and the folder you last picked an export from."""
    found = []
    cands = []
    try:
        cands.append(Path.home() / "Downloads" / "Phone Link")
    except Exception:
        pass
    try:
        cands.append(Path(VISIBLE_DIR_FILE.read_text().strip()))
    except (OSError, ValueError):
        pass
    for c in cands:
        try:
            if str(c) and c.is_dir() and c.resolve() != HERE.resolve() and c.resolve() not in [x.resolve() for x in found]:
                found.append(c)
        except OSError:
            pass
    return found


def find_new_visible_export():
    """Newest Visible_Data_Export*.csv in the folder the script lives in that has not been imported yet, or None. 'Newest' goes by the date in
    the file name (Visible_Data_Export_2026-11-14.csv), then by when the file was changed. A file counts as new if its name or size differs from
    the one imported last time."""
    try:
        folders = [HERE] + visible_outside_folders()
        files = [q for fo in folders for q in fo.glob("*.csv") if q.name.lower().startswith("visible_data_export")]
        if not files:
            return None
        def order(q):
            m = re.search(r"(\d{4}-\d{2}-\d{2})", q.name)
            return (m.group(1) if m else "", q.stat().st_mtime)
        newest = max(files, key=order)
        if VISIBLE_IMPORTED.exists() and VISIBLE_IMPORTED.read_text().strip() == _visible_export_sig(newest):
            return None
        return newest
    except OSError:
        return None


def mark_visible_imported(path):
    """Remembers an export from the script's folder as imported, so it is not picked up again next run."""
    try:
        q = Path(path)
        if q.name.lower().startswith("visible_data_export"):
            CACHE_DIR.mkdir(exist_ok=True)
            VISIBLE_IMPORTED.write_text(_visible_export_sig(q))
    except OSError:
        pass


def pick_visible_csv(parent):
    """Looks in the script's folder for a Visible export that has not been imported yet and uses it without asking. Otherwise asks:
    do you have a Visible export? Returns a path or None."""
    if not tk:
        return None
    auto = find_new_visible_export()
    if auto is not None:
        log(f"Found a new Visible export: {auto} ")
        return str(auto)
    last = visible_cache_last_date()
    saved = (f"\n\nYour earlier Visible imports are already saved (through {last:%b %d, %Y}) and will be used either way. "
             "Choose Yes only to add a newer export." if last is not None else
             "\n\nNo Visible data is saved yet. Without it the dashboard can't see your HRV or Visible's stability score, so it can't track "
             "flares. Choose Yes and pick your export.")
    if not messagebox.askyesno("Visible export", "Do you have a Visible export (CSV) to add?\n\nIt brings in your Visible HRV, stability, "
                               "crashes and symptoms. Choose No to skip.\n\nTip for your daily HRV reading: take it with Visible first thing after waking, before you "
                               "get active or take medicine, with a warm, dry finger on the camera." + saved, parent=parent):
        return None
    start_dir = str(HERE)
    try:
        start_dir = VISIBLE_DIR_FILE.read_text().strip() or start_dir
    except OSError:
        pass
    path = filedialog.askopenfilename(parent=parent, title="Choose your Visible export (.csv)", initialdir=start_dir,
                                      filetypes=[("CSV files", "*.csv"), ("All files", "*.*")])
    if not path:
        return None
    try:
        CACHE_DIR.mkdir(exist_ok=True)
        VISIBLE_DIR_FILE.write_text(str(Path(path).parent))
    except OSError:
        pass
    return path


def get_credentials():
    root = tk.Tk()
    dino_icon(root)
    root.title(f"POTS dashboard v{VERSION}")
    root.resizable(False, False)
    root.configure(bg="#12161c")
    center_now(root, 440, 520)
    tk.Label(root, text="Garmin Connect login", font=("Segoe UI", 15, "bold"), bg="#12161c", fg="white").pack(pady=(18, 10))
    vars_ = {}
    for key, label, show in (("email", "Email", ""), ("password", "Password", "*"), ("zip", "Zip code (optional, for pressure)", "")):
        tk.Label(root, text=label, font=("Segoe UI", 10), bg="#12161c", fg="white").pack(anchor="w", padx=30)
        vars_[key] = tk.StringVar()
        tk.Entry(root, textvariable=vars_[key], show=show, width=32, font=("Segoe UI", 11)).pack(padx=30, pady=(0, 8))
    result = {"ok": False}

    def go_():
        z = vars_["zip"].get().strip()
        if not vars_["email"].get() or not vars_["password"].get():
            messagebox.showwarning("Missing", "Enter your email and password.")
        elif z and not (z.isdigit() and len(z) == 5):
            messagebox.showwarning("Zip code", "Enter a 5-digit US zip code, or leave it blank.")
        else:
            result.update(ok=True, email=vars_["email"].get(), password=vars_["password"].get(), zip=z or None)
            root.destroy()

    tk.Button(root, text="Build dashboard", command=go_, font=("Segoe UI", 11, "bold"), bg="#4a90d9", fg="white",
              relief="flat", padx=20, pady=5).pack(pady=(14, 6))

    def skip_():
        result.update(ok=True, email=None, password=None, zip=None, offline=True)
        root.destroy()
    if CACHES["stats"].exists():
        ts = last_pull_time()
        when = f" (last pulled {ts:%b %d}, {fmt12(ts)})" if ts else ""
        tk.Button(root, text="Skip login: use saved data" + when, command=skip_, font=("Segoe UI", 10), padx=14, pady=3).pack(pady=(0, 10))
    tk.Button(root, text="Settings", command=lambda: settings_window(root), font=("Segoe UI", 9), padx=10).pack(pady=(0, 14))
    root.bind("<Return>", lambda e: go_())

    def quick_():
        global QUICK_REFRESH
        QUICK_REFRESH = True
        result.update(ok=True, email=None, password=None, zip=None)
        root.destroy()
    quick_square(root, "#12161c", quick_)
    root.mainloop()
    return result


def _is_network_error(ex):
    """True when an error means there is no usable internet connection (no network, DNS failure, timeout, connection refused or reset),
    as opposed to Garmin rejecting the login. Looks through the whole chain of errors, because the Garmin library wraps them."""
    import socket
    seen, e = set(), ex
    while e is not None and id(e) not in seen:
        seen.add(id(e))
        if isinstance(e, (ConnectionError, TimeoutError, socket.gaierror, socket.timeout)):
            return True
        name, text = type(e).__name__.lower(), str(e).lower()
        if "connectionerror" in name or "timeout" in name or "urlerror" in name or any(t in text for t in (
                "getaddrinfo", "name or service not known", "temporary failure in name resolution", "max retries exceeded",
                "network is unreachable", "no route to host", "timed out", "connection refused", "connection reset", "connection aborted")):
            return True
        e = e.__cause__ or e.__context__
    return False


def last_pull_time():
    try:
        return dt.datetime.fromisoformat(LAST_PULL.read_text().strip())
    except Exception:
        try:
            return dt.datetime.fromtimestamp(CACHES["stats"].stat().st_mtime)
        except OSError:
            return None


def ask_use_saved_data():
    """If the Garmin data was pulled recently, offer to skip the login and just rebuild the dashboard from the saved data."""
    if not tk or CACHE_FRESH_HOURS <= 0 or not CACHES["stats"].exists() or "--refresh" in sys.argv:
        return "--cached" in sys.argv
    if "--cached" in sys.argv:
        return True
    ts = last_pull_time()
    if ts is None:
        return False
    mins = (dt.datetime.now() - ts).total_seconds() / 60.0
    if mins > CACHE_FRESH_HOURS * 60 or mins < 0:
        return False
    age = f"{mins:.0f} minutes" if mins < 90 else f"{mins / 60:.1f} hours"
    BG_, FG_, MU_ = "#12161c", "white", "#8d96a3"
    root = tk.Tk()
    dino_icon(root)
    root.title(f"POTS dashboard v{VERSION}")
    root.configure(bg=BG_)
    show_centered(root)
    root.resizable(False, False)
    choice = {"use": None}
    tk.Label(root, text="Saved Garmin data", font=("Segoe UI", 14, "bold"), bg=BG_, fg=FG_).pack(padx=26, pady=(18, 4))
    tk.Label(root, text=f"Your Garmin data was last pulled {age} ago.", bg=BG_, fg=FG_, font=("Segoe UI", 10)).pack(padx=26)
    tk.Label(root, text="Use the saved data: no login, opens right away.\nOr log in and refresh from Garmin.", bg=BG_, fg=MU_, font=("Segoe UI", 9)).pack(padx=26, pady=(2, 12))

    def pick(v):
        choice["use"] = v
        root.destroy()
    row = tk.Frame(root, bg=BG_)
    row.pack(padx=26, pady=(0, 6))
    tk.Button(row, text="Use saved data", command=lambda: pick(True), bg="#4a90d9", fg="white", relief="flat", font=("Segoe UI", 10, "bold"), padx=14, pady=5).pack(side="left", padx=4)
    tk.Button(row, text="Log in and refresh", command=lambda: pick(False), font=("Segoe UI", 10), padx=14, pady=4).pack(side="left", padx=4)
    tk.Button(root, text="Settings", command=lambda: settings_window(root), font=("Segoe UI", 9), padx=10).pack(pady=(4, 16))
    root.protocol("WM_DELETE_WINDOW", lambda: pick(False))

    def quick_():
        global QUICK_REFRESH
        QUICK_REFRESH = True
        pick(False)
    quick_square(root, BG_, quick_)
    root.mainloop()
    return bool(choice["use"])


def last_garmin_sleep(raw):
    """(date_key, record) of the most recent night Garmin recorded, or None."""
    best = None
    for d in sorted(raw.get("sleep", {})):
        r = raw["sleep"][d]
        if r and r.get("onset_ms") and r.get("offset_ms"):
            best = (d, r)
    return best


def save_symptom_fields(date_key, fields):
    """Writes (or updates) some columns for one date in symptoms.csv, keeping everything else in the file."""
    ensure_symptoms_header()
    d = pd.read_csv(SYMPTOMS_CSV, dtype=str, keep_default_na=False) if SYMPTOMS_CSV.exists() else pd.DataFrame(columns=SYMPTOM_COLS)
    for c in SYMPTOM_COLS:
        if c not in d:
            d[c] = ""
    d["date"] = d["date"].str.strip()
    if not (d["date"] == date_key).any():
        d = pd.concat([d, pd.DataFrame([{c: (date_key if c == "date" else "") for c in d.columns}])], ignore_index=True)
    m = d["date"] == date_key
    for c, v in fields.items():
        d.loc[m, c] = v
    d.to_csv(SYMPTOMS_CSV, index=False, encoding="utf-8")


def no_sleep_night(bed, wake, hrs):
    """If the hours typed are 0 (you did not sleep), bed and wake times mean nothing: return them cleared so a leftover or typed 0 there cannot get in the way."""
    try:
        if str(hrs).strip() != "" and float(hrs) == 0:
            return "", "", "0"
    except ValueError:
        pass
    return bed, wake, hrs


def save_sleep_correction(date_key, bed, wake, hours):
    """Writes (or updates) the bed / wake / sleep_h columns for one night in symptoms.csv."""
    save_symptom_fields(date_key, {"bed": bed or "", "wake": wake or "", "sleep_h": hours or ""})


def answered_today(col):
    try:
        if not SYMPTOMS_CSV.exists():
            return False
        d = pd.read_csv(SYMPTOMS_CSV, dtype=str, keep_default_na=False)
        if col not in d:
            return False
        return bool(((d["date"].str.strip() == date.today().isoformat()) & (d[col].str.strip() != "")).any())
    except Exception:
        return False


def today_value(col):
    """Today's saved answer for one symptoms.csv column, or '' if there is none."""
    try:
        if not SYMPTOMS_CSV.exists():
            return ""
        d = pd.read_csv(SYMPTOMS_CSV, dtype=str, keep_default_na=False)
        if col not in d:
            return ""
        v = d.loc[d["date"].str.strip() == date.today().isoformat(), col].astype(str).str.strip()
        return v[v != ""].iloc[-1] if (v != "").any() else ""
    except Exception:
        return ""


def flare_answered_today():
    return answered_today("flare")


def parse_date_text(txt):
    """Accepts 2026-11-02, 11/02/2026 or 11/02 (this year, or last year if that would be in the future). Returns a date or None."""
    t = (txt or "").strip()
    for fmt in ("%Y-%m-%d", "%m/%d/%Y", "%m/%d/%y"):
        try:
            return dt.datetime.strptime(t, fmt).date()
        except ValueError:
            pass
    try:
        d = dt.datetime.strptime(t + f"/{date.today().year}", "%m/%d/%Y").date()
        return d if d <= date.today() else d.replace(year=d.year - 1)
    except ValueError:
        return None


def period_starts():
    """Every period start date known from Garmin's cycle data and your own logs, sorted."""
    out = set()
    if period_question_off():                       # cycle data is switched off: nothing about periods is read
        return []

    def _d(x):
        try:
            return dt.datetime.strptime(str(x).strip(), "%Y-%m-%d").date()
        except ValueError:
            return None
    try:
        mp = CACHES["menstrual"]
        M = json.loads(mp.read_text(encoding="utf-8")) if mp.exists() else {}
        for _, v in (M.get("days") or {}).items():
            x = _d(((v or {}).get("daySummary") or {}).get("startDate"))
            if x:
                out.add(x)
        for ch in (M.get("calendar") or {}).get("chunks") or []:
            for cs in ch.get("cycleSummaries") or []:
                x = _d(cs.get("startDate"))
                if x and not cs.get("predictedCycle"):
                    out.add(x)
    except Exception:
        pass
    try:
        if SYMPTOMS_CSV.exists():
            d = pd.read_csv(SYMPTOMS_CSV, dtype=str, keep_default_na=False)
            if "period" in d:
                for x, p_ in zip(d["date"], d["period"]):
                    y = _d(x)
                    if p_.strip() == "1" and y:
                        out.add(period_run_start(y))
    except Exception:
        pass
    try:                                              # period days in your saved Visible history count too, like they do on the dashboard
        vh = read_visible_cache()
        if vh is not None and len(vh):
            vp = parse_visible(vh[is_period_row(vh)])["daily"]["vis_period"]
            days = sorted(x.date() for x in vp[vp == 1].index)
            prev = None
            for x in days:
                if prev is None or (x - prev).days > 8:
                    out.add(x)
                prev = x
    except Exception:
        pass
    keep = []                                         # starts within 8 days of an earlier one are the same period seen by two sources
    for x in sorted(out):
        if not keep or (x - keep[-1]).days > 8:
            keep.append(x)
    return keep


def last_period_start(upto=None):
    """The most recent period start on or before `upto` (default today), or None."""
    upto = upto or date.today()
    c = [x for x in period_starts() if x <= upto]
    return c[-1] if c else None


def predicted_next_period(upto=None):
    """(date, 'your history', 'Garmin' or 'a typical cycle') of the next period start predicted after the last one on or before `upto`, or None.
    Same rule as the dashboard's Cycle tab: the median of your 6 most recent gaps between period starts (18 to 60 days, from Garmin, Visible and your
    own logs). Only when there are no such gaps is Garmin's own predicted cycle length used, then CYCLE_LENGTH_DEFAULT."""
    last = last_period_start(upto)
    if last is None:
        return None
    st = [x for x in period_starts() if x <= last]
    gaps = [(b - a).days for a, b in zip(st, st[1:]) if 18 <= (b - a).days <= 60][-6:]       # the same rule the dashboard uses: your 6 most recent usual-length gaps
    n = int(round(float(np.median(gaps)))) if gaps else CYCLE_LENGTH_DEFAULT
    if gaps:
        return last + timedelta(days=n), "your history"
    try:
        mp = CACHES["menstrual"]
        days = (json.loads(mp.read_text(encoding="utf-8")) if mp.exists() else {}).get("days") or {}
        for k in sorted(days, reverse=True):
            ds = (days[k] or {}).get("daySummary") or {}
            if ds.get("startDate") == last.isoformat() and ds.get("predictedCycleLength"):
                return last + timedelta(days=int(ds["predictedCycleLength"])), "Garmin"
    except Exception:
        pass
    return last + timedelta(days=n), "a typical cycle"


def period_hint(upto=None):
    """Plain text shown next to the start-date box: last start and predicted next one."""
    last = last_period_start(upto)
    if last is None:
        return "No earlier period found, so leave the box blank if it started today."
    t = f"Your last period started {last:%b %d, %Y}."
    pn = predicted_next_period(upto)
    if pn:
        t += f" Predicted next start: {pn[0]:%b %d, %Y} ({pn[1]})."
    return t


def open_period_start(day):
    """Start of a period you logged here that has no end yet: a period day was logged within the last 14 days up to `day` and no 'not a period day'
    answer came after it. Returns that period's first logged day, or None."""
    if period_question_off():
        return None
    try:
        if not SYMPTOMS_CSV.exists():
            return None
        d = pd.read_csv(SYMPTOMS_CSV, dtype=str, keep_default_na=False)
        if "period" not in d:
            return None
        rows = []
        for x, p_ in zip(d["date"], d["period"]):
            try:
                rows.append((dt.datetime.strptime(x.strip(), "%Y-%m-%d").date(), p_.strip()))
            except ValueError:
                pass
        ones = [x for x, v in rows if v == "1" and x <= day]
        if not ones:
            return None
        ones = sorted(ones)
        last = ones[-1]
        zeros = [x for x, v in rows if v == "0"]
        if (day - last).days > 14 or any(last < z <= day for z in zeros):
            return None
        start = last                                    # walk back through logged period days (gaps of up to 6 days are the same period) until a "no" or a long gap
        for x in reversed(ones[:-1]):
            if (start - x).days > 6 or any(x < z < start for z in zeros):
                break
            start = x
        return start
    except Exception as ex:
        log(f"Could not look up an open period: {ex}")
        return None


def apply_period_end(start, end, upto):
    """You said the period that began on `start` ended on `end`: any day from start to end you have not answered is marked as a period day, and
    the day after the end is marked 'not a period day' (when it is not in the future and has no answer yet). Days you already answered stay as they are."""
    for k in range((end - start).days + 1):
        dk = (start + timedelta(days=k)).isoformat()
        if day_value("period", dk) == "":
            save_symptom_fields(dk, {"period": "1"})
    nxt = end + timedelta(days=1)
    if nxt <= upto and day_value("period", nxt.isoformat()) == "":
        save_symptom_fields(nxt.isoformat(), {"period": "0"})


def period_confirm_date(day):
    """The predicted start date to ask about on `day`: it is that date or up to 3 days after it, and no period day is logged from it on. Else None."""
    pn = predicted_next_period(day)
    if not pn:
        return None
    pd_ = pn[0]
    if not (0 <= (day - pd_).days <= 3):
        return None
    if day_value("period", pd_.isoformat()) == "1":
        return None
    try:
        if SYMPTOMS_CSV.exists():
            d = pd.read_csv(SYMPTOMS_CSV, dtype=str, keep_default_na=False)
            if "period" in d and any(p_.strip() == "1" and x.strip() >= pd_.isoformat() for x, p_ in zip(d["date"], d["period"])):
                return None
    except Exception:
        pass
    return pd_


def period_question_off():
    return (not TRACK_PERIOD) or PERIOD_OFF.exists()


def grab_when_visible(win, tries=0):
    """win.grab_set() fails while a window is still hidden (show_centered keeps it hidden for a moment): try again until it is on screen."""
    try:
        win.grab_set()
    except Exception:
        if tries < 60:
            try:
                win.after(50, lambda: grab_when_visible(win, tries + 1))
            except Exception:
                pass


def center_now(win, w, h):
    """For a window with a fixed size: open it in the middle of the screen at w x h."""
    try:
        x = max(0, (win.winfo_screenwidth() - w) // 2)
        y = max(0, (win.winfo_screenheight() - h) // 2)
        win.geometry(f"{w}x{h}+{x}+{y}")
    except Exception:
        pass


def show_centered(win):
    """For a window whose size depends on what is in it: keep it hidden until its contents are laid out, then show it in the middle of the screen
    (new windows otherwise open in the top left corner). Call it right after creating the window; it needs the window's event loop to run afterwards."""
    try:
        win.withdraw()
    except Exception:
        return

    def place(final=False):
        try:
            if not final:
                win.update()
            sw, sh = win.winfo_screenwidth(), win.winfo_screenheight()
            w, h = win.winfo_reqwidth(), win.winfo_reqheight()
            if final:
                w, h = max(w, win.winfo_width()), max(h, win.winfo_height())
            h = min(h, sh - 80)
            win.geometry(f"+{max(0, (sw - w) // 2)}+{max(0, (sh - h) // 2 - 20)}")
            if not final:
                win.deiconify()
                win.lift()
                win.after(150, lambda: place(True))
        except Exception:
            try:
                win.deiconify()
            except Exception:
                pass
    win.after(20, place)


def scroll_body(top, bg):
    """Content area for a popup that can be taller than a small screen: returns (body, footer). Put the questions in body; buttons go in footer,
    which always stays visible. A scrollbar appears only when the content is taller than the screen allows."""
    footer = tk.Frame(top, bg=bg)
    footer.pack(side="bottom", fill="x")
    outer = tk.Frame(top, bg=bg)
    outer.pack(side="top", fill="both", expand=True)
    canvas = tk.Canvas(outer, bg=bg, highlightthickness=0)
    bar = tk.Scrollbar(outer, orient="vertical", command=canvas.yview)
    body = tk.Frame(canvas, bg=bg)
    canvas.create_window((0, 0), window=body, anchor="nw")
    canvas.configure(yscrollcommand=bar.set)
    canvas.pack(side="left", fill="both", expand=True)

    def sync(_e=None):
        try:
            canvas.configure(scrollregion=canvas.bbox("all"))
            need = body.winfo_reqheight()
            limit = max(300, top.winfo_screenheight() - 220)
            canvas.configure(width=body.winfo_reqwidth(), height=min(need, limit))
            if need > limit:
                bar.pack(side="right", fill="y")
            else:
                bar.pack_forget()
        except Exception:
            pass
    body.bind("<Configure>", sync)

    def wheel(e):
        try:
            canvas.yview_scroll(int(-1 * (e.delta / 120)) if e.delta else (-1 if getattr(e, "num", 0) == 4 else 1), "units")
        except Exception:
            pass
    top.bind("<MouseWheel>", wheel)
    top.bind("<Button-4>", wheel)
    top.bind("<Button-5>", wheel)
    return body, footer


def ask_flare_checkin(parent, force=False):
    """Once a day, one small window: are you in a flare, and is your period happening? Answers are saved in symptoms.csv
    (flare = 1/0 and period = 1/0 for today; a period start date back-fills the days since).
    force=True (from Settings) asks both questions again, showing today's saved answers so they can be changed."""
    if not tk:
        return
    ask_flare = force or not flare_answered_today()
    ask_period = not period_question_off() and (force or not answered_today("period"))
    ask_hrv = force or not answered_today("hrv")
    ask_stab = force or not answered_today("stab")
    ask_nap = force or not answered_today("nap")
    ask_crash = force or not answered_today("pem")
    if not (ask_flare or ask_period or ask_hrv or ask_stab or ask_nap or ask_crash):
        return
    top = tk.Toplevel(parent)
    top.title("Change today's answers" if force else "How are you today?")
    show_centered(top)
    top.configure(bg="#12161c")
    top.resizable(False, False)
    BG_, FG_, MU_ = "#12161c", "white", "#8d96a3"
    win, footer = scroll_body(top, BG_)
    tk.Label(win, text=("Your answers for today are filled in. Change them and press Save; Skip leaves a question as it was." if force
                        else "Quick check-in. Answers are saved to symptoms.csv on your computer."),
             bg=BG_, fg=MU_, font=("Segoe UI", 9), justify="left", wraplength=420).pack(padx=20, pady=(14, 6), anchor="w")
    flare_v = tk.StringVar(value=today_value("flare") if force else "")
    period_v = tk.StringVar(value=today_value("period") if force else "")
    _lps = last_period_start()
    start_v = tk.StringVar(value=_lps.isoformat() if _lps else "")        # your last period start, never today's date
    confirm_v = tk.StringVar(value="")
    end_v = tk.StringVar(value="")
    _open = open_period_start(date.today())
    off_v = tk.IntVar(value=0)
    mood_v = tk.StringVar(value=today_value("mood") if force else "")
    disc_v = tk.StringVar(value=today_value("discharge") if force else "")
    sym_v = tk.StringVar(value=today_value("period_symptoms") if force else "")
    hrv_v = tk.StringVar(value=today_value("hrv") if force else "")
    stab_v = tk.StringVar(value=today_value("stab") if force else "")
    nap_v = tk.StringVar(value=today_value("nap") if force else "")
    crash_v = tk.StringVar(value=today_value("pem") if force else "")

    def radios(parent_, var, items):
        r = tk.Frame(parent_, bg=BG_)
        r.pack(anchor="w", padx=20, pady=(0, 8))
        for text, val in items:
            # tristatevalue: Tk draws every button in "mixed" state when the variable is empty (its default tristate value is ""), which made
            # Yes, No and Skip all look ticked. A value that never occurs turns that off, so only Skip shows as chosen.
            tk.Radiobutton(r, text=text, variable=var, value=val, tristatevalue="__never__", bg=BG_, fg=FG_, selectcolor="#1a2029",
                           activebackground=BG_, activeforeground=FG_, font=("Segoe UI", 10)).pack(side="left", padx=(0, 12))

    if ask_flare:
        tk.Label(win, text="Are you in a flare today?", bg=BG_, fg=FG_, font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=20)
        radios(win, flare_v, [("Yes", "1"), ("No", "0"), ("Skip", "")])
    if ask_hrv:
        tk.Label(win, text="Optional: your HRV from Visible this morning (ms)", bg=BG_, fg=MU_, font=("Segoe UI", 9)).pack(anchor="w", padx=20)
        tk.Entry(win, textvariable=hrv_v, width=10, font=("Segoe UI", 11)).pack(anchor="w", padx=20, pady=(0, 8))
    if ask_stab:
        tk.Label(win, text="Optional: your stability score from Visible this morning (1 to 5)", bg=BG_, fg=MU_, font=("Segoe UI", 9)).pack(anchor="w", padx=20)
        tk.Entry(win, textvariable=stab_v, width=10, font=("Segoe UI", 11)).pack(anchor="w", padx=20, pady=(0, 8))
    if ask_nap:
        tk.Label(win, text="Optional: did you nap today?", bg=BG_, fg=MU_, font=("Segoe UI", 9)).pack(anchor="w", padx=20)
        radios(win, nap_v, [("Yes", "1"), ("No", "0"), ("Skip", "")])
    if ask_crash:
        tk.Label(win, text="Optional: are you in a crash today? (a sudden drop in energy or wellbeing, from any cause)", bg=BG_, fg=MU_, font=("Segoe UI", 9)).pack(anchor="w", padx=20)
        radios(win, crash_v, [("Yes", "1"), ("No", "0"), ("Skip", "")])
    if ask_period:
        tk.Label(win, text="Is your period happening today? (spotting counts)", bg=BG_, fg=FG_, font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=20)
        radios(win, period_v, [("Yes", "1"), ("No", "0"), ("Skip", "")])
        _pc = period_confirm_date(date.today())
        if _pc is not None:
            tk.Label(win, text=f"Your period was predicted to start on {_pc:%b %d}. Did it?", bg=BG_, fg="#f2c14e",
                     font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=20)
            radios(win, confirm_v, [(f"Yes, it started {_pc:%b %d}", "1"), ("No, not yet", "0"), ("Skip", "")])
        tk.Label(win, text="If yes: the day this period STARTED (YYYY-MM-DD or MM/DD). Only that day and today are marked; you confirm the other days. " + period_hint(), bg=BG_, fg=MU_,
                 font=("Segoe UI", 9), justify="left", wraplength=440).pack(anchor="w", padx=20)
        tk.Entry(win, textvariable=start_v, width=14, font=("Segoe UI", 11)).pack(anchor="w", padx=20, pady=(0, 6))
        if _open is not None:
            tk.Label(win, text=f"Your period started {_open:%b %d} and has no end yet. Has it ended? Type the LAST day of bleeding "
                               "(YYYY-MM-DD or MM/DD), or leave blank if it is still going. Until you confirm an end, the dashboard assumes your usual length and marks those days as estimated:", bg=BG_, fg="#f2c14e", font=("Segoe UI", 9, "bold"),
                     justify="left", wraplength=440).pack(anchor="w", padx=20)
            tk.Entry(win, textvariable=end_v, width=14, font=("Segoe UI", 11)).pack(anchor="w", padx=20, pady=(0, 6))
        tk.Label(win, text="Optional: mood today (1 low to 5 great)", bg=BG_, fg=MU_, font=("Segoe UI", 9)).pack(anchor="w", padx=20)
        radios(win, mood_v, [("1", "1"), ("2", "2"), ("3", "3"), ("4", "4"), ("5", "5"), ("Skip", "")])
        tk.Label(win, text="Optional: discharge today", bg=BG_, fg=MU_, font=("Segoe UI", 9)).pack(anchor="w", padx=20)
        tk.OptionMenu(win, disc_v, "", "none or dry", "sticky", "creamy", "watery", "egg-white (clear, stretchy)").pack(anchor="w", padx=20, pady=(0, 6))
        tk.Label(win, text="Optional: cycle symptoms (cramps, bloating, headache...)", bg=BG_, fg=MU_, font=("Segoe UI", 9)).pack(anchor="w", padx=20)
        tk.Entry(win, textvariable=sym_v, width=34, font=("Segoe UI", 10)).pack(anchor="w", padx=20, pady=(0, 6))
        tk.Checkbutton(win, text="Don't ask about periods again", variable=off_v, bg=BG_, fg=MU_, selectcolor="#1a2029", activebackground=BG_,
                       activeforeground=MU_, font=("Segoe UI", 9)).pack(anchor="w", padx=20, pady=(0, 6))

    def save():
        today = date.today()
        try:
            if ask_hrv and hrv_v.get().strip():
                try:
                    hv_ = float(hrv_v.get().strip())
                except ValueError:
                    hv_ = None
                if hv_ is None or not (5 <= hv_ <= 300):
                    messagebox.showwarning("HRV", "Please type your HRV as a number of milliseconds, like 54.", parent=win)
                    return
                save_symptom_fields(today.isoformat(), {"hrv": f"{hv_:g}"})
            if ask_stab and stab_v.get().strip():
                try:
                    sv_ = float(stab_v.get().strip())
                except ValueError:
                    sv_ = None
                if sv_ is None or not (1 <= sv_ <= 5):
                    messagebox.showwarning("Stability", "Please type your stability score as a number from 1 to 5, like 3.", parent=win)
                    return
                save_symptom_fields(today.isoformat(), {"stab": f"{sv_:g}"})
            if ask_flare and flare_v.get() != "":
                save_symptom_fields(today.isoformat(), {"flare": flare_v.get()})
            if ask_nap and nap_v.get() != "":
                save_symptom_fields(today.isoformat(), {"nap": nap_v.get()})
            if ask_crash and crash_v.get() != "":
                save_symptom_fields(today.isoformat(), {"pem": crash_v.get()})
            ed = None
            if ask_period and end_v.get().strip():
                ed = parse_date_text(end_v.get())
                if ed is None or ed > today or (_open is not None and ed < _open):
                    messagebox.showwarning("Period end", "Please type the last day of your period like 2026-11-02 or 11/02. It cannot be in the future "
                                           "or before the day it started.", parent=win)
                    return
            if ask_period and confirm_v.get() == "1" and _pc is not None:
                save_symptom_fields(_pc.isoformat(), {"period": "1"})              # only the start day is marked
            elif ask_period and confirm_v.get() == "0" and _pc is not None and period_v.get() != "1":
                save_symptom_fields(_pc.isoformat(), {"period": "0"})
            if ask_period and period_v.get() == "1":
                sd = parse_date_text(start_v.get()) if start_v.get().strip() else today          # blank = it started today
                if sd is None or sd > today or (today - sd).days > 45:
                    messagebox.showwarning("Period start", "Please type the day this period started, like 2026-11-02 or 11/02. It has to be within the last 45 days. "
                                           "If it started today, type today's date.", parent=win)
                    return
                save_symptom_fields(sd.isoformat(), {"period": "1"})                    # the start day and today only: other days are confirmed by you
                save_symptom_fields(today.isoformat(), {"period": "1"})
            elif ask_period and period_v.get() == "0":
                save_symptom_fields(today.isoformat(), {"period": "0"})
            if ed is not None:
                apply_period_end(_open or ed, ed, today)
            if ask_period:
                extra = {k: v for k, v in (("mood", mood_v.get()), ("discharge", disc_v.get().split(" (")[0]), ("period_symptoms", sym_v.get().strip())) if v}
                if extra:
                    save_symptom_fields(today.isoformat(), extra)
            if ask_period and off_v.get():
                CACHE_DIR.mkdir(exist_ok=True)
                PERIOD_OFF.write_text("off")
                apply_settings()
        except Exception as ex:
            log(f"Could not save your check-in: {ex}")
        top.destroy()

    row = tk.Frame(footer, bg=BG_)
    row.pack(pady=(4, 16))
    tk.Button(row, text="Save", command=save, bg="#4a90d9", fg="white", relief="flat", padx=14, pady=4).pack(side="left", padx=6)
    tk.Button(row, text="Skip for now", command=top.destroy, padx=12, pady=4).pack(side="left", padx=6)
    top.transient(parent)
    grab_when_visible(top)
    parent.wait_window(top)


def day_value(col, key):
    """The saved answer for one symptoms.csv column on one date (YYYY-MM-DD), or '' if there is none."""
    try:
        if not SYMPTOMS_CSV.exists():
            return ""
        d = pd.read_csv(SYMPTOMS_CSV, dtype=str, keep_default_na=False)
        if col not in d:
            return ""
        v = d.loc[d["date"].str.strip() == key, col].astype(str).str.strip()
        return v[v != ""].iloc[-1] if (v != "").any() else ""
    except Exception:
        return ""


def period_run_start(day):
    """First day of the run of logged period days that includes `day` (or the day before it), else `day`."""
    try:
        if SYMPTOMS_CSV.exists():
            d = pd.read_csv(SYMPTOMS_CSV, dtype=str, keep_default_na=False)
            if "period" in d:
                on = set()
                for x, p_ in zip(d["date"], d["period"]):
                    try:
                        if p_.strip() == "1":
                            on.add(dt.datetime.strptime(x.strip(), "%Y-%m-%d").date())
                    except ValueError:
                        pass                                    # a row with a bad date is skipped, not fatal
                cur = day if day in on else day - timedelta(days=1)
                if cur in on:
                    while cur - timedelta(days=1) in on:
                        cur -= timedelta(days=1)
                    return cur
    except Exception as ex:
        log(f"Could not look up a period start: {ex}")
    return day


def garmin_day_facts(key):
    """What Garmin's saved data says for one date: {'sleep': record or None, 'period': text or '', 'hrv': number or None}. All read from the cache files."""
    out = {"sleep": None, "period": "", "hrv": None}
    try:
        sp = CACHES["sleep"]
        r = (json.loads(sp.read_text(encoding="utf-8")) if sp.exists() else {}).get(key)
        if r and r.get("onset_ms") and r.get("offset_ms"):
            out["sleep"] = r
    except Exception:
        pass
    try:
        hp = CACHES["hrv"]
        v = ((json.loads(hp.read_text(encoding="utf-8")) if hp.exists() else {}).get(key) or {}).get("hrv")
        out["hrv"] = float(v) if v not in (None, "") else None
    except Exception:
        pass
    try:
        mp = CACHES["menstrual"]
        ds = (((json.loads(mp.read_text(encoding="utf-8")) if mp.exists() else {}).get("days") or {}).get(key) or {}).get("daySummary") or {}
        if ds.get("startDate"):
            a = dt.datetime.strptime(ds["startDate"], "%Y-%m-%d").date()
            k = dt.datetime.strptime(key, "%Y-%m-%d").date()
            ln = int(ds.get("periodLength") or 0)
            inside = ln > 0 and 0 <= (k - a).days < ln
            out["period"] = (f"period day {(k - a).days + 1} (started {a:%b %d})" if inside
                             else f"not a period day (cycle day {ds.get('dayInCycle', '?')}, last period started {a:%b %d})")
    except Exception:
        pass
    return out


def edit_past_day(parent):
    """Settings: pick one of the last 7 days, then change that day's flare, sleep times, period/mood and HRV answers. Each section shows what Garmin
    has for that day and a button to go back to it (this clears your own answer for that section)."""
    if not tk:
        return
    BG_, FG_, MU_ = "#12161c", "white", "#8d96a3"
    today = date.today()
    days = [today - timedelta(days=i) for i in range(7)]
    names = [f"{x:%a %b %d}" + (" (today)" if x == today else "") for x in days]
    pick = tk.Toplevel(parent)
    pick.title("Change an earlier day")
    show_centered(pick)
    pick.configure(bg=BG_)
    pick.resizable(False, False)
    tk.Label(pick, text="Which day?", bg=BG_, fg=FG_, font=("Segoe UI", 10, "bold")).pack(padx=20, pady=(14, 4), anchor="w")
    sel = tk.StringVar(value=names[1])
    tk.OptionMenu(pick, sel, *names).pack(padx=20, anchor="w")
    chosen = {}

    def nxt():
        chosen["day"] = days[names.index(sel.get())]
        pick.destroy()
    tk.Button(pick, text="Next", command=nxt, font=("Segoe UI", 10, "bold"), padx=14, pady=4).pack(padx=20, pady=14, anchor="w")
    pick.transient(parent)
    grab_when_visible(pick)
    parent.wait_window(pick)
    if "day" not in chosen:
        return
    D = chosen["day"]
    key = D.isoformat()
    G = garmin_day_facts(key)
    top = tk.Toplevel(parent)
    top.title(f"Change {D:%a %b %d}")
    show_centered(top)
    top.configure(bg=BG_)
    top.resizable(False, False)
    win, footer = scroll_body(top, BG_)
    tk.Label(win, text=f"{D:%A, %B %d}", font=("Segoe UI", 13, "bold"), bg=BG_, fg=FG_).pack(padx=20, pady=(14, 2), anchor="w")
    tk.Label(win, text="Your answers are filled in. Under each question is what Garmin has for that day; Use Garmin data drops your answer for that section.",
             bg=BG_, fg=MU_, font=("Segoe UI", 9), justify="left", wraplength=430).pack(padx=20, pady=(0, 6), anchor="w")
    state = tk.Label(win, text="", bg=BG_, fg="#7bd88f", font=("Segoe UI", 9))

    def sect(title):
        tk.Frame(win, bg="#2a323d", height=1).pack(fill="x", padx=20, pady=6)
        tk.Label(win, text=title, bg=BG_, fg=FG_, font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=20)

    def note(txt):
        tk.Label(win, text=txt, bg=BG_, fg=MU_, font=("Segoe UI", 9), justify="left", wraplength=430).pack(anchor="w", padx=20, pady=(0, 3))

    def radios(var, items):
        r = tk.Frame(win, bg=BG_)
        r.pack(anchor="w", padx=20, pady=(0, 4))
        for text, val in items:
            tk.Radiobutton(r, text=text, variable=var, value=val, tristatevalue="__never__", bg=BG_, fg=FG_, selectcolor="#1a2029", activebackground=BG_,
                           activeforeground=FG_, font=("Segoe UI", 10)).pack(side="left", padx=(0, 12))

    def entry(var, width):
        tk.Entry(win, textvariable=var, width=width, font=("Segoe UI", 11)).pack(anchor="w", padx=20, pady=(0, 4))

    saved = {c: day_value(c, key) for c in ("flare", "nap", "pem", "period", "mood", "discharge", "period_symptoms", "hrv", "stab", "bed", "wake", "sleep_h")}
    # flare
    sect("Were you in a flare?")
    flare_v = tk.StringVar(value=saved["flare"])
    radios(flare_v, [("Yes", "1"), ("No", "0"), ("Not answered", "")])
    note("Garmin has no flare data; the dashboard works it out from your HRV, resting heart rate and what you log.")
    sect("Optional: did you nap?")
    nap_v = tk.StringVar(value=saved["nap"])
    radios(nap_v, [("Yes", "1"), ("No", "0"), ("Not answered", "")])
    sect("Optional: were you in a crash? (a sudden drop in energy or wellbeing, from any cause)")
    crash_v = tk.StringVar(value=saved["pem"])
    radios(crash_v, [("Yes", "1"), ("No", "0"), ("Not answered", "")])
    # sleep
    sect(f"Sleep (the night that ended on the morning of {D:%b %d})")
    gs = G["sleep"]
    on = off = None
    if gs:
        on = dt.datetime.fromtimestamp(gs["onset_ms"] / 1000, tz=dt.timezone.utc).replace(tzinfo=None)
        off = dt.datetime.fromtimestamp(gs["offset_ms"] / 1000, tz=dt.timezone.utc).replace(tzinfo=None)
        note(f"Garmin: {fmt12(on)} to {fmt12(off)}, {(gs.get('asleep_s') or 0) / 3600.0:.1f} h asleep.")
    else:
        note("Garmin has no sleep saved for this night.")
    has_fix = bool(saved["bed"] or saved["wake"] or saved["sleep_h"])
    bed_v = tk.StringVar(value=saved["bed"] or (fmt12(on) if on else ""))
    wake_v = tk.StringVar(value=saved["wake"] or (fmt12(off) if off else ""))
    hrs_v = tk.StringVar(value=saved["sleep_h"])
    init_sleep = (bed_v.get(), wake_v.get(), hrs_v.get())
    tk.Label(win, text="Went to bed (e.g. 7:00 PM)   |   Woke up (e.g. 6:30 AM)   |   Hours actually slept (optional, 0 = no sleep)", bg=BG_, fg=MU_, font=("Segoe UI", 9)).pack(anchor="w", padx=20)
    rw = tk.Frame(win, bg=BG_)
    rw.pack(anchor="w", padx=20, pady=(0, 4))
    for v_, w_ in ((bed_v, 8), (wake_v, 8), (hrs_v, 8)):
        tk.Entry(rw, textvariable=v_, width=w_, font=("Segoe UI", 11)).pack(side="left", padx=(0, 10))

    def use_garmin_sleep():
        save_sleep_correction(key, "", "", "")
        bed_v.set(fmt12(on) if on else "")
        wake_v.set(fmt12(off) if off else "")
        hrs_v.set("")
        init = (bed_v.get(), wake_v.get(), "")
        init_sleep_box[:] = [init]
        state.config(text="Sleep: using Garmin's times again.")
    init_sleep_box = [init_sleep]
    if gs or has_fix:
        tk.Button(win, text="Use Garmin data", command=use_garmin_sleep, padx=10, pady=2).pack(anchor="w", padx=20, pady=(0, 4))
    # period and mood (hidden while cycle data is switched off)
    cycle_on = not period_question_off()
    _pc = None
    confirm_v = tk.StringVar(value="")
    period_v = tk.StringVar(value=saved["period"])
    start_v = tk.StringVar(value="")
    end_v = tk.StringVar(value="")
    _open = open_period_start(D) if cycle_on else None
    mood_v = tk.StringVar(value=saved["mood"])
    sym_v = tk.StringVar(value=saved["period_symptoms"])
    if cycle_on:
        sect("Period, mood and cycle notes")
        note("Garmin: " + (G["period"] if G["period"] else "no cycle information saved for this day."))
        radios(period_v, [("Period day", "1"), ("Not a period day", "0"), ("Not answered", "")])
        _pc = period_confirm_date(D)
        if _pc is not None:
            tk.Label(win, text=f"Your period was predicted to start on {_pc:%b %d}. Did it?", bg=BG_, fg="#f2c14e",
                     font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=20)
            radios(confirm_v, [(f"Yes, it started {_pc:%b %d}", "1"), ("No, not yet", "0"), ("Skip", "")])
        tk.Label(win, text="If a period day: the day it STARTED (YYYY-MM-DD or MM/DD). Only that day and this day are marked; you confirm the other days. " + period_hint(D), bg=BG_, fg=MU_, font=("Segoe UI", 9),
                 justify="left", wraplength=430).pack(anchor="w", padx=20)
        _lps = last_period_start(D)
        start_v.set(_lps.isoformat() if _lps else "")
        entry(start_v, 14)
        if _open is not None:
            tk.Label(win, text=f"A period started {_open:%b %d} and has no end yet. Has it ended? Type the LAST day of bleeding "
                               "(YYYY-MM-DD or MM/DD), or leave blank if it is still going. Until you confirm an end, the dashboard assumes your usual length and marks those days as estimated:", bg=BG_, fg="#f2c14e", font=("Segoe UI", 9, "bold"),
                     justify="left", wraplength=430).pack(anchor="w", padx=20)
            entry(end_v, 14)
        tk.Label(win, text="Mood (1 low to 5 great)", bg=BG_, fg=MU_, font=("Segoe UI", 9)).pack(anchor="w", padx=20)
        radios(mood_v, [("1", "1"), ("2", "2"), ("3", "3"), ("4", "4"), ("5", "5"), ("None", "")])
        tk.Label(win, text="Cycle symptoms (cramps, bloating, headache...)", bg=BG_, fg=MU_, font=("Segoe UI", 9)).pack(anchor="w", padx=20)
        entry(sym_v, 36)

        def use_garmin_period():
            save_symptom_fields(key, {"period": ""})
            period_v.set("")
            state.config(text="Period: your answer for this day was removed, so Garmin's cycle data is used.")
        if G["period"] or saved["period"]:
            tk.Button(win, text="Use Garmin data", command=use_garmin_period, padx=10, pady=2).pack(anchor="w", padx=20, pady=(0, 4))
    # hrv
    sect("HRV from Visible (ms)")
    note("Garmin: " + (f"{G['hrv']:.0f} ms" if G["hrv"] is not None else "your watch has no HRV for this day."))
    hrv_v = tk.StringVar(value=saved["hrv"])
    entry(hrv_v, 10)

    def use_garmin_hrv():
        save_symptom_fields(key, {"hrv": ""})
        hrv_v.set("")
        state.config(text="HRV: your number was removed, so Garmin's reading is used.")
    if G["hrv"] is not None:
        tk.Button(win, text="Use Garmin data", command=use_garmin_hrv, padx=10, pady=2).pack(anchor="w", padx=20, pady=(0, 4))
    sect("Stability score from Visible (1 to 5)")
    stab_v = tk.StringVar(value=saved["stab"])
    entry(stab_v, 10)
    state.pack(anchor="w", padx=20, pady=(6, 0))

    def save():
        try:
            hv = hrv_v.get().strip()
            if hv:
                try:
                    hvf = float(hv)
                except ValueError:
                    hvf = None
                if hvf is None or not (5 <= hvf <= 300):
                    messagebox.showwarning("HRV", "Please type your HRV as a number of milliseconds, like 54.", parent=win)
                    return
            sv = stab_v.get().strip()
            if sv:
                try:
                    svf = float(sv)
                except ValueError:
                    svf = None
                if svf is None or not (1 <= svf <= 5):
                    messagebox.showwarning("Stability", "Please type your stability score as a number from 1 to 5, like 3.", parent=win)
                    return
            bed, wake, hrs = no_sleep_night(bed_v.get().strip(), wake_v.get().strip(), hrs_v.get().strip())
            sleep_changed = (bed, wake, hrs) != init_sleep_box[0]
            if sleep_changed:
                if bed and wake and not (parse_clock(bed) and parse_clock(wake)):
                    messagebox.showwarning("Sleep times", "Please type times like 2:30 AM or 7:00 PM.", parent=win)
                    return
                if bool(bed) != bool(wake):
                    messagebox.showwarning("Sleep times", "Enter both a bed time and a wake time, or clear both and enter only the hours.", parent=win)
                    return
                if hrs:
                    try:
                        if not 0 <= float(hrs) <= 24:
                            raise ValueError
                    except ValueError:
                        messagebox.showwarning("Sleep hours", "Hours slept should be a number such as 4.5, or 0 for no sleep.", parent=win)
                        return
            sd = None
            ed = None
            if cycle_on and end_v.get().strip():
                ed = parse_date_text(end_v.get())
                if ed is None or ed > D or (_open is not None and ed < _open):
                    messagebox.showwarning("Period end", "Please type the last day of the period like 2026-11-02 or 11/02. It cannot be after this day "
                                           "or before the day it started.", parent=win)
                    return
            if period_v.get() == "1" and saved["period"] != "1":
                sd = parse_date_text(start_v.get()) if start_v.get().strip() else D           # blank = it started on this day
                if sd is None or sd > D or (D - sd).days > 45:
                    messagebox.showwarning("Period start", "Please type the day this period started, like 2026-11-02 or 11/02. It has to be up to 45 days before this day. "
                                           "If it started on this day, type this day's date.", parent=win)
                    return
            fields = {}
            if flare_v.get() != saved["flare"]:
                fields["flare"] = flare_v.get()
            if nap_v.get() != saved["nap"]:
                fields["nap"] = nap_v.get()
            if crash_v.get() != saved["pem"]:
                fields["pem"] = crash_v.get()
            if hv != saved["hrv"]:
                fields["hrv"] = f"{float(hv):g}" if hv else ""
            if sv != saved["stab"]:
                fields["stab"] = f"{float(sv):g}" if sv else ""
            if mood_v.get() != saved["mood"]:
                fields["mood"] = mood_v.get()
            if sym_v.get().strip() != saved["period_symptoms"]:
                fields["period_symptoms"] = sym_v.get().strip()
            if period_v.get() != saved["period"] and period_v.get() != "1":
                fields["period"] = period_v.get()
            if confirm_v.get() == "1" and _pc is not None:
                save_symptom_fields(_pc.isoformat(), {"period": "1"})                 # only the predicted start day is marked
            elif confirm_v.get() == "0" and _pc is not None and period_v.get() != "1":
                save_symptom_fields(_pc.isoformat(), {"period": "0"})
            if fields:
                save_symptom_fields(key, fields)
            if sd is not None:
                save_symptom_fields(sd.isoformat(), {"period": "1"})                  # the start day and this day only: other days are confirmed by you
                save_symptom_fields(key, {"period": "1"})
            if ed is not None:
                apply_period_end(_open or ed, ed, D)
            if sleep_changed:
                save_sleep_correction(key, bed, wake, hrs)
        except Exception as ex:
            log(f"Could not save the earlier day: {ex}")
            messagebox.showerror("Change an earlier day", f"Could not save: {ex}", parent=win)
            return
        top.destroy()
    row = tk.Frame(footer, bg=BG_)
    row.pack(pady=(8, 16))
    tk.Button(row, text="Save", command=save, bg="#4a90d9", fg="white", relief="flat", padx=14, pady=4).pack(side="left", padx=6)
    tk.Button(row, text="Cancel", command=top.destroy, padx=12, pady=4).pack(side="left", padx=6)
    top.transient(parent)
    grab_when_visible(top)
    parent.wait_window(top)


def ask_sleep_correction(parent, raw):
    """Optional popup about the most recent night: Garmin's sleep times are not always right, so you can replace them."""
    if not tk:
        return
    last = last_garmin_sleep(raw)
    if not last:
        return
    d, r = last
    try:
        done = set(SLEEP_CHECKED.read_text().split()) if SLEEP_CHECKED.exists() else set()
    except OSError:
        done = set()
    if d in done or d in load_sleep_overrides():
        return
    sleep_popup(parent, d, r, later=True)


def sleep_popup(parent, d, r, later=True):
    """The sleep-times popup for one night (d = the day you woke up, r = Garmin's record). later=False is the Settings version for any past
    night: your saved correction, if there is one, is filled in instead of Garmin's times, and there is no 'Ask me later' button."""
    utc = dt.timezone.utc
    on = dt.datetime.fromtimestamp(r["onset_ms"] / 1000, tz=utc).replace(tzinfo=None)
    off = dt.datetime.fromtimestamp(r["offset_ms"] / 1000, tz=utc).replace(tzinfo=None)
    asleep = (r.get("asleep_s") or 0) / 3600.0
    win = tk.Toplevel(parent)
    win.title("Check last sleep" if later else "Correct a night's sleep")
    show_centered(win)
    win.configure(bg="#12161c")
    win.resizable(False, False)
    tk.Label(win, text=f"Garmin recorded your sleep ending {off:%a %b %d} as {fmt12(on)} to {fmt12(off)}, "
                       f"{asleep:.1f} hours asleep.\nWatch sleep times are not always right. Is that about right?",
             bg="#12161c", fg="white", font=("Segoe UI", 10), justify="left").pack(padx=20, pady=(16, 8))
    _ov = {} if later else load_sleep_overrides().get(d, {})
    _t = lambda c: fmt12(c) if hasattr(c, "hour") else (str(c) if c else "")
    vals = {"bed": tk.StringVar(value=_t(_ov.get("bed")) or fmt12(on)), "wake": tk.StringVar(value=_t(_ov.get("wake")) or fmt12(off)),
            "hrs": tk.StringVar(value=(f"{_ov['sleep_h']:g}" if _ov.get("sleep_h") is not None else ""))}
    for key, label in (("bed", "Went to bed (e.g. 2:30 AM)"), ("wake", "Woke up (e.g. 10:00 AM)"),
                       ("hrs", "Hours you actually slept (optional, e.g. 4.5; type 0 if you did not sleep)")):
        tk.Label(win, text=label, bg="#12161c", fg="#8d96a3", font=("Segoe UI", 9)).pack(anchor="w", padx=20)
        tk.Entry(win, textvariable=vals[key], width=16, font=("Segoe UI", 11)).pack(anchor="w", padx=20, pady=(0, 6))
    result = {"saved": False}

    def mark_checked():
        try:
            CACHE_DIR.mkdir(exist_ok=True)
            with open(SLEEP_CHECKED, "a") as fh:
                fh.write(d + "\n")
        except OSError:
            pass

    def save():
        bed, wake, hrs = no_sleep_night(vals["bed"].get().strip(), vals["wake"].get().strip(), vals["hrs"].get().strip())
        if bed and wake and not (parse_clock(bed) and parse_clock(wake)):
            messagebox.showwarning("Sleep times", "Please type times like 2:30 AM or 10:00 AM.", parent=win)
            return
        if bool(bed) != bool(wake):
            messagebox.showwarning("Sleep times", "Enter both a bed time and a wake time, or clear both and enter only the hours.", parent=win)
            return
        if hrs:
            try:
                if not 0 <= float(hrs) <= 24:
                    raise ValueError
            except ValueError:
                messagebox.showwarning("Sleep hours", "Hours slept should be a number such as 4.5, or 0 for no sleep.", parent=win)
                return
        try:
            save_sleep_correction(d, bed, wake, hrs)
            result["saved"] = True
        except Exception as ex:
            log(f"Could not save the sleep correction: {ex}")
        win.destroy()

    def keep():
        mark_checked()
        win.destroy()

    row = tk.Frame(win, bg="#12161c")
    row.pack(pady=(6, 16))
    tk.Button(row, text="Save my correction", command=save, bg="#4a90d9", fg="white", relief="flat", padx=12, pady=4).pack(side="left", padx=6)
    if later:
        tk.Button(row, text="Garmin is right", command=keep, padx=12, pady=4).pack(side="left", padx=6)
    tk.Button(row, text="Ask me later" if later else "Cancel", command=win.destroy, padx=12, pady=4).pack(side="left", padx=6)
    win.transient(parent)
    grab_when_visible(win)
    parent.wait_window(win)


SINGLE_INSTANCE_PORT = 47931          # local-only port used as a "this app is already running" marker (nothing is sent over it)
_instance_lock = None


# ------------------------------------------------------------------- updates
UPDATE_BASE = "https://raw.githubusercontent.com/axlekitty/POTSzilla/main/"
UPDATE_NAME_RE = re.compile(r"^POTSzilla_dashboard_(\d+)\.(\d+)\.(\d+)\.pyw$")


def _ver_tuple(v):
    m = re.fullmatch(r"\s*(\d+)\.(\d+)\.(\d+)\s*", str(v))
    return tuple(int(x) for x in m.groups()) if m else None


def parse_latest(text):
    """latest.txt holds two lines: the newest version, then the script's file name. Returns (version, file name) or None if it is not
    exactly that. The file name must be the usual POTSzilla_dashboard_x.y.z.pyw and match the version, so nothing else can be fetched."""
    lines = [x.strip() for x in str(text).strip().splitlines() if x.strip()]
    if len(lines) < 2:
        return None
    ver, name = lines[0], lines[1]
    m = UPDATE_NAME_RE.match(name)
    if not _ver_tuple(ver) or not m or tuple(int(x) for x in m.groups()) != _ver_tuple(ver):
        return None
    return ver, name


def fetch_text(url, limit=3_000_000, timeout=6):
    req = urllib.request.Request(url, headers={"User-Agent": "PotsZilla-update-check"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read(limit + 1).decode("utf-8")


def check_for_update(timeout=6):
    """Returns (version, file name) if GitHub lists a newer version than this one, else None. Any failure (offline, blocked, odd file) returns None."""
    try:
        got = parse_latest(fetch_text(UPDATE_BASE + "latest.txt", 2000, timeout))
        if got and _ver_tuple(got[0]) > _ver_tuple(VERSION):
            return got
    except Exception as ex:
        log(f"Update check skipped: {ex}")
    return None


def verify_update_source(src, ver):
    """True only if the downloaded text is valid Python that declares exactly VERSION = "<ver>"."""
    import ast
    try:
        ast.parse(src)
    except SyntaxError:
        return False
    return re.search(r'^VERSION = "%s"\s*$' % re.escape(ver), src, re.M) is not None


def download_update(ver, name, folder=None):
    """Downloads the new script next to this one. Never overwrites a file, and never touches garmin_cache. Returns the saved path."""
    if parse_latest(f"{ver}\n{name}") is None:
        raise ValueError("unexpected file name")
    folder = Path(folder) if folder else HERE
    dest = folder / name
    if dest.exists():
        raise FileExistsError(f"{name} is already in this folder")
    src = fetch_text(UPDATE_BASE + name, 6_000_000, 30)
    if len(src) > 6_000_000 or not verify_update_source(src, ver):
        raise ValueError("the downloaded file did not look right, so it was not saved")
    tmp = folder / (name + ".part")
    tmp.write_text(src, encoding="utf-8", newline="\n")
    os.replace(tmp, dest)
    return dest


def old_scripts_dir(folder):
    """Where old scripts go: a folder you already have called "Old Scripts" or "old_versions", otherwise old_versions is made."""
    folder = Path(folder)
    for n in ("Old Scripts", "old_versions"):
        if (folder / n).is_dir():
            return folder / n
    return folder / "old_versions"


def archive_old_script(script, folder=None):
    """Moves the running script into an old_versions folder next to it (never overwriting anything there) so only the new version is left in
    the main folder. Returns the archived path, or None if it could not be moved. The script is already loaded in memory, so moving it is safe."""
    import shutil
    script = Path(script)
    if not script.is_file():
        return None
    try:
        arch = old_scripts_dir(Path(folder) if folder else script.parent)
        arch.mkdir(exist_ok=True)
        dest = arch / script.name
        n = 1
        while dest.exists():
            dest = arch / f"{script.stem} ({n}){script.suffix}"
            n += 1
        shutil.move(str(script), str(dest))
        return dest
    except Exception as ex:
        log(f"Could not archive the old version: {ex}")
        return None


def tidy_old_versions(folder=None):
    """At start-up: older POTSzilla_dashboard_x.y.z.pyw files sitting next to this script are moved into an old_versions folder, so one version is
    left in the main folder. If this script has the official name, it is the one that stays and every lower version is moved. If it has another
    name (a test copy, say), the highest official version already in the folder stays, so the folder never ends up with no app in it. Only
    files with exactly the official name are moved; nothing is deleted or overwritten, and garmin_cache, your data files and anything else are
    left alone. Returns the list of names moved."""
    import shutil
    moved = []
    try:
        me_path = Path(__file__).resolve()
        folder = Path(folder) if folder else me_path.parent
        found = []
        for f in sorted(folder.iterdir()):
            m = UPDATE_NAME_RE.match(f.name)
            if m and f.is_file():
                found.append((tuple(int(x) for x in m.groups()), f))
        if UPDATE_NAME_RE.match(me_path.name):
            keep = _ver_tuple(VERSION)                       # this script is the one that stays
        elif found:
            keep = max(v for v, _ in found)                  # a renamed copy: keep the highest official version that is already here
        else:
            return moved
        for v, f in found:
            if v >= keep or f.resolve() == me_path:
                continue
            arch = old_scripts_dir(folder)
            arch.mkdir(exist_ok=True)
            dest = arch / f.name
            n = 1
            while dest.exists():
                dest = arch / f"{f.stem} ({n}){f.suffix}"
                n += 1
            shutil.move(str(f), str(dest))
            moved.append(f.name)
    except Exception as ex:
        log(f"Could not tidy old versions: {ex}")
    if moved:
        log("Moved older versions into " + old_scripts_dir(folder).name + ": " + ", ".join(moved))
    return moved


def _unique(dest):
    n = 1
    out = dest
    while out.exists():
        out = dest.with_name(f"{dest.stem} ({n}){dest.suffix}")
        n += 1
    return out


def _merge_dir(src, dst, dup):
    """Moves everything in src into dst without overwriting. An item that already exists in dst stays there; the copy from src goes into dup
    (a folder of leftovers, so nothing is deleted). Two folders with the same name are merged item by item."""
    import shutil
    for it in sorted(src.iterdir()):
        tgt = dst / it.name
        if not tgt.exists():
            shutil.move(str(it), str(tgt))
        elif it.is_dir() and tgt.is_dir() and not it.is_symlink() and not tgt.is_symlink() and it.name.lower() != "tokens":   # login files stay together: never mixed
            _merge_dir(it, tgt, dup / it.name)
        else:
            dup.mkdir(parents=True, exist_ok=True)
            shutil.move(str(it), str(_unique(dup / it.name)))
    try:
        src.rmdir()
    except OSError:
        pass


def tidy_nested_cache(cache=None):
    """Older versions could leave a garmin_cache folder INSIDE garmin_cache (and a second tokens folder in it). This folds the inner one into the
    outer one: files that are only in the inner folder move up; anything that exists in both stays where it is in the outer folder and the inner
    copy goes to garmin_cache/Old duplicates. Nothing is deleted, and your saved data, settings and login in the outer folder are not changed."""
    cache = Path(cache) if cache else CACHE_DIR
    moved = False
    try:
        def flatten(d):
            nonlocal moved
            child = d / "garmin_cache"
            if child.is_dir() and not child.is_symlink():
                flatten(child)
                _merge_dir(child, d, cache / "Old duplicates")
                moved = True
        flatten(cache)
    except Exception as ex:
        log(f"Could not tidy the nested garmin_cache folder: {ex}")
    if moved:
        log("Folded a garmin_cache folder found inside garmin_cache into the outer one (duplicates kept in Old duplicates).")
    return moved


def visible_keys(df):
    return set(zip(df["observation_date"].str.strip(), df["tracker_name"].str.strip(), df["tracker_category"].str.strip()))


VISIBLE_REPORT_DIR = "Visible reports"


def collect_visible_reports(folder=None):
    """Visible's monthly Health Summary PDFs (Visible_Health_Summary*.pdf) found in the main folder are moved into a 'Visible reports' folder
    (nothing is deleted or opened) and every report kept there is returned, newest first, as [(label, relative path)]."""
    import shutil
    out = []
    try:
        folder = Path(folder) if folder else HERE
        arch = folder / VISIBLE_REPORT_DIR
        for f in sorted(folder.glob("*.pdf")):
            if f.name.lower().startswith("visible_health_summary"):
                arch.mkdir(exist_ok=True)
                shutil.move(str(f), str(_unique(arch / f.name)))
                log(f"Moved {f.name} into '{VISIBLE_REPORT_DIR}'.")
        for fo in (visible_outside_folders() if folder == HERE else []):          # Phone Link / last-used folder: COPY only, the original stays where it is
            for f in sorted(fo.glob("*.pdf")):
                if f.name.lower().startswith("visible_health_summary"):
                    arch.mkdir(exist_ok=True)
                    if not any(o.name == f.name and o.stat().st_size == f.stat().st_size for o in arch.glob("*.pdf")):
                        shutil.copy2(str(f), str(_unique(arch / f.name)))
                        log(f"Copied {f.name} from {fo} into '{VISIBLE_REPORT_DIR}' (the original was left where it is).")
        items = []
        if arch.is_dir():
            for f in arch.glob("*.pdf"):
                m = re.search(r"(\d{4})-(\d{1,2})-(\d{1,2})", f.name)
                try:
                    d = dt.date(int(m.group(1)), int(m.group(2)), int(m.group(3))) if m else dt.date.fromtimestamp(f.stat().st_mtime)
                except Exception:
                    d = dt.date.fromtimestamp(f.stat().st_mtime)
                items.append((d, f.stat().st_mtime, f))
        for d, _, f in sorted(items, key=lambda t: (t[0], t[1]), reverse=True):
            out.append((f"{d:%d %b %Y}", f"{VISIBLE_REPORT_DIR}/{f.name}"))
    except Exception as ex:
        log(f"Could not look for Visible reports: {ex}")
    return out


def _vis_chart(series, title, unit, color, limit=None, bars=False, fixed=None):
    """One of the Visible tab's charts: Visible's own daily numbers drawn as an inline SVG (hover a point for the date and value)."""
    s_ = series.dropna()
    if len(s_) < 2:
        return ""
    W, H, L, R, T, B = 760.0, 190.0, 44.0, 14.0, 12.0, 26.0
    x0, x1 = s_.index[0], s_.index[-1]
    span = max((x1 - x0).days, 1)
    lim = None if limit is None else limit.dropna()
    top = max(float(s_.max()), float(lim.max()) if lim is not None and len(lim) else 0.0)
    lo = 0.0 if bars else float(s_.min())
    if fixed:
        lo, top = fixed
    else:
        pad = (top - lo) * 0.12 or 1.0
        top, lo = top + pad, (lo if bars else lo - pad)
    X = lambda d: L + (d - x0).days / span * (W - L - R)
    Y = lambda v: T + (1 - (v - lo) / ((top - lo) or 1.0)) * (H - T - B)
    out = [f"<svg viewBox='0 0 {W:.0f} {H:.0f}' style='width:100%;height:auto;display:block' role='img' aria-label='{_esc(title)}'>"]
    rng_ = top - lo
    step = 1.0 if (fixed and rng_ <= 6) else next((m_ * 10 ** e_ for e_ in range(-1, 5) for m_ in (1, 2, 2.5, 5) if rng_ / (m_ * 10 ** e_) <= 5), rng_ / 4)     # round tick values
    ticks = []
    v_ = math.ceil(lo / step - 1e-9) * step
    while v_ <= top + 1e-9:
        ticks.append(v_)
        v_ += step
    for v in ticks:
        out.append(f"<line x1='{L}' x2='{W - R}' y1='{Y(v):.1f}' y2='{Y(v):.1f}' stroke='#2a3140' stroke-width='1'/>"
                   f"<text x='{L - 6}' y='{Y(v) + 4:.1f}' text-anchor='end' font-size='11' fill='#8d96a3'>{v:.0f}</text>")
    if span <= 100:         # dates along the bottom: about 7 evenly spaced days, the last one always today's end
        every = max(1, round(span / 6))
        ds = [x1 - pd.Timedelta(days=every * i) for i in range(0, span // every + 1)]
        for d_ in ds:
            out.append(f"<line x1='{X(d_):.1f}' x2='{X(d_):.1f}' y1='{H - B}' y2='{H - B + 4}' stroke='#8d96a3'/>"
                       f"<text x='{min(max(X(d_), L + 14), W - R - 14):.1f}' y='{H - 8}' text-anchor='middle' font-size='11' fill='#8d96a3'>{d_:%d %b}</text>")
    m = x0.replace(day=1) + pd.DateOffset(months=1)
    while m <= x1 and span > 100:
        out.append(f"<text x='{X(m):.1f}' y='{H - 8}' text-anchor='middle' font-size='11' fill='#8d96a3'>{m:%b}</text>")
        m += pd.DateOffset(months=max(1, span // 150 + 1) if span > 200 else 1)
    if lim is not None and len(lim):
        pts = " ".join(f"{X(d):.1f},{Y(v):.1f}" for d, v in lim.items())
        out.append(f"<polyline points='{pts}' fill='none' stroke='{WARN}' stroke-width='2' stroke-dasharray='6 4'/>")
    if bars:
        bw = max(2.0, min(14.0, (W - L - R) / (span + 1) * 0.7))
        for d, v in s_.items():
            out.append(f"<rect x='{X(d) - bw / 2:.1f}' y='{Y(v):.1f}' width='{bw:.1f}' height='{max(Y(lo) - Y(v), 1):.1f}' fill='{ALERT if lim is not None and d in lim.index and v > lim[d] else color}'><title>{d:%d %b %Y}: {v:.1f} {unit}</title></rect>")
    else:
        out.append(f"<polyline points='{' '.join(f'{X(d):.1f},{Y(v):.1f}' for d, v in s_.items())}' fill='none' stroke='{color}' stroke-width='2.5' stroke-linejoin='round'/>")
        for d, v in s_.items():
            out.append(f"<circle cx='{X(d):.1f}' cy='{Y(v):.1f}' r='3.2' fill='{color}'><title>{d:%d %b %Y}: {v:.1f} {unit}</title></circle>")
    out.append("</svg>")
    leg = "" if lim is None or not len(lim) else f"<span class='muted'> | <span style='color:{WARN}'>dashed</span> = Visible's limit, <span style='color:{ALERT}'>red</span> = over it</span>"
    return (f"<div class='panel' style='margin-bottom:12px'><div class='ct'>{_esc(title)}<span class='muted' style='font-weight:400'> "
            f"| latest {s_.iloc[-1]:.1f} {unit} on {x1:%d %b}</span>{leg}</div>{''.join(out)}</div>")


def _vis_overlay_chart(hrv, stab, c_hrv, c_stab):
    """Visible's HRV and stability score on one chart: HRV (ms) on the left axis in its own color, stability (0 to 5) on the right axis in its own color."""
    a_, b_ = hrv.dropna(), stab.dropna()
    if len(a_) < 2 or len(b_) < 2:
        return ""
    W, H, L, R, T, B = 760.0, 220.0, 48.0, 44.0, 12.0, 26.0
    x0, x1 = min(a_.index[0], b_.index[0]), max(a_.index[-1], b_.index[-1])
    span = max((x1 - x0).days, 1)
    pad = (float(a_.max()) - float(a_.min())) * 0.12 or 1.0
    lo, top = float(a_.min()) - pad, float(a_.max()) + pad
    base = float(a_.median())                              # your usual HRV sits on the same line as a stability score of 3
    tot = max((base - lo) / 0.6, (top - base) / 0.4)
    lo, top = base - 0.6 * tot, base + 0.4 * tot
    X = lambda d: L + (d - x0).days / span * (W - L - R)
    YL = lambda v: T + (1 - (v - lo) / ((top - lo) or 1.0)) * (H - T - B)
    YR = lambda v: T + (1 - v / 5.0) * (H - T - B)
    out = [f"<svg viewBox='0 0 {W:.0f} {H:.0f}' style='width:100%;height:auto;display:block' role='img' aria-label='HRV and stability score from Visible'>"]
    for v in range(0, 6):                                   # right axis: stability 0 to 5, also the grid lines
        out.append(f"<line x1='{L}' x2='{W - R}' y1='{YR(v):.1f}' y2='{YR(v):.1f}' stroke='#2a3140' stroke-width='1'/>"
                   f"<text x='{W - R + 6}' y='{YR(v) + 4:.1f}' text-anchor='start' font-size='11' fill='{c_stab}'>{v}</text>")
    rng_ = top - lo
    step = next((m_ * 10 ** e_ for e_ in range(-1, 5) for m_ in (1, 2, 2.5, 5) if rng_ / (m_ * 10 ** e_) <= 5), rng_ / 4)
    v_ = math.ceil(lo / step - 1e-9) * step
    while v_ <= top + 1e-9:                                 # left axis: HRV in ms
        out.append(f"<text x='{L - 6}' y='{YL(v_) + 4:.1f}' text-anchor='end' font-size='11' fill='{c_hrv}'>{v_:.0f}</text>")
        v_ += step
    if span <= 100:
        every = max(1, round(span / 6))
        for d_ in [x1 - pd.Timedelta(days=every * i) for i in range(0, span // every + 1)]:
            out.append(f"<line x1='{X(d_):.1f}' x2='{X(d_):.1f}' y1='{H - B}' y2='{H - B + 4}' stroke='#8d96a3'/>"
                       f"<text x='{min(max(X(d_), L + 14), W - R - 14):.1f}' y='{H - 8}' text-anchor='middle' font-size='11' fill='#8d96a3'>{d_:%d %b}</text>")
    m = x0.replace(day=1) + pd.DateOffset(months=1)
    while m <= x1 and span > 100:
        out.append(f"<text x='{X(m):.1f}' y='{H - 8}' text-anchor='middle' font-size='11' fill='#8d96a3'>{m:%b}</text>")
        m += pd.DateOffset(months=max(1, span // 150 + 1) if span > 200 else 1)
    for ser, Y, col, unit in ((b_, YR, c_stab, "/5"), (a_, YL, c_hrv, "ms")):
        out.append(f"<polyline points='{' '.join(f'{X(d):.1f},{Y(v):.1f}' for d, v in ser.items())}' fill='none' stroke='{col}' stroke-width='2.5' stroke-linejoin='round'/>")
        for d, v in ser.items():
            out.append(f"<circle cx='{X(d):.1f}' cy='{Y(v):.1f}' r='3.2' fill='{col}'><title>{d:%d %b %Y}: {v:.1f} {unit}</title></circle>")
    out.append("</svg>")
    leg = (f"<span style='font-weight:400'> | <b style='color:{c_hrv}'>HRV in ms</b> (left axis) and <b style='color:{c_stab}'>stability score</b> (right axis, 0 to 5). Your usual HRV lines up with a stability of 3.</span>")
    return (f"<div class='panel' style='margin-bottom:12px'><div class='ct'>HRV and stability score (Visible){leg}"
            f"<span class='muted' style='font-weight:400'> | latest HRV {a_.iloc[-1]:.0f} ms, stability {b_.iloc[-1]:.0f}/5</span></div>{''.join(out)}</div>")


def build_visible_charts(f):
    """Visible's own HRV, stability score and pace points, copied from the imported Visible data. Only what Visible actually provided is drawn."""
    def col(n):
        return f[n] if n in f.columns else pd.Series(dtype=float)
    parts = [
        _vis_overlay_chart(col("vis_hrv"), col("vis_stab"), BETTER, REM) or _vis_chart(col("vis_hrv"), "HRV (Visible)", "", BETTER),
        "" if len(col("vis_hrv").dropna()) >= 2 and len(col("vis_stab").dropna()) >= 2 else _vis_chart(col("vis_stab"), "Stability score (Visible)", "/5", REM, fixed=(0.0, 5.0)),
        _vis_chart(col("vis_pace"), "Pace points (Visible)", "pts", BETTER, limit=col("vis_pace_limit") if "vis_pace_limit" in f.columns else None, bars=True),
    ]
    parts = [p_ for p_ in parts if p_]
    return ("<div class='tgh'><h3>From your Visible data</h3><i></i></div>" + "".join(parts)) if parts else ""


def build_visible_html(reports, charts=""):
    """The Visible tab: the newest monthly report shown in the browser's own PDF viewer, with a menu for earlier months."""
    from urllib.parse import quote
    if not reports:
        return "<h2>Visible</h2><p class='sub'>Visible's own numbers, as imported from your Visible export.</p>" + charts
    opts = "".join(f"<option value=\"{quote(rel)}\">{_esc(lab)}</option>" for lab, rel in reports)
    first = quote(reports[0][1])
    return ("<h2>Visible</h2><p class='sub'>Visible's own numbers from your export, then your Visible Health Summary reports, kept in the 'Visible reports' folder next to this page. "
            "Drop a new Visible_Health_Summary PDF into the main folder and it is filed here the next time you update.</p>" + charts +
            f"<div class='tgh' style='margin-top:18px'><h3>Health Summary reports</h3><i></i></div><div class='panel'><label style='font-size:15px'>Report from: <select id='vr-pick' style='margin-left:6px'>{opts}</select></label> "
            f"<a id='vr-open' href=\"{first}\" target='_blank' rel='noopener' style='margin-left:14px;color:#9bd6f5;text-decoration:underline;font-weight:600'>Open in a new tab</a>"
            f"<iframe id='vr-frame' src=\"{first}\" title='Visible Health Summary' style='display:block;width:100%;height:1100px;margin-top:12px;border:1px solid var(--line,#2a3140);border-radius:8px;background:#fff'></iframe>"
            "<div class='muted' style='margin-top:8px'>If the report does not appear, your browser may block local PDFs inside a page; use Open in a new tab.</div></div>"
            "<script>(function(){var s=document.getElementById('vr-pick');if(!s)return;s.addEventListener('change',function(){"
            "document.getElementById('vr-frame').src=s.value;document.getElementById('vr-open').href=s.value;});})();</script>")


def archive_visible_exports(folder=None):
    """After your Visible data is imported into garmin_cache/visible_history.csv, each Visible_Data_Export*.csv in the main folder whose every row
    is confirmed to be in that saved history is moved into a 'Visible exports (imported)' folder. A file with anything not yet in the history, or
    one that cannot be read, is left where it is. Nothing is deleted. Returns the names moved."""
    import shutil
    moved = []
    try:
        folder = Path(folder) if folder else HERE
        cache = read_visible_cache()
        if cache is None or cache.empty:
            return moved
        have = visible_keys(cache)
        for f in sorted(folder.glob("*.csv")):
            if not f.name.lower().startswith("visible_data_export"):
                continue
            try:
                rows = read_visible_rows(f)
                if not TRACK_PERIOD:
                    rows = rows[~is_period_row(rows)]           # period rows are never saved while cycle data is off
                ok = len(rows) > 0 and visible_keys(rows) <= have
            except Exception as ex:
                log(f"Left {f.name} where it is (could not verify it): {ex}")
                continue
            if not ok:
                continue
            arch = folder / "Visible exports (imported)"
            arch.mkdir(exist_ok=True)
            shutil.move(str(f), str(_unique(arch / f.name)))
            moved.append(f.name)
    except Exception as ex:
        log(f"Could not archive the imported Visible files: {ex}")
    if moved:
        log("Moved imported Visible exports into 'Visible exports (imported)': " + ", ".join(moved))
    return moved


def keep_visible_copy(path, parent=None):
    """After an export from OUTSIDE the app folder (Downloads, Phone Link, a USB stick...) has been imported, always put a copy in the app's
    'Visible exports (imported)' folder so it is never lost, then ask whether to also move it (remove the original). The original is only
    removed if you say yes and the copy is confirmed to be the same size. A file that cannot be read is left alone. Returns a short status."""
    import shutil
    try:
        src = Path(path)
        if not src.is_file() or src.parent.resolve() == HERE.resolve():
            return ""
        arch = HERE / "Visible exports (imported)"
        arch.mkdir(exist_ok=True)
        dest = None
        for old in arch.glob("*.csv"):                                  # already archived with the same name and size: do not copy twice
            if old.name == src.name and old.stat().st_size == src.stat().st_size:
                dest = old
                break
        if dest is None:
            dest = _unique(arch / src.name)
            shutil.copy2(str(src), str(dest))
        log(f"Copied the Visible export {src.name} into 'Visible exports (imported)'.")
        if tk and parent is not None:
            move = messagebox.askyesno("Visible export", f"A copy of {src.name} is now saved in the app's 'Visible exports (imported)' folder.\n\n"
                                       f"The original is still in:\n{src.parent}\n\nMove it (remove the original so only the saved copy is left)?\n"
                                       "Choose No to leave the original where it is.", parent=parent, default="no")
            if move and dest.stat().st_size == src.stat().st_size:
                src.unlink()
                log(f"Moved {src.name} (original removed from {src.parent}).")
                return "moved"
        return "copied"
    except Exception as ex:
        log(f"Could not copy the Visible export into the app folder: {ex}")
        return ""


def launch_script(path):
    """Starts a script in its own process with the same Python (pythonw on Windows, so no console window opens). The running copy's
    one-copy marker is released first so the new copy does not think the app is already open."""
    import subprocess
    global _instance_lock
    try:
        if _instance_lock is not None:
            _instance_lock.close()
            _instance_lock = None
    except Exception:
        pass
    exe = sys.executable
    flags = 0
    if os.name == "nt":
        pw = Path(exe).with_name("pythonw.exe")
        if pw.exists():
            exe = str(pw)
        flags = 0x00000008 | 0x00000200                      # DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP: it keeps running after this copy closes
    subprocess.Popen([exe, str(path)], cwd=str(Path(path).parent), close_fds=True, creationflags=flags)


def offer_update():
    """At startup: if a newer version exists, ask. Update downloads it as a new file next to this one; the old script is kept."""
    if not tk:
        return
    if not UPDATE_NAME_RE.match(Path(__file__).name):      # a renamed copy (a test copy, say) never offers an update, so it can't download over or move itself away
        return
    st = load_settings()
    if not st.get("check_updates", True):
        return
    box = {}
    import threading
    th = threading.Thread(target=lambda: box.update(r=check_for_update()), daemon=True)
    th.start()
    th.join(7)
    got = box.get("r")
    if not got or st.get("skip_update_version") == got[0]:
        return
    ver, name = got
    BG_, FG_, MU_ = "#12161c", "white", "#8d96a3"
    win = tk.Tk()
    dino_icon(win)
    win.title("PotsZilla update")
    show_centered(win)
    win.configure(bg=BG_)
    win.resizable(False, False)
    tk.Label(win, text=f"Version {ver} is available", font=("Segoe UI", 14, "bold"), bg=BG_, fg=FG_).pack(padx=24, pady=(18, 4), anchor="w")
    tk.Label(win, text=f"You have {VERSION}. Update saves {name} next to this one. Your old script, saved data and settings are not touched.",
             bg=BG_, fg=MU_, font=("Segoe UI", 10), justify="left", wraplength=400).pack(padx=24, pady=(0, 6), anchor="w")
    msg = tk.Label(win, text="", bg=BG_, fg="#f2c14e", font=("Segoe UI", 10), justify="left", wraplength=400)
    msg.pack(padx=24, anchor="w")
    row = tk.Frame(win, bg=BG_)
    row.pack(padx=24, pady=14, anchor="w")
    done = {"updated": False}

    def do_update():
        try:
            dest = download_update(ver, name)
        except FileExistsError:
            msg.config(text=f"{name} is already in this folder. Close this copy and open that file instead.")
            return
        except Exception as ex:
            log(f"Update failed: {ex}")
            msg.config(text=f"Could not update: {ex}")
            return
        done["updated"] = True
        done["new"] = dest
        for w in row.winfo_children():
            w.destroy()
        msg.config(fg="#7bd88f", text=f"Updated to {ver}. Your old version is being moved into an old_versions folder and the new one opens now.")
        win.after(1500, win.destroy)

    def skip():
        d = load_settings()
        d["skip_update_version"] = ver
        try:
            save_settings(d)
        except OSError:
            pass
        win.destroy()
    tk.Button(row, text="Update", command=do_update, font=("Segoe UI", 10, "bold"), padx=14, pady=5).pack(side="left")
    tk.Button(row, text="Not now", command=win.destroy, font=("Segoe UI", 10), padx=14, pady=5).pack(side="left", padx=8)
    tk.Button(row, text="Skip this version", command=skip, font=("Segoe UI", 10), padx=14, pady=5).pack(side="left")
    win.mainloop()
    if done["updated"]:
        arch = archive_old_script(Path(__file__).resolve())
        try:
            launch_script(done["new"])
        except Exception as ex:
            log(f"Could not open the new version: {ex}")
            r_ = tk.Tk()
            r_.withdraw()
            messagebox.showinfo("PotsZilla update", f"Updated to {ver}. Please open {done['new'].name} from the same folder"
                                + (f"; the old version is in {arch.parent.name}." if arch else "."), parent=r_)
            r_.destroy()
        sys.exit(0)


def already_running():
    """True if another copy of the app is already open. The first copy keeps a local-only socket bound for as long as it runs; a second copy cannot
    bind it. The socket is released automatically when the app closes or crashes, so there is no stale lock file. If the check itself fails for
    any other reason, the app just carries on."""
    global _instance_lock
    import errno
    import socket
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        sock.bind(("127.0.0.1", SINGLE_INSTANCE_PORT))
    except OSError as ex:
        sock.close()
        return ex.errno in (errno.EADDRINUSE, 10048)        # 10048 = Windows' "address already in use"; any other error means the check cannot tell, so carry on
    _instance_lock = sock
    return False


def main():
    apply_settings()
    if "--settings" not in sys.argv and already_running():
        msg = "PotsZilla is already open. Switch to its window instead of starting a second copy. If you cannot find it, close it from the taskbar and start the app again."
        log("A second copy was started while PotsZilla was already running, so it exited.")
        try:
            if tk:
                _r = tk.Tk()
                _r.withdraw()
                messagebox.showinfo("PotsZilla is already open", msg, parent=_r)
                _r.destroy()
            else:
                print(msg)
        except Exception:
            print(msg)
        sys.exit(0)
    if "--settings" in sys.argv and tk:
        settings_window()
        apply_settings()
    elif "--settings" not in sys.argv:
        tidy_nested_cache()
        tidy_old_versions()
        try:
            offer_update()
        except SystemExit:
            raise
        except Exception as ex:
            log(f"Skipped the update check: {ex}")
    offline = False
    try:
        offline = ask_use_saved_data()
    except Exception as ex:
        log(f"Skipped the saved-data question: {ex}")
    creds = {"ok": True, "email": None, "password": None, "zip": None} if (offline or QUICK_REFRESH) else get_credentials()
    if not creds["ok"]:
        sys.exit(0)
    if creds.get("offline"):
        offline = True
    progress = Progress()
    try:
        try:
            if QUICK_REFRESH and not offline:                  # saved login only; if it does not work, use the saved data without asking anything
                try:
                    raw, start, end = fetch_all(None, None, None, progress, offline=False)
                except Exception as ex:
                    log(f"Quick refresh could not reach Garmin with the saved login, so the saved data was used: {type(ex).__name__}: {ex}")
                    raw, start, end = fetch_all(None, None, None, progress, offline=True)
            else:
                raw, start, end = fetch_all(creds["email"], creds["password"], creds["zip"], progress, offline=offline)
        except Exception as ex:
            auth = "authentication" in type(ex).__name__.lower() or "401" in str(ex)
            net = not auth and _is_network_error(ex)
            if net and not offline and CACHES["stats"].exists():
                _ts = last_pull_time()
                _age = "" if _ts is None else (f" (last pulled {_ts:%b %d} at {_ts:%I:%M %p})".replace(" 0", " "))
                if messagebox.askyesno("No internet connection", "PotsZilla could not reach Garmin, so there seems to be no internet connection right now.\n\n"
                                       f"Open the dashboard with your saved data instead{_age}? Nothing is lost, and the next time you are online it pulls the new data.", parent=progress.root):
                    log("There was no internet connection, so the dashboard was built from the saved data" + (f" from {_ts:%b %d, %I:%M %p}." if _ts else "."))
                    raw, start, end = fetch_all(None, None, None, progress, offline=True)
                else:
                    raise
            elif auth and not offline and CACHES["stats"].exists() and messagebox.askyesno(
                    "Garmin login failed", "Garmin did not accept the login. This can happen even with the right password, because Garmin sometimes blocks "
                    "programs from signing in.\n\nUse your saved data instead? (No login needed.)", parent=progress.root):
                log("Garmin did not accept the login, so the dashboard was built from the saved data.")
                raw, start, end = fetch_all(None, None, None, progress, offline=True)
            else:
                raise
        visible = None
        path = None if QUICK_REFRESH else pick_visible_csv(progress.root)
        if path:
            progress.update("Reading Visible export (" + Path(path).name + ")...", 93)
        try:
            if path or VISIBLE_CACHE.exists():
                visible = load_visible_csv(path)
                had_period = bool(path and VISIBLE_PERIOD_ROWS)
                if had_period and ask_visible_period_data(progress.root, VISIBLE_PERIOD_ROWS, path):
                    _res = delete_original_after_copy(path)
                    log("Period-data file: " + _res)
                    if _res.startswith("kept"):
                        mark_visible_imported(path)
                elif path:
                    mark_visible_imported(path)
                if not QUICK_REFRESH:
                    archive_visible_exports()
                if path and not had_period:                  # a file with period rows is never copied into the app folder
                    keep_visible_copy(path, progress.root)
                log(("Visible import (saved for next time): " if path else "Using the Visible data saved from earlier imports: ") + visible["info"])
        except Exception as ex:
            log(f"Could not read the Visible file: {ex}")
            messagebox.showwarning("Visible export", f"Could not read that file, so the dashboard will use only what was saved before (if anything).\n\n{ex}", parent=progress.root)
            try:
                visible = load_visible_csv(None) if VISIBLE_CACHE.exists() else None
            except Exception:
                visible = None
        if not QUICK_REFRESH:                                  # the quick refresh skips every question
            try:
                ask_flare_checkin(progress.root)
            except Exception as ex:
                log(f"Skipped the flare check-in: {ex}")
            try:
                ask_sleep_correction(progress.root, raw)
            except Exception as ex:
                log(f"Skipped the sleep check: {ex}")
            try:
                run_startup_hooks(progress.root)
            except Exception as ex:
                log(f"Skipped the plugin start-up step: {ex}")
        progress.update("Analyzing...", 95)
        page, f = run_while_showing_progress(progress, build_report, raw, start, end, visible)
        if page is None:
            progress.destroy()
            show_error("No data", "Garmin returned no data.\n\n" + "\n".join(LOG[:6]))
            sys.exit(1)
        OUTPUT.write_text(page, encoding="utf-8")
        write_exports(f, raw.get("loc"))
        progress.destroy()
        webbrowser.open(OUTPUT.resolve().as_uri())
    except Exception as ex:
        progress.destroy()
        if "authentication" in type(ex).__name__.lower() or "401" in str(ex):
            show_error("Garmin login failed", "Garmin did not accept the login (401: invalid email or password).\n\n"
                       "- Check the email and password and try again (the password box hides what you type).\n"
                       "- If you just tried several times, wait a few minutes: Garmin can block repeated logins.\n"
                       "- To skip the login and use the data already saved, press \"Skip login: use saved data\" on the first window.\n"
                       f"- Your saved login (if any) lives in: {TOKEN_DIR}")
            sys.exit(1)
        show_error("Error", str(ex) + "\n\n" + traceback.format_exc())
        sys.exit(1)


if __name__ == "__main__":
    main()
