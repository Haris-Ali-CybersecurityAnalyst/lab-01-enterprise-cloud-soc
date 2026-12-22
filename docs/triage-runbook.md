# Triage runbook: privileged VM Run Command

**Goal:** decide within 15 minutes whether the command was authorised.

## 1. Read the incident

Note the caller, source address, target VM, time and correlation ID.

## 2. Ask four questions

| Question | Where to look | Suspicious when |
|---|---|---|
| Is the caller expected to manage this VM? | Role assignments, change record | No ticket, or a new role assignment |
| Is the source address normal? | `SigninLogs`, `AADServicePrincipalSignInLogs` | New country, hosting provider or anonymiser |
| What else did the caller do? | [`run-command-context.kql`](../hunting/run-command-context.kql) | Role changes, key listing or disk snapshots |
| What ran on the VM? | On Linux, `/var/lib/waagent/run-command/` and the system journal | Downloads, new users, new keys or cron jobs |

The Activity Log records that a command ran. It does not record the script, so evidence from the VM is needed.

## 3. Decide

- **Authorised:** record the ticket, close as *Benign positive*, and consider an allow-list entry for that service principal.
- **Unclear after 15 minutes:** treat as unauthorised.
- **Unauthorised:** go to containment.

## 4. Contain

1. Revoke the caller's sessions and disable the account or rotate the credential.
2. Remove the role assignment that allowed the action.
3. Isolate the VM with a deny-all network security group. Do not delete it.
4. Snapshot the disks before any clean-up.

## 5. Tune

Run [`duplicate-alert-review.kql`](../hunting/duplicate-alert-review.kql). If one operation produced more than one alert, fix the rule, not the queue.
