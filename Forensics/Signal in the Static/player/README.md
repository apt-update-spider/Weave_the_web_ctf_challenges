# Challenge: One Real Alert
**Level:** Beginner | **Category:** SOC / Alert Triage

You have 10 alerts in `alerts.csv`. Only **one** is a real attack.
Use `asset_notes.txt` to rule out the false alarms.

## Flag
`SPA{alertid_sourceip}`

Example: `SPA{A-100_192.0.2.1}`

## Hints
1. High severity does not always mean a real attack.
2. Which activity is not explained by the SOC notes?
