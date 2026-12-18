# Global app distribution | Product operations

**Sebastian Guo · MEXC · UK Growth Operations · 2025**

I raised a UK app availability issue with headquarters and led the launch of a shared download page in **25 days**. After launch, I helped regional teams adapt the experience for a global rollout.

[Live product](https://www.mexc.com/download) · [Requirements and rollout](delivery.md) · [SQL funnel](sql/funnel.sql) · [Example results](results/funnel.csv)

## Why a shared page?

A user arriving from a community post could follow the same link as someone on the website and still face a different installation process. The device mattered, and app store availability could change by market. A translated campaign message alone could go out of date while the link was still circulating.

I proposed a shared destination where teams could maintain installation guidance centrally and adapt the wording locally. Headquarters adopted the proposal. I consolidated requirements, wrote the product brief, drew wireframes and worked directly with IT on device detection, regional routing and channel tracking. I also wrote and translated copy and supported local teams during rollout.

## What shipped

| Decision | Operational value |
|---|---|
| Separate iOS and Android instructions | Users could follow the steps relevant to their device. |
| Adapt guidance by market | Regional teams could account for differences in store availability. |
| Track the source of each visit | Teams could distinguish website, community, creator and partner traffic. |

The core experience remained in use when I reviewed it in December 2026. The public page shows the current interface. The project history is my account of the work.

## How I would evaluate the next change

Would clearer instructions help more visitors open the app, or simply increase clicks? The [measurement plan](measurement.md) uses first opens per visit as the primary outcome. In the synthetic example, community traffic generates 68 more clicks than website traffic but 131 fewer first opens across equal numbers of visits.

Run `python3 analyse.py` with Python 3.9+ from the repository root. It builds synthetic events in memory, runs SQLite queries, checks event ordering and writes a CSV. No external dependencies or customer data are required.

**Evidence boundary.** The delivery timeline and rollout describe my work. The documents are reconstructions. The analytical example is new and uses fictional traffic. Page-level install and conversion figures are unavailable.
