# Third-party notices / Сторонние компоненты

The ControlPowerNator project code is licensed GPL-3.0-only; dependencies retain their original licenses. The v1.0.1 script uses Python's standard library only, including tkinter for the graphical interface.

The existing Windows executable was packaged with PyInstaller and contains **CPython 3.11.9**, Tcl/Tk 8.6 and CPython-distributed runtime libraries (including Visual C++ runtime, libcrypto and libffi). The historical PyInstaller version was not established. Its bootloader is covered by the PyInstaller license and bootloader exception. Original runtime and upstream license notices for the corresponding CPython version, Tk and the available PyInstaller distribution are reproduced in the `third-party-licenses` directory.

- [CPython 3.11.9 source](https://www.python.org/downloads/release/python-3119/) — Python Software Foundation license and bundled libraries' notices, see `third-party-licenses/Python-3.11.9-LICENSE.txt`.
- [Tcl/Tk](https://www.tcl.tk/) — permissive Tcl/Tk terms, see `third-party-licenses/Tk-license.terms` (extracted verbatim from the published executable).
- [PyInstaller](https://pyinstaller.org/) — GPL-2.0-or-later with special exception for the bootloader; see `third-party-licenses/PyInstaller-6.22.3-COPYING.txt` for the available local distribution's full text. This file does not assert that 6.22.3 was used historically.

The Windows executable was not replaced; runtime license notices are provided alongside it. The original project source is available in the repository and as the identical release source asset; the README provides build instructions.

Лицензия GPL-3.0-only относится к коду проекта, а не заменяет лицензии CPython, Tcl/Tk, PyInstaller и остальных компонентов среды выполнения.
