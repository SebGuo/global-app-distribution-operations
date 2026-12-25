# From a UK request to a shared release

[Case overview](README.md) · Reconstructed product brief

## Scope and ownership

I took the initial request to headquarters, consolidated market needs and translated the proposal into wireframes and requirements for IT. I led delivery with IT and helped regional teams adapt the content for the global rollout. The checklist below describes how I would verify a comparable release today.

## Mobile web coordination

I worked across departments to coordinate the mobile web experience and the backend work it required. Customers could use the product in their browser and add a shortcut to their home screen. The download page and the website served different needs.

For a comparable release, I would check that a returning web user can reopen the site from the shortcut and that the visit creates neither an app install nor a duplicate registration in reporting.

## Acceptance criteria

| Situation | Expected behaviour | Release check |
|---|---|---|
| Mobile visitor | Show instructions for the detected platform and allow correction | Test both operating systems and a misidentified browser |
| Desktop visitor | Offer a phone handoff and a readable alternative | Scan on both platforms and verify destination |
| Availability unknown | Show availability information and support | Confirm no automatic forwarding to an unverified destination |
| Local copy changes | Keep button text consistent with the guide | Check line breaks, translated steps and fallback language |
| Repeat click from a creator link | Keep original session attribution | Replay two clicks and confirm one converting visit |

## Proposed interaction

```mermaid
flowchart TD
  A[Open download page] --> B{Available in market?}
  B -->|Unknown or unavailable| C[Availability notice and support]
  B -->|Yes| D{Device}
  D -->|Phone| E[Platform guide]
  D -->|Desktop| F[QR handoff]
  D -->|Unknown| G[Choose platform]
  G --> E
```

## Rollout decision

Keep device handling and event names shared. Let market teams maintain translations and verify local destinations. Before releasing a locale, record the reviewer, device, destination and test date. If a listing changes, pause the affected route, display a support message and retest before restoring it. Other verified locales can remain live.

## Who coordinated each decision?

This is a reconstruction of working relationships. Arrows show handoffs, independent of formal reporting lines.

```mermaid
flowchart TD
  A[UK Growth Operations] -->|Proposal| B[Headquarters]
  B -->|Shared scope| C[Project lead · Sebastian Guo]
  C -->|Wireframes and requirements| D[IT delivery]
  C -->|Copy and guidance| E[Regional marketing teams]
  D -->|Shared release| E
  E -->|Local feedback| C
```

## Prototype review

[Open the reconstructed wireframes](prototype.svg). The first screen lets a visitor correct the device choice. The second makes help available before the store handoff. A useful usability check is whether a visitor who sees the wrong device can recover without returning to the campaign link.
