# Challenge: Urgent Mailbox
**Level:** Beginner | **Category:** SOC / Phishing

A student reported this email. As the SOC analyst, investigate `suspicious.eml`.
Open it in a **text editor** to see the raw source. Do not visit any links.

## Find these
1. The IP address that sent the email
2. The domain the link really opens

## Flag
`SPA{ip_domain}`

Example: `SPA{192.0.2.1_example.org}`

## Hints
1. Read the `Received` header.
2. The text of a link and its destination can be different. Read the `href`.
