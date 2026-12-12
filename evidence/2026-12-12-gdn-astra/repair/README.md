# Reproduce a verified repair on python-tabulate

On the [pinned upstream revision](https://github.com/astanin/python-tabulate/tree/268615a5c27dc40e5c22454c07b44d5c50410da0), some text formats ignored vertical alignment on multiline cells. The [one-file patch](rowalign.patch) gives each data row its requested alignment. Separators leave the next row’s alignment available.

| Check | Before | After |
|---|---:|---:|
| [26 targeted checks](test_rowalign.py) | 8 passed, 18 failed | 26 passed |
| Existing upstream tests | 365 passed, 1 skipped | 365 passed, 1 skipped |

GPT-6.3 Astra at Extra High produced this patch in a single local attempt. The agent saw task metadata and expected counts. A file relay supplied its change to GDN H07. The planner and exact-change reviewer used scripts. Q04 applied the change to a fresh source copy, checked its identity and reran both suites. The handoff rejected an altered source tree, an incorrect evidence digest and an existing output directory. OC Labs then repeated the patch application and both test runs directly against clean copies.

This is one local repair. Upstream review, model-generation time and model-to-model performance are outside the result. The procedure below reproduces the code change and test outcomes. GDN’s private verification controller is separate.

## Try it

Run these commands from this directory with Git, Python 3.12 and pytest. Use a fresh, disposable test environment. The recorded runs used CPython 3.12.16, pytest 9.2.0, NumPy 2.3.5, pandas 2.2.3 and wcwidth 0.9.5. Optional dependencies affect the upstream skip count.

```sh
git clone https://github.com/astanin/python-tabulate.git upstream
cd upstream
git checkout --detach 268615a5c27dc40e5c22454c07b44d5c50410da0
export PYTEST_DISABLE_PLUGIN_AUTOLOAD=1
sha256sum tabulate/__init__.py
python -m pytest -q ../test_rowalign.py
```

Expect the first targeted test run to exit with 18 failures. Then run the upstream suite, apply the patch and repeat both checks.

```sh
python -m pytest -q test
git apply --check ../rowalign.patch
git apply ../rowalign.patch
sha256sum tabulate/__init__.py
python -m pytest -q ../test_rowalign.py
python -m pytest -q test
```

| File state | SHA-256 of tabulate/__init__.py |
|---|---|
| Pinned upstream | `cb20fb0964b5e761f8a31103a7f29c7ff23331cae508277afc2a12e8a6e62ece` |
| Repaired | `7e4d0832bd9c42d6edf230ec7454721e72425561b12df5edbea3854904c3ae94` |

The patch includes context from python-tabulate. See the [upstream MIT licence](LICENSE).
