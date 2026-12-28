# Proposal: an `audiofm` GitHub organization

**Status: proposal only.** No organization has been created and no repository
has been transferred or renamed by this document. Creation and any transfer
require the account owner's explicit decision.

## Why

The AudioFM work spans more than one codebase (a desktop TTS/audiobook studio,
a Telegram-backed storytelling platform, and an Unreal title in progress).
Today everything lives under a personal account, which limits:

- team onboarding (single-owner permissions, no teams/roles),
- a recognizable public namespace for releases and documentation, and
- separation between personal experiments and maintainer-owned products.

## Proposed shape (when approved)

| Name (proposed) | Contents | Visibility |
|---|---|---|
| `audiofm-tts` | AudioFM TTS Studio (Rust/Tauri + Python) | private until release audit passes |
| `audiofm` | AudioFM storytelling platform (FastAPI + bots) | private |
| `aethravya` | Unreal Engine 5.9 title | private |
| `audiofm-docs` | public documentation hub (mirrors the portfolio hub) | public |

Proposed display name: **AudioFM**. Handle must be checked for availability at
creation time; `audiofm-dev` is the fallback candidate. Final choice is the
owner's.

## Governance sketch

- Owner: Jagadee (sole owner initially); teams added only when collaborators join.
- CODEOWNERS + branch protection on release branches; Dependabot on every repo.
- Secrets stay in the owner's accounts; no credentials move with repositories.
- Public documentation repos only ever contain material already cleared for publication.

## Migration checklist (manual, owner-executed, in order)

1. Create the organization; verify the handle and billing/plan.
2. Audit each candidate repo: secrets, large files/models, licensing, release assets.
3. Transfer one repo at a time (start with the smallest); update local remotes.
4. Re-point CI secrets/trusted publishers (e.g. PyPI) to the new owner names.
5. Update public links (portfolio/profile) only after each transfer verifies.
6. Keep redirects: GitHub forwards old URLs after transfer; verify, don't assume.

## Alternatives considered

- **Stay personal** — simplest, already working; revisit when collaborators join.
- **Free personal namespace split** (more repos under `itsjagadee-web`) — cheaper,
  but keeps single-owner semantics.

## Decision needed

Owner to confirm: (a) create or not, (b) handle choice, (c) which repos move
first. Until then this file is the complete record of the proposal.
