# Contributing to LPAP

Thanks for your interest in LPAP. This is an academic research project, so contributions are welcome but
**selective**. Reading this page first will save both of us time.

By taking part, you agree to follow the [Code of Conduct](CODE_OF_CONDUCT.md) and the
[responsible use](README.md#responsible-use) expectations of this project.

## What we're looking for

| Contribution | Welcome? |
| --- | --- |
| Bug fixes (with a test or a script that reproduces the bug) | Yes, open a PR directly |
| Small improvements, typo and documentation fixes | Yes, open a PR directly |
| New attacks, defenses, models, or datasets | Open an issue first and wait for a reply |
| Large refactors or changes to the experiment design | Open an issue first and wait for a reply |
| Security problems | Do **not** open a public issue, see [SECURITY.md](SECURITY.md) |

LPAP has a focused research scope (see the README), so a PR may be declined even when it works well, if it
doesn't fit that scope. Asking in an issue first avoids wasted work.

## Reporting bugs and suggesting ideas

Please use the [issue templates](.github/ISSUE_TEMPLATE) and search existing issues before opening a new one.
A good bug report includes:

- what you did, what you expected, and what happened instead
- the smallest code or command that reproduces it
- the dataset, model, random seed, and settings you used
- your Python version, scikit-learn version, and operating system

Write issues and pull requests in **English**.

## Development setup

You need [uv](https://docs.astral.sh/uv/) and Python `3.12`.

```bash
# 1. Fork the repository on GitHub, then clone your fork
git clone https://github.com/<your-username>/LPAP.git
cd LPAP

# 2. Create the environment and install dependencies
uv sync

# 3. Run the tests
uv run pytest
```

## Branches

| Branch | Purpose |
| --- | --- |
| `main` | Stable, reviewed work. Please do not open PRs against it. |
| `develop` | Ongoing development. **Open your PRs against `develop`.** |

Create your own branch from `develop`, with a short kebab-case name that says what it does, for example
`fix-label-noise-rate` or `add-svm-experiment`.

## Making a change

1. Create a branch from the latest `develop`.
2. Keep the change focused: one fix or one idea per pull request.
3. Add or update tests where it makes sense. A bug fix should include a test that fails without the fix.
4. Update the documentation if behavior changes.
5. Run the tests and make sure everything passes.
6. Open a pull request against `develop` and fill in the pull request template.

## Research and reproducibility

Because this is a research project, results must be repeatable:

- **Fix random seeds** and write them down, so others can reproduce your numbers.
- **State the setup** of an experiment: dataset, model and its parameters, attack type, flip rate, and
  metrics.
- **Don't commit large files**, such as datasets or trained models. Add a script or a link that fetches or
  rebuilds them instead.
- **Cite your sources** when your change is based on a paper or someone else's method.
- Only use datasets whose license allows it, and never include personal or private data.

## Code style

There is no automatic formatter or linter yet, so please:

- Follow the style of the existing code and keep it readable.
- Add type hints and short docstrings to functions you write.
- Prefer clear names over clever tricks. This is research code that others need to understand.

## Commit messages

Use the format `type (scope): short description`. The scope is optional.

```text
feat (attack): add targeted label flipping
fix (data): keep class balance when splitting
test: add test for random flipping rate
docs: update installation steps
```

Common types: `feat`, `fix`, `test`, `docs`, `refactor`, `chore`. Write the description in the imperative
mood and keep the first line short.

## Pull request checklist

Before you submit, please check that:

- [ ] the PR targets `develop`
- [ ] the change is focused and explained in the description
- [ ] tests are added or updated, and they pass
- [ ] experiments are reproducible (seeds and settings are written down)
- [ ] documentation is updated if behavior changed
- [ ] commit messages follow the format above

## Review process

I review pull requests in my spare time, so replies can take a while. I may ask for changes, or close a pull
request that doesn't fit the project. Please don't take that personally. Be patient, and be kind.

## Questions

For questions, ideas, and general help, please use
[GitHub Discussions](https://github.com/KaAshaHua/LPAP/discussions) instead of opening an issue. Issues are
for bug reports, feature requests, and documentation problems.

## License

By contributing, you agree that your contributions are licensed under the project's [MIT License](LICENSE).
