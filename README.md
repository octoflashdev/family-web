# Wake Up Your Friend, website

Static landing page for **Wake Up Your Friend**, the ring-groups app for family
and friends (app source at `../family_project`, not open source). The whole
site is organised around ring groups: what one is, how a ring works, roles
(Sponsor, Admin, Member), 6-character invite codes and free guests, the
school-week DND schedule, sharing signals (all on by default, opt out per
group in group settings; family kids locked on), per-member ring status,
medication reminders and daily step goals (Standard and Premium), the
three-door onboarding flow, and Standard/Premium/Free pricing. The forgotten-school-
silent-switch story is the "why people use it" callout. No build step, plain
HTML/CSS/JS, deployed to GitHub Pages.

- Live site: **https://www.wakeup-your-friend.club/**
- Google Play: https://play.google.com/store/apps/details?id=com.diondev.battmonhub&listing=wakeup
- Support: octoflash.sup@gmail.com (revealed on-site behind a click to deter scrapers)

## Local preview

```sh
python3 -m http.server 8000
# open http://localhost:8000
```

## Structure

- `index.html`, hero, what is a ring group, getting started, roles, ring group features, medications and daily steps, sharing signals, pricing, privacy, FAQ, footer
- `ring-through-silent-mode.html`, guide to the full-volume alarm stream, full-screen lock-screen ring and DND behavior
- `find-my-phone-by-sound.html`, guide to ringing a misplaced phone by sound, with no location permission or map
- `family-phone-monitor.html`, guide to family monitoring signals, consent controls and plans
- `privacy.html`, site privacy note plus a summary of the app's data practices, linking the authoritative Google Sites policy
- `404.html`, not-found page (absolute paths, works from any URL depth)
- `css/style.css`, dark sunrise design tokens and layout
- `js/main.js`, scroll reveal and the support email reveal
- `assets/`, icon, favicons, web manifest, OG image
- `CNAME`, `www.wakeup-your-friend.club`
- `robots.txt`, `sitemap.xml`

## Deploy (GitHub Pages)

- Repository: `github.com/octoflashdev/family-web`
- Pages is configured with **Source: Deploy from a branch**, branch `main`, folder `/ (root)`.
  Every push to `main` republishes the site; there is no build step and no Actions workflow to maintain.
- To switch to a GitHub Actions deployment later (like `kenosis-web`), the account token needs the
  `workflow` scope (`gh auth refresh -s workflow`), then a Pages workflow can be added under
  `.github/workflows/`.

## Custom domain (Porkbun DNS)

The domain is registered at Porkbun. A new Porkbun domain usually starts with
parking A records (`207.207.210.107`, `207.207.210.229` and similar); delete
those first. Then add these records, click **Save**, and wait for propagation
(usually minutes, up to an hour):

| Type | Host | Answer |
|---|---|---|
| A | `@` (or blank) | `185.199.108.153` |
| A | `@` (or blank) | `185.199.109.153` |
| A | `@` (or blank) | `185.199.110.153` |
| A | `@` (or blank) | `185.199.111.153` |
| CNAME | `www` | `octoflashdev.github.io` |

Optional IPv6, four AAAA records for `@`:

```
2606:50c0:8000::153
2606:50c0:8001::153
2606:50c0:8002::153
2606:50c0:8003::153
```

Then in GitHub: **Settings, Pages, Custom domain** = `www.wakeup-your-friend.club`,
Save, and enable **Enforce HTTPS** once the certificate is issued. The `CNAME`
file pins the `www` host (same pattern as `kenosis-web`); GitHub redirects the
apex domain to `www`.

Check propagation with:

```sh
dig +short wakeup-your-friend.club A
dig +short www.wakeup-your-friend.club CNAME
```

## Copy rules

- No em dashes anywhere in site copy or code comments.
- Every claim must be verified against current app code in `../family_project`;
  see `CLAUDE.md` for the mandatory audit and the claim-to-source map. Docs and
  old commits are hints only, because the code wins.
- Rings never get suppressed by DND or the school schedule; the ring uses the
  alarm stream, stops after 30 seconds, and the sender can cancel within 60.
- Joining by invite is free. Ring-group invite codes are 6 characters shown as
  XXX-XXX. Creating a group of up to 20 people needs Premium from Google Play;
  do not hardcode prices because they vary by country.
- Medication reminders are included on Standard and Premium plans; daily step
  tracking is free on every phone and off by default. Standard allows 3
  monitored devices and Premium 10.
- Sharing signals (battery, silent/DND, recent activity) are on by default and
  opt out per group in group settings; family-group kids are locked on.
- Ring-group guests need no subscription or monitored device, but their phone
  reports the same per-group presence signals as any member (battery,
  silent/DND and recent activity on by default and switchable; last-seen and
  steps opt-in). Never shared: location, phone number, device info, contacts.
- Only sponsors and group admins mint multi-use invite codes; parents and kids
  can make single-use codes; plain guests cannot invite.
- The Play listing is branded "Wake Up Your Friend: Ring'em" through the
  `listing=wakeup` custom listing, and the default listing is being updated to
  the same name. This site presents the app as "Wake Up Your Friend"; the
  package id stays `com.diondev.battmonhub`.
