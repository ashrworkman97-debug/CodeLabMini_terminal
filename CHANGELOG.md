# Changelog

Notable changes to CLM-1 are documented here.

## 1.16.0 — Linux XDG Directory Support

- Honor absolute `XDG_DATA_HOME` and `XDG_CONFIG_HOME` overrides for Linux application data and user configuration, while retaining the existing `~/.local/share/clm-1` and `~/.config/clm-1` defaults.
- Ignore relative XDG overrides as required by the XDG Base Directory Specification.
- Keep macOS Application Support and Windows AppData paths unchanged.
- Added regression tests for XDG overrides, invalid relative values, and cross-platform path isolation.
- Updated the CLI, Linux/macOS/Windows installer labels, and command-reference banner to 1.16.0.

## 1.15.2 — Self-Update Downgrade Protection

- Refuse update archives whose CLI version is older than the installed version, preventing a lagging GitHub default branch from silently downgrading a newer installation.
- Refuse updates when either the installed CLI or downloaded archive has no valid numeric application version, rather than replacing files without downgrade protection.
- Added an offline regression test proving a downgrade is rejected before any installed files are replaced.
- Updated the CLI, Linux/macOS/Windows installer labels, and command-reference banner to 1.15.2.

## 1.15.1 — Cross-platform Update Archive Validation

- Reject Windows reserved device names (including names with extensions), invalid Windows filename characters, control characters, and trailing-dot/space aliases in update ZIP paths before extraction.
- Added regression cases for reserved device files and directories, superscript COM aliases, invalid characters, and trailing-dot/space names.
- Updated the CLI, Linux/macOS/Windows installer labels, and command reference to 1.15.1.


## 1.15.0 — Transactional Self-Updates

- Stage every core module, data file, and version marker beside its destination before replacing installed files, so a staging failure leaves the current installation untouched.
- Use atomic per-file replacement and roll back already-replaced files if a later replacement fails; retain and identify backup files if rollback itself cannot complete.
- Added offline tests for successful staging, staging failures, replacement rollback, and the recoverable missing-diagnostics-module step in the 1.6.0-to-1.7.0 update transition.
- Updated the CLI, Linux/macOS/Windows installer labels, and command reference to 1.15.0.

## 1.14.0 — Safer Self-Updates

- Validate that every required CLM-1 core module is present in the downloaded update archive before replacing any installed files.
- Reject incomplete archives before touching the existing CLI installation, preventing partial updates from silently omitting modules needed at startup.
- Safely extract ZIP updates by rejecting traversal and symbolic-link entries, limiting expanded contents to 64 MiB, and bounding archive entry counts before installed files are replaced.
- Added offline tests for complete and incomplete archives and verified that missing required modules cause no installed files to be copied or changed.
- Updated the CLI, Linux/macOS/Windows installer labels, and command reference to 1.14.0.
- The Windows installer checks that its selected interpreter is Python 3.10 or newer and falls back from an unsupported `py -3` launcher to a compatible `python` command; CI exercises the fallback.

## 1.13.0 — Linux Distribution Identification

- Updated Linux `whoami` reporting to prefer `PRETTY_NAME` from `/etc/os-release`, with a `NAME` + `VERSION_ID` fallback for valid files that omit the optional pretty name. If `VERSION_ID` is absent, it also uses the descriptive `VERSION` field.
- Identifies distributions such as Linux Mint, Debian, Fedora, and Ubuntu by their product name instead of only their kernel release.
- Kept ChromeOS Crostini milestone detection as the higher-priority host label, with kernel-release fallback when distribution metadata is unavailable.
- Added offline tests for Linux distribution identification and unavailable `os-release` metadata.
- Updated the CLI, Linux/macOS/Windows installer labels, and command reference to 1.13.0.

## 1.12.0 — ChromeOS Host Identification

- Updated `whoami` to recognize ChromeOS Crostini through its `/dev/.cros_milestone` marker.
- Reports the ChromeOS milestone alongside the Crostini Linux kernel release, while retaining ordinary Linux reporting when the marker is absent or invalid.
- Added offline tests for detected, absent, and malformed ChromeOS milestone markers.
- Updated the CLI, Linux/macOS/Windows installer labels, and command reference to 1.12.0.

## 1.4.0 — Direct Firmware Flashing

