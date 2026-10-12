---
id: D005
title: Incident Postmortem - Reno Warehouse Management System Outage
company: Meridian Outdoor Gear, Inc.
document_type: Incident Postmortem
incident_id: INC-2026-0914
severity: SEV-1
date_of_incident: 2026-09-14
owner: Tomás Herrera, Director of Distribution
author: Kenji Watanabe, Staff Engineer, Supply Chain Systems
status: Action items in progress
classification: Internal
---

# Incident Postmortem: Reno Warehouse Management System Outage (INC-2026-0914)

This is a blameless postmortem. Its purpose is to understand what happened and improve our systems, not to assign individual fault.

## Summary

From 01:12 PT on Sunday, September 14, 2026 to 08:20 PT on Monday, September 15 (about 31 hours), the warehouse management system (WMS) at the Reno, Nevada distribution center was unavailable. During that time, Reno could not pick, pack, ship, or receive inventory. About 8,400 direct-to-consumer orders shipped one to four days late, and inbound receiving fell four days behind schedule.

The outage started during a scheduled database migration from the WMS vendor's legacy on-premises database to a managed cloud database. A schema conversion script failed partway through and left the inventory location table in an inconsistent state. The rollback plan assumed the legacy database would stay writable, but it had already been set to read-only, so the rollback failed.

## Impact

- **Customer impact:** 8,400 DTC orders delayed. 1,950 customers contacted support, and average support wait time peaked at 47 minutes, compared with a normal 4 minutes.
- **Financial impact:** About $486,000 in total one-time cost:
  - $212,000 in shipping refunds and $15 goodwill credits
  - $148,000 in overtime and temporary labor to clear the backlog
  - $96,000 in expedited outbound freight (2-day air for orders more than 3 days late)
  - $30,000 in emergency vendor professional services
- **Brand impact:** Net Promoter Score fell from 58 (Q2) to 52 (Q3). Social media mentions with negative sentiment rose 6x over the following week.
- **Downstream impact:** Receiving of the first TrailLite 2 inventory shipment was pushed back, increasing launch risk (see document D004).
- **Not affected:** The Columbus, Ohio distribution center runs a separate WMS instance and was not affected. It absorbed about 2,100 rerouted orders.

## Timeline (all times Pacific)

| Time | Event |
|---|---|
| Sep 13, 22:00 | Maintenance window begins. Orders paused at Reno. |
| Sep 13, 23:30 | Legacy database set to read-only, per the vendor runbook. |
| Sep 14, 00:05 | Schema conversion script starts. |
| Sep 14, 01:12 | Script fails on the `inv_location` table because of an unexpected NULL value in a legacy bin-code column. WMS cannot start. |
| Sep 14, 01:40 | On-call engineer pages the vendor. Rollback begins. |
| Sep 14, 02:55 | Rollback fails because the legacy database is read-only and the restore procedure needs write access. Incident escalated to SEV-1. |
| Sep 14, 06:30 | Incident commander (Kenji Watanabe) assigned. Decision made to fix the forward migration instead of attempting a full restore. |
| Sep 14, 09:00 | Customer support notified. Website banner posted about shipping delays. |
| Sep 14, 14:15 | Root cause identified: 312 bin records with NULL bin codes from a 2021 rack reconfiguration. |
| Sep 14, 19:45 | Data cleaned and conversion script patched. Migration restarted. |
| Sep 15, 04:10 | Migration complete. Data validation begins. |
| Sep 15, 06:30 | Inventory cycle counts on 5% sample pass at 99.7% accuracy. |
| Sep 15, 08:20 | WMS restored. Picking resumes. |
| Sep 18, 17:00 | Outbound backlog cleared. |
| Sep 19, 12:00 | Inbound receiving backlog cleared. Incident closed. |

## Root Cause

The direct cause was 312 inventory location records with NULL values in a column the new schema defined as NOT NULL. These records came from a 2021 rack reconfiguration in Zone C that was never fully cleaned up.

Contributing factors:

1. **No full-data rehearsal.** The migration was tested in staging on a 10% data sample that did not include the Zone C records.
2. **Rollback depended on an unverified assumption.** The vendor runbook made the legacy database read-only before the migration. Our internal rollback plan did not account for that step and was never tested end to end.
3. **Slow escalation.** It took 5 hours and 18 minutes from first failure to the assignment of an incident commander, because the on-call rotation for the WMS was not yet linked to the corporate SEV paging policy.
4. **Peak-adjacent timing.** The migration window was scheduled two weeks before major inbound launch inventory, which left little buffer.

## What Went Well

- Columbus absorbed 2,100 orders on short notice.
- Customer support had a templated response and a goodwill credit approved within 8 hours.
- The decision to fix forward instead of restoring from a 24-hour-old backup prevented loss of a full day of inventory transactions.

## Action Items

| # | Action | Owner | Due | Status |
|---|---|---|---|---|
| 1 | Require full-volume data rehearsal in staging for all WMS migrations | Kenji Watanabe | Oct 15, 2026 | Done |
| 2 | Add data quality checks (NULLs, orphaned records) as a pre-migration gate | Kenji Watanabe | Oct 15, 2026 | Done |
| 3 | Rewrite and test the WMS rollback runbook end to end, including vendor steps | Tomás Herrera | Oct 31, 2026 | In progress |
| 4 | Add WMS on-call to the corporate SEV-1 paging policy | IT Operations | Sep 30, 2026 | Done |
| 5 | Freeze all non-emergency WMS changes from Nov 1, 2026 through Jan 5, 2027 (peak season) | Tomás Herrera | Nov 1, 2026 | Planned |
| 6 | Set up Columbus as an automatic failover for DTC orders when Reno is down for more than 2 hours | Grace Liu | Nov 15, 2026 | In progress |
| 7 | Run a Zone C bin data audit and clean up all legacy rack records | Reno Site Ops | Oct 10, 2026 | Done |

## Lessons Learned

Migrations that look routine still need production-scale testing and a rollback that has been proven to work. The Columbus facility showed the value of running two independent distribution centers. Making that capacity an automatic failover is the most important resilience investment before the holiday peak.
