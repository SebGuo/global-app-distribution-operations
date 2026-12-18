# From a UK request to a shared release

[Case overview](README.md) · Reconstructed product brief

## Scope and ownership

I took the initial request to headquarters, consolidated market needs and translated the proposal into wireframes and requirements for IT. The first release took 25 days. I then helped other markets adapt the content. The checklist below describes how I would verify a comparable release today.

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
