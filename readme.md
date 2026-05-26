# ✨ Premium Age Calculator Suite ✨

A highly precise, elegant, and feature-rich Python command-line application to perform various age calculations and conversions. Built using pure Python standard library modules (`datetime`, `sys`), this application operates smoothly on any machine with Python 3 installed.

---

## 🚀 Features

The **Premium Age Calculator Suite** provides three core modules designed to handle all aspects of age-related computations with high precision:

### 1. 📅 Precise Age & Birthday Countdown
* **How it works:** Input your year, month, and day of birth.
* **Output:**
  * **Precise Age:** Calculates your exact age in **Years, Months, and Days** (correctly handling borrowing and leap years).
  * **Total Days Lived:** Displays the cumulative days since your birth.
  * **Birthday Countdown:** Tells you exactly how many days remain until your next birthday and the weekday it falls on.
  * **Special Celebration:** Displays a festive visual greeting if it's your birthday!

### 2. ⚡ Age breakdown / Time Converter
* **How it works:** Input your current age in years.
* **Output:** Translates your age into multiple time metrics:
  * Months
  * Weeks (averaging leap years)
  * Days (averaging leap years)
  * Hours
  * Minutes
  * Seconds

### 3. 🔮 Birth Year Estimator
* **How it works:** Enter your age and specify whether you have already celebrated your birthday this year.
* **Output:** Displays your exact calculated birth year.

---

## 🛠️ Requirements & Installation

This application requires only standard **Python 3.x** and uses no external dependencies, ensuring compatibility and secure execution on all platforms.

1. Ensure Python 3 is installed:
   ```bash
   python --version
   ```

2. Clone this repository or navigate to the source directory:
   ```bash
   cd SpecDriven-Workshop-IITM
   ```

---

## 💻 How to Run

Launch the interactive CLI menu by running:

```bash
python app.py
```

### 🎮 Interface Preview

```text
============================================================
║              ✨ PREMIUM AGE CALCULATOR SUITE ✨            ║
============================================================
 1. Calculate exact age from Birth Date
 2. Convert current Age into months, days, seconds
 3. Calculate birth year from current Age
 4. Exit
------------------------------------------------------------
👉 Select an option (1-4): 
```

---

## 🛡️ Error Handling & Robustness
* **Leap Year Intelligence:** Prevents invalid date inputs (e.g., entering `29` for February on non-leap years).
* **Future Date Blocker:** Rejects date entries that exist in the future relative to the current local system date.
* **Safe CLI Input Loop:** Protects against application crashes by catching empty inputs or non-numeric characters and prompting the user gently to correct their inputs.
* **Graceful Exit:** Supports menu option `4` or Standard interrupt signals (`Ctrl+C`) to exit cleanly without dumping stack traces.

---

*Crafted as a sleek and functional utility for Python enthusiasts.*
