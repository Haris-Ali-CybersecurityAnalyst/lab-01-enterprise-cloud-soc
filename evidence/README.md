# Evidence

Exported from Microsoft Sentinel and Log Analytics on 24 and 25 November 2026.

| Result | File |
|---|---|
| 6 incidents | [`incidents.csv`](data/incidents.csv) |
| 29 alerts for 19 operations | [`alerts.csv`](data/alerts.csv) |
| 27 automation updates | [`automation-updates.csv`](data/automation-updates.csv) |
| First incident investigated and closed | [`incident-1-history.csv`](data/incident-1-history.csv) |
| Azure activity reached the workspace | [`activity-log-query.csv`](data/activity-log-query.csv), [`caller-summary-query.csv`](data/caller-summary-query.csv), [`01-activity-log-query.png`](screenshots/01-activity-log-query.png) |
| Ingestion delay | [`ingestion-delay-query.csv`](data/ingestion-delay-query.csv) |
| Rule is enabled | [`02-analytics-rule-enabled.png`](screenshots/02-analytics-rule-enabled.png) |
| Incident created | [`03-incident-1.png`](screenshots/03-incident-1.png) |
| Owner and tags set automatically | [`04-automation-rule.png`](screenshots/04-automation-rule.png), [`05-incident-2-owner-and-tags.png`](screenshots/05-incident-2-owner-and-tags.png) |

## What was changed before publication

- Personal names, email addresses, subscription, tenant, object and resource IDs were replaced. The same original value always gets the same placeholder within a repository, so records can still be matched.
- Public addresses became `203.0.113.x`, and the lab's home network became `192.0.2.x`. Both ranges are reserved for documentation.
- In screenshots, private details are covered with solid boxes.
- Results, times, status codes and counts were not changed.
- Azure resource names and the `10.10.x.x` addresses of the lab network are kept. They are not secrets, and they make the records readable.

The screenshot of incident 1 shows 4 alerts because it was taken early. The incident ended with 6.
