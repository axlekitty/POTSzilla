# Changelog

Current version: **5.0.1**. The version number lives in `POTSzilla_dashboard_5.0.1.pyw` (`VERSION`), is shown in window titles and on the dashboard, and is bumped on every change.

## 5.0.1
- Doctor tab: the printed or saved PDF now holds only the summary, with no warning banners or footer notes.
- Fitbit / Google Health exports and period data: with cycle data off, the period, flow, symptom and mood files are never read, but the zip itself still holds them, so after an import a popup says so and lets you resave the zip without them (checked before the original is deleted), delete it, or leave it. Delete period data also removes imported Fitbit cycle days and offers the same three choices for a zip in the app folder or 'Fitbit exports (imported)'. The checker script lists such zips and any saved Fitbit period days.
- The checker script (POTSzilla_Check_For_Period_Data.pyw) also lists Fitbit zips that still hold period files and saved Fitbit period days.
- Optional REM total boost (Settings has a Retrain scikit-learn for REM button that relearns it once on the next run): if scikit-learn is installed (pip install scikit-learn), the REM estimate also learns each night's total REM time with a small boosted model, kept only when it does better on held-out Fitbit nights. Each watch is read against its own usual night (learned from your own recorded nights, so a watch or medicine that changes your resting heart rate does not skew it); with fewer than 30 such nights the plain share is used. It is learned once, saved as plain numbers, and relearned only when Fitbit data changes or scikit-learn is added or removed. The dashboard works the same without it.
- The REM estimate has a safety limit: if the boosted total looks far off for a watch, that night uses the plain estimate.

## 5.0.0
- New Doctor tab: one clean page for a doctor's visit, with a Print / save as PDF button. It is grouped into Heart rate, Daily numbers, Flares, crashes and sleep, Symptoms and cycle, Blood pressure (only when there are readings) and About these numbers, and everything on it covers the last 6 months. It starts with key findings in plain sentences.
- Doctor tab, heart rate: how often heart rate went to 100, 120 or 140 bpm for at least 6 minutes in a row (all episodes, and only those outside a recorded exercise), when in the day those episodes start, how long they last and how often they repeat, and which symptoms were rated more often on days with an episode. A note says that walking the watch did not log still counts as outside recorded exercise, and how many of those days were also higher-step days.
- Doctor tab, the rest: 7 day to 6 month measurements compared with your own 6-month average, an events table (sudden HRV drops, peak flare days, days in a flare, crash days, short nights, days over your pace, higher-step days), how long each flare lasted and when a flare counts as recovered, flare days by month, every symptom you track, the cycle, and a plain description of how pace points are calculated.
- Flares are now counted two ways: peak flare days (the flare at its worst) and days in a flare (the whole stretch, like the orange strip on the calendar). A flare is counted as recovered when HRV is back near your usual and Visible stability is 4 or more, and a day with no reading never counts as recovery.
- Blood pressure: when Garmin Connect holds readings (typed in or from a connected monitor), the last 6 months are pulled and the Doctor tab gets its own page with a chart, averages and your latest readings. Lines only join readings on back-to-back days. Nothing shows when there are no recent readings.
- Cycle and Flares tab: a clear strip view with one row per cycle (newest first) and one square per cycle day, with the phase colors along the top and a plain headline about which cycle day has had flares most often. It sits above the section on what your body numbers do through the cycle. The colors are violet so they are never confused with the flare colors.
- Sleep: the restless-sleep and sleep-time check is now part of the app, so the old add-on file is no longer needed (a copy left in the plugins folder is ignored). New sleep score modeled on the Fitbit score. For watches that do not report REM, an estimate learns from your own Fitbit nights and is drawn as lighter bars on Sleep history and the Timeline. The REM tab explains how good it is, with the studies on how accurate wearables are at sleep stages.
- A new day starts when you wake, so a night that is still being recorded no longer counts as the next day. Hours are shown the way you say them, such as 10h 28m.
- Fitbit and Google Health: drop a Google Takeout zip in the main folder and the dashboard imports its days, then moves the zip into Fitbit exports (imported). Nothing is deleted.
- Garmin: Settings can pull all of your older Garmin history (it saves as it goes and carries on if it stops), and water and recorded exercise are pulled too.
- Your own files now live in a potszilla_data folder, apart from garmin_cache, so garmin_cache can be deleted to pull everything from Garmin again and nothing of yours is lost. Older files are moved there for you, never deleted.
- Visible readings come first: the morning HRV and stability you already imported pre-fill the check-in, and Visible's morning resting heart rate is used instead of the watch's whenever there is one.
- Flares and the calendar: a rough-weather day marker (a big pressure drop with low HRV, without a flare), calendar cells that show how many minutes you spent over your pace line, a morning effort table, and clearer flare wording throughout.
- Check-in: more choices for flow and discharge. The next period reads "right now" while a period is on. Wording is the same everywhere for the same thing.
- How it works: the Research used list has a new group of studies from the Polar research library (heart rate variability and wearables in conditions like fibromyalgia, ME/CFS, rheumatoid arthritis, POTS and long COVID), with every title, journal and DOI.
- Plugins: a plugins folder is now in the repository. It holds the optional Food Log add-on (Foods, Flares and Fluids on the Patterns tab, with a water log), which opens its own page in your browser to log what you ate and drank.
- Fixed a crash that could stop the dashboard from building on some data. The history-pull warning in Settings is softer.
- Notes: the sleep score was calibrated on one person's Fitbit data, so treat it as a rough guide, and the REM estimate learns from each user's own Fitbit nights and is an estimate, not a measurement. Medicines are not recorded anywhere in the app.

