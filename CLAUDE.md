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
- Prices come from `/home/ante/git/family_project/docs/billing.md`; update the
  site when billing changes.
- Do not add feature claims that the app or its docs do not support.

## Commits

```
type(scope): description
```

Types: feat | fix | refactor | docs | test | chore. Atomic commits.
