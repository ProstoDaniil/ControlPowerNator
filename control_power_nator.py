import ctypes
import datetime
import html
import os
import platform
import re
import socket
import subprocess
import sys
import threading
import time
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import winreg

CREATE_NO_WINDOW = 0x08000000
NET_CLASS_PATH = r"SYSTEM\CurrentControlSet\Control\Class\{4d36e972-e325-11ce-bfc1-08002be10318}"

THEMES = {
    "Тёмно-синяя": {
        "dark": True,
        "bg": "#0B1120",
        "panel": "#111A2E",
        "card": "#16223B",
        "border": "#243554",
        "fg": "#F1F5F9",
        "muted": "#94A3B8",
        "accent": "#38BDF8",
        "btn_bg": "#1D3354",
        "btn_hover": "#2563EB",
        "btn_border": "#2E4B75",
        "btn_fg": "#F8FAFC",
        "accent_btn": "#1D4ED8",
        "accent_btn_hov": "#2563EB",
        "accent_btn_brd": "#3B82F6",
        "tab_active": "#1D3354",
        "tab_inactive": "#111A2E",
        "ok": "#34D399",
        "warn": "#FBBF24",
        "err": "#FB7185",
        "log_bg": "#070C17",
        "log_fg": "#CBD5E1",
    },
    "Тёмный монохром": {
        "dark": True,
        "bg": "#0F0F10",
        "panel": "#18181B",
        "card": "#202024",
        "border": "#323238",
        "fg": "#F4F4F5",
        "muted": "#A1A1AA",
        "accent": "#FFFFFF",
        "btn_bg": "#2B2B31",
        "btn_hover": "#3F3F46",
        "btn_border": "#46464F",
        "btn_fg": "#FFFFFF",
        "accent_btn": "#3F3F46",
        "accent_btn_hov": "#52525B",
        "accent_btn_brd": "#71717A",
        "tab_active": "#2B2B31",
        "tab_inactive": "#18181B",
        "ok": "#4ADE80",
        "warn": "#FACC15",
        "err": "#F87171",
        "log_bg": "#09090B",
        "log_fg": "#D4D4D8",
    },
    "Кибер-неон": {
        "dark": True,
        "bg": "#090B14",
        "panel": "#111526",
        "card": "#171D35",
        "border": "#2B3661",
        "fg": "#E0F2FE",
        "muted": "#8B9DC3",
        "accent": "#00F0FF",
        "btn_bg": "#1D2647",
        "btn_hover": "#0284C7",
        "btn_border": "#33447A",
        "btn_fg": "#E0F2FE",
        "accent_btn": "#0369A1",
        "accent_btn_hov": "#00B4D8",
        "accent_btn_brd": "#00F0FF",
        "tab_active": "#1D2647",
        "tab_inactive": "#111526",
        "ok": "#00FF9D",
        "warn": "#FFD300",
        "err": "#FF2A6D",
        "log_bg": "#05070D",
        "log_fg": "#7DD3FC",
    },
    "Изумруд / Матрица": {
        "dark": True,
        "bg": "#060D0A",
        "panel": "#0C1914",
        "card": "#11241C",
        "border": "#1F4234",
        "fg": "#ECFDF5",
        "muted": "#6EE7B7",
        "accent": "#10B981",
        "btn_bg": "#153327",
        "btn_hover": "#059669",
        "btn_border": "#225440",
        "btn_fg": "#ECFDF5",
        "accent_btn": "#047857",
        "accent_btn_hov": "#10B981",
        "accent_btn_brd": "#34D399",
        "tab_active": "#153327",
        "tab_inactive": "#0C1914",
        "ok": "#34D399",
        "warn": "#FDE047",
        "err": "#FB7185",
        "log_bg": "#030806",
        "log_fg": "#A7F3D0",
    },
}

PLAN_GUIDS = [
    ("balanced", "381b4222-f694-41f0-9685-ff5bb260df2e"),
    ("high", "8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c"),
    ("saver", "a1841308-3541-4fab-bc81-f71556f20b4a"),
    ("ultimate", "ULTIMATE"),
]

