# ControlPowerNator

**Windows 11 power settings, diagnostics & monitoring** · [Русский](README.ru.md) · [GPL-3.0-only](LICENSE)

A lightweight, dependency-free Python/Tkinter desktop utility for viewing and adjusting Windows power management from one interface.

> **Administrator privileges / UAC.** Normal launch requests elevation because power settings use Windows `powercfg`, system registry values and device power-management settings. You decide whether to allow it. Decline the UAC prompt if you do not want to grant access. **Some buttons apply changes immediately; not every action shows a second confirmation.** Start with the telemetry/report features and read the consequences below.

## Download v1.0.1

**[Latest release](https://github.com/ProstoDaniil/ControlPowerNator/releases/latest)**

- [Portable Windows executable (.7z)](https://github.com/ProstoDaniil/ControlPowerNator/releases/download/v1.0.1/power_control_gui.7z) — extract the archive to a folder and run `power_control_gui.exe`. No Python installation is needed.
- [Python source (.py)](https://github.com/ProstoDaniil/ControlPowerNator/releases/download/v1.0.1/power_control_gui.py) — identical to [control_power_nator.py](control_power_nator.py) in this repository.
- [SHA-256 checksums](SHA256SUMS.txt).

The executable is **unsigned**. Windows may show SmartScreen or antivirus warnings. Do not interpret a warning as proof of a false positive, disable protection, or run an unverified download. Compare the SHA-256 checksum and inspect the source; if uncertain, run the source or rebuild it yourself.

## Features

| Area | What you can do |
| --- | --- |
| Telemetry | View uptime, the active power plan, hibernation/Fast Startup state, `hiberfil.sys` size, display/sleep/disk timeouts, USB/PCIe/network power settings and wake timers. |
| Fast Startup & hibernation | Disable Fast Startup independently or turn hibernation off/on. Enabling hibernation here keeps Fast Startup disabled. |
| Power plans & timeouts | Switch among supported plans, attempt to create/select Ultimate Performance, and change display/sleep/hibernate timeouts on AC **and** battery. |
| No Sleep preset | Keeps a positive display timeout (uses five minutes if invalid) and disables automatic sleep and hibernation timeouts. It does not prevent every possible sleep or shutdown event. |
| Hardware & network | Adjust USB selective suspend, PCIe link-state power management, disk idle timeout, Wi‑Fi and physical network adapter power-saving settings. |
| Diagnostics | Inspect the last wake source, wake-enabled devices and run the built-in Windows `powercfg /energy` audit (~60 seconds). |
| Reports & UI | Export standalone HTML, four dark themes, in-app log, tooltips and RU/EN interface switch. |

## Read before changing settings

- Disabling hibernation removes `hiberfil.sys` and prevents normal hibernation; Fast Startup is affected. The separate Fast Startup switch sets `HiberbootEnabled` to 0, not a permanent guarantee against future Windows changes.
- No Sleep and high-performance profiles can increase energy consumption and heat. On laptops, disabling sleep on battery can drain the battery quickly. Disabling USB/PCIe/disk/network power saving can reduce battery life; driver or hardware support varies.
- Power settings are changed in the **currently active plan** (AC and DC). Network actions also modify the `PnPCapabilities` registry flags (bits 0x18) of detected physical network adapters. These are persistent system settings; closing/deleting the app does not undo them.
- Disabling wake timers may interfere with scheduled tasks that rely on wake events. Manually re-enable wake timers in Windows if needed.
- **Save your work before using the Reboot button.** It asks for confirmation, then calls immediate restart. The monitor-off command sends a display power-off message.
- The HTML report includes the local computer name, OS and device/wake information, and the Windows energy report may include more diagnostics. Inspect/redact sensitive information before sharing.

### Restore settings

Record your original active plan, AC/DC values and adapter settings before changing anything. Export a power-plan backup or make an appropriate restore point/registry backup first. Windows Power Options and Device Manager can be used to restore previous values. The app's re-enable controls apply preset values, **not** an exact historical rollback. In particular, enabling USB/PCIe power saving does not restore the old disk timeout; enabling hibernation here still leaves Fast Startup off. Verify results after changes: a driver or Windows policy can reject or ignore them.

## Run from source

Requires Windows 11 and Python 3.10+ with tkinter. The original release bundles CPython 3.11.9; no external packages are required for running the script.

```powershell
python control_power_nator.py
```

To build your own standalone executable on Windows:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install pyinstaller
.\.venv\Scripts\python.exe -m PyInstaller --onefile --windowed --uac-admin --name ControlPowerNator control_power_nator.py
```

The output is in `dist/ControlPowerNator.exe`; a local rebuild need not be byte-identical to the historical release.

## Release verification

The original v1.0.1 archive passed a 7-Zip integrity test, its published SHA-256 was confirmed, and the standalone EXE's embedded Python code object was compared against the release source under Python 3.11.9: exact match. The original source in the repository and release .py also match byte-for-byte. This was a non-executing audit; live power-setting changes, reboot, monitor-off, device-specific behavior and Windows policy compatibility were not exercised.

## License

The project source is now available under [GPL-3.0-only](LICENSE), with the author's authorization. The historical v1.0.1 tag and existing release binaries remain unchanged. [Third-party notices](THIRD_PARTY_NOTICES.md) identify bundled runtime components.

*Built with the help of Gemini.*

## Screenshots / Скриншоты

Original v1.0.1 UI; read-only telemetry, no power settings changed. / Интерфейс v1.0.1, только чтение телеметрии, без изменения настроек питания.

![ru](docs/screenshot-ru.jpg)

![en](docs/screenshot-en.jpg)
