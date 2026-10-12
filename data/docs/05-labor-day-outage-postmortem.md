---
id: HAL-OPS-031
title: Incident Postmortem - Labor Day Sale Inventory Sync Outage
document_type: Incident Postmortem
company: Halcyon Outdoor Co.
owner: Sam Kowalczyk, Director of Engineering
incident_date: 2026-09-05
date: 2026-09-18
severity: SEV-1
status: Action items in progress
classification: Internal Confidential
---

# Incident Postmortem: Labor Day Sale Inventory Sync Outage

## Summary

On **Saturday, September 5, 2026**, from **9:12 a.m. to 3:48 p.m. Mountain Time** (6 hours and 36 minutes), Halcyon's storefront could not sync inventory with the warehouse management system (WMS) run by Pinecrest Fulfillment Partners. The storefront marked most products as out of stock, and orders that did go through could not be sent to the Reno warehouse.

The outage happened on the busiest day of our Labor Day Sale, which ran from September 3 through September 7. This is a blameless postmortem. Its purpose is to understand what happened and prevent it from happening again.

**Author:** Sam Kowalczyk, Director of Engineering
**Contributors:** Priya Raman (VP of Operations), Alicia Moreno (Customer Experience Manager), Devin Hart (Senior Platform Engineer)

## Customer and Business Impact

- About **14,200 orders** were delayed by 1 to 3 days.
- About **3,100 orders** were cancelled, either by customers or because inventory was oversold.
- Estimated **lost revenue: $1.9 million**, based on sessions and conversion rates on comparable sale days.
- **$310,000** in expedited shipping costs to upgrade delayed orders to two-day delivery.
- Customer support contacts were 4.6 times normal volume on September 5 and 6. The average first response time reached 19 hours, against our 4-hour target.
- Affected customers received a 15% discount code valid through October 31.

## Timeline (Mountain Time)

| Time | Event |
|---|---|
| Sep 5, 8:55 a.m. | Pinecrest begins a WMS database migration to a new inventory schema. Halcyon is not notified. |
| 9:12 a.m. | The migration locks the WMS inventory table. Calls to the inventory sync API start timing out. |
| 9:20 a.m. | Halcyon's storefront marks SKUs with stale inventory as out of stock, as designed. About 70% of the catalog shows "Sold Out." |
| 9:31 a.m. | Halcyon on-call engineer Devin Hart is paged for API error rates above 25%. |
| 9:58 a.m. | Halcyon confirms the errors come from the Pinecrest WMS and calls Pinecrest's support line. |
| 11:52 a.m. | Pinecrest sends its first written notice, confirming a "database maintenance issue" (2 hours 40 minutes after the outage began). |
| 12:30 p.m. | Halcyon pauses all paid marketing for the sale to stop sending traffic to sold-out pages. |
| 1:15 p.m. | Pinecrest decides to roll back the migration. |
| 3:48 p.m. | Rollback completes and inventory sync resumes. The storefront shows correct stock levels. |
| 5:30 p.m. | Halcyon finds 412 oversold orders caused by stale counts after recovery and starts outreach. |
| Sep 6 to 8 | Backlog of delayed orders shipped with expedited upgrades. |

## Root Cause

Pinecrest ran a non-emergency database migration on its production WMS during the Labor Day Peak Period. Under Section 8 of the Master Services Agreement (HAL-LEG-007), Pinecrest must give 14 days' written notice and get Halcyon's written approval before any non-emergency WMS change during a Peak Period. Pinecrest gave no notice. In its root-cause analysis, Pinecrest said the migration was scheduled by an engineering team that did not know about the change freeze.

The migration took an exclusive lock on the inventory table, which blocked every read by the inventory sync API. Pinecrest had not tested the migration against a production-sized data set, so it ran far longer than expected.

## Contributing Factors

1. **No fallback in the storefront.** Our storefront treats inventory counts older than 15 minutes as zero to avoid overselling. That rule is sensible in a short blip, but during a long outage it took most of the catalog offline.
2. **Late vendor notification.** Pinecrest's first notice came 2 hours 40 minutes after the outage began. The MSA requires notice of a Severity 1 incident within 1 hour.
3. **Slow internal escalation.** It took 46 minutes from the first page to reach Pinecrest by phone because the Pinecrest escalation contact list in our runbook was out of date.
4. **Paid marketing kept running** for more than three hours, sending traffic to sold-out pages.

## Contract and SLA Implications

- September WMS availability was **99.08%** (6 hours 36 minutes of downtime in a 720-hour month). That falls in the 99.0% to below 99.9% band, which earns a **5% service credit** on September fees under Section 6.
- Pinecrest also missed the same-day shipping SLA in September (96.1% vs. 98%), which adds a further 3% credit.
- This is Pinecrest's **second SLA failure in a rolling six-month window**, after the May 2026 order accuracy miss (99.4% vs. 99.7%). A third SLA failure by the end of October 2026 would give Halcyon the right to terminate for cause under Section 11.
- Running an unannounced change during a Peak Period that caused a Severity 1 incident is a **material breach** under Section 8. Material breaches of Section 8 are excluded from the 12-month liability cap (Section 10), so Halcyon may claim damages beyond service credits.

Priya Raman sent Pinecrest a formal notice of breach and service credit claim on September 11, 2026.

## What Went Well

- Automated alerts caught the error spike within 19 minutes.
- The customer experience team set up an overflow queue and brought in 12 off-shift agents within 2 hours.
- The decision to pause paid marketing prevented an estimated $85,000 in wasted ad spend.

## Action Items

| # | Action | Owner | Due date | Status |
|---|---|---|---|---|
| 1 | Add a "degraded mode" so the storefront keeps selling top SKUs using last-known inventory with a safety buffer during WMS outages | Devin Hart | 2026-10-30 | In progress |
| 2 | Update the Pinecrest escalation contacts in the on-call runbook and verify them every quarter | Sam Kowalczyk | 2026-09-25 | Done |
| 3 | Get written confirmation from Pinecrest of the November 15 to December 31 change freeze, including the names of their responsible engineering leads | Priya Raman | 2026-10-15 | In progress |
| 4 | Automatically pause paid campaigns when more than 30% of the catalog is out of stock | Marketing Ops | 2026-11-01 | Not started |
| 5 | Run an end-to-end peak-readiness game day with Pinecrest, including a simulated WMS outage | Sam Kowalczyk and Priya Raman | 2026-11-06 | Scheduled |
| 6 | Pursue service credits and damages for the Section 8 breach | Priya Raman with Legal | 2026-10-31 | In progress |
| 7 | Evaluate a secondary 3PL to reduce single-vendor risk (see the Q3 2026 QBR) | Priya Raman | 2027-03-31 | In progress |

## Lessons Learned

Fail-safe behavior that protects us in a five-minute outage can hurt us in a six-hour one. Contract protections such as change freezes only work if the vendor's engineering teams know about them, so we will check vendor readiness directly before each peak period instead of relying on the contract alone.