## 4.15.4
- Pace tab gauge: all three zones (under 80%, 80 to 100% and over your ceiling) are always drawn at full color and the needle is longer, so it is clear which zone you are in. The faded unfilled part of the middle band used to look like the over-ceiling zone.
- Small fixes.

## 4.15.3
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

## 4.15.2
- How it works tab: the Research used list is rewritten. Each study is its own entry with the authors, the title in parentheses with the journal, and a short plain description, grouped under HRV, lupus and other autoimmune conditions; ME/CFS, long COVID and Visible; hypermobile Ehlers-Danlos syndrome; WHOOP; and Cycle (only when cycle data is on). New entries cover a lupus study, a long COVID wearable pilot, a pacing survey for ME/CFS and long COVID, and hEDS studies on heart rate, HRV and cycle effects.
- Today tab: the Strain today card uses its own light blue to magenta colors, so it no longer looks like the cards beside it.
- Wording that mentions a setting now follows it: the long-sleep hours, the number of days of history and the HRV flare drop are taken from your settings instead of being fixed in the text.
- Checked that turning cycle data off and on hides and restores every cycle section, and that the page builds with 12 to 200 days of data.

## 4.15.1
- Cycle tab: the four phase cards now sit two by two instead of leaving one alone on a second row. README pictures were refreshed to match the new card layouts.

## 4.15.0
- Today and Cycle tabs: game-style cards. The Cycle tab has a phase wheel with day-by-day blocks, quest cards and phase cards marked YOU ARE HERE.
- Sleep tab: weekly bars are colored by stage (awake at the bottom, then deep, light and REM). Nights you marked by hand use the watch's stages inside your marked hours, and those stages now feed the sleep score and the stage bars too.
- Sleep score: larger wheel and labels. Sleep timing now sits right under the sleep score, and its chart has fewer overlapping ticks and a range that ignores old, unusually long nights. Sleep history starts on 2 weeks.
- Patterns tab: every card now has the same layout (a one-line intro, a table with a "How sure" column), including Period start and flares, which no longer drops its pill below the text.
- Timeline: starts on the last 2 weeks and adds Sleep, Bedtime, Pace, Symptoms and Mood panels. Stress and Breathing panels appear only when your watch reports them.
- Visible tab: HRV and Stability are overlaid on one graph, each in its own color with its own title.
- The analyzing step now runs while the progress window stays responsive.
- Warning banners are a little larger.

## 4.14.0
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

