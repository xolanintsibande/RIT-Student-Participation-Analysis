# Data Dictionary

## Source fields

| Field | Description | Type |
|---|---|---|
| `LearnerSignUpDateTime` | Date and time the learner registered on the platform | datetime |
| `OpportunityID` | Unique identifier for the opportunity | integer/string |
| `OpportunityName` | Title of the opportunity | string |
| `OpportunityCategory` | Opportunity type: Internship, Course, Event, Competition, or Engagement | string |
| `OpportunityEndDate` | Date the opportunity ends | date |
| `FirstName` | Learner first name | string |
| `DateOfBirth` | Learner date of birth | date |
| `Gender` | Learner gender | string |
| `Country` | Learner country | string |
| `InstitutionName` | Learner institution | string |
| `Major` | Learner current or intended major | string |
| `EntryCreatedAt` | Date and time the application entry was created | datetime |
| `StatusDescription` | Application or participation status | string |
| `StatusCode` | Encoded application status | integer/string |
| `ApplyDate` | Date the learner applied | date |
| `OpportunityStartDate` | Date the opportunity begins; missing for 44.3% of records | date |

## Status mapping

| Code | Status |
|---:|---|
| 1010 | Applied |
| 1030 | Rejected |
| 1040 | Waitlisted |
| 1050 | Dropped Out |
| 1070 | Team Allocated |
| 1080 | Started |
| 1110 | Withdraw |
| 1120 | Rewards Award |

## Derived fields

| Field | Definition | Purpose |
|---|---|---|
| `Age` | Age calculated from date of birth using a defined reference date | Demographic analysis |
| `Age_Group` | Age bucket: under 18, 18–22, 23–26, 27–30, 31+ | Segmented analysis |
| `days_to_apply` | Days between signup and application | Application-timing analysis |
| `ApplyYear` | Year of application | Trend analysis |
| `ApplyMonth` | Month of application | Seasonality analysis |
| `ApplyDayOfWeek` | Day of week of application | Behavioral analysis |
| `apply_YM` | Application year-month period | Cohort analysis |
| `opp_duration_days` | Days between opportunity start and end | Duration analysis; available only when start date exists |
| `Engaged_Flag` | 1 for Team Allocated, Started, or Rewards Award; otherwise 0 | Binary participation/engagement target |

## Target definition

`Engaged_Flag = 1` if the application status is `Team Allocated`, `Started`, or `Rewards Award`. All other statuses are coded 0.

This definition reflects the project team’s agreed participation threshold. It does not by itself establish completion, quality of participation, or long-term retention.
