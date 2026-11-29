# Metelegram Calculator — R&R Met Stn Jammu

**63 Field Regiment · R&R Met Section · Jammu · Region 51 · Stn Ht 1200 ft**

This is a small offline web app. It turns one **surface weather observation** into a finished **METTELEGRAM**: the ballistic temperature (TT), wind speed (VV) and wind direction (DDD) for each time of flight (05 to 60 seconds).

It works through every serial of the paper **Met Observation Form**, **Form A** and **Form B**. It uses the **Jammu reference tables** (Tables A, B, C and ECW for all 12 months) and the R&R **Table 2** factors. Every step is shown on screen, so the answer can be checked line by line against a hand-worked sheet.

- It is a single HTML file.
- No internet, installation or server is needed. Open it in Chrome or Edge.
- Nothing you type is ever sent anywhere.

---

## Contents

1. [Quick start](#1-quick-start)
2. [Files in this folder](#2-files-in-this-folder)
3. [A tour of the screen](#3-a-tour-of-the-screen)
4. [What you enter](#4-what-you-enter)
5. [What you get (all outputs explained)](#5-what-you-get-all-outputs-explained)
6. [The Ballistic Met panel: the graph and the circle](#6-the-ballistic-met-panel-the-graph-and-the-circle)
7. [How the calculation works](#7-how-the-calculation-works)
8. [Calculation options](#8-calculation-options)
9. [Ser 10 overrides (Form B only)](#9-ser-10-overrides-form-b-only)
10. [Buttons](#10-buttons)
11. [Warnings, errors and safety checks](#11-warnings-errors-and-safety-checks)
12. [Worked example 1: Ex Area (Form B, gun site higher)](#12-worked-example-1-ex-area-form-b-gun-site-higher)
13. [Worked example 2: Gun Area (Form B, gun site lower)](#13-worked-example-2-gun-area-form-b-gun-site-lower)
14. [Worked example 3: Standard site (Form A)](#14-worked-example-3-standard-site-form-a)
15. [Glossary](#15-glossary)
16. [Updating the reference tables](#16-updating-the-reference-tables)
17. [Testing that was done](#17-testing-that-was-done)
18. [Limits and things to know](#18-limits-and-things-to-know)

---

## 1. Quick start

1. Open **`index.html`** (the home page) and click **Open the calculator**, or open **`met-telegram-calculator.html`** directly.
2. Fill in the **Met observation form** on the left, from top to bottom.
3. The results on the right update as you type.
4. Read the **METTELEGRAM** card.
5. Use **Copy Metelegram** or **Print / PDF**.
6. Press **Reset** before the next observation. It clears every field.

To see a finished example first, use **Load sample → Ex Area · Form B**.

On an Android phone, tap **Android app** on the home page to download `Metelegram.apk`, then open it to install. Android will ask you to allow installs from that app (Chrome, Files, WhatsApp), and Play Protect may ask you to confirm because the app is not from the Play Store. The app has both pages built in and works with no internet.

---

## 2. Files in this folder

| File | What it is |
|---|---|
| `index.html` | Home page: what the app does, the 63 Field Regiment crest, and a button to open the calculator |
| `met-telegram-calculator.html` | The calculator itself. All Jammu tables and the logo are built into this one file |
| `tools/update_reference_data.py` | Reloads the tables from the Excel workbook if it is ever revised |
| `assets/63-fd-regt-logo.png` | The 63 Field Regiment crest with a transparent background. Both pages already have it built in; this copy is for reuse |
| `downloads/Metelegram.apk` | The Android app, downloaded by the **Android app** button on the home page |
| `android/` | Source for the Android app and `build.py`, which rebuilds the APK from the two pages |
| `README.md` | This guide |

To move the app to another computer, copying `met-telegram-calculator.html` alone is enough.

---

## 3. A tour of the screen

On a wide screen the page has two columns. On a phone they stack, inputs first.

### Top bar
**Home** · **Load sample** · **Reset** · **Print / PDF** · **Copy Metelegram**

### Left column: inputs
| Card | What it holds |
|---|---|
| **Met observation form** | Time, Date, Month, Place, Region, Bty Ht, Stn Ht and the **Diff Ht** readout, which shows Form A or Form B. A chip in the corner shows which ECW period (Morning / Evening) is being used |
| **Observations** | Bar pressure, Bar at MSL, surface wind, low clouds, temperatures T / X′ / N′ |
| **Form B · Ser 10 overrides** | Appears **only for Form B**. One box per T of F to force a Ser 10 correction (see [section 9](#9-ser-10-overrides-form-b-only)) |
| **Calculation options** | ECW period, working precision, TT rounding, DDD rounding (see [section 8](#8-calculation-options)) |

### Right column: outputs (top to bottom)
| Card | What it shows |
|---|---|
| **Status line** | What is still missing, any input errors (red) and warnings (amber) |
| **Ballistic Met panel** | Four summary tiles, the trajectory graph and the wind-rose circle (see [section 6](#6-the-ballistic-met-panel-the-graph-and-the-circle)). It is for quick reading only and is **not printed** |
| **METTELEGRAM** | The final answer: header (St Met, Time, Bar, Form) and the T of F / TT / VV / DDD table |
| **Ballistic temperature** | The full temperature working, laid out like the paper Form A or Form B |
| **Wind · from ECW & observations** | The full wind working: where each VV and DDD came from |
| **Reference tables** | Folded by default. Click to see the ECW, Table C and Table 2 values for the chosen month |

---

## 4. What you enter

| # | Field | Example | Notes |
|---|---|---|---|
| | **Time** | `0900` | 15-minute slots, 0000 to 2345. **Now** picks the current time, rounded to the nearest 15 min. The time chooses the column of Tables A and B and the ECW period |
| | **Date** | `22-11-2026` | Optional. Choosing a date also sets the Month |
| | **Month** | `November` | Chooses which month's tables are used. **Required** |
| | **Place (ST MET)** | `GUN AREA` | Printed on the telegram |
| | **Region / Region No** | `JAMMU` / `51` | Printed on the telegram |
| | **Bty / Site Ht** | `316` **m** or `1036` **ft** | Height of the gun position. Use the **ft / m** switch. Metres are converted with 1 m = 3.28 ft, and the converted value is shown under the box |
| | **Stn Ht** | `1200` ft | The height the Jammu tables are made for. The **Table** button puts 1200 back |
| 1 | **Bar pressure** | `30.6` | Observed pressure in inches of mercury |
| | **Bar at MSL** | *(leave blank)* | Filled in automatically as **Bar + Bty Ht (ft) ÷ 1000**. Type a value only if you want to override it |
| 2(a) | **Surface wind Bg / speed** | `235` / `5` | The direction the wind comes **from** (0–360°) and its speed. Speed `0` means calm |
| 2(b) | **Low clouds Bg** | `170` | Only if low clouds are present. Otherwise leave it blank |
| 3 | **Temperatures T, X′, N′** | `20`, `24`, `12` | T = now, X′ = highest in the last 24 h, N′ = lowest in the last 24 h. Use the **°F / °C** switch. °C is converted to °F automatically and the °F value is shown under each box |

**Required:** Time, Month, Bty Ht, Stn Ht, T, X′, N′, and the surface wind (Bg and speed). Until all of these are filled in, the telegram shows dashes and the status line lists what is still missing.

**Not required:** Date, Place, Region, Bar and low clouds.
- Without Bar, the BAR line shows a dash.
- Without low clouds, the ECW direction is used for T of F 30–60.

---

## 5. What you get (all outputs explained)

### 5.1 The METTELEGRAM card

This is the final product, the same as the bottom block of the paper form.

**Header, four boxes:**

| Box | Big value | Small line under it |
|---|---|---|
| **St Met** | Place, e.g. `GUN AREA` | Region and number, e.g. `Region JAMMU · No 51` |
| **Time** | Observation time, e.g. `1500 hrs` | Date (or month) and the ECW period used, e.g. `22 NOV 2026 · Evening` |
| **Bar (MSL)** | Pressure reduced to mean sea level, e.g. `31.64″` | The observed pressure, and `auto reduced` if the app worked out the MSL value |
| **Form** | `FORM A` or `FORM B` | The height difference, e.g. `Diff Ht −164 ft` |

Under the header, one line repeats the main inputs (Bty Ht, Stn Ht, surface wind, low clouds). If any Ser 10 override is in use, an **amber note** appears there too.

**The table:**

```
T OF F   TT   VV   DDD
05       71   05   235
10       72   05   235
20       69   05   235
30       66   03   203
40       62   04   170
50       57   06   170
60       53   09   170
```
*(Gun Area example, with TT set to Nearest °. See [section 13](#13-worked-example-2-gun-area-form-b-gun-site-lower).)*

| Column | Meaning | Format |
|---|---|---|
| **T of F** | Time of flight of the shell, in seconds: 05, 10, 20, 30, 40, 50, 60. Each line describes the air that a shell with that flight time passes through. The gun position uses the line nearest its own time of flight, from the firing tables | 2 digits |
| **TT** | **Ballistic temperature in °F**: the single "average" temperature the shell feels over its whole flight. It is the Actual BAT (Ser 13 on Form A, Ser 17 on Form B), rounded as chosen under Calculation options | whole °F by default |
| **VV** | **Ballistic wind speed** for that T of F | 2 digits, e.g. `05` |
| **DDD** | **Ballistic wind direction**, the bearing the wind blows **from** | 3 digits. `360` = from north; `000` = calm |

**Copied text.** **Copy Metelegram** puts this plain text on the clipboard:

```
METTELEGRAM
ST MET : GUN AREA   REGION JAMMU NO 51
TIME   : 1500 HRS   22 NOV 2026
BAR    : 31.64 IN (REDUCED TO MSL)

T OF F    TT    VV   DDD
05        71    05   235
...
```

### 5.2 Ballistic temperature worksheet

This card shows how TT was reached, laid out like the paper form, so it can be compared line by line. The chip on the card says **Form A** or **Form B**.

**Form A (gun site within 150 ft of 1200 ft):**

| Ser | Row | What it is |
|---|---|---|
| 4 | **K′** | (T + X′ + N′) ÷ 3 in °F: today's mean temperature |
| 7 | **K** | Normal mean for this month and time, from **Table B**. The raw table value is shown too |
| 8 | **dk = K′ − K** | **Abnormality of the day**: how much warmer (+) or colder (−) today is than normal |
| 9 | Normal surface temp | **T from Table B**, the same for every T of F |
| 10 | Correction to T | From **Table A**, one value per T of F (none for 05) |
| 11 | Normal ballistic temp | 9 + 10 |
| 12 | dk | From Ser 8, the same for every T of F |
| 13 | **Actual ballistic temp** | 11 + 12 |
| | **TT (Metelegram)** | Ser 13 rounded for the telegram. The label shows which rounding is in use |

**Form B (gun site more than 150 ft above or below 1200 ft):**

Top part, Ser 5–8:

| Ser | Row | What it is |
|---|---|---|
| 5 | **dH** | Bty Ht − Stn Ht (shown as a sum) |
| 6 | **K′** | (T + X′ + N′) ÷ 3 in °F |
| 7 | **K ± dH/300** | K from Table B, adjusted for height (about 1 °F per 300 ft) |
| 8 | **dk** | K′ − (K ± dH/300) |

Middle part, **Ser 9: correction for NBT of the standard station.** This is a table with one row per air layer:

| Column | Meaning |
|---|---|
| (a) Ht of std stn | The layer: Surface, 3000, 5000 … 15000 ft |
| (b) Ht above obs stn | The same heights measured from the gun position (height − dH) |
| (c) Temp at std stn | Normal temperature at that height: Surface from **Table B**, the rest from **Table C** |
| (d) [L − U] × dH ÷ depth | The sum written out: lower-minus-upper temperature × dH ÷ layer depth |
| (e) | The result of (d) |
| (f) 10 … 60 | (e) × the **Table 2** factor for that layer and T of F. Blank where Table 2 has no factor |
| **Total** | Sum of (f) for each T of F |

Bottom part, Ser 11–17:

| Ser | Row | What it is |
|---|---|---|
| 11 | Normal surface temp | T from Table B |
| 12 | Corrn to T | From Table A (none for 05) |
| 13 | NBT | 11 + 12 |
| 14 | Corrn for NBT of std stn | **Ser 10 = − Total** from the Ser 9 table (none for 05). An override shows here in amber |
| 15 | NBT of obs stn | 13 + 14 |
| 16 | dk | From Ser 8 |
| 17 | **Actual BAT** | 15 + 16 |
| | **TT (Metelegram)** | Ser 17 rounded for the telegram |

### 5.3 Wind worksheet

| Row | Meaning |
|---|---|
| 2a Surface wind | Observed bearing / speed (or "calm") |
| 2b Low clouds Bg | Observed bearing, or "not present" |
| ECW speed / ECW bearing | Normal upper wind from the **ECW table** for this month and period (Morning / Evening), for T of F 10–60 |
| VV taken from | `Surface` (05–20) or `ECW` (30–60) |
| DDD taken from | `Surface` (05–20), `Mean sfc & clouds` (30), `Low clouds` (40–60), or `ECW` when there are no low clouds |
| Direction | The direction before rounding, in degrees |
| **VV / DDD (Metelegram)** | The final telegram values |

### 5.4 Reference tables panel
Click **Reference tables · *month*** to unfold it. It shows the values used for the chosen month:
- **ECW:** Morning and Evening speed and bearing for T of F 10–60.
- **Table C:** normal temperature at 3000 … 15000 ft, with the L − U difference between layers.
- **Table 2:** the layer factors.

### 5.5 Printout
**Print / PDF** prints the following, ready for the file:
- a **Met observation** record of all inputs, including any Ser 10 overrides;
- the METTELEGRAM;
- both worksheets.

The buttons, input boxes and the Ballistic Met panel are left off the printout.

---

## 6. The Ballistic Met panel: the graph and the circle

This panel is a **picture of the same answer** shown in the METTELEGRAM card. It helps you spot mistakes at a glance, such as a wind pointing the wrong way or one temperature far from the others.

> **It is not a firing-data tool.** The drawing is **not to scale**. The arc heights and lengths do **not** represent real ranges, heights or trajectories. Only the numbers and directions written on it come from the calculation. It is never printed.

### 6.1 Heading and four tiles
The small line above the title shows **R&R MET · place · time HRS · month**.

| Tile | Meaning |
|---|---|
| **Form** | `A` or `B` |
| **Diff Ht** | Bty Ht − Stn Ht in feet (`+` = guns higher than 1200 ft, `−` = lower) |
| **dk** | Abnormality of the day in °F (`+` = warmer than normal, `−` = colder) |
| **Bar MSL** | Pressure reduced to mean sea level, inches |

### 6.2 The trajectory graph (left)

*Title: "Trajectories · TT & wind per T of F"*

What you see:
- A **gun symbol** on the left, standing on the **ground line** (the hatched strip).
- **Seven coloured arcs**, one per T of F. A longer time of flight is drawn as a **taller, longer arc**, because a shell that flies longer goes higher and further and passes through colder air aloft.
- Each arc has its own colour. The same colours are used in the wind rose:

  | T of F | 05 | 10 | 20 | 30 | 40 | 50 | 60 |
  |---|---|---|---|---|---|---|---|
  | Colour | red-orange | orange | ochre | olive | green | teal | dark blue |

- At the **landing point** of each arc:
  - a coloured **tag with TT** (for example `72°`), the ballistic temperature for that T of F;
  - the **T of F label** under the ground line (for example `10s`).
- At the **top of each arc**, a white "shell" circle with a small **arrow above it**. The arrow shows the wind for that T of F:
  - It points the way the wind is **blowing towards**, which is the opposite of DDD. The note "ARROW = WIND BLOWING TOWARDS" is written in the corner.
  - It is drawn like a map: **up = north, right = east**.
  - Example: DDD `235` (wind from the south-west) gives an arrow pointing up and to the right (towards the north-east).
  - Where the wind is calm or unknown, there is no arrow.
- The arcs animate once when the result changes. They do not re-animate while you type something that gives the same answer.

How to read it: look along the tags from left to right. TT normally changes smoothly from 05 to 60. A sudden jump suggests a typing mistake or an override worth checking.

### 6.3 The wind rose, the circle (right)

*Title: "Wind rose · VV / DDD"*

This is a compass card seen from above:
- **N** (in orange) is at the top, then **E**, **S**, **W**. The outer ring has a tick every 10° and a longer tick every 30°.
- The two dashed inner rings are only guides for needle length. They are not fixed knot values.
- There is **one coloured needle for each T of F**, in the same colours as the trajectory graph. The colour key (05 … 60) is under the circle.
  - **Direction of a needle:** it points **to the DDD bearing**, the direction the wind comes **from**. A needle pointing to 235° means wind from 235°, exactly as in the telegram. This is the opposite of the arrows on the trajectory graph, which show where the wind goes.
  - **Length of a needle:** it is proportional to **VV**, compared with the strongest wind on the telegram (or 10, whichever is bigger). A longer needle means a stronger wind.
  - **Calm (VV 00):** no needle is drawn.
  - **Needles lying on top of each other:** they have the same direction. For example, 05, 10 and 20 always share the surface wind, and 40, 50 and 60 share the low-cloud bearing. They are drawn in order, with 60 at the bottom and 05 on top, so the needle you see at the tip is the longest of the group.

How to read it: you can see at once how the wind turns from the surface (05–20) through T of F 30 (halfway) to the upper wind (40–60). In the Gun Area example:
- the 05/10/20 needles point to 235°;
- the 30 needle points to about 203°;
- the 40/50/60 needles point to 170°, with 60 the longest (VV 09).

---

## 7. How the calculation works

### Step 1: tidy the inputs
| Conversion | Rule |
|---|---|
| °C → °F | × 1.8 + 32 |
| m → ft | × 3.28 |
| Bar at MSL | Bar + 1 inch for every 1000 ft of Bty Ht (Bar + Bty Ht ÷ 1000) |

### Step 2: Form A or Form B?
**Diff Ht (dH) = Bty Ht − Stn Ht**
- **150 ft or less** (either way) → **Form A**
- **more than 150 ft**, higher **or** lower → **Form B**, which adds a height correction

### Step 3: how much warmer or colder than normal is today? (dk)
- **K′** = (T + X′ + N′) ÷ 3: today's average, in °F
- **K** = the normal average for this month and time, from **Table B**
- **Form A:** dk = K′ − K
- **Form B:** first move K to the gun's height, K − dH ÷ 300 (about 1 °F colder per 300 ft higher). Then dk = K′ − (K − dH ÷ 300).
  - Example: guns 164 ft *lower* gives 70.7 + 164/300 = 71.2.

### Step 4: normal temperature along each shell's path (NBT)
- Normal surface temperature **T** from **Table B**
- plus the **Table A** correction for each T of F (none for 05)
- **NBT = T + Table A**

**Form A answer:** Actual BAT = **NBT + dk**. Then go to Step 6.

### Step 5 (Form B only): height correction, Ser 9 and Ser 10
The tables describe the air above a 1200 ft station. If the guns are higher, every layer the shell flies through is higher, and so colder. If the guns are lower, it is warmer.

1. For each layer (surface–3000, 3000–5000, … 13000–15000 ft) take the normal temperatures from **Table B** (surface) and **Table C** (aloft):
   **e = (lower temp − upper temp) × dH ÷ layer depth**. The depth is 3000 for the first layer and 2000 for the others.
2. **Table 2** says how much each layer counts for each T of F. For example, the surface layer counts 0.92 for T of F 10 but only 0.03 for T of F 60, because the long flights spend most of their time high up.
   **f = e × factor**. Add up f for each T of F.
3. **Ser 10 correction = − total** (none for T of F 05).
4. **NBT of obs stn = NBT + correction**
5. **Actual BAT = NBT of obs stn + dk**

**Table 2 factors used:**

| Layer | 10 | 20 | 30 | 40 | 50 | 60 |
|---|---|---|---|---|---|---|
| Surface | .92 | .70 | .30 | .14 | .08 | .03 |
| 3000 | .07 | .27 | .64 | .31 | .17 | .08 |
| 5000 | | | | .43 | .14 | .09 |
| 7000 | | | | | .16 | .09 |
| 9000 | | | | | .28 | .10 |
| 11000 | | | | | | .11 |
| 13000 | | | | | | .27 |

**About the signs:**
- Guns **higher** (dH +) → e is +, the correction is **−** (colder).
- Guns **lower** (dH −) → e is −, the correction is **+** (warmer).

Some hand sheets write the signs inside column (d) differently. The final Ser 10 is the same.

### Step 6: winds (same for Form A and Form B)
| T of F | VV (speed) | DDD (direction) |
|---|---|---|
| 05, 10, 20 | surface wind speed | surface wind bearing |
| 30 | **ECW** speed | **halfway** between the surface wind and the low clouds (taken the short way round the compass) |
| 40, 50, 60 | **ECW** speed | low-cloud bearing |

- **ECW** is the normal upper wind for the month: **Morning** 0000–1145, **Evening** 1200–2345 (Auto), or chosen by hand.
- **No low clouds:** the ECW bearing takes the place of the low-cloud bearing for T of F 30–60.
- **Calm surface wind:** T of F 05–20 become `00` / `000`, and T of F 30 takes the upper direction.

### Step 7: rounding for the telegram
| Item | Rule |
|---|---|
| TT | Chosen under Calculation options: drop decimals (default), nearest whole degree, or 0.1 |
| VV | Nearest whole number, 2 digits |
| DDD | Nearest 1° (or 10°), 3 digits. North is written `360`, calm `000` |
| BAR | 2 decimals |

Rounding of .5 is always **away from zero** (65.5 → 66, −6.75 → −6.8), the same as rounding by hand.

### Reference data built into the app
| Table | What it gives | Source |
|---|---|---|
| Table A | Correction to T for each T of F, every 15 min | Jammu workbook, 12 months |
| Table B | K (normal mean) and T (normal surface temp), every 15 min | Jammu workbook |
| Table C | Normal temperature at 3000 … 15000 ft | Jammu workbook |
| ECW | Morning / Evening wind speed and bearing for T of F 10–60 | Jammu workbook |
| Table 2 | Layer factors for the Form B correction | R&R handwritten table |

---

## 8. Calculation options

| Option | Choices (default **bold**) | What it does |
|---|---|---|
| **ECW period** | **Auto** / Morning / Evening | Which half of the ECW table to use. Auto follows the time (0000–1145 Morning, 1200–2345 Evening) |
| **Working precision** | **As on form** / Full | *As on form* rounds every step the way it is written on paper: 2 decimals on Form A, 1 decimal on Form B. The worksheet then matches a hand-worked sheet line by line. *Full* keeps every decimal until the end; answers can then differ from paper by 0.1 |
| **TT** | **Drop decimals** / Nearest ° / 0.1 | How Actual BAT becomes TT. Example 65.5: Drop decimals → `65`, Nearest ° → `66`, 0.1 → `65.5` |
| **DDD** | **1°** / 10° | Round the wind direction to the nearest degree or the nearest 10° |

> **About the TT rounding:**
> - The **Gun Area** sheet rounds TT to the **nearest** degree (65.5 → 66, 61.6 → 62, 56.7 → 57, 52.8 → 53).
> - The earlier **Ex Area** sheet wrote 77.6 as 77.
>
> Use the option that matches your section's rule. With **Nearest °**, the Gun Area sheet matches exactly.

---

## 9. Ser 10 overrides (Form B only)

When the form is Form B, a card called **Form B · Ser 10 overrides** appears, with one box per T of F. Each box shows the calculated correction in grey.

- Leave them **blank** to use the calculated values. This is normal use.
- Type a value only to force a correction, for example to match a value read off the hand table. The handwritten Table 2 sometimes rounds a .x5 value down: 9.5 × 0.70 = 6.65 is written 6.6, while the app uses 6.7.
- An override turns **amber**. It is reported in the warnings, on the METTELEGRAM card and on the printout.
- **Clear overrides before the next observation.** Reset clears them.

---

## 10. Buttons

| Button | Action |
|---|---|
| **Home** | Back to the home page |
| **Load sample** | Fills in a worked example: *Ex Area · Form B* or *Standard site · Form A* |
| **Reset** | Asks to confirm, then clears **every** field and override, puts the Calculation options back to their defaults, and deletes the saved copy. The page stays empty after a reload |
| **Print / PDF** | Prints the observation record, METTELEGRAM and worksheets. Choose "Save as PDF" in the print window to make a file |
| **Copy Metelegram** (also **Copy** on the card) | Copies the telegram as text. It **refuses** if anything is missing or wrong |
| **Now** | Sets Time to the current time, rounded to the nearest 15 min |
| **Table** | Puts Stn Ht back to 1200 ft |
| **ft / m**, **°F / °C** | Unit switches for Bty Ht and temperatures |

---

## 11. Warnings, errors and safety checks

- **Nothing is assumed.** With no Time or Month, nothing is calculated and the results say "Select Time and Month to read the Jammu tables."
- **Missing inputs** are listed in the status line.
- **Wrong inputs** turn **red** and are explained, for example a bearing outside 0–360 or a negative speed.
- **Warnings** (amber) appear for:
  - Max temp (X′) lower than Min temp (N′)
  - T outside the 24-hour max/min range
  - A temperature above 55 while the unit is °C (looks like °F)
  - All temperatures below 15 while the unit is °F (looks like °C)
  - A Date in a different month from the Month chosen
  - Ser 10 overrides in use
  - Surface wind exactly opposite the low clouds, which makes the T of F 30 direction ambiguous. The warning gives both possible answers; check DDD for 30 by hand
- **Copy is blocked** while the telegram is incomplete or has errors.
- Inputs are saved **in this browser only**, so a page reload keeps them. Nothing is sent anywhere.

---

## 12. Worked example 1: Ex Area (Form B, gun site higher)

**Inputs:** November · 0900 · Place EX AREA · Bty Ht **950 m** (3116 ft) · Stn Ht 1200 ft · Bar 29.51 · Wind 190 / 10 · Low clouds 250 · T / X′ / N′ = 27 / 38 / 18 **°C** (80.6 / 100.4 / 64.4 °F)

**Ser 5–8:**
- dH = +1916 ft, so Form B
- K′ = 81.8
- dk = 81.8 − 60.5 = **+21.3**

| Ser | | 05 | 10 | 20 | 30 | 40 | 50 | 60 |
|---|---|---|---|---|---|---|---|---|
| 11 | Normal surface temp | 65.8 | 65.8 | 65.8 | 65.8 | 65.8 | 65.8 | 65.8 |
| 12 | Corrn to T (Table A) | — | +0.3 | −0.3 | +1.0 | −0.5 | −5.0 | −8.0 |
| 13 | NBT | 65.8 | 66.1 | 65.5 | 66.8 | 65.3 | 60.8 | 57.8 |
| 14 | Corrn for NBT (Ser 10) | — | −9.4 | −9.3* | −9.0 | −8.4 | −6.7 | −5.8 |
| 15 | NBT of obs stn | 65.8 | 56.7 | 56.2 | 57.8 | 56.9 | 54.1 | 52.0 |
| 16 | dk | +21.3 | +21.3 | +21.3 | +21.3 | +21.3 | +21.3 | +21.3 |
| 17 | Actual BAT | 87.1 | 78.0 | 77.5 | 79.1 | 78.2 | 75.4 | 73.3 |

\*The hand-worked sheet has −9.2, from the handwritten Table 2. Typing −9.2 as a Ser 10 override reproduces it exactly (77.6).

**METTELEGRAM** · ST MET EX AREA · TIME 0900 · BAR 32.63

| T of F | 05 | 10 | 20 | 30 | 40 | 50 | 60 |
|---|---|---|---|---|---|---|---|
| TT | 87 | 78 | 77 | 79 | 78 | 75 | 73 |
| VV | 10 | 10 | 10 | 06 | 05 | 06 | 09 |
| DDD | 190 | 190 | 190 | 220 | 250 | 250 | 250 |

The TT row uses Drop decimals, as on that sheet. With Nearest °, TF 20 becomes 78.

---

## 13. Worked example 2: Gun Area (Form B, gun site lower)

**Inputs:** 22 Nov 2026 · 1500 hrs · Place GUN AREA · Jammu 51 · Bty Ht **316 m** (1036 ft) · Stn Ht 1200 ft · Bar 30.6 · Wind 235 / 5 · Low clouds 170 · T / X′ / N′ = 20 / 24 / 12 **°C** (68 / 75.2 / 53.6 °F)

**Ser 5–8:**
- dH = **−164 ft**, so Form B
- K′ = 65.6
- K + 164/300 = 70.7 + 0.55 = 71.2
- dk = 65.6 − 71.2 = **−5.6**

**Ser 9:**

| Layer | (c) temp | (e) | f 10 | f 20 | f 30 | f 40 | f 50 | f 60 |
|---|---|---|---|---|---|---|---|---|
| Surface | 77 | −1.4 | −1.3 | −1.0 | −0.4 | −0.2 | −0.1 | 0.0 |
| 3000 | 51 | −0.8 | −0.1 | −0.2 | −0.5 | −0.2 | −0.1 | −0.1 |
| 5000 | 41 | −0.8 | | | | −0.3 | −0.1 | −0.1 |
| 7000 | 31 | −0.6 | | | | | −0.1 | −0.1 |
| 9000 | 24 | −0.6 | | | | | −0.2 | −0.1 |
| 11000 | 17 | −0.6 | | | | | | −0.1 |
| 13000 | 10 | −0.6 | | | | | | −0.2 |
| **Total** | | | −1.4 | −1.2 | −0.9 | −0.7 | −0.6 | −0.7 |

**Ser 11–17:**

| Ser | | 05 | 10 | 20 | 30 | 40 | 50 | 60 |
|---|---|---|---|---|---|---|---|---|
| 11 | Normal surface temp | 77 | 77 | 77 | 77 | 77 | 77 | 77 |
| 12 | Corrn to T (Table A) | — | −0.8 | −3.5 | −6.8 | −10.5 | −15.3 | −19.3 |
| 13 | NBT | 77.0 | 76.2 | 73.5 | 70.2 | 66.5 | 61.7 | 57.7 |
| 14 | Corrn for NBT (Ser 10) | — | +1.4 | +1.2 | +0.9 | +0.7 | +0.6 | +0.7 |
| 15 | NBT of obs stn | 77.0 | 77.6 | 74.7 | 71.1 | 67.2 | 62.3 | 58.4 |
| 16 | dk | −5.6 | −5.6 | −5.6 | −5.6 | −5.6 | −5.6 | −5.6 |
| 17 | Actual BAT | 71.4 | 72.0 | 69.1 | 65.5 | 61.6 | 56.7 | 52.8 |

**METTELEGRAM** · ST MET GUN AREA · TIME 1500 · BAR 31.64

| T of F | 05 | 10 | 20 | 30 | 40 | 50 | 60 |
|---|---|---|---|---|---|---|---|
| TT (Nearest °) | 71 | 72 | 69 | 66 | 62 | 57 | 53 |
| TT (Drop decimals) | 71 | 72 | 69 | 65 | 61 | 56 | 52 |
| VV | 05 | 05 | 05 | 03 | 04 | 06 | 09 |
| DDD | 235 | 235 | 235 | 203 | 170 | 170 | 170 |

- **ECW:** November, Evening (1500 hrs).
- **DDD for 30:** halfway between 235 and 170 = 202.5, which rounds to 203.

Every value matches the hand-worked sheet when TT is set to **Nearest °**.

---

## 14. Worked example 3: Standard site (Form A)

This is the built-in sample **Load sample → Standard site · Form A**.

**Inputs:** January · 0745 · Site Ht 1250 ft · Stn Ht 1200 ft · Bar 28.65 · Wind 300 / 6 · Low clouds 270 · T / X′ / N′ = 52 / 61 / 41 °F

- Diff Ht = +50 ft, so Form A
- K′ = 51.33
- K = 53.92
- dk = **−2.59**

| Ser | | 05 | 10 | 20 | 30 | 40 | 50 | 60 |
|---|---|---|---|---|---|---|---|---|
| 9 | Normal surface temp | 50.81 | 50.81 | 50.81 | 50.81 | 50.81 | 50.81 | 50.81 |
| 10 | Correction to T | — | +1.00 | +2.25 | +5.94 | +5.06 | +0.63 | −2.38 |
| 11 | NBT | 50.81 | 51.81 | 53.06 | 56.75 | 55.87 | 51.44 | 48.43 |
| 12 | dk | −2.59 | −2.59 | −2.59 | −2.59 | −2.59 | −2.59 | −2.59 |
| 13 | Actual BAT | 48.22 | 49.22 | 50.47 | 54.16 | 53.28 | 48.85 | 45.84 |

**METTELEGRAM** · TIME 0745 · BAR 29.90 (Drop decimals)

| T of F | 05 | 10 | 20 | 30 | 40 | 50 | 60 |
|---|---|---|---|---|---|---|---|
| TT | 48 | 49 | 50 | 54 | 53 | 48 | 45 |
| VV | 06 | 06 | 06 | 05 | 03 | 04 | 07 |
| DDD | 300 | 300 | 300 | 285 | 270 | 270 | 270 |

With Nearest °, TT would be 48 49 50 54 53 49 46.

---

## 15. Glossary

| Term | Meaning |
|---|---|
| **METTELEGRAM** | The short coded message giving TT, VV and DDD for each T of F, sent to the guns |
| **T of F** | Time of flight of the shell, in seconds |
| **TT** | Ballistic temperature for the telegram, °F |
| **VV** | Ballistic wind speed |
| **DDD** | Ballistic wind direction, the bearing the wind comes **from** |
| **BAT / Actual BAT** | Actual ballistic temperature, before rounding to TT |
| **NBT** | Normal ballistic temperature, what TT would be on a normal day |
| **K′** | Today's mean temperature: (T + X′ + N′) ÷ 3 |
| **K** | Normal mean temperature for this month and time (Table B) |
| **dk** | Abnormality of the day: K′ − K (adjusted for height on Form B) |
| **dH / Diff Ht** | Bty Ht − Stn Ht |
| **Stn Ht** | Height of the standard station the tables are made for (Jammu, 1200 ft) |
| **Bty Ht / Site Ht** | Height of the gun position |
| **ECW** | Normal upper wind for the month and time of day, from the tables |
| **Table A** | Correction from surface temperature to NBT, for each T of F |
| **Table B** | K and normal surface temperature T, every 15 minutes |
| **Table C** | Normal temperatures at 3000 … 15000 ft |
| **Table 2** | How much each air layer counts for each T of F (Form B) |
| **MSL** | Mean sea level |
| **Form A / Form B** | Paper worksheets: A when the guns are within 150 ft of Stn Ht, B otherwise |

---

## 16. Updating the reference tables

All tables live inside `met-telegram-calculator.html`, between the `// BEGIN DATA` and `// END DATA` lines. If the Jammu workbook is revised, run:

```powershell
python tools/update_reference_data.py "C:\path\to\Jammu Extract Printout.xlsx"
```

The script first checks that every sheet has the expected layout and that overlapping time slots (1000, 1800, 0200) agree. Then it rewrites the data block. You need Python with `openpyxl` installed.

The Android app carries its own copy of the pages, so rebuild it after any change. First raise `VERSION_CODE` (and `VERSION_NAME`) at the top of `android/build.py` so phones accept it as an update, then run:

```powershell
python android/build.py
```

It refreshes `downloads/Metelegram.apk`; commit and push to publish it. The build needs JDK 17 and the Android SDK (set up under `%LOCALAPPDATA%\Android`) and the signing key in `android/signing/`. That folder is kept out of git; keep it backed up, because updates must be signed with the same key or phones have to uninstall the old app first.

---

## 17. Testing that was done

- **Ex Area** hand-worked Form B sheet (guns 1916 ft higher), entered by hand into the app: **all 21 TT / VV / DDD values match**.
- **Gun Area** hand-worked Form B sheet (guns 164 ft lower), entered into the app:
  - dk, every Ser 9 value, Ser 10–17, BAR, and all VV and DDD **match exactly**;
  - TT matches when set to **Nearest °**.
- A **separate checker**, written independently in Python, was compared with the app on **1,020 cases** (338 Form A and 682 Form B, 254 with overrides). The checker reads the Excel workbook directly and uses exact decimal arithmetic. **0 differences.**
  The cases covered:
  - every month;
  - the 1145 / 1200 ECW switch;
  - Diff Ht of exactly 150 and 151 ft;
  - sites below the station;
  - °C and °F, and heights in metres;
  - calm wind and no clouds;
  - every option.

---

## 18. Limits and things to know

- Only the **Jammu (Region 51)** tables are included.
- **Bar** is in inches. The automatic MSL reduction uses 1 inch per 1000 ft.
- **Form A** has been checked against independent calculations, but not yet against a real filled-in Form A sheet.
- **Print / PDF** layout has not been tested on every printer.
- The Ballistic Met panel is a picture only and is not to scale.
- This tool helps with the calculation. The met section remains responsible for checking the final METTELEGRAM before it is sent.