## 4.13.0
- The Today tab has a new full-width Pace points card in its own section above Right now: a dial that empties as you use points, the points used out of your ceiling, an orange pill for minutes in the over-exertion zone, small yesterday and typical-day badges, the day in hourly bars (a typical day dashed for the hours still to come) and the pace-rate line.
- Flare status shows Easing (blue, arrow up) when today has few or no flare signs after recent flare days, and the headline says so. An active flare keeps the arrow down.
- An earlier HRV drop shows as a Past badge under Body, not under Right now, and a sudden drop today is red.
- New slim warning banners under the header: a pressure drop (when your own history links drops to flares), the luteal phase, and a period due within 4 days (cycle tracking only; the period banner replaces the luteal one).
- The top badge strip keeps only badges that matter today, so a recovering day no longer shows an orange warning stripe.
- Visible import also looks in Downloads and Downloads/Phone Link for any Windows user, copies the file into the app folder and asks whether to move or keep the original. Old copies are archived, never deleted.

## 4.12.1
- The start-up tidy no longer empties your main folder when a renamed copy of the script (a test copy, say) is run. A renamed copy keeps the highest official POTSzilla_dashboard_x.y.z.pyw already in the folder and moves only lower versions, and moves nothing if there is none. A script with the official name still keeps itself and moves every lower version. Nothing is ever deleted.

## 4.12.0
- The Today tab's Last 8 weeks calendar is reworked. Each flare is one orange strip from its first to its last day, including any better days in between (the same span the Recovery tab uses). Each day is shaded and given a bar by its stability: lower is taller and redder, the number sits beside the bar, and a ~ with a faded bar means estimated. A 3 inside a flare is yellow. Period days show a droplet, large pressure drops show a bright triangle, and the legend sits on the right so the whole calendar fits on one screen. Hover a day for the details.
- Two flares are now counted as one when the quiet days between them number 3 or fewer and none has any HRV data, since missing data cannot show recovery.
- New Visible tab (only when Visible data or monthly PDF reports exist): your Visible PDF reports are shown there, monthly reports found in the main folder are moved into their own folder, and Visible's own HRV, stability score and pace points graphs are copied in (hidden when Visible does not provide them).
- Patterns tab: new What tends to set off a flare panel. For a big pressure drop, a disrupted night, a high-step day and a high-strain day it shows how many flares started on that day or the next compared with ordinary days, and how often stability fell in the next 2 days. It is worded as a lean, not proof, and notes that stability is partly estimated from the same watch data.
- Patterns tab: a comparison card that finds no difference now says so, instead of saying results will show as more days are logged.
- Sleep tab: new Sleep timing chart (bed to wake for every night, your usual bedtime, disrupted nights flagged) and a Sleep around your flares panel. A night counts as disrupted when it is under 5 hours or the bedtime is far from your usual; a night with 0 hours counts too. Naps are no longer tracked because the watch does not detect them.
- Pressure card: the graph shows the deviation from your normal pressure, highlights sudden drops, and is larger. Hovering a small graph shows that day's value.
- Crashes no longer count toward flare signs; a separate panel shows the crashes you or Visible logged and what happened around them. The daily check-in and Change an earlier day both have optional nap and crash questions.
- The stability estimate for days without a Visible score is calibrated against your own Visible history when you have at least 14 rated days, and a Visible score always wins. A stability field is in the check-in.
- Pace card: shows a clear message when the day has not started, and a burn-rate line comparing the pace points you have used with the rate you are using, so you can see if you will run out.
- The top flare level that said High now says Warning. The tab row is one justified line on a wider page, emojis were removed from the Right now cards and their setting, the header is toned down and the badges are smaller and sit on one row.
- Today tab colours: good values are teal and typical values light blue on the Today tab only; every other tab keeps its blue and grey. High resting heart rate is red and strain is orange. Long sleep keeps its dark blue and purple.
- Every clock time is shown as AM/PM with no leading zero, including the sleep-stage chart and the Garmin sleep lines in the pop-ups.
- Typing 0 for hours slept in a sleep correction is accepted (no sleep that night); the bed and wake boxes are ignored then.
- The Settings window now scrolls and keeps its Close button in view; check-in and Change an earlier day windows are scrollable and centred.
- The Cycle tab and cycle questions are hidden when cycle tracking is off. Period start, end, prediction and confirmation handling was improved.
- Start-up tidy: older POTSzilla_dashboard_x.y.z.pyw files next to the running script are moved into an old_versions folder (or your existing Old Scripts folder). A garmin_cache folder inside garmin_cache is folded into the outer one, with duplicates kept in Old duplicates. A Visible_Data_Export*.csv whose rows are all confirmed in the saved history is moved into a Visible exports (imported) folder.

