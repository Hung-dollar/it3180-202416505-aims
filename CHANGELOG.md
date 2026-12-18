# Changelog

All notable changes to this project are documented here.

## [Unreleased]

## [1.0.1] - 2026-12-18

### Fixed
- Make `search_by_title()` case-insensitive (#20).

## [1.0.0] - 2026-12-17

### Added
- `Cart.print_cart()` and cart total calculation.
- `search_by_title()` for searching DVDs by title.
- Tests for the cart capacity limit.

### Fixed
- Reject adding a DVD beyond the 20 item cart limit (#6).

### Changed
- Organize the application source in the `aims` package.
