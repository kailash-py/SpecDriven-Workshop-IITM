## ADDED Requirements

### Requirement: Calculate birth year from age
The system SHALL request the user's current age in years and whether they have already celebrated their birthday in the current calendar year, then calculate and output their estimated birth year.

#### Scenario: User has already celebrated birthday
- **WHEN** the user enters their current age (e.g., 30) and confirms they have celebrated their birthday this year
- **THEN** the system SHALL calculate the birth year as Current Year - Age

#### Scenario: User has not yet celebrated birthday
- **WHEN** the user enters their current age (e.g., 30) and indicates they have not yet celebrated their birthday this year
- **THEN** the system SHALL calculate the birth year as Current Year - Age - 1