## 4.11.2
- When you press Update, the app now moves the old script into an old_versions folder next to it, opens the new version by itself and closes the old copy, so only one version is left in the main folder.

## 4.11.1
- Flare status: when the flare rule still says Active but today has no flare signals at all and is lower than the worst of the last 4 days, the card, badge, headline and mascot say "looking better, don't push, take it easy. Your data shows you are recovering" in orange instead of a red Active flare. The flare rule, strain and pace ceiling are unchanged; telling the app you are in a flare turns it red again.
- The HRV drop badge now says when the drop happened (today, yesterday or N days ago, with the date) and only says "possible flare incoming" when it was today.
- The Symptoms badge only appears when you logged symptoms today or yesterday; an older entry stays on its card, greyed out and marked "not used today".
- The check-in's period start date is filled in from your logged period if it is still going, otherwise today, and is labelled as the day the period started.
- Fixed Yes, No and Skip all looking ticked in the check-in questions: only Skip shows as chosen until you answer.
- New in the app's Settings window: "Change an earlier day..." (any of the last 7 days: flare, sleep times, period, mood, HRV, with what Garmin has for that day and a Use Garmin data button per section) and "Correct a night..." for sleep times.
- The dashboard's Settings tab points to where earlier days can be changed.

## 4.11.0
- Update check at start-up: the app asks GitHub for one small file (latest.txt) to see whether a newer version exists. If so, a window offers Update, Not now or Skip this version. Update saves the new script as a new file next to this one; your old script, saved data and settings are not touched. Nothing about you is sent.
- New Settings option to turn the update check off.

## 4.10.1
- A second copy of the app no longer starts while one is already open: it says PotsZilla is already open and exits. The check uses a local-only marker on your computer that is released when the app closes.
- The intensity-minutes panel's message (shown when every day is zero) points to the project's GitHub page instead of talking to the developer.

