# Contributing

## Basics

When contributing with fixes and new features, please start forking/branching from the [dev
branch](https://github.com/vacanza/holidays/tree/dev) to work on the latest code and reduce merging
issues. If you add/change holiday official dates or names, your code must include references to all
sources (government sites, archived web pages, wiki pages, etc.) you've used while working on this
PR. That could be done either as a `References` section update or as a comment on the relevant part
of the code. Contributed [PRs](https://github.com/vacanza/holidays/pulls) are required to include
100% test coverage in order to be merged. Please don't hesitate to ask for help if you need one
with the tests.

Thanks a lot for your support.

## AI policy

AI tools are welcome, but you are responsible for everything you submit. Please read the
[AI policy](https://github.com/vacanza/holidays/blob/dev/AI_POLICY.md) before using them to
contribute.

## Issue assignment

Every PR must be linked to an issue that is assigned to the PR author. PRs from code owners and bots
are exempt. Before you start working:

1. Find an existing [issue](https://github.com/vacanza/holidays/issues) or open a new one.
2. Ask in the issue comments to be assigned to it, and wait for a maintainer to assign you.
3. Link the issue in your PR description using a closing keyword, e.g. `Closes #1234`.

PRs are checked automatically when they are opened, reopened, edited, or updated with new commits. A
PR is closed with a comment explaining the reason if:

- it has no linked issue
- the linked issue has no assignee
- the linked issue is assigned to someone other than the PR author

If your PR was closed, get the issue assigned to you, make sure the PR description links to it, and
then ask a maintainer to reopen the PR. It is not reopened automatically.

Maintainers can accept a PR that doesn't meet these requirements (a typo or other small fix, for
example) by assigning the PR itself to a code owner. If the PR is already closed, assign it first and
then reopen it.

## Running tests

First step is setting up the development environment and installing all the required dependencies.
Install any recent [`uv`](https://docs.astral.sh/uv/getting-started/installation/#installation-methods)
on your `PATH` (used only to bootstrap), then run:

<!-- markdownlint-disable MD046 -->
=== "macOS and Linux"

    ```shell
    make setup
    ```

=== "Windows"

    ```shell
    .\make setup
    ```

`make setup` creates `.venv`, installs the lockfile-pinned `uv` into it, and syncs all dependency
groups. Later `make` targets prefer `.venv/bin/uv` (or `.venv\Scripts\uv.exe` on Windows), so the
system `uv` version no longer matters after bootstrap.

> [!note]
> **WSL Windows File Permission Fix**
>
> If you're a Windows-based developer setting this up via WSL for the first time and encounter
> file permission errors (e.g., `[Errno 1] Operation not permitted`) where `ls -l` shows files
> owned by root like `-rwxrwxrwx 1 root root ...`, follow these steps:
>
> **Step 1**: Edit the WSL configuration file:
>
> ```shell
> sudo nano /etc/wsl.conf
> ```
>
> **Step 2**: Add the following section at the bottom of `wsl.conf`, then save (Ctrl+O, Enter) and exit (Ctrl+X):
>
> ```ini
> [automount]
> enabled = true
> options = "metadata,umask=22,fmask=11"
> ```
>
> **Step 3**: Close your WSL session, open PowerShell, then restart WSL:
>
> ```powershell
> wsl --shutdown
> wsl ~
> ```
>
> After this, running `ls -l` on your local `holidays` installation should show:
>
> ```console
> drwxr-xr-x 1 username username ...
> ```
>
> You're good to go!

The project provides automated style, tests and coverage checks:

=== "macOS and Linux"

    ```shell
    make check
    ```

=== "Windows"

    ```shell
    .\make check
    ```

You can run them separately:

=== "macOS and Linux"

    ```shell
    make pre-commit
    make test
    ```

=== "Windows"

    ```shell
    .\make pre-commit
    .\make test
    ```

It'll retrieve uncovered lines too.

You can run specific tests using the `pytest` command:

```shell
pytest tests/countries/test_argentina.py
```

Or even more granular:

```shell
pytest tests/countries/test_argentina.py::TestArgentina::test_country_aliases
```

Due to how pytest-xdist is implemented, the -s/--capture=no option [doesn't
work](https://pytest-xdist.readthedocs.io/en/latest/known-limitations.html#output-stdout-and-stderr-from-workers).
Use pytest directly if you need `-s` option:

```shell
pytest -s tests/countries/test_argentina.py
```

## Localization

In order to add or update existing holiday names translation you'll need to generate pygettext
.pot file first:

=== "macOS and Linux"

    ```shell
    make l10n
    ```

=== "Windows"

    ```shell
    .\make l10n
    ```

If the template file is empty, make sure that the country/market entity has the `default_language`
attribute set, and all holiday names are wrapped with `tr`/`self.tr` helpers. Use [ISO 639-1
codes](https://en.wikipedia.org/wiki/List_of_ISO_639-1_codes) when adding new languages. Copy the
generated template to all locale folders you're going to translate this country holiday names into
(e.g., for Argentina: holidays/locale/en/LC_MESSAGES/AR.po - note the file extension difference
here). Also copy the template to the default country or market language folder (e.g., for
Argentina `holidays/locale/es/LC_MESSAGES`) and leave holiday-name `msgstr` entries empty. After
copying the `.po` files, open them with your favorite `.po` file editor and translate the
**non-default** locales only. Don't forget to fill in the translation file headers. Finally, update
the list of supported translations for the country in the README.md.

> [!note]
> **Default language `.po` files**
>
> In this project, the `.po` file for each country or market's **default** language (the one that
> matches that entity's `default_language` attribute) **intentionally** keeps `msgstr` values
> empty for those messages. Holiday names are already authored in that language in the source
> code; the catalog is still required for tooling and consistency. Please do not treat empty
> `msgstr` lines there as missing work or duplicate the `msgid` text into `msgstr` unless
> maintainers explicitly ask for a change.

If the translation already exists you'll just need to update it with the new template entries
(your .po file editor may help you to do that with no hassle).

Please also add tests (see already translated countries tests for examples). The .mo files are
generated automatically for the tests and the holidays package, so you shouldn't worry about it.
Just don't forget to initialize the `setUpClass` properly:

```python
@classmethod
def setUpClass(cls):
    super().setUpClass(Argentina)
```

## Build MkDocs NG documentation

The project provides MkDocs NG documentation under `./docs`, published online on
[readthedocs.io](https://holidays.readthedocs.io/).

Great documentation is absolutely key in any project. MkDocs NG is a fork of MkDocs,
so if you are not familiar with writing Markdown for MkDocs NG, here you can read a
[MkDocs NG Primer](https://mkdocs-ng.org/user-guide/writing-your-docs/).

## GitHub Actions

CI chooses runners in `.github/workflows/resolve-runners.yml` via the
`platform` input (`blacksmith` or `github`; default `blacksmith`).
[Blacksmith](https://www.blacksmith.sh/) is used only when
`github.repository` is `vacanza/holidays`.

- **Fork repositories** (testing before opening a PR into main): always
  GitHub-hosted. Your fork is not `vacanza/holidays`, so Blacksmith is
  never selected.
- **Pull requests into `vacanza/holidays`**: after maintainers approve
  workflow runs, jobs use Blacksmith when `platform` defaults to
  `blacksmith`. The same applies to pushes and other workflows on the
  main repository.

To force GitHub-hosted runners for all `vacanza/holidays` runs (including
PRs from forks), set the `platform` default in `resolve-runners.yml` to
`github`. Repository Actions variables are unavailable to fork PRs, so
the platform toggle lives in YAML rather than a variable.

Entry workflows (`ci.yml`, `ci-previous-os.yml`, `publish-release.yml`,
etc.) call `resolve-runners` once and pass `platform` / runs-on labels
into reusable workflows. Reusable `run-*.yml` workflows require those
inputs and never resolve runners themselves.

All new GitHub actions must use commit SHAs instead of version tags. When updating an action,
contributors should explicitly use the commit SHA from the latest release, with the version
tag included as a comment for readability. Dependabot will keep both the SHA and comment
in sync automatically.

### Example

Allowed:

```yaml
uses: actions/checkout@de0fac2e4500dabe0009e67214ff5f5447ce83dd  # v6.0.2
```

Not allowed:

```yaml
uses: actions/checkout@v6
```

## Contact

If you have questions, suggestions, or would like to connect with the maintainers and community:

- Join our [Slack](https://join.slack.com/t/vacanza-team/shared_invite/zt-31jz9je5t-dl0vayg0iJ3DEzDh82~8Sg) workspace and reach out in the `#general` channel.
- Start a thread in [GitHub Discussions](https://github.com/vacanza/holidays/discussions) for general questions and proposals.
- Open an issue in [GitHub Issues](https://github.com/vacanza/holidays/issues) for bug reports and feature requests.

## Contributors

In order to keep the list of contributors up to date, we encourage you add your name (in
alphabetical order) to the [CONTRIBUTORS](https://github.com/vacanza/holidays/blob/dev/CONTRIBUTORS)
file if it's not there yet. Thanks for your contribution!

[![contributors](https://img.shields.io/github/contributors/vacanza/holidays)](https://github.com/vacanza/holidays/graphs/contributors)
