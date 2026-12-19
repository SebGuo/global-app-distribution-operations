# Measurement and reconciliation

[Dashboard](https://sebguo.github.io/global-app-distribution-operations/) · [Case](README.md)

## Which account gets credit?

The [UK growth model](https://github.com/SebGuo/exchange-growth-analytics/tree/be26b0c601b528c57966dbcf4fab39015205c27b) supplies the synthetic cohort. This repository includes a copy of its generator with directory creation added and six comparison fields from its cohort report.

- **Channel** records acquisition. The model normalises URL paths, treats the three matching UK routes as Direct, and maps creators to KOL and partners to BD. The remaining channels are Referral, Paid search, Paid social and Organic. Conflicting creator or partner paths stop this simulation for review.
- **Route** records registration. Each unique account receives one simulated route. App means a modelled download-page journey ending in mobile signup. Website means signup in a browser. Other covers assisted or unclassified signups. A mobile browser signup belongs to Website. Adding a home-screen shortcut or using the app later does not create another signup. The simulation cannot isolate mobile web usage or measure shortcut adoption.
- **Device** applies only to App. The SQL join collapses repeat events to first qualifying dates. Verification precedes funding and only a fee-bearing futures fill on or after funding counts. Same-day transitions are allowed. The ledger contains 369 users with waived fills only. None qualifies through those fills.
- **Window** covers UTC registration cohorts from July through December 2025, with events through 31 December. The daily first-trader series groups by signup day. A late December signup has less observation time than a July signup.

## What was simulated?

The model works backwards from the shared account ledger. It draws one route per account from channel-specific probabilities and assigns devices to App signups. Daily loss counts are sampled separately for each channel and route using the [seeded assumptions](analyse.py). Each app signup has one modelled first open, click and visit on its cohort day. Additional sessions drop out at each step. Non-app visits skip download events. Visits count sessions, so never interpret them as distinct people.

The simulation increases expected **non-converting traffic** by a factor of 1.22 on weekends and 1.64 during 11–16 August, 6–10 October and 24–30 November. These multipliers compound. The calendar is illustrative and cannot support causal estimates. Existing customer counts stay fixed. For the full UK sample, daily visits average 414.2 on ordinary weekdays, 478.2 on non-campaign weekends and 670.6 on campaign days.

## Account review

The primary funnel includes all accounts. Screening removes unresolved or confirmed abuse cases and accounts with outstanding or failed VPN rechecks. The lower panel reports 11,582 eligible registrations and 4,064 paid traders for the full selection. The build compares verified, funded, registered and first-trader counts for all 42 month–channel groups with [the pinned benchmark](reference.csv).

## Proposed experiment

Randomly assign eligible visitors within each platform and channel to current copy or a short platform-specific guide. Keep assignment stable across repeat visits and use the first eligible visit per visitor. Measure matched first opens per visitor within 24 hours. Monitor help requests and attribution coverage. Set the minimum useful effect and sample size before launch using a measured baseline. Wait for the full observation window and review uncertainty before deciding whether to expand.

## Worked A/B decision · synthetic, independent of the channel simulation

Suppose we want at least a two percentage point improvement in first opens per visitor to justify translating new copy. Each visitor enters one group once.

| Group | Visitors | First opens | Rate |
|---|---:|---:|---:|
| A · Current copy | 1,000 | 320 | 32.0% |
| B · Short guide | 1,000 | 355 | 35.5% |

**Decision: keep the current copy.** The estimated difference is +3.5 percentage points. The approximate 95% confidence interval runs from −0.64 to +7.64 points. It includes both a small loss and a worthwhile gain. Check tracking coverage, then size a fresh test for the two-point threshold before committing to translation.

[Python calculation](experiment.py) uses the independent two-proportion normal approximation with separate variance estimates. This illustration does not estimate the historical impact of the download page.