## 4.10.0
- Top banner (Today tab only): game-style badges for every warning plus Sleep and Next period. Flare, Sleep and Next period are the top line, the rest sit on a second line, all centred and sized to fit a 1366 x 768 screen. New pixel icons: flame (flare), shield (stability), bolt (strain), wave (stress), cross (symptoms) and a calendar with a phase mark (ZZ luteal, green ++ follicular, red double chevron menstrual, rabbit ovulation), coloured like the Cycle tab. Badges that read "=" are hidden. An HRV drop badge says "possible flare incoming", and the strain badge shows "Activity effort".
- Date, place, Visible and Garmin status and the version moved into a slim bar above the tabs. The sentence chips under the badges are gone.
- Today cards are an organised two-per-line list with the graph on the right. The Flare status graph uses fixed flare colours, the Visible status pill is coloured like the Garmin pill, and flare percentages are coloured by severity.
- Flare scoring: after a sudden HRV drop, the drop keeps counting (up to 7 days) while your HRV is still below its usual, so a flare is not cleared early.
- Normal-range bands adapt to your own level and spread (steps, resting HR, stress, sleep score, symptoms), so the grey band follows your normal activity. Steps above your usual show as caution.
- Strain now comes only from your body signals (resting HR, HRV as a 3-day average, stress) and is no longer lifted by the flare status, which is shown separately. Strain numbers carry "SD".
- New Recovery tab: how many days each flare took to recover (two days in a row with no flare day and 3-day HRV, resting HR and stability back in your normal range), the exertion or pressure drop in the 3 days before it, and pressure drops while recovering. Flares less than 5 days apart with no recovery between them count as one.
- Patterns tab reorganised: a "What your data shows" summary, comparison tables grouped into sleep, activity and weather, your cycle and early warning signs, and the research text folded under "Why this matters".
- Cycle tab: phase boxes are bulleted, the same height and show your flare rate per phase; research is folded under "Research behind this". The usual period length is learned from your own logged periods (no 8-day cap).
- Pace tab: a pace-points gauge, and the minutes spent in the over-exertion zone are shown under the heading. The intensity-minutes panel says so when every day is zero or Garmin sends no value.
- Pace points: when today has no points yet, the card says its number is the last day's total (and is not shown as an alert). Time with no recorded wake-up (days without sleep) is no longer counted as one 24-hour day.
- Study information now sits at the bottom of each section (a "Research" block at the end of each phase card, the general-research note under the wheel, and "Research used" last in How it works), and study names are highlighted.
- Cycle tab: the table of time between periods lists every logged period, including the latest one, and marks gaps over 60 days as "not counted" instead of leaving them out.
- Flare wording: the Flare status card says "Flare signs" (was "Possible flare symptoms") and "Active flare" (was "Active"); the banner headline says "Flare signs are showing. Go easy today." when it is the orange level
- The lowest alert level is now a bell with a CAUTION tag (was an eyes emoji and WATCH).
- The top banner shows when Garmin data was last pulled and the newest day of Garmin data (and sleep) held in the saved data; the pill is green when the pull is recent and turns yellow with a CAUTION tag when it is more than a day old.
- HRV warnings: a fall from the day before now counts as a drop even after a run of low days; a sudden drop is worth 1 flare point and a major drop 2; the banner shows a badge when the latest Visible HRV is more than 2 days old; the daily check-in has an optional box for today's Visible HRV so a drop shows before the next export.
- The top banner headline is coloured by severity (orange for flare signs, red for an active flare) and matches the banner's edge stripe.
- The top banner shows videogame-style pixel badges (heart, pulse, moon...) with an up/down/steady arrow and a plain-words line instead of sentences.
- Flare status: when flare signals were seen in the last few days but there is no recent HRV, Visible export or answer, the card says "Flare signs" with "limited data" instead of "Not enough data". Days with no resting heart rate, sleep or HRV leave strain and stability blank instead of reading as a good day.
- Nights of 9 hours or more are flagged gently on the Last sleep card ("you've been sleeping more than usual") and earn fewer sleep-score duration points. For HRV and sleep, far from your usual in either direction is shown in orange (near your usual is healthy). The bars graph (Settings) is now centred on your usual: up is better, down is worse.
- New "HRV drop" card with a SUDDEN DROP / MAJOR DROP badge when your HRV falls sharply from your last few readings; a major drop also counts as a flare point.
- Clicking a card on the Today tab opens the tab with that signal in detail, and the browser's back button returns to the previous tab (sleep cards open Sleep, cycle cards open Cycle, pace opens Pace, the rest open Timeline).

## 4.9.0
- A failed Garmin call for a day's sleep or heart rate is no longer saved as an empty day (it is retried next run), and sleep that was empty is re-checked for the last week.
- Settings has a "Re-pull recent days from Garmin" button (3, 7 or 14 days), and recent days saved with no heart rate and no sleep are asked for again automatically.
- A new Visible_Data_Export*.csv in the script's folder is found and imported automatically before the app asks you for a file.
- Strain now starts from the signal that looks most off, so a normal resting heart rate can't cancel a low HRV. It never goes below 0 and is held up while flare signals are showing, and the Today card says which signals are off.

## 4.8.7
- Calendar: the word for stability 1 is now "lowest" so it no longer wraps onto a second line in the day squares.

## 4.8.6
- The mascot dino is now the icon on the app's windows (instead of Tk's default feather).

## 4.8.5
- Period days in the Timeline events strip are a red circle instead of the blood-drop emoji (which did not show on some systems).

## 4.8.4
- Calendar days show a small word next to the stability number (lowest, low, mid, good, great); the key under the calendar is set off with a divider line.

## 4.8.3
- Calendar days are now square.

## 4.8.2
- The calendar squares are all the same, smaller size (date and symbols on top, stability below; strain is in the hover text).

## 4.8.1
- Today cards: the sleep cards now sit in the Right now row, and the cycle cards share a row with the other signals.

## 4.8.0
- Today card graphs: the up/down bars are replaced by dots on a shaded band of your usual range (ringed dot = today). Bars with a dashed usual line are a Settings choice.

## 4.7.9
- Today cards no longer stretch across two columns; every card is the same width. Fixed alert-level cards (4.7.7) dropping out of their groups, so Flare status is back under Right now.

