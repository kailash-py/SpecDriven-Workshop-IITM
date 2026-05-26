## ADDED Requirements

### Requirement: Calculate exact age from birth date
The system SHALL request a birth year, month, and day, calculate the user's age in exact years, months, and days relative to the current local system date, and calculate the number of days until their next birthday.

#### Scenario: Birthdate is in the past
- **WHEN** the user enters a valid birth date (e.g., June 15, 1990) that is in the past relative to the current date (e.g., May 26, 2026)
- **THEN** the system SHALL output their age in exact years, months, and days, along with the total days lived and countdown to their next birthday

#### Scenario: Birthday is today
- **WHEN** the user enters a birth date where the month and day match the current date
- **THEN** the system SHALL output their age and show a happy birthday greeting
