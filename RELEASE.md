# How to release a new version of Holidays

- Finalize the current development version
  - switch to `dev` branch and pull the most recent changes from
    <https://github.com/vacanza/holidays> remote `dev` branch.
  - generate release notes by running `make release-notes`
  - insert the command's output into the top of `CHANGES.md` file (see previous release notes for
    consistent formatting)
  - update the supported versions table at `SECURITY.md` file (the table should contain the
    version being currently released)
  - commit the updated `CHANGES.md` and `SECURITY.md` files to `dev` branch with the following
    commit message 'Finalize v\<version\>', e.g. 'Finalize v0.39'
  - push changes to <https://github.com/vacanza/holidays> `dev` branch
  - make sure the push related CI jobs have been completed successfully
- Merge the finalized changes into `main` branch:
  - create a new PR for the recent changes from `dev` to `main` branch using 'v\<version\>'
    as a PR title and the previously generated release notes as a PR description
  - get the PR reviewed by at least one of the code owners
  - merge the PR into `main` branch using 'Merge when ready' button
  - make sure the PR related CI jobs have been completed successfully
  - make sure readthedocs.org documentation build jobs at
    <https://app.readthedocs.org/projects/holidays/builds/> have been completed successfully
- Create a new release:
  - open <https://github.com/vacanza/holidays/releases> page and click on the 'Draft a new
    release' button
  - click on 'Choose a tag', enter 'v\<version\>' into the input field (you should see
    something like 'Create a new tag: v0.39' on publish'
  - select **main** - instead of default `dev` in 'Target' dropdown
  - put 'v\<version\>' into 'Release title' field, e.g. 'v0.39'
  - click on 'Generate release notes' button to collect new contributors and full changelog
    link information (we normally keep it at the bottom with a bit of re-formatting)
  - replace auto-generated release notes with the previously generated release notes (keep the
    new contributors and full changelog link)
  - check/uncheck the 'Set as the latest release' checkbox depending on the release status
  - save the draft (do not publish it yet)
  - preview the release on <https://github.com/vacanza/holidays/releases>
  - after making sure everything looks right click 'Edit' and then 'Publish release'
- Verify the new release:
  - make sure the `Publish to PyPI` workflow has been completed successfully
  - check <https://pypi.org/project/holidays/> package page -- it should have the current
    version and the released date updated
- Finish the process with the following post-release actions:
  - pull the recent changes from `main` branch into `dev`
  - bump the Holidays version at the root `VERSION` file
  - create a commit with 'Initialize v\<version\>' message, e.g. 'Initialize v0.40' and
    push it to `dev` branch (this may require running `make package` to pass the tests locally)
  - make sure `dev` branch **is not behind** the `main` branch (there will be a message on top
    of the <https://github.com/vacanza/holidays/tree/dev> page in case it is)
  - make sure the push related CI jobs have been completed successfully

## Pre-release versions

On `dev`, `VERSION` is the **next** stable version (for example `0.103` after `0.102`
was released). Successful CI on `dev` triggers a pre-release publish that rewrites
`VERSION` in the ephemeral checkout only to `0.103.devYYYYMMDDHHMMSS`, builds, and
uploads that artifact to PyPI. The `.dev` suffix is not committed.

Because a local `make package` on `dev` builds the bare `VERSION` string (no `.dev`
suffix), do not upload those artifacts as a final release; only the tagged release
workflow should publish non-pre versions. Pre-release publishes are serialized so
calendar-based `.dev` timestamps do not collide.

## TestPyPI validation

Before publishing to production PyPI, `Publish to PyPI` (`.github/workflows/publish-release.yml`)
publishes the built `dist` artifacts to TestPyPI (`publish-testpypi`) and verifies TestPyPI
release metadata, artifact filenames/SHA-256 hashes, installation, and smoke tests
(`test-testpypi`) using the same built artifacts.

### Required maintainer configuration and rollout sequence

Because `publish` requires `test-testpypi` (and therefore `publish-testpypi`) to succeed, missing
TestPyPI or GitHub environment configuration **will block both `dev` pre-releases and `main`
official releases**. Complete these steps **before** merging this workflow change:

1. **GitHub environment**: Create a repository environment named `testpypi` in `vacanza/holidays`
   Settings -> Environments.
2. **TestPyPI project & Trusted Publisher**: Because the `holidays` project already exists on
   TestPyPI, ensure a maintainer has Owner/Maintainer access on
   <https://test.pypi.org/project/holidays/> and register a GitHub Trusted Publisher in
   TestPyPI project Publishing settings (`Manage` -> `Publishing`):
   - **Owner**: `vacanza`
   - **Repository name**: `holidays`
   - **Workflow name**: `publish-release.yml`
   - **Environment name**: `testpypi`
3. **Merge and verify on `dev` first**: Merge the change to `dev` and confirm a `dev`
   pre-release completes `publish-testpypi`, `test-testpypi`, and `publish` before merging to
   `main` for an official release.

TestPyPI validation verifies Warehouse upload acceptance, `Description-Content-Type`
(`text/markdown`), `README.md` metadata parity, exact wheel/sdist SHA-256 integrity, and
hash-checked package installation from TestPyPI. It does **not** guarantee visual HTML/CSS
rendering on the project page, because Warehouse's Markdown parser and `nh3` sanitizer tolerate
malformed markup and strip disallowed HTML without failing upload (`markdownlint` in pre-commit
remains the primary Markdown syntax linter).

### Reruns and collision recovery

PyPI and TestPyPI **permanently forbid reusing a distribution filename even after a release or
file is deleted** - deleting an uploaded file on TestPyPI does **not** permit re-uploading the
same filename.

- **Transient failure after `publish-testpypi` succeeded**: Use **Re-run failed jobs** in GitHub
  Actions so the existing `dist` artifact is reused without rebuilding.
- **Full workflow rerun (`Re-run all jobs`) on an official `v<version>` release**: The build job
  uses `SOURCE_DATE_EPOCH` and deterministic `tar.gz` normalization so rebuilding the same tag
  commit produces identical wheel and sdist SHA-256 hashes, allowing `skip-existing: true` and
  hash verification to succeed. (Pre-releases on `dev` generate a fresh `.devYYYYMMDDHHMMSS`
  version on each build.)
- **Filename collision with different artifacts** (for example, an incompatible build or manual
  upload already published under that exact version on TestPyPI): Bump the version (such as a
  post-release or patch release like `v0.111.1` or `v0.112`) and create a new GitHub release
  rather than attempting to delete and reuse the existing filename.
