# CLAUDE.md (family_web)

Static marketing site for the family app in `/home/ante/git/family_project`.

## Hard rule: no publishing without approval

- Never run `git push`, create or delete GitHub repositories, enable or change
  GitHub Pages, set a custom domain, or change DNS unless the user explicitly
  asks for that action in the current turn.
- Local commits are fine. Publishing is not.
- This rule comes from the user on 2026-12-09, after an unapproved push. Treat
  any earlier deployment or approval as expired.

## Project

- Site: `/home/ante/git/family_web`
- Canonical URL: `https://www.wakeup-your-friend.club/` (www pattern, like `kenosis-web`)
- App source: `/home/ante/git/family_project`, package `com.diondev.battmonhub`,
  named "Remote Device Monitor" on Google Play. This site deliberately brands it
  "Wake Up Your Friend", the user's choice for the domain.
- No build step: plain HTML/CSS/JS. Preview with `python3 -m http.server 8000`.
- Deployment, only when approved: separate GitHub repo `family-web`, Pages from
  branch `main`, Porkbun DNS with `www` CNAME to `octoflashdev.github.io` plus
  GitHub apex A records. Full runbook in `README.md`.

## Copy rules

- No em dashes anywhere, in copy, titles, comments or docs.
- **Fact-check every statement against the app code before committing.**
  This applies to every feature, default, setting name and location, limit,
  status word, role, retention period, price, platform or version claim on
  the site. The user has been burned by stale copy (quiet hours removed,
  sharing defaults changed, fixed prices, "opt-in" when it is opt-out), so
  treat unverified copy as a bug.
- **Code wins over docs and memory.** `docs/ring_groups.md`,
  `docs/billing.md` and earlier summaries can lag the app. Read the current
  implementation in `/home/ante/git/family_project`:
  - Rings, statuses, roles, invites, rate limits, retention, sharing defaults:
    `functions/index.js`, `database.rules.json`, `lib/features/ring_groups/`,
    `lib/views/ring_group_view.dart`, `lib/models/ring_group.dart`.
  - Settings labels, defaults and opt-outs: `_buildMySettings` in
    `lib/views/ring_group_view.dart`, `applyShareToggle` and
    `getGroupPresence` in `functions/index.js`, English strings in
    `lib/src/localization/app_en.arb` (quote UI labels verbatim).
  - DND schedule: `functions/dnd_schedule_helpers.js`, `setDndSchedule` and
    `isNotificationDndActive` in `functions/index.js`, plus the app's DND
    editor. Rings are never suppressed by DND or a schedule.
  - Tiers and billing: `lib/models/subscription_tier.dart`,
    `lib/views/subscription_view.dart`, `docs/billing.md`,
    `docs/google_sites_content.md`. Do not hardcode euro prices or claim a
    monthly price is universal: invited members join free, group creation
    needs Premium, and Google Play shows the local price.
  - Privacy, data collection, retention and children: `docs/google_sites_content.md`,
    `functions/index.js` (prune jobs and export callables). Check that the
    site matches the actual callables, not just the policy prose.
  - App version and supported languages: `pubspec.yaml` `version:` and
    `lib/src/localization/` files.
- **Mandatory audit before every copy change is committed:**
  1. Run `git -C /home/ante/git/family_project log --oneline -20` and skim
     recent commits touching ring groups, DND, sharing, billing or privacy
     since the last site commit.
  2. List each new or changed claim and the `file:line` that proves it (or
     the `git` command output). Do not rely on this file's summary, old
     commits, or docs alone.
  3. If a claim cannot be proven in current code, remove it or rewrite it to
     match the code exactly. Never add a plausible-sounding feature.
  4. Include the claim-to-source list in the commit message body when copy
     changed, so the proof is recorded with the commit.
  5. When the app repo changes a default, removes a feature, or renames a
     setting, re-audit the whole site, not just the touched sentence.

## Commits

```
type(scope): description
```

Types: feat | fix | refactor | docs | test | chore. Atomic commits.
