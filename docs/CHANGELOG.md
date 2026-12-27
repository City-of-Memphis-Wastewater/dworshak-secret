# Changelog
All notable changes to this project will be documented in this file.
The format is (read: strives to be) based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

---

## [1.3.8] - 2026-12-27
### Changed:
- increase typer-helptree to 0.2.15

---

## [1.3.7] - 2026-12-27
### Changed:
- add black, isort, flake8, and pyright as dev deps
- repace security.py and fernet.py
- various linting improvements
- increase pyhabitat to 1.3.18
- increase typer-helptree to 0.2.13

---

## [1.3.6] - 2026-07-07
### Changed:
- increase pyhabitat to 1.3.4
- increase typer-helptree to 0.2.11
- Use semvar 

---

## [1.3.5.1] - 2026-06-15
### Fixed:
- Path resolution improved.
- Rule: users must provide a filepath for the vault, not just a dir.

---

## [1.3.5] - 2026-06-4
### Changed:
- Improved logging, propogate the new app-based approach to the CLI, using configure_logging_for_application().

---

## [1.3.4] - 2026-06-1
### Fixed:
- Guard missing cryptography dep in key.py

---

## [1.3.2] - 2026-06-1
### Changed:
- Don't request a response for "remove" if the -y/--yes flag is missing but also there is no existing credential.
- Force or suggest typer for CLI, in __main__.py

---

## [1.3.1] - 2026-05-1
### Changed:
- cli_stdlib.py is now blocked and removed. There is only one CLI, cli.py, and it uses Typer.
- The key file needs to also have an explicot pathing argument and a default fallback. The default fallback is ".key" within the same dir as the vault file.
- At time of vault initialization, key should be created. Gaurd against key overwrites.
- Leverage fail fast and explicit vault creation, rather than auto creation.
- Breaking: Adjust cli path flags to be more specific: --path becomes --vault-path, --key becomes --key-path.

### Added:
- pytest battery additions.

### Internal:
- Vault should have a secure fingerprint to pair with key - not yet implemented.

---

## [1.2.20] - 2026-04-10
### Changed:
- Add registration of custom keys, in registration.py, for custom keys.

---

## [1.2.18] - 2026-04-10
### Changed:
- Add yes flag to the remove command, to avoid a headless prompt hang.
- Add vault functions wrappers to DworshakSecret class; leverage `**kwargs` to passthrough vars without increasing the maintenance burden For the import_records() function wrapper, explicitly provide the json_path keyword, in addition to the `**kwargs` passthrough, without which the function is useless.

### Internal:
- I am so close to tossing out non-Typer CLI. It is not worth the maintenance.
- Move exposure of ecosystem libs from dworshak to dworshak-prompt. dworshak is a cli, that is all. Users should not expect to have dworshak in a project venv, only in their system via pipx.

---

## [1.2.17] - 2026-03-27
### Fixed:
- Correct failure of key rotation by properly implementing DworshakSecret class instantiation, rather than the outdated use of the core.store_secret() wrapper function.

---

## [1.2.16] - 2026-03-26
### Fixed:
- Reference actions.py for import of backup_vault() function, which had been moved from vault.py.

---

## [1.2.15] - 2026-03-07
### Changed:
- If vault does not exists, initialize it within each core operation.

---

## [1.2.14] - 2026-03-06
### Changed:
- Updated publish.yml to generate and attach checksums, rather than attaching attestations.

---

## [1.2.13] - 2026-03-06
### Changed:
- Improve README.
- Add emit suggestions if `--emit` flaf is not used.
- Fix typos.
- DworshakObtain -> Obtain
- Update helptree and helptree file reference in README.

---

## [1.2.12] - 2026-03-06
### Changed:
- Catch keyboard interrupt and click Abort
- Add `--emit` flag and `--empty` flag, to both cli.py and cli_stdlib.py.
- Separate stdout and stderr for bash assignment capture.
- Remove `--value-only` flag, now that we have separation of stderr and stdout.

---

