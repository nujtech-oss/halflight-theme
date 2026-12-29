# Publishing Halflight

Do these in order. Steps 1 to 3 are one-time setup and take about 30 minutes. After that, each release is just `git tag v1.0.1 && git push --tags`.

## 1. Create the public GitHub repo

1. Create the open-source organisation **github.com/nujtech-oss** at https://github.com/organizations/plan (the free plan is fine). It's kept separate from the private **nujtech** org, so no org-wide rulesets, secrets or member permissions are shared with private repos.
   - Org avatar: `nujtech-square-color-white-1200.png` from Branding/registered/png/social.
   - Display name: `Nujtech Open Source`, with a link to nujtech.com.
2. Move the repo there: in **nujtech/halflight-theme → Settings → General → Danger zone → Transfer ownership**, pick **nujtech-oss**. Stars and issues move with it, and the old URL redirects.
   - Description: `Calm midtone VS Code themes between dark and light. WCAG AA, colour-blind safe. By Nujtech.`
   - Website: `https://marketplace.visualstudio.com/items?itemName=nujtech.halflight-theme`
3. Point your local copy at the new home and push the cleaned-up commit:

```bash
cd path/to/halflight
git remote set-url origin https://github.com/nujtech-oss/halflight-theme.git
git reset --soft $(git rev-list --max-parents=0 HEAD)   # fold all commits into the first one
git add -A && git commit --amend --no-edit
git push --force -u origin main     # one-time: nujtech-oss has no ruleset yet
```

4. Protect `main` with a repo ruleset. On the free plan, rulesets are set per repo, not per org.
   1. Open **github.com/nujtech-oss/halflight-theme → Settings → Rules → Rulesets → New ruleset → New branch ruleset**.
   2. **Ruleset name:** `protect-main`. **Enforcement status:** Active.
   3. **Bypass list:** leave it empty.
   4. **Target branches:** click **Add target → Include default branch**.
   5. **Branch rules:** tick **Restrict deletions** and **Block force pushes**. Leave everything else off for now.
   6. Click **Create**.
   7. Optional, to keep release tags safe: create a second ruleset, **New ruleset → New tag ruleset**, named `protect-release-tags`. Make it Active, use **Add target → Include by pattern** with `v*`, and tick **Restrict updates** and **Restrict deletions**.
   8. Later, when outside contributors start sending pull requests, edit `protect-main` and tick **Require a pull request before merging** and **Require status checks to pass**, adding the `verify` check. Don't turn on required status checks before then. They also apply to your own direct pushes to `main`, and would block them.
5. In the repo's **Settings**:
   - **General → Social preview:** upload `images/social-preview.png`. This is the card people see when the link is shared.
   - **General → Features:** turn on **Discussions**.
   - **About (gear icon on the repo home):** add these topics: `vscode`, `vscode-theme`, `vscode-extension`, `color-scheme`, `theme`, `accessibility`, `colorblind`, `wcag`, `low-contrast`, `developer-tools`.

If you use a different org or repo name, search and replace `nujtech-oss/halflight-theme` in `package.json`, `README.md`, `CONTRIBUTING.md` and `.github/`.

## 2. Create the Marketplace publisher (no token needed)

Azure DevOps global Personal Access Tokens were retired on 1 December 2026, so Halflight publishes to the Marketplace with **Trusted Publishing**: GitHub Actions proves its identity to the Marketplace with OIDC, and there's no token to create or renew. Source: https://code.visualstudio.com/api/working-with-extensions/publishing-extension

1. Go to https://marketplace.visualstudio.com/manage and sign in with the Microsoft account Nujtech will own. Use a private window if you get a sign-in loop between Microsoft accounts.
2. Click **Create publisher** and fill in:
   - **ID:** `nujtech`. It must match `"publisher"` in package.json, and it can't be changed later.
   - **Name:** `Nujtech`
   - Optional: the logo (`favicon/app-icon-512.png` from Branding/registered), nujtech.com and github.com/nujtech-oss.
3. Click **Create**.
4. **First release, uploaded by hand:** click **New extension → Visual Studio Code** and upload `halflight-theme-1.0.0.vsix` from the repo folder. It goes live after a short automatic scan, usually within minutes.
5. **Turn on Trusted Publishing for later releases:** open the **nujtech** publisher, choose **Trusted Publishing → Create**, and fill in:
   - Policy name: `halflight-release`
   - Repository owner: `nujtech-oss`
   - Repository: `halflight-theme`
   - Workflow: `release.yml`
   - Environment: leave it empty

Later, you can verify the publisher with a DNS record for nujtech.com to get the blue check. The Marketplace only allows this once a publisher has had an extension listed for 6 months.

## 3. Create the Open VSX namespace and publish once by hand

Open VSX is the store used by Cursor, VSCodium, Windsurf and Gitpod.

1. Sign in at https://open-vsx.org with GitHub, then accept the Eclipse publisher agreement in your profile.
2. Create an access token under **Settings → Access Tokens**.
3. Create the namespace once: `npx ovsx create-namespace nujtech -p <OPEN_VSX_TOKEN>`
4. Publish the first version by hand: `npx ovsx publish <file>.vsix -p <OPEN_VSX_TOKEN>`. Trusted publishing only works for an extension that already has a version.

## 4. Turn on trusted publishing on Open VSX

Go to **Settings → Trusted Publishers** on https://open-vsx.org, pick the **nujtech** namespace, choose GitHub, and fill in:
- Extension: `halflight-theme`
- Organization or User name: `nujtech-oss`
- Repository name: `halflight-theme`
- Workflow filename: `release.yml`
- Environment name: leave it empty

Then delete the access token from step 3. Neither store needs a secret in GitHub.

## 5. Final checks before the first release

- [ ] Search https://marketplace.visualstudio.com/search?term=halflight&target=VSCode and https://open-vsx.org/?search=halflight. If either shows another "Halflight" theme, rename before you publish.
- [ ] The CI workflow is green on `main`: themes are up to date, comfort rules pass, and it packages.
- [ ] `CHANGELOG.md` has the release date.

## 6. Publish

```bash
git tag v1.0.0
git push --tags
```

The **Release** workflow checks the themes, publishes to both stores and attaches the `.vsix` to a GitHub release. Because you uploaded 1.0.0 to both stores by hand in steps 2 and 3, the workflow skips them this first time and only creates the GitHub release. From 1.0.1 on, it handles both stores itself. The Marketplace page is usually live within 5 to 10 minutes:
https://marketplace.visualstudio.com/items?itemName=nujtech.halflight-theme

**Publishing by hand instead:** upload the `.vsix` at https://marketplace.visualstudio.com/manage (**nujtech → … → Update**), and run `npx ovsx publish halflight-theme-1.0.0.vsix -p <OPEN_VSX_TOKEN>` for Open VSX.

## Later releases

1. Edit `tools/build_themes.py`.
2. Run `python3 tools/build_themes.py themes && python3 tools/verify.py`.
3. Bump `"version"` in package.json and add a line to CHANGELOG.md.
4. Commit, then `git tag vX.Y.Z && git push --tags`.

See `LAUNCH.md` for how to get the word out once it's live.