- Added `clm_h@cker_init` for local Arduino CLI compilation and USB-serial firmware uploads.
- Added FTDI 0403:6015 detection, explicit port selection, compile-only mode, and typed FLASH confirmation.
- Added prompt-based installation of the required Arduino platform core.
- Added offline uploader tests and project Terms of Use.
- Updated the host application, installer, and command documentation to 1.4.0.

## 1.5.0 — Windows and macOS Support

- Added native per-user PowerShell installer for Windows 10/11.
- Added macOS installer with an isolated Python environment and shell launchers.
- Added platform-aware application/configuration storage paths.
- Updated serial-port examples and explicit-port handling for COM ports and macOS device paths.
- Made API-key file writing compatible with Windows.
- Expanded CI and tests to cover Linux, Windows, and macOS.

## 1.6.0 — Power-up and Self-Updater

- Reworked POWERUP into a longer charging sequence with escalating pitch, LED cycling, vibration crescendo, and a final burst.
- Added a quiet automatic GitHub update check at startup and a `clm update` self-updater.
- Added `clm update check` for a manual version check.

## 1.7.0 — Setup Diagnostics

- Added `clm doctor`, a read-only diagnostic report for Python, pySerial, USB serial visibility, Arduino CLI, and the bundled firmware sketch; `--json` provides a versioned report for scripts.
- Added offline tests for connected, disconnected, and incomplete local setups.
- Added the diagnostic module to Linux, Windows, macOS, and self-updater installs.

## 1.8.0 — USB Access Diagnostics

- Extended `clm doctor` to check read/write permissions for detected Unix serial devices without opening the port.
- Added Linux dialout-group guidance when a detected device is not accessible.
- Marked the filesystem permission check as not applicable on Windows COM ports.
- Added offline tests for accessible, inaccessible, and Windows serial-device behavior.

## 1.9.0 — Strict Diagnostic Mode

- Added `clm doctor --strict` (also available inside the interactive console) to return a non-zero exit code when warnings or required failures are reported.
- Added a `strict` field to JSON diagnostic reports and offline tests for strict text, JSON, and CLI behavior.
- Updated Linux, macOS, and Windows installer version labels to 1.9.0.

## 1.11.0 — Cross-platform Host Identification

- Expanded `whoami` to report the host OS and Python version; macOS uses its product version (not the Darwin kernel version), and Windows 11 is distinguished from Windows 10 by build number.
- Corrected terminal help text so the local time command is described independently of Chromebook.
- Added offline coverage for Linux, macOS, and Windows host identification.
- Updated the CLI, Linux/macOS/Windows installer labels, and command reference to 1.11.0.

## 1.10.0 — Multi-device Diagnostics

- Updated `clm doctor` to warn when multiple matching FTDI 0403:6015 devices are visible, since firmware flashing requires an explicit target when more than one Mini is connected.
- Included the detected port names in the warning and recommended `clm_h@cker_init --port PORT` for explicit selection.
- Added an offline regression test for multiple matching devices.
- Updated the CLI, Linux/macOS/Windows installer labels, and command reference to 1.10.0.

## Unreleased

- Cancel in-progress CI runs for a pull request when a newer commit arrives, so superseded revisions do not keep consuming runner time.

- Added offline unit tests for the AI macro validator.
- Added GitHub Actions CI for supported Python versions, Python compilation, installer syntax, and CLI startup.
- Added secret/configuration exclusions, a security policy, and GitHub issue/PR templates.
- Improved the installer so a missing `~/.bashrc` is created before adding the CLM-1 PATH entry.
- Refreshed project documentation and contributor guidance.

## 1.3.0 — AI Command Studio and Mini Firmware

- Added optional OpenAI API integration for generating custom hardware macros.
- Added hidden API-key entry, local key storage, model selection, connection testing, and key removal.
- Added schema-validated macro generation with preview and explicit save confirmation.
- Added custom command listing, inspection, execution, and deletion.
- Updated the Code Lab Mini firmware protocol to version 1.3.0.
- Added support for the `VIBRATE` serial command alias.
- Documented installation, hardware connections, command usage, and troubleshooting.

## 1.2.1

- Refined the built-in command set and terminal help.
- Updated host and firmware version reporting.

## 1.2.0

- Added individual LED controls and color combinations.
- Added LED animations including blink, chase, wave, and rainbow.
- Added speaker, vibration motor, knob-control, and status commands.
- Added hardware effects and local terminal utilities.
- Added reset behavior for device outputs when leaving the application.
