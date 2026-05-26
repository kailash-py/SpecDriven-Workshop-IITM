## Context

The workspace requires a reliable, standard-library-only Python console utility to perform precise age calculations, conversions, and predictions. The user interacts through a CLI loop, and calculations must correctly handle leap years, month boundaries, and future date checks without external third-party dependencies.

## Goals / Non-Goals

**Goals:**
- Implement the console application entirely in `app.py` using standard Python modules.
- Support clean, structured outputs with visually appealing Unicode dividers and layout borders.
- Include robust boundary validation for invalid date and integer input fields.

**Non-Goals:**
- Building graphical user interfaces (GUI), web apps (Flask, Streamlit), or remote database integrations.
- Adding third-party package dependencies in `requirements.txt`.

## Decisions

### Decision 1: Use Date Arithmetic for Precision Age
- **Option A (Date difference using calendar library):** Explicitly subtract years, months, and days while handling the underflow (e.g., negative days or months) using standard day borrow logic.
- **Option B (Total days / 365.25):** Calculate age by dividing raw days by 365.25.
- **Rationale:** Option A is selected because it produces exact chronological age breakdowns (e.g., "35 years, 11 months, 11 days") conforming with standard legal age measurements, which Option B cannot guarantee due to rounding.

### Decision 2: Pure Python Command-Line Menu loop
- **Option A (Single-run CLI args):** Take arguments via `sys.argv`.
- **Option B (Interactive Menu Loop):** Keep the user inside an interactive input-driven loop until they choose to exit.
- **Rationale:** Option B is selected as it creates a cohesive "suite" feeling, making it accessible to non-technical users and supporting interactive multi-step prompts.

## Risks / Trade-offs

- **Risk:** System timezone or local clock discrepancies → *Mitigation:* Use native Python local datetime methods and clearly output current/birth dates for verification.
- **Risk:** Keyboard interrupts or unexpected exits → *Mitigation:* Catch `KeyboardInterrupt` and exit cleanly.
