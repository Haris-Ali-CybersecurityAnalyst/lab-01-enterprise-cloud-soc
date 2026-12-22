![Enterprise Cloud SOC, SIEM and SOAR](assets/banner.png)

# Enterprise Cloud SOC, SIEM and SOAR

![Status](https://img.shields.io/badge/status-completed-2ea44f)
[![Checks](https://github.com/Haris-Ali-CybersecurityAnalyst/lab-01-enterprise-cloud-soc/actions/workflows/checks.yml/badge.svg)](https://github.com/Haris-Ali-CybersecurityAnalyst/lab-01-enterprise-cloud-soc/actions/workflows/checks.yml)

A Microsoft Sentinel lab that detects commands run inside a virtual machine through the Azure control plane, turns them into incidents, and assigns and tags each incident automatically.

> [!NOTE]
> **How to read this repository.** The results are the ones recorded in the original lab. The code is a clean reference version of the design, prepared for publication with example names and addresses. It is not an export of the original environment. Lab evidence is listed in [`evidence/`](evidence/) and is added only after it has been sanitised.

## Why this detection matters

Azure Run Command lets an identity with enough rights run a script inside a VM as root or SYSTEM. It does not need an open port, an SSH key or a password, and nothing appears in the SSH log. An attacker who steals a cloud credential can use it to move from the control plane into a server. MITRE ATT&CK lists the technique as [T1651, Cloud Administration Command](https://attack.mitre.org/techniques/T1651/).

## Architecture

![Detection and response flow](assets/architecture.png)

## Recorded results

![Recorded results: 6 incidents, 29 alert records, 27 automation updates](assets/results.png)

| Measure | Result | Meaning |
|---|---:|---|
| Incidents validated | 6 | Raised by controlled Run Command tests |
| Alert records reviewed | 29 | About 4.8 alerts for each incident |
| Automation updates | 27 | Owner and tag changes attributed to SOAR |

**The main finding is the ratio.** Six incidents held 29 alerts, so the rule reported the same activity more than once. A detection that works but repeats itself costs analyst time, which makes this a tuning gap and not a success.

## How the reference rule prevents duplicates

| Cause | Control in this repository |
|---|---|
| One operation writes several Activity Log rows | Only the final `Success` row is used |
| The rule looks back further than it runs, to catch late data | `ingestion_time()` makes sure that each row is evaluated once |
| Related alerts open separate incidents | Alerts are grouped by account and VM for five hours |

The trade-off is that failed attempts are not reported. A separate low-severity hunting query is a better place for them.

## Repository map

| Path | Purpose |
|---|---|
| [`detections/`](detections/privileged-vm-run-command.kql) | The KQL detection |
| [`hunting/`](hunting/) | Duplicate review, automation audit, and context around an incident |
| [`infra/`](infra/) | Bicep for the network, VM, workspace, Sentinel, rule and automation |
| [`docs/triage-runbook.md`](docs/triage-runbook.md) | What an analyst does with the incident |
| [`evidence/`](evidence/) | Evidence register |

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
