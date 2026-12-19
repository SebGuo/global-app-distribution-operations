[Sebastian Guo](https://github.com/SebGuo) &nbsp; / &nbsp; **M01** &nbsp; / &nbsp; Product operations &nbsp; / &nbsp; [Case study](https://sebguo.github.io/cases/m01/) · [Portfolio](https://sebguo.github.io/)

# App Distribution & Mobile Web Access

**MEXC · Marketing & Strategy Manager · UK product operations · 2025**

**[Live dashboard ↗](https://sebguo.github.io/global-app-distribution-operations/)** · [App download](https://www.mexc.com/download) · [Mobile website](https://www.mexc.com/) · [Rollout](delivery.md) · [Wireframes](prototype.svg) · [SQL funnel](sql/funnel.sql)

[![UK activation funnel and daily traffic by registration route](dashboard-preview.jpg)](https://sebguo.github.io/global-app-distribution-operations/)

I raised a UK app availability issue with headquarters and led the launch of a shared download page in **25 days**. After launch, I helped regional teams adapt the experience for a global rollout.

**Case scope** · 25 days to first launch · iOS and Android · UK proposal adopted for global rollout

UK acquisition model · Synthetic data · July–December 2025 · [Attribution and A/B analysis](measurement.md)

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

The live product links show the current interfaces. The project history and wireframes describe my work at the time.

## Mobile web access without a download

Customers who preferred to stay in the browser could use the [MEXC website](https://www.mexc.com/) on their phone and choose **Add to Home Screen** for quicker return visits. I coordinated the work across departments, including the backend changes needed to support this route. The 25-day milestone covers the first release of the download page only.

A home-screen shortcut opens the website. It does not establish that someone installed the native app or created a new account. The model groups browser signups under **Website** and has no separate count of shortcuts or mobile web adoption.

## Iteration after launch

I worked on several rounds of refinements to both the download page and the mobile web experience. Both retained the same core journeys. When I revisited the public interfaces after leaving MEXC, those journeys still looked familiar. That observation covers the visible experience only.

### From support questions to release checks

I investigated campaign links reported as inaccessible, tested help links and maintained guidance for recurring download and registration questions. I also helped colleagues build and review localised landing pages. These examples show how I would turn those reports into repeatable acceptance checks.

| User report | Reproduce and isolate | Close the issue when |
|---|---|---|
| “The link opens a blank page.” | Compare the tagged link in an in-app browser and the system browser. Check redirects and the destination separately. | Both paths show the intended page or a clear supported fallback, with source attribution intact. |
| “I can’t see the app in my store.” | Confirm the device and supported market. Check the current availability message. | The guide shows only available options and an appropriate support route. |
| “I registered but the offer is missing.” | Verify campaign dates, market rules and the link between registration and offer enrolment. | Support can explain the eligibility decision without asking for private details in a public channel. |

For every change, update the landing page and support article together. Log locale, device, route, expected result and retest outcome. The checklist is a reconstruction for this case.

## How much activation can the app route explain?

The UK model assigns **6,378 of 12,023 registrations** to the app route. Counting every UK signup as a download-page conversion would incorrectly include 5,645 website and other registrations. The split illustrates an attribution problem. It cannot measure the actual impact of the launch.

| Simulated route | Sessions | Registrations | Verified | Funded | First paid traders |
|---|---:|---:|---:|---:|---:|
| App | 57,241 | 6,378 | 4,775 | 3,471 | 2,189 |
| Website | 20,805 | 3,966 | 2,982 | 2,185 | 1,417 |
| Other | 5,922 | 1,679 | 1,261 | 936 | 605 |
| **UK before review** | **83,968** | **12,023** | **9,018** | **6,592** | **4,211** |

**Try the dashboard.** Select App and compare iOS with Android. For every 100 simulated download clicks, roughly 48 iOS and 57 Android visitors reach a matched first open. I would check attribution across the store handoff before changing the guide. The simulation assumes different device losses, so this gap demonstrates the diagnostic method.

[Daily data](results/funnel.csv) · [Funnel SQL](sql/funnel.sql) · [Account checks](sql/audit.sql) · [Assumptions and experiment](measurement.md) · [UK growth model](https://github.com/SebGuo/exchange-growth-analytics)

## Reproduce the analysis

The two UK repositories share the **same synthetic accounts**. Never add their totals. The reported registration and first-trader benchmarks set the scale. All route assignments, traffic and device figures are simulated. The launch history comes from my project experience.

Run in order with Python 3.11+ and the standard library.

```sh
python3 source_model.py
python3 analyse.py
python3 dashboard.py
python3 test_model.py
python3 experiment.py
```

Open [the dashboard](https://sebguo.github.io/global-app-distribution-operations/) or load the generated docs/index.html locally. The dashboard works offline. The test checks the source ledger, the 184-day coverage and reconciliation. The final command runs an independent A/B example.

GitHub language statistics exclude the dashboard template and generated HTML. The [template](view.html) and [Python build](dashboard.py) are available for inspection.
