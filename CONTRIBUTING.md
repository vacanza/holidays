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

## Performance benchmarks

Run the benchmarks from a development checkout after setting up the environment:

``` shell
uv run --group benchmarks python scripts/benchmark.py -o ../baseline.json
```

The suite uses [pyperf](https://pyperf.readthedocs.io/) to measure calendar creation for one
year and ten years, membership checks with `date` and ISO date strings, and lazy year
population. It covers the United States, India, and Japan with fixed years and an explicit
language. Imports and translation caches are warmed before timing. Membership checks use an
already populated calendar. January 1, 2025 is a hit for the US and Japan and a miss for
India. Compare each benchmark against the same case from the baseline. Lazy population uses
a fresh empty calendar on every iteration,
with construction outside the timed interval. Creation benchmarks include construction and
population. These benchmarks do not measure cold imports or first-time translation loading.

For a quick smoke test of the benchmark suite:

``` shell
uv run --group benchmarks python scripts/benchmark.py --debug-single-value
```

To assess a change, save a baseline before editing, run the same suite afterward, and compare:

``` shell
uv run --group benchmarks python scripts/benchmark.py -o ../candidate.json
uv run --group benchmarks python -m pyperf compare_to ../baseline.json ../candidate.json --table
```

Use the same machine, Python version, dependencies, and benchmark script for both runs. Keep
other workloads to a minimum and investigate pyperf's stability warnings before drawing
conclusions. Quick runs are for checking the runner, not for reporting performance gains.
Keep result files outside commits; include the relevant comparison and commit IDs in your PR.
Benchmarks are separate from the test suite and do not impose timing thresholds on CI.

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

## Build ProperDocs documentation

The project provides ProperDocs documentation under `./docs`, published online on
[readthedocs.io](https://holidays.readthedocs.io/).

Great documentation is absolutely key in any project. ProperDocs is a fork of MkDocs,
so if you are not familiar with writing Markdown for ProperDocs, here you can read a
[ProperDocs Primer](https://properdocs.org/user-guide/writing-your-docs/).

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

## Contributors

In order to keep the list of contributors up to date, we encourage you add your name (in
alphabetical order) to the [CONTRIBUTORS](https://github.com/vacanza/holidays/blob/dev/CONTRIBUTORS)
file if it's not there yet. Thanks for your contribution!

[![contributors](https://img.shields.io/github/contributors/vacanza/holidays)](https://github.com/vacanza/holidays/graphs/contributors)
