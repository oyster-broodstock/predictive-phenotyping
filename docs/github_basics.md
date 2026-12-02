# GitHub in plain English

Read this once before your first upload. It takes about 10 minutes, and you don't need to install anything to follow it.

[← Back to the main page](../README.md) · Next: [Upload guide](upload_guide.md)

---

## The idea in one paragraph

The repository ("repo") is a shared folder that remembers every change ever made to it. Nobody edits the official copy directly. Instead, you make your own working copy (a **branch**), put your files there, and ask for them to be added (a **pull request**). A robot checks your files, a person reviews them, and only then are they **merged** into the official copy (**`main`**). Nothing you do on your branch can break anyone else's data, so you can't make a mistake that can't be fixed.

It works much like suggesting changes on a shared Google Doc: you propose, someone reviews, the proposal is accepted.

---

## The words you'll see

| Word | What it means | Everyday comparison |
|---|---|---|
| **Repository (repo)** | The project folder on GitHub, with its full history | A shared Drive folder that keeps every version |
| **`main`** | The official, reviewed copy of the data | The final, approved version of a document |
| **Branch** | Your own working copy of the repo, under a name you choose | A draft copy only you are editing |
| **Commit** | Saving a set of changes, with a short note saying what you did | Clicking *Save* and writing what changed |
| **Push** | Sending your saved changes from your computer up to GitHub | Uploading |
| **Pull** | Bringing changes from GitHub down to your computer | Downloading the latest version |
| **Pull request (PR)** | A request to add your branch's changes to `main`, where checks and review happen | "Please review my suggested changes" |
| **Check** | An automatic test that runs on every pull request (a green ✓ or red ✗) | A spell-checker for data |
| **Merge** | Accepting a pull request; your changes join `main` | Accepting the suggested changes |
| **Clone** | Making a full copy of the repo on your computer (GitHub Desktop only) | Syncing a Drive folder to your laptop |

**Push and pull only matter if you use GitHub Desktop.** On the GitHub website, every upload goes straight to GitHub, so there is nothing to push or pull.

---

## Two ways to work: pick one

| | **A. GitHub website** | **B. GitHub Desktop** |
|---|---|---|
| Install anything? | No | Yes, a free app |
| Best for | Occasional uploads; anyone new to GitHub | Frequent uploads; people who also use R on the data |
| Push / pull? | Not needed | Yes (two buttons) |
| Can run the R notebooks? | No | Yes, the repo is on your computer |

**If you're not sure, use the website.** Both are covered step by step in the [upload guide](upload_guide.md).

---

## One-time setup

### Everyone

1. **Make a GitHub account** at [github.com/signup](https://github.com/signup). Use your university email. Pick a username you're happy to have on the project's history.
2. **Send your username to the lead data manager** and ask to be added to `oyster-broodstock/predictive-phenotyping`. You'll get an email invitation; click **Accept invitation**.
3. **Ask for your operator ID** (for example `UW-OP05`). Data files use this ID instead of your name.
4. **Bookmark the repo:** `https://github.com/oyster-broodstock/predictive-phenotyping`.

### Only if you'll use GitHub Desktop

5. Download **GitHub Desktop** from [desktop.github.com](https://desktop.github.com) and install it.
6. Open it and sign in with your GitHub account (**GitHub Desktop → Settings → Accounts → Sign in**; on Windows, **File → Options → Accounts**).
7. **File → Clone repository…**, choose the **GitHub.com** tab, select `oyster-broodstock/predictive-phenotyping`, and click **Clone**. The default location is `Documents/GitHub/predictive-phenotyping`. This is now a normal folder on your computer that you can open in Finder or File Explorer.

---

## The golden rules

1. **Never work on `main`.** Always make a branch first. (`main` is locked, so GitHub will refuse anyway.)
2. **One upload = one branch = one pull request.** Start a new branch for each new batch of data.
3. **In GitHub Desktop: pull before you start, push when you finish.** This keeps your copy and GitHub's copy the same.
4. **Never edit data that are already merged.** Corrections are a new version (`_v2`) next to the old file.
5. **When something looks wrong, stop and ask.** Nothing on your branch can damage `main`, and everything can be undone.

---

## The GitHub Desktop daily routine

GitHub Desktop has three areas you'll use: the **Current Branch** menu (top middle), the **Fetch / Pull / Push** button (top right), and the **Changes** list with the **Commit** box (left).

**Every time you start:**

1. Open GitHub Desktop and check that **Current Repository** says `predictive-phenotyping`.
2. Click **Current Branch** and choose **main**.
3. Click **Fetch origin**. If the button then says **Pull origin**, click it. You now have the latest data.
4. Make your branch: **Current Branch → New Branch**, type the name (e.g. `upload/C1-UW-heatpriming-20271021`), click **Create Branch**, then **Publish branch**.

**While you work:**

5. Copy files into the repo folder on your computer (**Repository → Show in Finder / Show in Explorer**).
6. In GitHub Desktop, your new or changed files appear under **Changes** on the left. Untick anything you didn't mean to add.

**When you're done:**

7. At the bottom left, type a short summary (e.g. `Add C1-UW-heatpriming run 2027-10-21`) and click **Commit to upload/…**.
8. Click **Push origin** (top right). Your files are now on GitHub, on your branch.
9. Click **Create Pull Request** (or **Branch → Create Pull Request**). Your browser opens; finish the pull request there.

**If the automatic report adds a commit to your pull request** (it does for new raw data), click **Fetch origin**, then **Pull origin**, *before* you change anything else on that branch.

---

## When things go wrong

| What you see | What it means | What to do |
|---|---|---|
| **"Push rejected"** or **"newer commits on the remote"** (Desktop) | GitHub has changes your computer doesn't (usually the report robot's commit) | Click **Pull origin**, then **Push origin** again |
| **You committed to `main`** by mistake (Desktop) | `main` is locked, so the push will fail | **Branch → New Branch**, name it, and choose **Bring my changes** if asked. Then push the new branch |
| **"Protected branch"** error (website) | You tried to save straight to `main` | When committing, choose **Create a new branch for this commit and start a pull request** |
| **Merge conflict** | Two people changed the same file | Don't try to fix it yourself. Post the PR link in Slack and the data manager will sort it out |
| **Red ✗ on your pull request** | The automatic check found a problem in a file | Click **Details** and see [reading the check](upload_guide.md#step-6-read-the-automatic-check) |
| **Uploaded the wrong file** to your branch (before merge) | Nothing is in `main` yet | Upload the right file with the same name to the same branch; it replaces the wrong one. To remove a file, open it on GitHub, click **⋯ → Delete file**, and commit to your branch |
| **A file shows up under Changes that you didn't touch** (Desktop) | Often `.DS_Store` or an Excel lock file (`~$…`) | Untick it before committing. These are normally ignored automatically |
| **You can't see the repo** | Your invitation hasn't been accepted yet | Check your email for the invitation, or ask the data manager to resend it |

---

**Next:** [Upload guide →](upload_guide.md)