## 4.7.8
- The little line graphs on the Today cards are now up/down bars: each of the last 14 days as distance above or below your usual. Blue is better than usual, orange is worse (where better and worse apply), today is solid.

## 4.7.7
- Today cards that are yellow, orange or red now also get an emoji, a WATCH / HIGH / ALERT tag, a light tint and a thicker top border, so the level shows without relying on colour. A Settings checkbox turns the tint and emoji off (the word tag stays).

## 4.6.0
- A pixel-art mascot in the top banner reacts to your day (walks when steady, startled when strained, sleeps with Zs when you need rest, hops on a good day). The tabs are now a pixel-style menu with icons. Animation can be switched off in Settings.

## 4.5.3
- Sleep and pace chart legends moved above the plot (they were drawing over it).

## 4.5.2
- HRV on days with no Visible reading is estimated from the overnight watch data (scaled to your Visible readings, shown as hollow markers) when the two clearly agree. Period markers in the events strip stay pink.

## 4.5.1
- Pink is now only for period/cycle data (the worst-case color is red). "How it works" is a set of collapsible cards; rounder, outlined panels and cards.

## 4.5.0
- Modernized the top banner: pills for date, place and data status, a status dot, a sans-serif headline and the key facts as tiles.

## 4.4.5
- Login window is bigger so the skip button shows; if Garmin rejects the login, the app offers to use the saved data instead.

## 4.4.4
- If the script sits inside garmin_cache, the app uses the folder above it (so saved data, tokens, delete and skip-login find your files). Plain-language message for a rejected Garmin login.

## 4.4.3
- The login window has a "Skip login: use saved data" button whenever saved Garmin data exists.

## 4.4.2
- Delete popup shows which folder it is searching and lets you pick another; results name the folder. The script folder is resolved to a full path.

## 4.4.1
- Delete-period-data popup is larger, scrolls, and keeps the confirmation box and buttons pinned at the bottom.

## 4.4.0
- Settings window: turn cycle data off, and permanently delete all period-related data stored by this app. When cycle data is off, nothing about periods is requested from Garmin or read from saved files.

## 4.3.2
- Garmin cycle calendar is fetched in 90-day pieces (Garmin rejects ranges over 92 days).

## 4.3.1
- Histamine background reworded as evidence only, no usage guidance.

## 4.3.0
- The page is split into tabs: Today, Cycle, Sleep, Pace, Timeline, Patterns, How it works.

## 4.2.7
- Footer disclaimer reworded.

## 4.2.6
- Histamine card: removed the trials commentary.

## 4.2.5
- Histamine card: reworded to reflect widespread reports of H1 + H2 blocker relief and the lack of trials.

## 4.2.4
- Cycle tracker: histamine / mast cell and H1-H2 blocker note added (menstrual and luteal descriptions plus a sourced card).

## 4.2.3
- Cycle tracker moved to the top (under the summary cards); section headings larger with a divider, descriptions slightly larger.

## 4.2.2
- Linked-to-what section: removed hedging language, made the status messages larger and the background notes clearly separate, added a "Period start and flares" card.

## 4.2.1
- Range buttons sit a few lines above the chart titles so they no longer overlap them. Pace points matched to Visible's documented names (PacePoints, PacePoint budget).

## 4.2.0
- Top cards: explanations moved to hover text (with an info mark); resting heart rate card shows Garmin resting HR, Visible's morning reading and today's average; pace points card reads used/ceiling. If your Visible export has pace points (premium), they replace the app's own numbers. (Visible's pace-point format is untested.)

## 4.1.1
- period_cycles.csv now says which lengths are estimated (carried forward from the first logged day) and which gaps are too long to count.

## 4.1.0
- Garmin cycle parser now reads the cycle start date Garmin reports (so a period that began with spotting is dated correctly), shows Garmin's own cycle summary, and lists long gaps between periods. Version number added (shown at the top of this file, in the window titles and on the dashboard).

## 4.0.0
- Everything built on top of v3: Visible CSV import and cache, flare detection, pace points (own section, "REST!" verdict), colorblind-safe palette, events strip, cycle tracker with wheel and phase notes, Garmin cycle/steps pulls, saved-data option, before/after comparisons, low-HRV and low-step cards, and the flare-prediction backtest.
