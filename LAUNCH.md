# Launch plan: getting Halflight seen (and starred)

Stars come from people seeing the theme, liking the look in a screenshot, and finding the repo easily. Everything below is aimed at those three things. Do it in the first week after publishing, because launch-week activity is what puts a repo on GitHub's trending pages.

## Before launch day (one-time polish)

- [ ] Repo social preview set to `images/social-preview.png`, plus topics and Discussions turned on (see PUBLISHING.md step 1).
- [ ] **Pin** the repo on the Nujtech GitHub org profile, and add an org README (`nujtech-oss/.github/profile/README.md`) that links to it.
- [ ] Publisher domain verified on the Marketplace (the blue check).
- [ ] Add the Marketplace and GitHub links to nujtech.com, your developer docs footer and team email signatures.
- [ ] Record a 10-second GIF switching Slate ↔ Mist with OS dark mode, and add it to the top of the README. Moving images get far more attention than stills.

## Launch day

Post in this order, a few hours apart, and reply to every comment on the day.

| Where | Angle that works |
| --- | --- |
| **Reddit r/vscode** | "I made a midtone theme for people who find dark themes too harsh and light themes too bright". Include both screenshots inline. Don't lead with the brand. |
| **Hacker News, Show HN** | `Show HN: Halflight – midtone VS Code themes tested for colour blindness`. Talk about the method (WCAG ratios, CVD simulation, CI check), because HN rewards the how. |
| **dev.to / Hashnode** | A short write-up: "How we designed a colour-blind-safe VS Code theme", with the contrast table and colour-blind simulation images. Link the repo. |
| **X / LinkedIn / Bluesky** | One image (the social preview) plus a 3-line hook. Tag #vscode #accessibility. Ask Nujtech staff to reshare. |
| **Product Hunt** (optional) | List it under Developer Tools on a Tuesday to Thursday. Free tools do well there. |

## The week after

- [ ] Open PRs to add Halflight to curated lists, following each list's rules: `viatsko/awesome-vscode` (themes section) and accessibility-themed awesome lists.
- [ ] Check that https://vscodethemes.com picks it up. It indexes the Marketplace automatically, usually within days.
- [ ] Answer every issue within 24 hours and ship a quick 1.0.x fix if anyone reports a language that looks off. Fast, visible responsiveness converts visitors into stargazers.
- [ ] Label 2 or 3 easy issues as `good first issue`, such as adding a scope for a language. Contributors bring their own followers.

## Ongoing

- Small, regular releases (monthly) keep the repo looking alive in search and on the Marketplace's "recently updated" list.
- Reply to Marketplace reviews. Ratings strongly affect Marketplace search ranking.
- When you hit milestones (100 stars, 10k installs), post a short thank-you with what's next. It brings a second wave of visitors.

## Honest expectations

There are thousands of themes on the Marketplace. What sets Halflight apart is the midtone niche plus the provable accessibility, so keep every post focused on those two points rather than on general "beautiful theme" claims.
