# saltext-saltcheck

Salt Extension for Saltcheck: unit testing of Salt states

## Security

If you discover a security vulnerability, please refer
to [Salt's security guide][security].

## About

SaltCheck runs tests written in `.tst` files against the states of a minion and reports the
results, optionally as JUnit XML. It was part of the SaltStack NG core until it was migrated into
this extension, which provides:

* the `saltcheck` execution module;
* the `saltcheck` wrapper module for Salt SSH.

Existing `.tst` files and `saltcheck.*` calls work as before.

## Installation

Install the extension into the Python environment of every minion that runs SaltCheck and, for
Salt SSH, of the controller:

```bash
salt-pip install saltext-saltcheck
```

JUnit output (`junit=True`) needs the optional `junit-xml` dependency:

```bash
salt-pip install 'saltext-saltcheck[junit]'
```

On Salt releases that still bundle SaltCheck, the Salt loader uses the execution module and the
wrapper from the extension instead of the built-in ones.

## Usage

Tests for a state live in a `saltcheck-tests` directory next to it:

```text
/srv/salt/apache/
    init.sls
    saltcheck-tests/
        init.tst
```

`saltcheck-tests/init.tst`:

```yaml
apache_installed:
  module_and_function: pkg.version
  args:
    - apache2
  assertion: assertNotEmpty
```

Run the tests of a state, or of all states assigned to a minion in the top file:

```bash
salt '*' saltcheck.run_state_tests apache
salt-call saltcheck.run_state_tests apache check_all=True junit=True
salt-ssh '*' saltcheck.run_state_tests apache
salt '*' saltcheck.run_highstate_tests
```

## User Documentation

The documentation lives in [`docs/`](docs/) and in the
[execution module docstring](src/saltext/saltcheck/modules/saltcheck.py): test file keywords,
supported assertions, examples and configuration options. Build it locally with `make docs`.

## Contributing

The saltext-saltcheck project welcomes contributions from anyone!

The [Salt Extensions guide][salt-extensions-guide] provides comprehensive instructions on all aspects
of Salt extension development, including [writing tests][writing-tests], [running tests][running-tests],
[writing documentation][writing-docs] and [rendering the docs][rendering-docs].

### Quickstart

To get started contributing, first clone this repository (or your fork):

```bash
# Clone the repo
git clone --origin upstream git@github.com:SaltStackNG/saltext-saltcheck.git

# Change to the repo dir
cd saltext-saltcheck
```

#### Automatic
If you have installed [direnv][direnv], copying the included `.envrc.example` to `.envrc` and
allowing it to run ensures a proper development environment is present and the virtual environment is active.

Without `direnv`, you can still run the automation explicitly:

```bash
make dev  # or python3 tools/initialize.py
source .venv/bin/activate
```

#### Manual
Please follow the [first steps][first-steps], skipping the repository initialization and first commit.

### Pull request

Always make changes in a feature branch:

```bash
git switch -c my-feature-branch
```

Please ensure you include a [news fragment](https://salt-extensions.github.io/salt-extension-copier/topics/documenting/changelog.html#procedure)
describing your changes. This is a requirement for all user-facing changes (bug fixes, new features),
with the exception of documentation changes.

To [submit a Pull Request][submitting-pr], you'll need a fork of this repository in
your own GitHub account. If you followed the instructions above,
set your fork as the `origin` remote now:

```bash
git remote add origin git@github.com:<your_fork>.git
```

Ensure you followed the [first steps][first-steps] and commit your changes, fixing any
failing `pre-commit` hooks. Then push the feature branch to your fork and submit a PR.

### Ways to contribute

Contributions come in many forms, and they’re all valuable! Here are some ways you can help
without writing code:

* **Documentation**: Especially examples showing how to use this project
  to solve specific problems.
* **Triaging issues**: Help manage [issues][issues] and participate in [discussions][discussions].
* **Reviewing [Pull Requests][PRs]**: We especially appreciate reviews using [Conventional Comments][comments].

You can also contribute by:

* Writing blog posts
* Sharing your experiences using Salt + Saltcheck
  on social media
* Giving talks at conferences
* Publishing videos
* Engaging in IRC, Discord or email groups

Any of these things are super valuable to our community, and we sincerely
appreciate every contribution!

[security]: https://github.com/saltstack/salt/blob/master/SECURITY.md
[salt-extensions-guide]: https://salt-extensions.github.io/salt-extension-copier/
[writing-tests]: https://salt-extensions.github.io/salt-extension-copier/topics/testing/writing.html
[running-tests]: https://salt-extensions.github.io/salt-extension-copier/topics/testing/running.html
[writing-docs]: https://salt-extensions.github.io/salt-extension-copier/topics/documenting/writing.html
[rendering-docs]: https://salt-extensions.github.io/salt-extension-copier/topics/documenting/building.html
[first-steps]: https://salt-extensions.github.io/salt-extension-copier/topics/creation.html#initialize-the-python-virtual-environment
[submitting-pr]: https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-a-pull-request-from-a-fork
[direnv]: https://direnv.net
[issues]: https://github.com/SaltStackNG/saltext-saltcheck/issues
[PRs]: https://github.com/SaltStackNG/saltext-saltcheck/pulls
[discussions]: https://github.com/SaltStackNG/saltext-saltcheck/discussions
[comments]: https://conventionalcomments.org/
