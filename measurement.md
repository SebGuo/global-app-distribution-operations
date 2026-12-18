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
