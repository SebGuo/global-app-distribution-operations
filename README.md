# Global app distribution | From UK discovery to global rollout

**Sebastian Guo · MEXC · UK Marketing Manager · Growth Operations · 2025**

I raised a UK app availability issue with headquarters and led the launch of a shared download page in **25 days**. After launch, I helped regional teams adapt the experience for a global rollout.

| First launch | Product scope | Adoption |
|---|---|---|
| **25 days** from proposal | **iOS and Android** | Headquarters adopted the UK proposal for global rollout |

[Live product](https://www.mexc.com/download) · [Requirements and rollout](delivery.md) · [Wireframes](prototype.svg) · [A/B analysis](measurement.md)

## Why a shared page?

A user arriving from a community post could follow the same link as someone on the website and still face a different installation process. The device mattered, and app store availability could change by market. A translated campaign message alone could go out of date while the link was still circulating.

I proposed a shared destination where teams could maintain installation guidance centrally and adapt the wording locally. Headquarters adopted the proposal. I consolidated requirements, wrote the product brief, drew wireframes and worked directly with IT on device detection, regional routing and channel tracking. I also wrote and translated copy and supported local teams during rollout.

## How I led delivery

| Milestone | My contribution |
|---|---|
| UK discovery | Identified the gap between campaign links and what users could access in their local store. |
| Headquarters review | Proposed one shared page and consolidated requirements across markets. |
| Before launch | Produced wireframes, wrote and translated copy, and worked with IT on routing and tracking. |
| **Day 25** | Launched the first version. |
| After launch | Helped regional teams adapt and roll out the shared experience. |

## What shipped

![Reconstructed mobile wireframes showing platform selection and guided installation](prototype.svg)


| Decision | Operational value |
|---|---|
| Separate iOS and Android instructions | Users could follow the steps relevant to their device. |
| Adapt guidance by market | Regional teams could account for differences in store availability. |
| Track the source of each visit | Teams could distinguish website, community, creator and partner traffic. |

The core experience remained in use when I reviewed it in December 2026. The public page shows the current interface. The project history is my account of the work.

## Where would I investigate first?

In a simulation with equal traffic, community links produced **68 more clicks but 131 fewer first opens** than the website. I would check for lost attribution in in-app browsers before changing the campaign budget.

| Synthetic channel | Visits | Clicks | First opens | Opens per visit |
|---|---:|---:|---:|---:|
| Website | 1,000 | 615 | 448 | 44.8% |
| Creator | 1,000 | 530 | 342 | 34.2% |
| Community | 1,000 | 683 | 317 | 31.7% |
| Partner | 1,000 | 495 | 306 | 30.6% |

[Download the interactive dashboard](https://raw.githubusercontent.com/SebGuo/global-app-distribution-operations/main/results/app-distribution.html) and open the saved HTML file in a browser. Switch from clicks to first opens and compare iOS with Android.

[Experiment decision](measurement.md) · [SQL funnel](sql/funnel.sql) · [Platform breakdown](results/funnel.csv)

## Reproduce the analysis

Run from the repository root with Python 3.9+ and the standard library.

```sh
python3 analyse.py
python3 experiment.py
python3 dashboard.py
```

The first command validates event ordering and generates the CSV. The second evaluates a separate fictional A/B test. The third builds an offline dashboard from the CSV.

The project history is my account of delivery. The wireframes and rollout checklist are reconstructions. All funnel and experiment figures are synthetic. I have no page-specific production conversion figures to report.
