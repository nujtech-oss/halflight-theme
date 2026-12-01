# Publishing Nujtech Halflight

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

## 2. Create the Marketplace publisher and token

1. Sign in to https://dev.azure.com with the Microsoft account Nujtech will own, and create an organisation if asked.
2. Go to **User settings → Personal access tokens → New token**:
   - Organisation: **All accessible organizations**
   - Expiration: the maximum (1 year). Set a calendar reminder to renew it.
   - Scopes: **Custom defined → Marketplace → Manage**
3. Go to https://marketplace.visualstudio.com/manage, click **Create publisher**, and use:
   - ID: `nujtech`. It must match `"publisher"` in package.json.
   - Display name: `Nujtech`
   - Logo: `favicon/app-icon-512.png` from Branding/registered
   - Website and the GitHub org link (github.com/nujtech-oss)
4. Optional but worth it: verify the domain under the publisher's **Verified domain** tab. A blue check next to "Nujtech" builds trust and installs.

## 3. Create the Open VSX namespace and token

Open VSX is the store used by Cursor, VSCodium, Windsurf and Gitpod.

1. Sign in at https://open-vsx.org with GitHub, then accept the Eclipse publisher agreement in your profile.
2. Create an access token under **Settings → Access Tokens**.
3. Create the namespace once: `npx ovsx create-namespace nujtech -p <OPEN_VSX_TOKEN>`

## 4. Add the tokens to GitHub

In the repo, go to **Settings → Secrets and variables → Actions → New repository secret**:
- `VSCE_PAT`: the Azure DevOps token from step 2
- `OVSX_PAT`: the Open VSX token from step 3

## 5. Final checks before the first release

- [ ] Search https://marketplace.visualstudio.com/search?term=halflight&target=VSCode and https://open-vsx.org/?search=halflight. If either shows another "Halflight" theme, rename before you publish.
- [ ] The CI workflow is green on `main`: themes are up to date, comfort rules pass, and it packages.
- [ ] `CHANGELOG.md` has the release date.

## 6. Publish

```bash
git tag v1.0.0
git push --tags
```

The **Release** workflow checks the themes, publishes to both stores and attaches the `.vsix` to a GitHub release. The Marketplace page is usually live within 5 to 10 minutes:
https://marketplace.visualstudio.com/items?itemName=nujtech.halflight-theme

**Publishing by hand instead:**

```bash
npm install -g @vscode/vsce ovsx
vsce login nujtech            # paste VSCE_PAT
vsce publish
ovsx publish -p <OVSX_PAT>
```

## Later releases

1. Edit `tools/build_themes.py`.
2. Run `python3 tools/build_themes.py themes && python3 tools/verify.py`.
3. Bump `"version"` in package.json and add a line to CHANGELOG.md.
4. Commit, then `git tag vX.Y.Z && git push --tags`.

See `LAUNCH.md` for how to get the word out once it's live.
