# Repo setup (maintainers, one time)

These settings live on github.com, not in files, so they have to be set by a repo admin.

## 1. Protect `main`

Go to **Settings → Rules → Rulesets → New ruleset → New branch ruleset**.

- **Name:** `protect-main`. **Enforcement:** Active.
- **Target branches:** Add target → *Include default branch*.
- Tick these rules:
  - **Restrict deletions**
  - **Block force pushes**
  - **Require a pull request before merging**, with *Required approvals* = 1 and *Dismiss stale approvals when new commits are pushed*. Also tick *Require review from Code Owners* once CODEOWNERS is filled in (step 3).
  - **Require status checks to pass**: click *Add checks* and choose **validate** (the check appears after the workflow has run once, so open any PR first).
- **Bypass list:** add yourself (Repository admin) **only** if you want to be able to merge in an emergency.
- Click **Create**.

## 2. Settings → General

- **Pull Requests:** tick *Automatically delete head branches*. Optionally untick *Allow merge commits* and keep *Allow squash merging*, so each upload is one commit on `main`.

## 3. CODEOWNERS

Edit `.github/CODEOWNERS`: replace the placeholder usernames and remove the leading `# `. Code owners are automatically requested as reviewers.

## 4. Label for exceptional raw-file changes

Go to **Issues → Labels → New label** and create `raw-change-approved`. When a PR has this label, the validator reports changes to merged raw files as warnings instead of errors. Use it only for deliberate restructures (like the v0.2 restructure PR) and never for ordinary corrections, which should be `_v{n+1}` files.

## 5. Actions permissions

Go to **Settings → Actions → General** and allow GitHub Actions (the default). Under **Workflow permissions**, choose *Read and write permissions*: the `Experiment reports` workflow commits each experiment's processed tables, analysis outputs and data report to the pull request.

## 6. Token for the report commits

A commit pushed with GitHub's built-in token doesn't start other workflows, so after the report commit the **validate** check would not run on the pull request's new last commit, and the PR would wait for it. To avoid that, give the workflow a token of its own:

1. On github.com, go to your profile **Settings → Developer settings → Fine-grained tokens → Generate new token**. Resource owner: the `oyster-broodstock` organization. Repository access: only `predictive-phenotyping`. Permissions: **Contents: Read and write**. Choose an expiry (e.g. one year) and put a reminder in your calendar to renew it.
2. In the repo, go to **Settings → Secrets and variables → Actions → New repository secret**. Name: `REPORTS_TOKEN`. Paste the token.

Without the secret the workflow still runs and commits; push any small change to the branch (or close and reopen the PR) to make the check run again.

## 7. People

Invite node members under **Settings → Collaborators and teams** with the *Write* role. Branch protection stops them from changing `main` directly. Give *Maintain* or *Admin* only to data managers.
