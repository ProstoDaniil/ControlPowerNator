# ControlPowerNator v1.0.1

**RU:** Лёгкая десктопная утилита на Python (без сторонних зависимостей) для Windows 11. Позволяет в реальном времени мониторить состояние электропитания, навсегда отключать Fast Startup, запрещать засыпание USB / PCIe / сети / дисков, блокировать таймеры пробуждения и выгружать красивый автономный HTML-отчёт.

**EN:** A lightweight, zero-dependency Python GUI utility for Windows 11. Monitor real-time power telemetry, permanently disable Fast Startup, prevent USB / PCIe / Network / Disk sleep, block wake timers, and export standalone HTML diagnostic reports.

---

## Скачать и запустить / Download & Run

### Вариант 1: Готовый `.exe` (без установки Python) / Ready-to-use `.exe` (no Python required)
- **RU:** Скачай сжатый `ControlPowerNator.exe` прямо из этого репозитория (или из раздела [Releases](../../releases)) и запусти. Права администратора запросятся автоматически через UAC.
- **EN:** Download the compressed `ControlPowerNator.exe` directly from this repository (or from [Releases](../../releases)) and run it. Admin privileges (UAC) will be requested automatically.

> **Примечание / Note:** Если Windows Defender выдаёт предупреждение на сжатый `.exe` (стандартное ложное срабатывание для PyInstaller), исходный код полностью открыт рядом в `control_power_nator.py` — его можно проверить, запустить напрямую или собрать самостоятельно. / If Windows Defender flags the compressed `.exe` (a common false positive for PyInstaller), the full source code is right here in `control_power_nator.py` — you can inspect it, run it directly, or build it yourself.

### Вариант 2: Запуск из исходников / Run from source
Требуется **Windows 11** и **Python 3.10+** (сторонние библиотеки через `pip` не нужны).  
Requires **Windows 11** and **Python 3.10+** (no external `pip` packages needed).

```bash
python control_power_nator.py
```

---

## Возможности / Features

- **Живая телеметрия / Live Telemetry:** аптайм системы с последней чистой перезагрузки, активный профиль питания, статус гибернации и размер файла `hiberfil.sys`, статус Fast Startup, таймауты экранов/сна/дисков, состояние сна USB, PCIe, сети и таймеров пробуждения.
- **Fast Startup и Гибернация / Fast Startup & Hibernation:** отключение быстрого запуска навсегда (чтобы ядро и драйверы не копили ошибки) или полное отключение гибернации с удалением `hiberfil.sys`.
- **Профили и таймауты / Power Plans & Timeouts:** переключение схем питания (включая разблокировку скрытой *Ultimate Performance*), ручная настройка минут и пресет **«Без сна»** (гасит только мониторы — идеально для ПК и OLED).
- **Железо и Сеть / Hardware & Network:** запрет засыпания USB (Selective Suspend), шины PCIe (Link State Power Management), парковки дисков, энергосбережения Wi-Fi и физических сетевых адаптеров, а также блокировка таймеров пробуждения.
- **Диагностика / Diagnostics:** проверка последнего пробуждения (`powercfg /lastwake`), список устройств с правом будить ПК (`wake_armed`), запуск встроенного 60-секундного аудита Windows (`powercfg /energy`), мгновенное выключение мониторов без ухода в сон.
- **Экспорт в HTML / HTML Export:** сохранение автономного HTML-отчёта со снимком всех текущих настроек питания, который удобно переслать для диагностики.
- **Интерфейс / UI:** 4 тёмные контрастные темы с покраской системного заголовка Windows 11, всплывающие подсказки (tooltips) на каждой кнопке, встроенная консоль логов и переключение языка **RU / EN**.

---

## Сборка в `.exe` / Build `.exe`

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --uac-admin --name ControlPowerNator control_power_nator.py
```

---

## Дисклеймер / Disclaimer

**RU:** Всё, что вы делаете в этой утилите — на ваш страх и риск. Шанс что-то реально сломать здесь минимален (используются только штатные команды `powercfg` и ключи реестра Windows). Но помните: шанс встретить на улице медведя в шапке-ушанке крайне мал, однако никогда не равен нулю.

**EN:** Everything you do in this utility is at your own risk. The chance of actually breaking something here is minimal (only standard Windows `powercfg` commands and registry keys are used). Still, remember: the chance of meeting a bear wearing an ushanka on the street is very low, yet never zero.

---

*Собрано при помощи **Gemini** / Built with the help of **Gemini***