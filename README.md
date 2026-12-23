# Daily Dev Activity

A small, automated upstream release and developer knowledge tracker for software developers. It follows tools commonly used in full-stack development and desktop tooling.

## What is tracked

- Node.js LTS, Bun, Rust, Composer, Laravel, Tauri and TypeScript release versions in [the machine-readable catalog](catalog/releases.json).
- [Developer notes](reports/) with source-linked release, lifecycle, security and compatibility observations.

## How it works

The [GitHub Actions workflow](.github/workflows/releases.yml) checks upstream sources every day at 14:17 Asia/Dhaka (08:17 UTC), runs release-selection tests, and publishes a catalog update **only when the verified upstream data changes**. It excludes prereleases and filters out unrelated component tags. The GitHub Actions bot signs its own commits. It does not install or execute any upstream package.

A scheduled ZARVIS research task separately adds a concise, attributed developer note when it identifies a new, useful and independently verified finding. These are automated research/maintenance contributions, not claims of manual coding. No empty, random, or backdated commits are generated.

Versions in this repository are observations, not installation recommendations. Always check compatibility, existing project constraints and official documentation before upgrading.

## First report

- [2026-12-23: Baseline release and upgrade notes](reports/2026-12-23.md)
