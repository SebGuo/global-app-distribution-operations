# Which channel needs attention first?

[Overview](README.md) · [Generated results](results/funnel.csv) · [Query](sql/funnel.sql)

## Worked example with synthetic data

Each channel has 500 visits per platform. The simulation deliberately gives community traffic a high click rate and a lower chance of opening the app after clicking.

| Source | Visits | Clicks | First opens | Opens per visit |
|---|---:|---:|---:|---:|
| Community | 1,000 | 683 | 317 | 31.7% |
| Website | 1,000 | 615 | 448 | 44.8% |

Community leads by 68 clicks yet trails by 131 first opens. Before spending more on distribution, I would check whether in-app browsers lose attribution during the store handoff. If tracking holds, I would test the instructions shown before that handoff. The example cannot establish why users dropped out.

## Measurement contract

One ID represents one visit with a fixed source and platform. Count each stage once, in order, within 86,400 seconds of entry. A first open requires a matched app event. A click alone gives no evidence of installation. Unmatched opens stay outside the numerator. In production, report match coverage separately and compare only mature cohorts.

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
