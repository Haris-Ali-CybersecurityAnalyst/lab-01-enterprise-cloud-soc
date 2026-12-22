# Evidence

Each row links a recorded result to the file that proves it. **Pending** means that the result was recorded in the lab, but the file has not been sanitised and added here yet.

| Result | File to add | Status |
|---|---|---|
| 6 incidents validated | `01-incident-queue.png` | Pending |
| 29 alert records | `02-alerts-per-incident.csv` | Pending |
| 27 automation updates | `03-automation-audit.csv` | Pending |
| Rule is enabled | `04-analytics-rule.png` | Pending |
| Owner and tags set automatically | `05-incident-timeline.png` | Pending |

## Before a file is added

1. Remove subscription, tenant, object and workspace IDs, public IP addresses, email addresses, user names, tokens and keys. Cover them with a solid box. Blur can be reversed.
2. Check the browser address bar, the tabs and the account menu in every screenshot.
3. Remove image metadata: `exiftool -all= image.png`.
4. Give the date and the tool version in the file or beside it.
