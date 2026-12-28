# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

<!-- scriv-insert-here -->

## [v0.7.1] - 2026-12-28

### Changed

- The documentation is built with fairdm-docs at cd91a2e, its latest commit

- CI no longer runs on draft pull requests, and a change that only touches documentation skips the test suite. The required checks keep their names and report as passed. A failing test run on `main` opens a "Tests failing on main" issue, and changes are recorded as files in `changelog.d/`.

- mvp-shared 0.8.0, fairdm-docs 0.0.4 and sphinx-daisyui 0.6.0 are used for development and the documentation build.

## [v0.7.0] - 2026-12-14

### Changed

- Development uses mvp-shared 0.7.
- The package is built with hatchling instead of poetry-core, and developed with uv instead of
  Poetry. The wheel contains the same files as before. The source distribution holds the package, the
  readme and the licence, plus the repository's `.gitignore`, which hatchling includes so that a
  build from it leaves out the same files. It no longer carries the two `README.md` files from
  `tests/` and `example/`.
- The test suite also runs against Django 6.1.

### Added

- Add `extrakwargs` parameter to `{% icon %}` template tag allowing a mapping of attributes to be merged with direct kwargs (direct kwargs override collisions).

## [0.4.0] - 2025-12-03

### 🚀 Features

- feat: add show_icon_registry management command
- feat: add automatic icon renderer detection

### 🐛 Fixes

- fix: correct icon mappings in sprites renderer tests

### 🧪 Tests

- test: add comprehensive tests for show_icon_registry command
- test: add tests for icon registry and auto-detection

### 🔧 Chores

- chore: update development tooling and dependencies
- chore: update example template formatting

### Other

- updated package meta files
- update release notes based on commit messages

## [0.3.0] - 2025-09-26

### Added

- Support attr dict to icon tag

## [0.2.4] - 2025-09-10

- no changes

## [0.2.3] - 2025-09-10

- no changes

## [0.1.0]

### Added

- Initial release
- SVG, Provider, and Sprites renderers
- Template tag support
- Configuration system
- Comprehensive test suite

[Unreleased]: https://github.com/SamuelJennings/django-easy-icons/compare/v0.4.0...HEAD
[0.4.0]: https://github.com/SamuelJennings/django-easy-icons/releases/tag/v0.4.0
[0.3.0]: https://github.com/SamuelJennings/django-easy-icons/releases/tag/v0.3.0
[0.2.4]: https://github.com/SamuelJennings/django-easy-icons/releases/tag/v0.2.4
[0.2.3]: https://github.com/SamuelJennings/django-easy-icons/releases/tag/v0.2.3
[0.1.0]: https://github.com/SamuelJennings/django-easy-icons/releases/tag/v0.1.0
