# Challenge: New Admin
**Level:** Beginner | **Category:** SOC / Windows Logs

Someone may have created a backdoor administrator on SRV01.
Investigate `security_events.csv`.

## Find these
1. The new account that was added to Administrators
2. The IP address the attacker logged in from

## Flag
`SPA{account_ip}`

Example: `SPA{bob_192.0.2.1}`

## Hints
1. Event ID 4720 = account created, 4732 = added to a local group.
2. See who created the account, then find that user's logon (4624) just before.