STRINGS = {
    "ru": {
        "win_title": "ControlPowerNator — Центр управления питанием Windows 11",
        "subtitle": "Диагностика, мониторинг и тонкая настройка питания Windows 11",
        "theme_lbl": "Тема:",
        "btn_refresh": "↻ Обновить",
        "btn_html": "Скачать HTML",
        "btn_disclaimer": "Дисклеймер",
        "log_title": "Консоль логов",
        "tab_power": "Питание и Таймауты",
        "tab_hw": "Железо, Сеть и Диагностика",
        "tele_uptime": "Аптайм системы",
        "tele_plan": "Активный профиль",
        "tele_hiber": "Гибернация",
        "tele_fastboot": "Быстрый запуск",
        "tele_monitors": "Мониторы",
        "tele_sleep": "Сон / Гибернация",
        "tele_usb_pcie": "Сон USB / PCIe",
        "tele_network": "Сон Интернета",
        "tele_disks": "Парковка дисков",
        "tele_timers": "Таймеры пробуждения",
        "plan_balanced": "Сбалансированный",
        "plan_high": "Высокая производительность",
        "plan_saver": "Экономия энергии",
        "plan_ultimate": "Максимальная производительность (Ultimate)",
        "row_fb_t": "Быстрый запуск (Fast Startup)",
        "row_fb_d": "Отключает гибридное выключение, чтобы ядро и драйверы не копили ошибки",
        "btn_fb_off": "Отключить",
        "row_hib_t": "Гибернация и файл hiberfil.sys",
        "row_hib_d": "Полное отключение удалит hiberfil.sys с диска C: и освободит место",
        "btn_hib_on": "Включить",
        "btn_hib_off": "Вырубить всё",
        "row_plan_t": "Профиль электропитания",
        "row_plan_d": "Выбор схемы работы процессора (включая скрытый Ultimate Performance)",
        "btn_apply": "Применить",
        "row_to_t": "Таймауты экрана, сна и гибернации",
        "row_to_d": "Время в минутах (0 = никогда). Пресет «Без сна» гасит только мониторы — идеально для ПК и OLED",
        "lbl_mon": "Экран:",
        "lbl_slp": "Сон:",
        "lbl_hib": "Гибернация:",
        "btn_save": "Сохранить",
        "btn_nosleep": "Пресет: Без сна",
        "row_hw_t": "Энергосбережение USB, PCIe и дисков",
        "row_hw_d": "Убирает отвалы USB-устройств, парковку дисков и засыпание шины PCI Express",
        "row_net_t": "Интернет и сетевые адаптеры (Ethernet / Wi-Fi)",
        "row_net_d": "Запрещает Windows отключать сетевую карту и снижать мощность Wi-Fi в простое",
        "btn_default": "По умолчанию",
        "btn_nosleep_hw": "Не усыплять",
        "row_diag_t": "Пробуждение и диагностика питания",
        "row_diag_d": "Запрет ночных включений по таймеру, поиск виновника пробуждения и тест Windows",
        "btn_timers": "Запретить таймеры",
        "btn_who": "Кто будил ПК?",
        "btn_energy": "Тест Win (60с)",
        "row_act_t": "Экран и чистая перезагрузка",
        "row_act_d": "Мгновенно погасить мониторы без сна или сделать полный сброс ядра системы",
        "btn_mon_off": "Погасить экраны",
        "btn_reboot": "Перезагрузить ПК",
        # Подсказки (Tooltips)
        "tt_refresh": "Заново прочитать все текущие настройки питания, реестра и аптайм системы.",
        "tt_html": "Сохранить красивый автономный HTML-отчёт со всеми текущими настройками питания,\nчтобы удобно переслать его другу или для диагностики.",
        "tt_disclaimer": "Показать предупреждение об ответственности (RU / EN).",
        "tt_lang": "Переключить язык интерфейса между русским и английским.",
        "tt_fb_off": "Отключает Fast Startup в реестре (HiberbootEnabled = 0).\nWindows начнёт выключаться честно с нуля, без накопления глюков ядра и драйверов.\nСама гибернация при этом останется доступной.",
        "tt_hib_on": "Включает гибернацию (powercfg /h on), но оставляет Быстрый запуск выключенным.",
        "tt_hib_off": "Полностью выключает гибернацию и Быстрый запуск (powercfg /h off).\nУдаляет скрытый файл hiberfil.sys с системного диска и освобождает несколько гигабайт.",
        "tt_plan": "Активирует выбранную схему электропитания.\nЕсли выбран Ultimate Performance — сначала разблокирует его в системе.",
        "tt_save": "Сохраняет введённые минуты для выключения экрана, сна и гибернации\n(применяется одновременно для работы от сети и от батареи).",
        "tt_nosleep": "Ставит сон = 0 и гибернацию = 0, но оставляет выключение мониторов.\nКомп не уснёт во время закачек, а экран (особенно OLED) будет защищён от выгорания.",
        "tt_hw_def": "Возвращает стандартное энергосбережение Windows для портов USB и шины PCIe.",
        "tt_hw_off": "Запрещает Windows отключать USB-порты (Selective Suspend), усыплять шину PCIe\n(Link State Power Management) и парковать жёсткие диски в простое.",
        "tt_net_def": "Возвращает стандартное энергосбережение Wi-Fi и сетевых карт.",
        "tt_net_off": "Переводит Wi-Fi в режим максимальной производительности и запрещает Windows\nотключать физические сетевые адаптеры (Ethernet/Wi-Fi) для экономии энергии.",
        "tt_timers": "Отключает таймеры пробуждения (Wake Timers) в текущей схеме питания.\nWindows больше не сможет сама включать ПК посреди ночи ради обновлений и задач.",
        "tt_who": "Выводит в консоль логов, какое устройство или задача разбудили ПК в последний раз\n(powercfg /lastwake), а также список всех устройств с правом будить систему.",
        "tt_energy": "Запускает встроенный 60-секундный аудит питания Windows (powercfg /energy).\nПо завершении откроет в браузере подробный HTML-отчёт с ошибками драйверов и процессов.",
        "tt_mon_off": "Через 1.5 секунды отправляет команду погасить мониторы без ухода ПК в сон.\nЧтобы снова включить экраны — просто пошевели мышкой или нажми клавишу.",
        "tt_reboot": "Выполняет немедленную полную перезагрузку ПК (shutdown /r /t 0)\nс чистым сбросом ядра и всех драйверов.",
    },
    "en": {
        "win_title": "ControlPowerNator — Windows 11 Power Control Center",
        "subtitle": "Diagnostics, monitoring and fine-tuning of Windows 11 power settings",
        "theme_lbl": "Theme:",
        "btn_refresh": "↻ Refresh",
        "btn_html": "Export HTML",
        "btn_disclaimer": "Disclaimer",
        "log_title": "Log Console",
        "tab_power": "Power & Timeouts",
        "tab_hw": "Hardware, Network & Diagnostics",
        "tele_uptime": "System Uptime",
        "tele_plan": "Active Power Plan",
        "tele_hiber": "Hibernation",
        "tele_fastboot": "Fast Startup",
        "tele_monitors": "Monitors",
        "tele_sleep": "Sleep / Hibernate",
        "tele_usb_pcie": "USB / PCIe Sleep",
        "tele_network": "Network Sleep",
        "tele_disks": "Disk Spin-down",
        "tele_timers": "Wake Timers",
        "plan_balanced": "Balanced",
        "plan_high": "High Performance",
        "plan_saver": "Power Saver",
        "plan_ultimate": "Ultimate Performance",
        "row_fb_t": "Fast Startup",
        "row_fb_d": "Disables hybrid shutdown so kernel and drivers start fresh without accumulating bugs",
        "btn_fb_off": "Disable",
        "row_hib_t": "Hibernation & hiberfil.sys",
        "row_hib_d": "Disabling removes hiberfil.sys from drive C: and frees up several GB of space",
        "btn_hib_on": "Enable",
        "btn_hib_off": "Disable All",
        "row_plan_t": "Power Plan",
        "row_plan_d": "Switch active CPU power scheme (including hidden Ultimate Performance)",
        "btn_apply": "Apply",
        "row_to_t": "Display, Sleep & Hibernate Timeouts",
        "row_to_d": "Time in minutes (0 = never). 'No Sleep' preset turns off displays only — ideal for PC & OLED",
        "lbl_mon": "Display:",
        "lbl_slp": "Sleep:",
        "lbl_hib": "Hibernate:",
        "btn_save": "Save",
        "btn_nosleep": "Preset: No Sleep",
        "row_hw_t": "USB, PCIe & Disk Power Saving",
        "row_hw_d": "Prevents USB disconnects, disk spin-down and PCI Express link power saving",
        "row_net_t": "Internet & Network Adapters (Ethernet / Wi-Fi)",
        "row_net_d": "Stops Windows from turning off network cards or throttling Wi-Fi when idle",
        "btn_default": "Default",
        "btn_nosleep_hw": "Never Sleep",
        "row_diag_t": "Wake Events & Power Diagnostics",
        "row_diag_d": "Block scheduled wake timers, inspect last wake source and run Windows audit",
        "btn_timers": "Block Timers",
        "btn_who": "Who Woke PC?",
        "btn_energy": "Win Test (60s)",
        "row_act_t": "Display & Clean Reboot",
        "row_act_d": "Turn off monitors immediately without sleeping or perform a full kernel reboot",
        "btn_mon_off": "Turn Off Displays",
        "btn_reboot": "Reboot PC",
        # Tooltips
        "tt_refresh": "Re-read all current power settings, registry values and system uptime.",
        "tt_html": "Save a standalone styled HTML report with all current power settings\nto easily share for troubleshooting.",
        "tt_disclaimer": "Show the liability disclaimer (RU / EN).",
        "tt_lang": "Switch interface language between Russian and English.",
        "tt_fb_off": "Disables Fast Startup in registry (HiberbootEnabled = 0).\nWindows will perform a clean shutdown every time while keeping manual hibernation available.",
        "tt_hib_on": "Enables hibernation (powercfg /h on) while keeping Fast Startup disabled.",
        "tt_hib_off": "Completely disables hibernation and Fast Startup (powercfg /h off).\nDeletes hiberfil.sys from the system drive, freeing several GB.",
        "tt_plan": "Activates the selected power plan.\nIf Ultimate Performance is chosen, it will be unlocked automatically.",
        "tt_save": "Saves the entered timeout values in minutes for Display, Sleep and Hibernate\n(applied to both AC and Battery profiles).",
        "tt_nosleep": "Sets Sleep = 0 and Hibernate = 0 while keeping Display timeout active.\nPC stays awake for downloads/tasks while protecting your screen (great for OLED).",
        "tt_hw_def": "Restores default Windows power saving for USB ports and PCIe.",
        "tt_hw_off": "Disables USB Selective Suspend, PCIe Link State Power Management,\nand hard disk spin-down timeout.",
        "tt_net_def": "Restores default power saving for Wi-Fi and physical network adapters.",
        "tt_net_off": "Sets Wi-Fi to Maximum Performance and prevents Windows from turning off\nphysical Ethernet/Wi-Fi adapters to save power.",
        "tt_timers": "Disables Wake Timers in the active power plan.\nPrevents Windows Update and scheduled tasks from waking your PC at night.",
        "tt_who": "Logs what last woke up your PC (powercfg /lastwake)\nand lists all devices currently allowed to wake the system.",
        "tt_energy": "Runs the built-in 60-second Windows power efficiency audit (powercfg /energy)\nand opens the generated HTML report in your browser.",
        "tt_mon_off": "Turns off all monitors after 1.5 seconds without putting the PC to sleep.\nMove your mouse or press any key to wake the screens.",
        "tt_reboot": "Performs an immediate full system reboot (shutdown /r /t 0)\nto cleanly reset the OS kernel and all drivers.",
    },
}


class Tooltip:
    def __init__(self, widget: tk.Widget, text_fn, app):
        self.widget = widget
        self.text_fn = text_fn
        self.app = app
        self.tip_win = None
        self.after_id = None
        widget.bind("<Enter>", self._schedule, add="+")
        widget.bind("<Leave>", self._hide, add="+")
        widget.bind("<ButtonPress>", self._hide, add="+")

    def _schedule(self, _event=None):
        self._cancel()
        self.after_id = self.widget.after(350, self._show)

    def _cancel(self):
        if self.after_id:
            self.widget.after_cancel(self.after_id)
            self.after_id = None

    def _show(self):
        if self.tip_win:
            return
        text = self.text_fn()
        if not text:
            return
        t = self.app.theme
        x = self.widget.winfo_rootx() + 12
        y = self.widget.winfo_rooty() + self.widget.winfo_height() + 6
        self.tip_win = tw = tk.Toplevel(self.widget)
        tw.wm_overrideredirect(True)
        tw.wm_attributes("-topmost", True)
        tw.wm_geometry(f"+{x}+{y}")
        frame = tk.Frame(tw, bg=t["bg"], highlightbackground=t["accent"], highlightthickness=1, padx=10, pady=6)
        frame.pack()
        tk.Label(
            frame, text=text, justify="left", bg=t["bg"], fg=t["fg"], font=("Segoe UI", 8)
        ).pack()

    def _hide(self, _event=None):
        self._cancel()
        if self.tip_win:
            self.tip_win.destroy()
            self.tip_win = None