## [1.2.11] - 2026-02-28
### Changed:
- manage-vault -> vault
- update helptree"

---

## [1.2.10] - 2026-02-18
### Changed:
- Improve README.md. 
- Improve description in pyproject.toml.

---

## [1.2.9] - 2026-02-18
### Changed:
- README snippeds not show updated DworshakSecret and DworshakPrompt.secret() usage, rather than the original store_secret() and get_secret() functions.

### Added:
- helptree SVG
- Why 'Dworshak over keyring?' README section, focused on Android tablets in the workplace.

---

## [1.2.8] - 2026-02-17
### Changed:
- core.DworshakSecret.set() now accepts an overwrite argument.

### Internal:
- We may want a 'create' and 'update' underlying internal functions (underneath set), to clarify CRUD semantics.
- Overwrite is still handled explcitly in the cli.py and cli_stdlib.py, now redundantly, and also still does not use the DworshakSecret class.

---

## [1.2.7] - 2026-02-17
### Changed:
- cli.py improved to expose pathing.
- vault.py expanded to actions.py and core.py for separation of concerns.
- DworshakSecret class in core.py, to standarsize the pattern with DworshakEnv and DworshakConfig.
- Propogate db_path pathing to cli_stdlib.py

### Internal:
- In both cli.py and cli_stdlib.py, use DworshakSecret class, instead of get_secret() and store_secret() functions.
- get_secret() and store_secret() functions retained for backwards compatibility.

---

## [1.2.6] - 2026-02-16
### Changed:
- pyhabitat dep, min v1.2.2, to have is_likely_ci_or_non_interactice()
- Increase all dworshak ecosystem deps after stabilizing their cli.py and cli_stdlib.py to use our consistent CLI policy: positional required args, flags for optionals, and no prompting. The only exception is hidden prompting for dworshak-secret set.

---

## [1.2.5] - 2026-02-13
### Changed:
- Move vault cli typer app into a sub app of secret typer app.
- BREAKING, command change: store command -> set command, in cli.oy and cli_stdlib.py

### Internal:
- Make sure versioning is included with typer app.

---

## [1.2.4] - 2026-02-12
### Added:
- cli_std.py (for basic functionality)

### Changes:
- Standardized extras to typer and crypto.

---

## [1.2.3] - 2026-02-11
### Changed:
- Improve vault.initialize_vault() to privde VaultResponse dataclass regarding if it is new, old, successful, or erroneous, for better messaging in Dworshak.

---

## [1.2.2] - 2026-02-10
### Fixed:
- Missing comma in __init__.py

### Internal:
- Inspect eager import for aporopriateness with build_pyz.py in dworshak CLI consuming package.

---

## [1.2.1] - 2026-02-09
### Changed
- **Project Renamed**: Rebranded from `dworshak-access` to `dworshak-secret` to better reflect the "Vault" nature of the library, and to fit nicely within the wider `dworshak` ecosystem, which includes `dworshak-prompt` and `dworshak-config`.
- Updated internal package structure to `dworshak_secret`.

---

## [1.1.1] – 2026-01-26
### Changed:
- Improve installation_check() msg to include information about `--system-site-packages`.
- Bump to 1.1.1! We are live.

### Added:
- "Development Status :: 5 - Production/Stable" 🎉

---

## [0.1.29] – 2026-01-25
### Fixed:
- Removed all required dependencies to instead use optional 'crypto' section.
- Update README 

---

## [0.1.28] – 2026-01-25
### Changed:
- No longer install cryptography by default. Make it an optional dependency.
- Guard against missing dependency with an installation suggestion.

---

## [0.1.26] – 2026-01-24
### Added:
- rotate_key()
- backup_vault()

---

## [0.1.25] – 2026-01-24
### Added:
- Add 'yes' arg to export command to guard decryption.

---

## [0.1.24] – 2026-01-24
### Internal:
- Mysterious non-0o600 permissions seen in health check after new vault initialization.

---

## [0.1.23] – 2026-01-24
### Changed:
- Metadata keys in export.

