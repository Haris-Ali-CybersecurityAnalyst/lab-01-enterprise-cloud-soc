![Enterprise Cloud SOC, SIEM and SOAR](assets/banner.png)

# Enterprise Cloud SOC, SIEM and SOAR

![Status](https://img.shields.io/badge/status-completed-2ea44f)
[![Checks](https://github.com/Haris-Ali-CybersecurityAnalyst/lab-01-enterprise-cloud-soc/actions/workflows/checks.yml/badge.svg)](https://github.com/Haris-Ali-CybersecurityAnalyst/lab-01-enterprise-cloud-soc/actions/workflows/checks.yml)

A Microsoft Sentinel lab that detects commands run inside a virtual machine through the Azure control plane, turns them into incidents, and assigns and tags each incident automatically.

> [!NOTE]
> **How to read this repository.** [`original/`](original/) holds the detection and automation rules exported from the lab. [`evidence/`](evidence/) holds what the lab recorded. Account names, IDs and addresses were removed or replaced before publication, and [`evidence/README.md`](evidence/README.md) says how. The rest of the code is a separate reference version, prepared for publication after the lab.

## Why this detection matters

Azure Run Command lets an identity with enough rights run a script inside a VM as root or SYSTEM. It does not need an open port, an SSH key or a password, and nothing appears in the SSH log. An attacker who steals a cloud credential can use it to move from the control plane into a server. MITRE ATT&CK lists the technique as [T1651, Cloud Administration Command](https://attack.mitre.org/techniques/T1651/).

## Architecture

![Detection and response flow](assets/architecture.png)

## Recorded results

![Recorded results: 6 incidents, 29 alert records, 27 automation updates](assets/results.png)

| Measure | Result | Source |
|---|---:|---|
| Incidents from this detection | 6 | [`incidents.csv`](evidence/data/incidents.csv) |
| Alert records | 29 | [`alerts.csv`](evidence/data/alerts.csv) |
| Separate Run Command operations in those alerts | 19 | [`alerts.csv`](evidence/data/alerts.csv) |
| Updates made by the automation rule | 27 | [`automation-updates.csv`](evidence/data/automation-updates.csv) |
| Log ingestion delay, 4 events | 333 to 589 seconds | [`ingestion-delay-query.csv`](evidence/data/ingestion-delay-query.csv) |

### Two problems the data shows

**The same command was reported two or three times.** The rule runs every 5 minutes and looks back 15 minutes, so one event stays in view for several runs. Each of the 19 operations appears in two or three alerts. The rule removes duplicates inside one run, but not between runs.

**The automation ran twice.** Two enabled automation rules share the same name and actions. The first incident they handled has 3 updates (owner and two tags). Every later one has 6.

The first incident was investigated by hand and closed as *Benign Positive, suspicious but expected*. Its [full history](evidence/data/incident-1-history.csv) is included.

## In the lab

![The first incident, created by the custom rule. The source address is covered](evidence/screenshots/03-incident-1.png)

*The first incident, created by the custom rule. The source address is covered*

![Incident 2 with an owner and both tags set by automation. Personal details are covered](evidence/screenshots/05-incident-2-owner-and-tags.png)

*Incident 2 with an owner and both tags set by automation. Personal details are covered*

## How the reference rule prevents duplicates

The [reference rule](detections/privileged-vm-run-command.kql) is a proposed fix. It was not deployed in the lab, so no reduction has been measured.

| Cause | Control in this repository |
|---|---|
| One operation writes several Activity Log rows | Only the final `Success` row is used |
| The rule looks back further than it runs, to catch late data | `ingestion_time()` makes sure that each row is evaluated once |
| Related alerts open separate incidents | Alerts are grouped by account and VM for five hours |

The trade-off is that failed attempts are not reported. A separate low-severity hunting query is a better place for them.

## Repository map

| Path | Purpose |
|---|---|
| [`original/vm-run-command-rule.kql`](original/vm-run-command-rule.kql) | **The rule used in the lab**, with its [full settings](original/vm-run-command-rule.json) |
| [`original/automation-rules.json`](original/automation-rules.json) | **The automation rules used in the lab** |
| [`evidence/`](evidence/) | Data exports and five screenshots |
| [`detections/`](detections/privileged-vm-run-command.kql) | Reference detection with duplicate control |
| [`hunting/`](hunting/) | Duplicate review, automation audit, and context around an incident |
| [`infra/`](infra/) | Reference Bicep for the network, VM, workspace, Sentinel, rule and automation |
| [`docs/triage-runbook.md`](docs/triage-runbook.md) | What an analyst does with the incident |

## Deploy

You need an Azure subscription, the Azure CLI, and rights to assign roles. The VM and log ingestion cost money, so delete the resource group when you finish.

```bash
az group create --name soclab-rg --location westeurope
az deployment group create --resource-group soclab-rg --template-file infra/main.bicep \
  --parameters sshPublicKey="$(cat ~/.ssh/id_ed25519.pub)" adminSourceCidr=<your-ip>/32 \
               analystObjectId=<object-id> analystUpn=<user@domain>
az deployment sub create --location westeurope --template-file infra/activity-log.bicep \
  --parameters workspaceId=<workspaceId output>
```

Then produce one harmless event and wait for the rule to run:

```bash
az vm run-command invoke --resource-group soclab-rg --name soclab-vm \
  --command-id RunShellScript --scripts "id"
```

## Limits

- The reference templates compile, but they have not been deployed as a set. Test them in a lab subscription first.
- The tests were controlled. They show that the rule works, not how often it would raise false alarms in a busy subscription.
- Legitimate automation also uses Run Command. A production rule needs an allow-list of known service principals.

## Related labs

- [Lab 05: Cloud Security Posture](https://github.com/Haris-Ali-CybersecurityAnalyst/lab-05-cloud-security-posture) finds the weak settings that this lab watches for abuse.
- [Lab 03: AI Runtime Security](https://github.com/Haris-Ali-CybersecurityAnalyst/lab-03-ai-runtime-security) sends AI security events to the same Sentinel workflow.

---

**Haris Ali** · [GitHub](https://github.com/Haris-Ali-CybersecurityAnalyst) · [LinkedIn](https://www.linkedin.com/in/harisali-infosec) · [All labs](https://github.com/Haris-Ali-CybersecurityAnalyst/cybersecurity-labs-portfolio)
