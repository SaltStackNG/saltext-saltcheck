# Installation

Generally, extensions need to be installed into the same Python environment Salt uses.

:::{tab} State
```yaml
Install the saltcheck extension:
  pip.installed:
    - name: saltext-saltcheck
```
:::

:::{tab} Onedir installation
```bash
salt-pip install saltext-saltcheck
```
:::

:::{tab} Regular installation
```bash
pip install saltext-saltcheck
```
:::

:::{hint}
Saltexts are not distributed automatically via the fileserver like custom modules, they need to be installed
on each node you want them to be available on.
:::

## Where to install

* **Minions:** every minion that runs `saltcheck.*` functions, through `salt`, `salt-call`
  or `salt-call --local`.
* **Salt SSH:** the controller that runs `salt-ssh`. The `saltcheck` wrapper runs there and
  copies the states and `.tst` files to the target.

## JUnit output

Reports in JUnit XML format (`junit=True`) need the optional `junit-xml` package. Install the
extension with the `junit` extra to get it:

```bash
salt-pip install 'saltext-saltcheck[junit]'
```

## Salt releases that still bundle SaltCheck

Salt releases before the extraction still ship a built-in `saltcheck` module and wrapper.
The extension can be installed on top of them: the Salt loader then uses the execution module
and the wrapper from the extension instead of the built-in ones.