### Internal:
- Chose not to add suffix to export files differentiating encryption vs decryption.
- Mysterious non-0o600 permissions seen in health check after new vault initialization.

---

## [0.1.22] – 2026-01-23
### Added:
- vault.import_records()
- encryption vs decryption in export handled
- Auto copy db to backup when there is an intersection and when overwrite is true.

---

## [0.1.21] – 2026-01-23
### Changed:
- Most of the functions in vault have been tweaked, to handle mismatch betwen DB schema versioning.
- initialize_vault returns VaultStatus.

### Added:
- vault.export_vault()
- paths.get_default_export_path()

---

## [0.1.20] – 2026-01-19
### Added:
- remove_secret(): will return bool, true is successfully removed, false if nothing found.

---

## [0.1.18] – 2026-01-19
### Changed:
- Store single secret values for each item and service value, rather than pairs of username and password.

---


## [0.1.17] – 2026-01-19
### Changed:
- Ensure and check for 0o600 permissions on vault and .key file

---

## [0.1.16] – 2026-01-19
### Changed:
- Consistent variable naming: encrypted_secret

---

## [0.1.12] – 2026-01-19
### Changed:
- Complete refactor to align with Dworshak CLI


---

## [0.1.11] – 2026-01-08
### Changed:
- uv.lock added to .gitignore, and --locked flag remove from 'uv run --locked --dev pytest' in publish.yml

---

## [0.1.10] – 2026-01-08
### Added:
- ./tests/
- Add ./tests/ to publish.yml
- Add *.pyc and __pycache__/ to .gitignore
- Add .pytest_cache/ and .dworshak/ to .gitignore

### Changed:
- Remove uv.toml from the .gitignore, to allow it to be tracked.

---

## [0.1.9] – 2026-01-08
### Changed:
- Minimum Python version set to 3.9
- Use `from __future__ import annotations` in each .py file to ensure type hinting compatibility down to Python 3.9.

---

## [0.1.8] – 2026-01-08
### Changed:
- Polish top level description, to make clear that dworshak-access is meant to be added as a dependency, and why.

---

## [0.1.7] – 2026-01-08
### Added:
- Add github release .whl upload to package.yml

---

## [0.1.6] – 2026-01-08
### Changed:
- Update README for accuracy regarding uv and pip dependency management.
- Convert dependency installation approaches into codeblocks

### Fixed:
- Typo: python-crypography -> python-cryptography

---

## [0.1.5] – 2026-01-08
### Changed:
- Flesh out the README sections for the Termux options for including cryptopgraphy as a dependency.

### Fixed:
- Typos.
- In README example, do not use 'pass' as a var name; this collides with a Python reserved keyword.

---

## [0.1.4] – 2026-01-08
### Fixed:
- Correct get_credential() -> get_secret() in publish.yml
- Corrent Extra s, dworshak_accesss -> dworshak_access, in __init__.py

---

## [0.1.3] – 2026-01-08
### Fixed:
- In publish.yml, the import statement in the test needs to use the underscored `dworshak_access` rather than the hyphenated `dworshak-access`

---

## [0.1.2] – 2026-01-08
### Added:
- .github/workflows/ci.yml and .github/workflows/publish.yml. Now pushing to PyPI.

---

## [0.1.1] – 2026-01-07
### Changed:
- Change file name of the central file from **vault_util.py** to **vault.py**; Ensure that this is updated in the __init__ import and that no other references are made. 

### Fixed:
- Remove parentheses from the imports in the __init__.py file.
- Fix the underscore in **./src/dworshak-access/** -> **./src/dworshak_access/**.

### Added:
- Add example and library sections to README. Notes concerning uv and termux may be erroneous or too colloquial. Lighten up. At least I wrote them by hand.

---

## [0.1.0] – 2026-01-07
### Initialization
Welcome to the world **dworshak-access**. You will be a light-weight library that users can leverage to easily access locally stored credentials (a la the Dworshak CLI) for other scripts and programs.