def is_admin() -> bool:
    try:
        return bool(ctypes.windll.shell32.IsUserAnAdmin())
    except Exception:
        return False


def elevate():
    params = " ".join(f'"{arg}"' for arg in sys.argv)
    ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, params, None, 1)
    sys.exit(0)


def hex_to_colorref(hex_color: str) -> int:
    h = hex_color.lstrip("#")
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return (b << 16) | (g << 8) | r


def set_win11_titlebar(window: tk.Tk, bg_hex: str, fg_hex: str, is_dark: bool):
    try:
        window.update_idletasks()
        hwnd = ctypes.windll.user32.GetParent(window.winfo_id())
        dwmapi = ctypes.windll.dwmapi
        dark_val = ctypes.c_int(1 if is_dark else 0)
        cap_color = ctypes.c_int(hex_to_colorref(bg_hex))
        txt_color = ctypes.c_int(hex_to_colorref(fg_hex))
        dwmapi.DwmSetWindowAttribute(hwnd, 20, ctypes.byref(dark_val), ctypes.sizeof(dark_val))
        dwmapi.DwmSetWindowAttribute(hwnd, 35, ctypes.byref(cap_color), ctypes.sizeof(cap_color))
        dwmapi.DwmSetWindowAttribute(hwnd, 36, ctypes.byref(txt_color), ctypes.sizeof(txt_color))
    except Exception:
        pass


def run_cmd(cmd: list[str], timeout: int = 30) -> tuple[int, str]:
    try:
        res = subprocess.run(cmd, capture_output=True, creationflags=CREATE_NO_WINDOW, timeout=timeout)
        raw = res.stdout or res.stderr
        try:
            text = raw.decode("cp866")
        except UnicodeDecodeError:
            text = raw.decode("utf-8", errors="replace")
        return res.returncode, text.strip()
    except Exception as e:
        return -1, str(e)


def read_reg_dword(path: str, name: str) -> int | None:
    try:
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, path, 0, winreg.KEY_READ) as key:
            val, _ = winreg.QueryValueEx(key, name)
            return int(val)
    except Exception:
        return None


def write_reg_dword(path: str, name: str, value: int) -> bool:
    try:
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, path, 0, winreg.KEY_SET_VALUE) as key:
            winreg.SetValueEx(key, name, 0, winreg.REG_DWORD, int(value))
        return True
    except Exception:
        return False


def get_net_adapters_sleep_state() -> tuple[int, int]:
    total, can_sleep = 0, 0
    try:
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, NET_CLASS_PATH, 0, winreg.KEY_READ) as root:
            i = 0
            while True:
                try:
                    sub = winreg.EnumKey(root, i)
                    i += 1
                except OSError:
                    break
                if not sub.isdigit():
                    continue
                try:
                    with winreg.OpenKey(root, sub, 0, winreg.KEY_READ) as k:
                        chars, _ = winreg.QueryValueEx(k, "Characteristics")
                        if not (int(chars) & 0x4):
                            continue
                        total += 1
                        try:
                            pnp, _ = winreg.QueryValueEx(k, "PnPCapabilities")
                            if not (int(pnp) & 0x10):
                                can_sleep += 1
                        except FileNotFoundError:
                            can_sleep += 1
                except OSError:
                    continue
    except OSError:
        pass
    return total, can_sleep


def set_net_adapters_sleep(disable_sleep: bool) -> int:
    changed = 0
    try:
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, NET_CLASS_PATH, 0, winreg.KEY_READ) as root:
            i = 0
            while True:
                try:
                    sub = winreg.EnumKey(root, i)
                    i += 1
                except OSError:
                    break
                if not sub.isdigit():
                    continue
                sub_path = f"{NET_CLASS_PATH}\\{sub}"
                try:
                    with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, sub_path, 0, winreg.KEY_READ | winreg.KEY_SET_VALUE) as k:
                        chars, _ = winreg.QueryValueEx(k, "Characteristics")
                        if not (int(chars) & 0x4):
                            continue
                        try:
                            pnp, _ = winreg.QueryValueEx(k, "PnPCapabilities")
                            pnp = int(pnp)
                        except FileNotFoundError:
                            pnp = 0
                        new_pnp = (pnp | 0x18) if disable_sleep else (pnp & ~0x18)
                        winreg.SetValueEx(k, "PnPCapabilities", 0, winreg.REG_DWORD, new_pnp)
                        changed += 1
                except OSError:
                    continue
    except OSError:
        pass
    return changed


class ControlPowerNatorApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.lang = "ru"
        self.theme_name = "Тёмно-синяя"
        self.theme = THEMES[self.theme_name]
        self.active_tab = "power"
        self.styled = []
        self.i18n_widgets = []
        self.snapshot = {}

        self.geometry("1000x820")
        self.minsize(920, 740)

        self.style = ttk.Style(self)
        self.style.theme_use("clam")

        self._build_ui()
        self.apply_language()
        self.apply_theme(self.theme_name)
        self.refresh_telemetry()

        self.after(200, self.show_disclaimer)

    def tr(self, key: str) -> str:
        return STRINGS[self.lang].get(key, key)

    def _bind_i18n(self, widget, key: str, suffix: str = ""):
        self.i18n_widgets.append((widget, key, suffix))

    def _build_ui(self):
        # --- Шапка ---
        self.top_bar = tk.Frame(self, padx=18, pady=12)
        self.top_bar.pack(fill="x")
        self.styled.append(("bg", self.top_bar))

        title_box = tk.Frame(self.top_bar)
        title_box.pack(side="left")
        self.styled.append(("bg", title_box))

        lbl_t = tk.Label(title_box, text="CONTROLPOWERNATOR", font=("Segoe UI", 15, "bold"))
        lbl_t.pack(anchor="w")
        self.styled.append(("title", lbl_t))

        lbl_sub = tk.Label(title_box, font=("Segoe UI", 8))
        lbl_sub.pack(anchor="w")
        self.styled.append(("muted_bg", lbl_sub))
        self._bind_i18n(lbl_sub, "subtitle")

        self.btn_lang = self._make_btn(self.top_bar, "RU / EN", self.toggle_language, width=8, tt_key="tt_lang")
        self.btn_lang.pack(side="right", padx=(6, 0))

        b_disc = self._make_btn(self.top_bar, "", self.show_disclaimer, width=11, tt_key="tt_disclaimer")
        b_disc.pack(side="right", padx=(6, 0))
        self._bind_i18n(b_disc, "btn_disclaimer")

        b_html = self._make_btn(self.top_bar, "", self.export_html_report, width=13, accent=True, tt_key="tt_html")
        b_html.pack(side="right", padx=(6, 0))
        self._bind_i18n(b_html, "btn_html")

        b_ref = self._make_btn(self.top_bar, "", self.refresh_telemetry, width=11, tt_key="tt_refresh")
        b_ref.pack(side="right", padx=(6, 0))
        self._bind_i18n(b_ref, "btn_refresh")

        self.theme_var = tk.StringVar(value=self.theme_name)
        self.theme_combo = ttk.Combobox(
            self.top_bar,
            textvariable=self.theme_var,
            values=list(THEMES.keys()),
            state="readonly",
            width=18,
            font=("Segoe UI", 9),
            style="Dark.TCombobox",
        )
        self.theme_combo.pack(side="right", padx=(6, 6))
        self.theme_combo.bind("<<ComboboxSelected>>", lambda e: self.apply_theme(self.theme_var.get()))

        lbl_th = tk.Label(self.top_bar, font=("Segoe UI", 9))
        lbl_th.pack(side="right")
        self.styled.append(("muted_bg", lbl_th))
        self._bind_i18n(lbl_th, "theme_lbl")

        # --- Панель телеметрии ---
        self.tele_frame = tk.Frame(self, padx=16, pady=12, highlightthickness=1)
        self.tele_frame.pack(fill="x", padx=18, pady=(0, 12))
        self.styled.append(("panel", self.tele_frame))

        self.tele_labels = {}
        fields = [
            ("uptime", "tele_uptime"),
            ("plan", "tele_plan"),
            ("hiber", "tele_hiber"),
            ("fastboot", "tele_fastboot"),
            ("monitors", "tele_monitors"),
            ("sleep", "tele_sleep"),
            ("usb_pcie", "tele_usb_pcie"),
            ("network", "tele_network"),
            ("disks", "tele_disks"),
            ("timers", "tele_timers"),
        ]
        for idx, (key, tr_key) in enumerate(fields):
            row = idx // 2
            col = (idx % 2) * 2
            lbl_k = tk.Label(self.tele_frame, font=("Segoe UI", 9), anchor="w")
            lbl_k.grid(row=row, column=col, sticky="w", padx=(0, 8), pady=3)
            self.styled.append(("muted_panel", lbl_k))
            self._bind_i18n(lbl_k, tr_key, ":")

            lbl_v = tk.Label(self.tele_frame, text="...", font=("Segoe UI", 9, "bold"), anchor="w")
            lbl_v.grid(row=row, column=col + 1, sticky="w", padx=(0, 26), pady=3)
            self.styled.append(("val_panel", lbl_v))
            self.tele_labels[key] = lbl_v

        self.tele_frame.columnconfigure(1, weight=1)
        self.tele_frame.columnconfigure(3, weight=1)

        # --- Вкладки ---
        self.tab_bar = tk.Frame(self)
        self.tab_bar.pack(fill="x", padx=18)
        self.styled.append(("bg", self.tab_bar))

        self.tab_btns = {}
        self.tab_frames = {}

        self.tab_container = tk.Frame(self, padx=14, pady=14, highlightthickness=1)
        self.tab_container.pack(fill="both", expand=True, padx=18, pady=(0, 12))
        self.styled.append(("panel", self.tab_container))

        self.tab_power = tk.Frame(self.tab_container)
        self.tab_hw = tk.Frame(self.tab_container)
        self.styled.append(("panel_nobrd", self.tab_power))
        self.styled.append(("panel_nobrd", self.tab_hw))
        self.tab_frames["power"] = self.tab_power
        self.tab_frames["hw"] = self.tab_hw

        for key, tr_key in [("power", "tab_power"), ("hw", "tab_hw")]:
            btn = tk.Button(
                self.tab_bar,
                font=("Segoe UI", 9, "bold"),
                relief="flat",
                bd=0,
                padx=18,
                pady=8,
                cursor="hand2",
                command=lambda k=key: self.switch_tab(k),
            )
            btn.pack(side="left", padx=(0, 4))
            self.tab_btns[key] = btn
            self._bind_i18n(btn, tr_key)

        self._build_power_tab()
        self._build_hw_tab()
        self.switch_tab("power")

        # --- Консоль логов ---
        self.log_frame = tk.Frame(self, padx=18)
        self.log_frame.pack(fill="both", expand=False, pady=(0, 14))
        self.styled.append(("bg", self.log_frame))

        lbl_log = tk.Label(self.log_frame, font=("Segoe UI", 9, "bold"))
        lbl_log.pack(anchor="w", pady=(0, 4))
        self.styled.append(("muted_bg", lbl_log))
        self._bind_i18n(lbl_log, "log_title")

        self.log_inner = tk.Frame(self.log_frame, highlightthickness=1)
        self.log_inner.pack(fill="both", expand=True)
        self.styled.append(("log_inner", self.log_inner))

        self.log_text = tk.Text(
            self.log_inner, height=7, font=("Consolas", 9), state="disabled", wrap="word", relief="flat", padx=10, pady=8
        )
        log_scroll = ttk.Scrollbar(self.log_inner, style="Dark.Vertical.TScrollbar", command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=log_scroll.set)
        self.log_text.pack(side="left", fill="both", expand=True)
        log_scroll.pack(side="right", fill="y")

    def switch_tab(self, key: str):
        self.active_tab = key
        t = self.theme
        for k, frame in self.tab_frames.items():
            if k == key:
                frame.pack(fill="both", expand=True)
                self.tab_btns[k].configure(bg=t["tab_active"], fg=t["accent"])
            else:
                frame.pack_forget()
                self.tab_btns[k].configure(bg=t["tab_inactive"], fg=t["muted"])

    def _make_setting_row(self, parent, title_key: str, desc_key: str) -> tk.Frame:
        card = tk.Frame(parent, padx=14, pady=10, highlightthickness=1)
        card.pack(fill="x", pady=(0, 8))
        self.styled.append(("card", card))

        left = tk.Frame(card)
        left.pack(side="left", fill="both", expand=True)
        self.styled.append(("card_inner", left))

        l1 = tk.Label(left, font=("Segoe UI", 10, "bold"), anchor="w")
        l1.pack(fill="x")
        self.styled.append(("fg_card", l1))
        self._bind_i18n(l1, title_key)

        l2 = tk.Label(left, font=("Segoe UI", 8), anchor="w")
        l2.pack(fill="x", pady=(2, 0))
        self.styled.append(("muted_card", l2))
        self._bind_i18n(l2, desc_key)

        right = tk.Frame(card)
        right.pack(side="right", padx=(12, 0))
        self.styled.append(("card_inner", right))
        return right

    def _make_btn(self, parent, text: str, command, width=None, danger=False, accent=False, tt_key=None) -> tk.Button:
        kind = "btn_danger" if danger else ("btn_accent" if accent else "btn")
        btn = tk.Button(
            parent,
            text=text,
            command=command,
            font=("Segoe UI", 9, "bold" if (danger or accent) else "normal"),
            relief="flat",
            cursor="hand2",
            padx=12,
            pady=6,
            bd=0,
            highlightthickness=1,
            width=width,
        )
        btn.bind("<Enter>", lambda e, b=btn, k=kind: self._btn_hover(b, k, True))
        btn.bind("<Leave>", lambda e, b=btn, k=kind: self._btn_hover(b, k, False))
        self.styled.append((kind, btn))
        if tt_key:
            Tooltip(btn, lambda k=tt_key: self.tr(k), self)
        return btn

    def _btn_hover(self, btn, kind: str, entering: bool):
        t = self.theme
        if kind == "btn_danger":
            btn.configure(bg=t["err"] if entering else "#3B1824", fg="#FFFFFF" if entering else t["err"])
        elif kind == "btn_accent":
            btn.configure(bg=t["accent_btn_hov"] if entering else t["accent_btn"], fg="#FFFFFF")
        else:
            btn.configure(bg=t["btn_hover"] if entering else t["btn_bg"], fg="#FFFFFF" if entering else t["btn_fg"])

    def _build_power_tab(self):
        r1 = self._make_setting_row(self.tab_power, "row_fb_t", "row_fb_d")
        b1 = self._make_btn(r1, "", self.disable_fastboot, width=13, tt_key="tt_fb_off")
        b1.pack(side="left")
        self._bind_i18n(b1, "btn_fb_off")

        r2 = self._make_setting_row(self.tab_power, "row_hib_t", "row_hib_d")
        b2a = self._make_btn(r2, "", self.enable_hiber, width=11, tt_key="tt_hib_on")
        b2a.pack(side="left", padx=(0, 6))
        self._bind_i18n(b2a, "btn_hib_on")
        b2b = self._make_btn(r2, "", self.disable_hiber_all, width=13, accent=True, tt_key="tt_hib_off")
        b2b.pack(side="left")
        self._bind_i18n(b2b, "btn_hib_off")

        r3 = self._make_setting_row(self.tab_power, "row_plan_t", "row_plan_d")
        self.plan_combo = ttk.Combobox(r3, state="readonly", width=32, font=("Segoe UI", 9), style="Dark.TCombobox")
        self.plan_combo.pack(side="left", padx=(0, 8))
        b3 = self._make_btn(r3, "", self.apply_power_plan, width=11, tt_key="tt_plan")
        b3.pack(side="left")
        self._bind_i18n(b3, "btn_apply")

        card_t = tk.Frame(self.tab_power, padx=14, pady=10, highlightthickness=1)
        card_t.pack(fill="x", pady=(0, 4))
        self.styled.append(("card", card_t))

        lt1 = tk.Label(card_t, font=("Segoe UI", 10, "bold"), anchor="w")
        lt1.pack(fill="x")
        self.styled.append(("fg_card", lt1))
        self._bind_i18n(lt1, "row_to_t")

        lt2 = tk.Label(card_t, font=("Segoe UI", 8), anchor="w")
        lt2.pack(fill="x", pady=(2, 8))
        self.styled.append(("muted_card", lt2))
        self._bind_i18n(lt2, "row_to_d")

        row_t = tk.Frame(card_t)
        row_t.pack(fill="x")
        self.styled.append(("card_inner", row_t))

        for tr_key, attr, default in [("lbl_mon", "ent_mon", "10"), ("lbl_slp", "ent_slp", "0"), ("lbl_hib", "ent_hib", "0")]:
            lb = tk.Label(row_t, font=("Segoe UI", 9))
            lb.pack(side="left")
            self.styled.append(("fg_card", lb))
            self._bind_i18n(lb, tr_key)
            ent = tk.Entry(row_t, width=5, font=("Segoe UI", 10, "bold"), justify="center", relief="flat", highlightthickness=1)
            ent.insert(0, default)
            ent.pack(side="left", padx=(6, 14), ipady=3)
            self.styled.append(("entry", ent))
            setattr(self, attr, ent)

        b_ns = self._make_btn(row_t, "", self.apply_nosleep_preset, width=15, accent=True, tt_key="tt_nosleep")
        b_ns.pack(side="right")
        self._bind_i18n(b_ns, "btn_nosleep")

        b_sv = self._make_btn(row_t, "", self.apply_custom_timeouts, width=11, tt_key="tt_save")
        b_sv.pack(side="right", padx=(0, 6))
        self._bind_i18n(b_sv, "btn_save")

    def _build_hw_tab(self):
        r1 = self._make_setting_row(self.tab_hw, "row_hw_t", "row_hw_d")
        b1a = self._make_btn(r1, "", self.enable_hw_sleep, width=13, tt_key="tt_hw_def")
        b1a.pack(side="left", padx=(0, 6))
        self._bind_i18n(b1a, "btn_default")
        b1b = self._make_btn(r1, "", self.disable_hw_sleep, width=13, accent=True, tt_key="tt_hw_off")
        b1b.pack(side="left")
        self._bind_i18n(b1b, "btn_nosleep_hw")

        r2 = self._make_setting_row(self.tab_hw, "row_net_t", "row_net_d")
        b2a = self._make_btn(r2, "", self.enable_net_sleep, width=13, tt_key="tt_net_def")
        b2a.pack(side="left", padx=(0, 6))
        self._bind_i18n(b2a, "btn_default")
        b2b = self._make_btn(r2, "", self.disable_net_sleep, width=13, accent=True, tt_key="tt_net_off")
        b2b.pack(side="left")
        self._bind_i18n(b2b, "btn_nosleep_hw")

        r3 = self._make_setting_row(self.tab_hw, "row_diag_t", "row_diag_d")
        b3a = self._make_btn(r3, "", self.disable_wake_timers, width=16, tt_key="tt_timers")
        b3a.pack(side="left", padx=(0, 6))
        self._bind_i18n(b3a, "btn_timers")
        b3b = self._make_btn(r3, "", self.who_woke_pc, width=14, tt_key="tt_who")
        b3b.pack(side="left", padx=(0, 6))
        self._bind_i18n(b3b, "btn_who")
        b3c = self._make_btn(r3, "", self.run_energy_report, width=14, tt_key="tt_energy")
        b3c.pack(side="left")
        self._bind_i18n(b3c, "btn_energy")

        r4 = self._make_setting_row(self.tab_hw, "row_act_t", "row_act_d")
        b4a = self._make_btn(r4, "", self.turn_off_monitors, width=16, tt_key="tt_mon_off")
        b4a.pack(side="left", padx=(0, 6))
        self._bind_i18n(b4a, "btn_mon_off")
        b4b = self._make_btn(r4, "", self.clean_reboot, width=16, danger=True, tt_key="tt_reboot")
        b4b.pack(side="left")
        self._bind_i18n(b4b, "btn_reboot")

    def toggle_language(self):
        self.lang = "en" if self.lang == "ru" else "ru"
        self.apply_language()
        self.refresh_telemetry(silent=True)
        self.log("Language switched to English." if self.lang == "en" else "Язык переключён на русский.")

    def apply_language(self):
        self.title(self.tr("win_title"))
        for widget, key, suffix in self.i18n_widgets:
            widget.configure(text=self.tr(key) + suffix)

        cur_idx = self.plan_combo.current()
        if cur_idx < 0:
            cur_idx = 0
        plan_names = [self.tr(f"plan_{k}") for k, _ in PLAN_GUIDS]
        self.plan_combo.configure(values=plan_names)
        self.plan_combo.current(cur_idx)

    def apply_theme(self, name: str):
        self.theme_name = name
        t = THEMES[name]
        self.theme = t

        self.configure(bg=t["bg"])
        set_win11_titlebar(self, t["bg"], t["fg"], t["dark"])

        self.style.configure(
            "Dark.TCombobox",
            fieldbackground=t["panel"],
            background=t["btn_bg"],
            foreground=t["fg"],
            arrowcolor=t["accent"],
            bordercolor=t["border"],
            lightcolor=t["border"],
            darkcolor=t["border"],
            padding=5,
        )
        self.style.map(
            "Dark.TCombobox",
            fieldbackground=[("readonly", t["panel"])],
            background=[("readonly", t["btn_bg"]), ("active", t["btn_hover"])],
            foreground=[("readonly", t["fg"])],
            selectbackground=[("readonly", t["panel"])],
            selectforeground=[("readonly", t["fg"])],
        )
        self.option_add("*TCombobox*Listbox.background", t["panel"])
        self.option_add("*TCombobox*Listbox.foreground", t["fg"])
        self.option_add("*TCombobox*Listbox.selectBackground", t["btn_hover"])
        self.option_add("*TCombobox*Listbox.selectForeground", "#FFFFFF")

        self.style.configure(
            "Dark.Vertical.TScrollbar",
            background=t["btn_bg"],
            troughcolor=t["log_bg"],
            bordercolor=t["log_bg"],
            arrowcolor=t["accent"],
            lightcolor=t["btn_bg"],
            darkcolor=t["btn_bg"],
            relief="flat",
        )
        self.style.map("Dark.Vertical.TScrollbar", background=[("active", t["btn_hover"])])

        for kind, w in self.styled:
            if kind == "bg":
                w.configure(bg=t["bg"])
            elif kind == "title":
                w.configure(bg=t["bg"], fg=t["accent"])
            elif kind == "muted_bg":
                w.configure(bg=t["bg"], fg=t["muted"])
            elif kind == "panel":
                w.configure(bg=t["panel"], highlightbackground=t["border"])
            elif kind == "panel_nobrd":
                w.configure(bg=t["panel"])
            elif kind == "muted_panel":
                w.configure(bg=t["panel"], fg=t["muted"])
            elif kind == "val_panel":
                w.configure(bg=t["panel"])
            elif kind == "card":
                w.configure(bg=t["card"], highlightbackground=t["border"])
            elif kind == "card_inner":
                w.configure(bg=t["card"])
            elif kind == "fg_card":
                w.configure(bg=t["card"], fg=t["fg"])
            elif kind == "muted_card":
                w.configure(bg=t["card"], fg=t["muted"])
            elif kind == "entry":
                w.configure(bg=t["panel"], fg=t["accent"], insertbackground=t["accent"], highlightbackground=t["border"])
            elif kind == "log_inner":
                w.configure(bg=t["log_bg"], highlightbackground=t["border"])
            elif kind == "btn":
                w.configure(bg=t["btn_bg"], fg=t["btn_fg"], activebackground=t["btn_hover"], activeforeground="#FFFFFF", highlightbackground=t["btn_border"])
            elif kind == "btn_accent":
                w.configure(bg=t["accent_btn"], fg="#FFFFFF", activebackground=t["accent_btn_hov"], activeforeground="#FFFFFF", highlightbackground=t["accent_btn_brd"])
            elif kind == "btn_danger":
                w.configure(bg="#3B1824", fg=t["err"], activebackground=t["err"], activeforeground="#FFFFFF", highlightbackground="#6B243B")

        self.log_text.configure(bg=t["log_bg"], fg=t["log_fg"], insertbackground=t["fg"])
        self.switch_tab(self.active_tab)
        self.refresh_telemetry(silent=True)

    def log(self, msg: str):
        ts = time.strftime("%H:%M:%S")
        self.log_text.configure(state="normal")
        self.log_text.insert("end", f"[{ts}] {msg}\n")
        self.log_text.see("end")
        self.log_text.configure(state="disabled")

    def show_disclaimer(self):
        messagebox.showinfo(
            "Disclaimer / Дисклеймер — ControlPowerNator",
            "RU:\n"
            "Всё, что вы делаете в этой утилите — на ваш страх и риск.\n"
            "Шанс что-то реально сломать здесь минимален (используются только штатные команды powercfg и ключи реестра Windows).\n"
            "Но помните: шанс встретить на улице медведя в шапке-ушанке крайне мал, однако никогда не равен нулю.\n\n"
            "EN:\n"
            "Everything you do in this utility is at your own risk.\n"
            "The chance of actually breaking something here is minimal (only standard Windows powercfg commands and registry keys are used).\n"
            "Still, remember: the chance of meeting a bear wearing an ushanka on the street is very low, yet never zero.",
        )

    def _get_power_raw(self, subgroup: str, setting: str) -> tuple[int, int]:
        _, out = run_cmd(["powercfg", "/q", "SCHEME_CURRENT", subgroup, setting])
        matches = re.findall(r"0x[0-9a-fA-F]+", out)
        if len(matches) >= 2:
            return int(matches[-2], 16), int(matches[-1], 16)
        return 0, 0

    def refresh_telemetry(self, silent: bool = False):
        t = self.theme
        en = self.lang == "en"
        snap = {}

        # 1. Аптайм
        ms = ctypes.windll.kernel32.GetTickCount64()
        total_min = ms // 60000
        days, rem = divmod(total_min, 1440)
        hours, mins = divmod(rem, 60)
        up_str = f"{days}d {hours}h {mins}m" if en else f"{days} дн. {hours} ч. {mins} мин."
        up_status = "ok" if days < 3 else ("warn" if days < 7 else "err")
        if days >= 3:
            up_str += " (reboot advised!)" if en else " (пора ребутнуть!)"
        self.tele_labels["uptime"].configure(text=up_str, fg=t[up_status])
        snap["uptime"] = (up_str, up_status)

        # 2. Профиль
        _, scheme_out = run_cmd(["powercfg", "/getactivescheme"])
        m = re.search(r"\((.+?)\)", scheme_out)
        plan_name = m.group(1) if m else ("Unknown" if en else "Неизвестно")
        self.tele_labels["plan"].configure(text=plan_name, fg=t["accent"])
        snap["plan"] = (plan_name, "info")

        # 3. Гибернация
        hiber_val = read_reg_dword(r"SYSTEM\CurrentControlSet\Control\Power", "HibernateEnabled")
        hiber_on = hiber_val == 1
        hiber_path = os.path.join(os.environ.get("SystemDrive", "C:") + "\\", "hiberfil.sys")
        size_txt = ""
        if os.path.exists(hiber_path):
            try:
                unit = "GB" if en else "ГБ"
                size_txt = f" ({os.path.getsize(hiber_path) / (1024 ** 3):.2f} {unit})"
            except Exception:
                pass
        hib_str = (("ENABLED" if en else "ВКЛЮЧЕНА") + size_txt) if hiber_on else ("DISABLED" if en else "ОТКЛЮЧЕНА")
        hib_st = "warn" if hiber_on else "ok"
        self.tele_labels["hiber"].configure(text=hib_str, fg=t[hib_st])
        snap["hiber"] = (hib_str, hib_st)

        # 4. Быстрый запуск
        fb_val = read_reg_dword(r"SYSTEM\CurrentControlSet\Control\Session Manager\Power", "HiberbootEnabled")
        if not hiber_on:
            fb_str, fb_st = ("DISABLED (no hibernation)" if en else "ОТКЛЮЧЕН (нет гибернации)"), "ok"
        elif fb_val == 1:
            fb_str, fb_st = ("ENABLED (accumulates bugs!)" if en else "ВКЛЮЧЕН (копит ошибки!)"), "err"
        else:
            fb_str, fb_st = ("DISABLED" if en else "ОТКЛЮЧЕН"), "ok"
        self.tele_labels["fastboot"].configure(text=fb_str, fg=t[fb_st])
        snap["fastboot"] = (fb_str, fb_st)

        # 5. Мониторы, Сон, Гибернация
        mon_ac, mon_dc = self._get_power_raw("SUB_VIDEO", "VIDEOIDLE")
        slp_ac, _ = self._get_power_raw("SUB_SLEEP", "STANDBYIDLE")
        hib_ac, _ = self._get_power_raw("SUB_SLEEP", "HIBERNATEIDLE")
        mon_ac, mon_dc, slp_ac, hib_ac = mon_ac // 60, mon_dc // 60, slp_ac // 60, hib_ac // 60

        if mon_ac == 0:
            mon_str, mon_st = ("NEVER OFF (disabled)" if en else "НЕ ГАСНУТ (отключено)"), "warn"
        else:
            mon_str, mon_st = (f"Off after {mon_ac} min" if en else f"Гаснут через {mon_ac} мин."), "ok"
        if mon_dc != mon_ac:
            if en:
                mon_str += f" (bat: {'never' if mon_dc == 0 else f'{mon_dc}m'})"
            else:
                mon_str += f" (бат.: {'не гаснут' if mon_dc == 0 else f'{mon_dc} мин.'})"
        self.tele_labels["monitors"].configure(text=mon_str, fg=t[mon_st])
        snap["monitors"] = (mon_str, mon_st)

        if en:
            slp_txt = "Off" if slp_ac == 0 else f"{slp_ac}m"
            hib_txt = "Off" if hib_ac == 0 else f"{hib_ac}m"
            sleep_str = f"Sleep: {slp_txt}  |  Hibernate: {hib_txt}"
        else:
            slp_txt = "Откл." if slp_ac == 0 else f"{slp_ac} мин."
            hib_txt = "Откл." if hib_ac == 0 else f"{hib_ac} мин."
            sleep_str = f"Сон: {slp_txt}  |  Гиберн.: {hib_txt}"
        self.tele_labels["sleep"].configure(text=sleep_str, fg=t["fg"])
        snap["sleep"] = (sleep_str, "info")

        # 6. USB и PCIe
        usb_ac, _ = self._get_power_raw("2a737441-1930-4402-8d77-b2bebba308a3", "48e6b7a6-50f5-4782-a5d4-53bb8f07e226")
        pcie_ac, _ = self._get_power_raw("501a4d13-42af-4429-9fd1-a8218c268e20", "ee12f906-d277-404b-b6da-e5fa1a576df5")
        if en:
            hw_str = f"USB: {'No sleep' if usb_ac == 0 else 'Sleeps'}  |  PCIe: {'No sleep' if pcie_ac == 0 else 'Sleeps'}"
        else:
            hw_str = f"USB: {'Не спит' if usb_ac == 0 else 'Спит'}  |  PCIe: {'Не спит' if pcie_ac == 0 else 'Спит'}"
        hw_st = "ok" if (usb_ac == 0 and pcie_ac == 0) else "warn"
        self.tele_labels["usb_pcie"].configure(text=hw_str, fg=t[hw_st])
        snap["usb_pcie"] = (hw_str, hw_st)

        # 7. Интернет / Сеть
        wifi_ac, _ = self._get_power_raw("19cbb8fa-5279-450e-9fac-8a3d5fedd0c1", "12bbebe6-58d6-4636-95bb-3217ef867c1a")
        total_nic, sleep_nic = get_net_adapters_sleep_state()
        if wifi_ac == 0 and sleep_nic == 0:
            net_str, net_st = ("No sleep (all adapters active)" if en else "Не спит (все адаптеры активны)"), "ok"
        else:
            parts = []
            if wifi_ac != 0:
                parts.append("Wi-Fi saving" if en else "Wi-Fi экономит")
            if sleep_nic > 0:
                parts.append(f"sleeping NICs: {sleep_nic}/{total_nic}" if en else f"адаптеров со сном: {sleep_nic}/{total_nic}")
            net_str = ("May sleep (" if en else "Может спать (") + ", ".join(parts) + ")"
            net_st = "warn"
        self.tele_labels["network"].configure(text=net_str, fg=t[net_st])
        snap["network"] = (net_str, net_st)

        # 8. Парковка дисков
        disk_ac, _ = self._get_power_raw("0012ee47-9041-4b5d-9b77-535fba8b1442", "6738e2c4-e8a5-4a42-b16a-e040e769756e")
        disk_min = disk_ac // 60
        if disk_min == 0:
            disk_str, disk_st = ("Disabled (disks stay awake)" if en else "Отключена (диски не спят)"), "ok"
        else:
            disk_str, disk_st = (f"After {disk_min} min" if en else f"Через {disk_min} мин."), "warn"
        self.tele_labels["disks"].configure(text=disk_str, fg=t[disk_st])
        snap["disks"] = (disk_str, disk_st)

        # 9. Таймеры пробуждения
        tmr_ac, _ = self._get_power_raw("238c9fa8-0aad-41ed-83f4-97be242c8f20", "bd3b718a-0680-4d9d-8ab2-e1d2b4ac806d")
        if tmr_ac == 0:
            tmr_str, tmr_st = ("Blocked" if en else "Запрещены"), "ok"
        else:
            tmr_str, tmr_st = ("Allowed (PC may wake)" if en else "Разрешены (ПК может просыпаться)"), "warn"
        self.tele_labels["timers"].configure(text=tmr_str, fg=t[tmr_st])
        snap["timers"] = (tmr_str, tmr_st)

        self.snapshot = snap
        if not silent:
            self.log("Telemetry refreshed." if en else "Телеметрия обновлена.")

    def export_html_report(self):
        self.refresh_telemetry(silent=True)
        en = self.lang == "en"
        default_name = f"ControlPowerNator_Report_{datetime.datetime.now().strftime('%Y-%m-%d_%H-%M')}.html"
        path = filedialog.asksaveasfilename(
            title="Save HTML Report — ControlPowerNator" if en else "Сохранить HTML-отчёт ControlPowerNator",
            defaultextension=".html",
            initialfile=default_name,
            filetypes=[("HTML", "*.html"), ("All files", "*.*")],
        )
        if not path:
            return

        _, plans_out = run_cmd(["powercfg", "/list"])
        _, lastwake = run_cmd(["powercfg", "/lastwake"])
        _, wake_armed = run_cmd(["powercfg", "/devicequery", "wake_armed"])

        rows_meta = [
            (self.tr("tele_uptime"), "uptime"),
            (self.tr("tele_plan"), "plan"),
            (self.tr("tele_hiber"), "hiber"),
            (self.tr("tele_fastboot"), "fastboot"),
            (self.tr("tele_monitors"), "monitors"),
            (self.tr("tele_sleep"), "sleep"),
            (self.tr("tele_usb_pcie"), "usb_pcie"),
            (self.tr("tele_network"), "network"),
            (self.tr("tele_disks"), "disks"),
            (self.tr("tele_timers"), "timers"),
        ]

        cards_html = []
        for title, key in rows_meta:
            val, st = self.snapshot.get(key, ("—", "info"))
            cards_html.append(
                f'<div class="card"><div class="k">{html.escape(title)}</div>'
                f'<div class="v badge-{st}">{html.escape(val)}</div></div>'
            )

        h_sub = "Power configuration snapshot" if en else "Снимок конфигурации электропитания"
        h_plans = "Available Power Schemes" if en else "Доступные схемы электропитания"
        h_wake = "Last Wake Source (powercfg /lastwake)" if en else "Последнее пробуждение (powercfg /lastwake)"
        h_armed = "Wake-Armed Devices (wake_armed)" if en else "Устройства с правом будить ПК (wake_armed)"
        h_foot = "Generated by ControlPowerNator" if en else "Сформировано утилитой ControlPowerNator"

        doc = f"""<!DOCTYPE html>
<html lang="{self.lang}">
<head>
<meta charset="UTF-8">
<title>ControlPowerNator — Report</title>
<style>
  body {{ background:#0B1120; color:#F1F5F9; font-family:'Segoe UI',system-ui,sans-serif; margin:0; padding:32px; }}
  .wrap {{ max-width:920px; margin:0 auto; }}
  .hdr {{ display:flex; justify-content:space-between; align-items:flex-end; border-bottom:1px solid #243554; padding-bottom:16px; margin-bottom:24px; }}
  h1 {{ margin:0; color:#38BDF8; font-size:24px; letter-spacing:1px; }}
  .meta {{ color:#94A3B8; font-size:13px; text-align:right; }}
  .grid {{ display:grid; grid-template-columns:repeat(2,1fr); gap:12px; margin-bottom:24px; }}
  .card {{ background:#111A2E; border:1px solid #243554; border-radius:10px; padding:14px 16px; }}
  .k {{ color:#94A3B8; font-size:12px; margin-bottom:6px; }}
  .v {{ font-size:15px; font-weight:600; }}
  .badge-ok {{ color:#34D399; }}
  .badge-warn {{ color:#FBBF24; }}
  .badge-err {{ color:#FB7185; }}
  .badge-info {{ color:#38BDF8; }}
  .sec {{ background:#111A2E; border:1px solid #243554; border-radius:10px; padding:16px; margin-bottom:16px; }}
  .sec h2 {{ margin:0 0 10px 0; font-size:14px; color:#38BDF8; text-transform:uppercase; }}
  pre {{ background:#070C17; border:1px solid #1E293B; border-radius:6px; padding:12px; color:#CBD5E1; font-family:Consolas,monospace; font-size:12px; overflow-x:auto; margin:0; white-space:pre-wrap; }}
  .foot {{ color:#64748B; font-size:12px; text-align:center; margin-top:24px; }}
</style>
</head>
<body>
<div class="wrap">
  <div class="hdr">
    <div>
      <h1>CONTROLPOWERNATOR</h1>
      <div style="color:#94A3B8;font-size:13px;margin-top:4px;">{h_sub}</div>
    </div>
    <div class="meta">
      PC: <b>{html.escape(socket.gethostname())}</b><br>
      OS: {html.escape(platform.platform())}<br>
      Date: {datetime.datetime.now().strftime('%d.%m.%Y %H:%M:%S')}
    </div>
  </div>
  <div class="grid">{''.join(cards_html)}</div>
  <div class="sec"><h2>{h_plans}</h2><pre>{html.escape(plans_out)}</pre></div>
  <div class="sec"><h2>{h_wake}</h2><pre>{html.escape(lastwake)}</pre></div>
  <div class="sec"><h2>{h_armed}</h2><pre>{html.escape(wake_armed)}</pre></div>
  <div class="foot">{h_foot}</div>
</div>
</body>
</html>"""

        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write(doc)
            self.log(f"[OK] HTML saved: {path}" if en else f"[OK] HTML-отчёт сохранён: {path}")
            msg = "HTML report saved. Open in browser?" if en else "HTML-отчёт сохранён. Открыть в браузере?"
            if messagebox.askyesno("ControlPowerNator", msg):
                os.startfile(path)
        except Exception as e:
            self.log(f"[ERR] {e}")

    # --- Действия ---
    def disable_fastboot(self):
        ok = write_reg_dword(r"SYSTEM\CurrentControlSet\Control\Session Manager\Power", "HiberbootEnabled", 0)
        self.log("[OK] Fast Startup disabled." if ok else "[ERR] Registry write failed.")
        self.refresh_telemetry(silent=True)

    def disable_hiber_all(self):
        write_reg_dword(r"SYSTEM\CurrentControlSet\Control\Session Manager\Power", "HiberbootEnabled", 0)
        code, out = run_cmd(["powercfg", "/h", "off"])
        self.log("[OK] Hibernation & Fast Startup disabled, hiberfil.sys removed." if code == 0 else f"[ERR] {out}")
        self.refresh_telemetry(silent=True)

    def enable_hiber(self):
        code, out = run_cmd(["powercfg", "/h", "on"])
        write_reg_dword(r"SYSTEM\CurrentControlSet\Control\Session Manager\Power", "HiberbootEnabled", 0)
        self.log("[OK] Hibernation enabled (Fast Startup kept off)." if code == 0 else f"[ERR] {out}")
        self.refresh_telemetry(silent=True)

    def apply_power_plan(self):
        idx = self.plan_combo.current()
        if idx < 0:
            return
        _, guid = PLAN_GUIDS[idx]
        if guid == "ULTIMATE":
            run_cmd(["powercfg", "-duplicatescheme", "e9a42b02-d5df-448d-aa00-03f14749eb61"])
            _, out = run_cmd(["powercfg", "/list"])
            m = re.search(r"([0-9a-fA-F-]{36})\s+\((?:Максимальная|Ultimate)", out)
            if m:
                guid = m.group(1)
            else:
                self.log("[ERR] Ultimate Performance scheme not found.")
                return
        code, out = run_cmd(["powercfg", "/setactive", guid])
        self.log(f"[OK] Power plan applied: {self.plan_combo.get()}" if code == 0 else f"[ERR] {out}")
        self.refresh_telemetry(silent=True)

    def apply_custom_timeouts(self):
        try:
            t_mon = int(self.ent_mon.get().strip())
            t_slp = int(self.ent_slp.get().strip())
            t_hib = int(self.ent_hib.get().strip())
        except ValueError:
            messagebox.showwarning("ControlPowerNator", "Enter integer minutes (0 = never)." if self.lang == "en" else "Вводи целые числа в минутах (0 = никогда).")
            return
        for args in [
            ["powercfg", "/change", "monitor-timeout-ac", str(t_mon)],
            ["powercfg", "/change", "monitor-timeout-dc", str(t_mon)],
            ["powercfg", "/change", "standby-timeout-ac", str(t_slp)],
            ["powercfg", "/change", "standby-timeout-dc", str(t_slp)],
            ["powercfg", "/change", "hibernate-timeout-ac", str(t_hib)],
            ["powercfg", "/change", "hibernate-timeout-dc", str(t_hib)],
        ]:
            run_cmd(args)
        self.log(f"[OK] Timeouts updated: display={t_mon}m, sleep={t_slp}m, hibernate={t_hib}m.")
        self.refresh_telemetry(silent=True)

    def apply_nosleep_preset(self):
        try:
            t_mon = int(self.ent_mon.get().strip())
            if t_mon <= 0:
                t_mon = 5
        except ValueError:
            t_mon = 5
        self.ent_mon.delete(0, "end")
        self.ent_mon.insert(0, str(t_mon))
        self.ent_slp.delete(0, "end")
        self.ent_slp.insert(0, "0")
        self.ent_hib.delete(0, "end")
        self.ent_hib.insert(0, "0")
        self.apply_custom_timeouts()

    def disable_hw_sleep(self):
        for c in [
            ["powercfg", "/setacvalueindex", "SCHEME_CURRENT", "2a737441-1930-4402-8d77-b2bebba308a3", "48e6b7a6-50f5-4782-a5d4-53bb8f07e226", "0"],
            ["powercfg", "/setdcvalueindex", "SCHEME_CURRENT", "2a737441-1930-4402-8d77-b2bebba308a3", "48e6b7a6-50f5-4782-a5d4-53bb8f07e226", "0"],
            ["powercfg", "/setacvalueindex", "SCHEME_CURRENT", "501a4d13-42af-4429-9fd1-a8218c268e20", "ee12f906-d277-404b-b6da-e5fa1a576df5", "0"],
            ["powercfg", "/setdcvalueindex", "SCHEME_CURRENT", "501a4d13-42af-4429-9fd1-a8218c268e20", "ee12f906-d277-404b-b6da-e5fa1a576df5", "0"],
            ["powercfg", "/change", "disk-timeout-ac", "0"],
            ["powercfg", "/change", "disk-timeout-dc", "0"],
            ["powercfg", "/setactive", "SCHEME_CURRENT"],
        ]:
            run_cmd(c)
        self.log("[OK] USB, PCIe and Disk sleep disabled.")
        self.refresh_telemetry(silent=True)

    def enable_hw_sleep(self):
        for c in [
            ["powercfg", "/setacvalueindex", "SCHEME_CURRENT", "2a737441-1930-4402-8d77-b2bebba308a3", "48e6b7a6-50f5-4782-a5d4-53bb8f07e226", "1"],
            ["powercfg", "/setdcvalueindex", "SCHEME_CURRENT", "2a737441-1930-4402-8d77-b2bebba308a3", "48e6b7a6-50f5-4782-a5d4-53bb8f07e226", "1"],
            ["powercfg", "/setacvalueindex", "SCHEME_CURRENT", "501a4d13-42af-4429-9fd1-a8218c268e20", "ee12f906-d277-404b-b6da-e5fa1a576df5", "1"],
            ["powercfg", "/setdcvalueindex", "SCHEME_CURRENT", "501a4d13-42af-4429-9fd1-a8218c268e20", "ee12f906-d277-404b-b6da-e5fa1a576df5", "1"],
            ["powercfg", "/setactive", "SCHEME_CURRENT"],
        ]:
            run_cmd(c)
        self.log("[OK] USB & PCIe power saving restored to default.")
        self.refresh_telemetry(silent=True)

    def disable_net_sleep(self):
        for c in [
            ["powercfg", "/setacvalueindex", "SCHEME_CURRENT", "19cbb8fa-5279-450e-9fac-8a3d5fedd0c1", "12bbebe6-58d6-4636-95bb-3217ef867c1a", "0"],
            ["powercfg", "/setdcvalueindex", "SCHEME_CURRENT", "19cbb8fa-5279-450e-9fac-8a3d5fedd0c1", "12bbebe6-58d6-4636-95bb-3217ef867c1a", "0"],
            ["powercfg", "/setactive", "SCHEME_CURRENT"],
        ]:
            run_cmd(c)
        cnt = set_net_adapters_sleep(True)
        self.log(f"[OK] Network sleep disabled (Wi-Fi max perf + adapters updated: {cnt}).")
        self.refresh_telemetry(silent=True)

    def enable_net_sleep(self):
        for c in [
            ["powercfg", "/setacvalueindex", "SCHEME_CURRENT", "19cbb8fa-5279-450e-9fac-8a3d5fedd0c1", "12bbebe6-58d6-4636-95bb-3217ef867c1a", "1"],
            ["powercfg", "/setdcvalueindex", "SCHEME_CURRENT", "19cbb8fa-5279-450e-9fac-8a3d5fedd0c1", "12bbebe6-58d6-4636-95bb-3217ef867c1a", "1"],
            ["powercfg", "/setactive", "SCHEME_CURRENT"],
        ]:
            run_cmd(c)
        cnt = set_net_adapters_sleep(False)
        self.log(f"[OK] Network power saving restored (adapters: {cnt}).")
        self.refresh_telemetry(silent=True)

    def disable_wake_timers(self):
        for c in [
            ["powercfg", "/setacvalueindex", "SCHEME_CURRENT", "238c9fa8-0aad-41ed-83f4-97be242c8f20", "bd3b718a-0680-4d9d-8ab2-e1d2b4ac806d", "0"],
            ["powercfg", "/setdcvalueindex", "SCHEME_CURRENT", "238c9fa8-0aad-41ed-83f4-97be242c8f20", "bd3b718a-0680-4d9d-8ab2-e1d2b4ac806d", "0"],
            ["powercfg", "/setactive", "SCHEME_CURRENT"],
        ]:
            run_cmd(c)
        self.log("[OK] Wake timers disabled.")
        self.refresh_telemetry(silent=True)

    def who_woke_pc(self):
        _, lastwake = run_cmd(["powercfg", "/lastwake"])
        _, armed = run_cmd(["powercfg", "/devicequery", "wake_armed"])
        self.log("--- LAST WAKE ---\n" + lastwake)
        self.log("--- WAKE-ARMED DEVICES ---\n" + armed)

    def run_energy_report(self):
        self.log("Running Windows powercfg /energy audit (60 sec)...")

        def worker():
            out_path = os.path.join(os.environ.get("TEMP", "."), "energy-report.html")
            run_cmd(["powercfg", "/energy", "/output", out_path], timeout=90)
            if os.path.exists(out_path):
                self.after(0, lambda: self.log(f"[OK] System report ready: {out_path}"))
                os.startfile(out_path)
            else:
                self.after(0, lambda: self.log("[ERR] Failed to generate energy report."))

        threading.Thread(target=worker, daemon=True).start()

    def turn_off_monitors(self):
        self.log("Turning off displays in 1.5s (move mouse to wake)...")

        def worker():
            time.sleep(1.5)
            ctypes.windll.user32.SendMessageW(0xFFFF, 0x0112, 0xF170, 2)

        threading.Thread(target=worker, daemon=True).start()

    def clean_reboot(self):
        msg = "Reboot PC right now?" if self.lang == "en" else "Точно перезагрузить ПК прямо сейчас?"
        if messagebox.askyesno("ControlPowerNator", msg):
            run_cmd(["shutdown", "/r", "/t", "0"])


if __name__ == "__main__":
    if not is_admin():
        elevate()
    app = ControlPowerNatorApp()
    app.mainloop()