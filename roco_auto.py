"""
洛克王国 - 自动清污染脚本
鼠标中键 = 开始/暂停    终端输入1 = 退出
"""
import os
import sys
import json
import time
import random
import threading
from pynput import mouse
from pynput.keyboard import Key, Controller

kb = Controller()
running = False
stop_thread = False
min_interval = 0.3
max_interval = 0.6

# ── 读取/设置自动按键 ──────────────────────
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(SCRIPT_DIR, "config.json")

SPECIAL_KEYS = {
    "space": Key.space, "enter": Key.enter, "tab": Key.tab,
    "esc": Key.esc, "backspace": Key.backspace,
    "shift": Key.shift, "ctrl": Key.ctrl, "alt": Key.alt,
    "up": Key.up, "down": Key.down, "left": Key.left, "right": Key.right,
    "f1": Key.f1, "f2": Key.f2, "f3": Key.f3, "f4": Key.f4,
    "f5": Key.f5, "f6": Key.f6, "f7": Key.f7, "f8": Key.f8,
    "f9": Key.f9, "f10": Key.f10, "f11": Key.f11, "f12": Key.f12,
    "delete": Key.delete, "insert": Key.insert, "home": Key.home, "end": Key.end,
    "page_up": Key.page_up, "page_down": Key.page_down,
    "caps_lock": Key.caps_lock, "num_lock": Key.num_lock,
    "print_screen": Key.print_screen, "scroll_lock": Key.scroll_lock,
}


def load_press_key():
    """加载自动按键设置"""
    if os.path.exists(CONFIG_PATH):
        try:
            with open(CONFIG_PATH, "r", encoding="utf-8") as f:
                cfg = json.load(f)
            k = cfg.get("press_key", "x")
            if k.lower() in SPECIAL_KEYS:
                return SPECIAL_KEYS[k.lower()]
            return k
        except Exception:
            pass

    # 首次使用
    print("\n" + "=" * 50)
    print("    首次使用 — 设置自动按键")
    print("    普通键: x a z 1 2 3 ...")
    print("    功能键: space enter tab esc f1~f12 ...")
    print("=" * 50)
    print('直接回车默认使用 "x"')
    choice = input('请输入要自动按的键：').strip()
    if not choice:
        choice = "x"
    with open(CONFIG_PATH, "w", encoding="utf-8") as f:
        json.dump({"press_key": choice.lower() if choice.lower() in SPECIAL_KEYS else choice},
                  f, ensure_ascii=False, indent=2)
    if choice.lower() in SPECIAL_KEYS:
        return SPECIAL_KEYS[choice.lower()]
    return choice


press_key = load_press_key()


def key_name(k):
    if isinstance(k, Key):
        return k.name
    return str(k)


def auto_press():
    global running, stop_thread
    while not stop_thread:
        if running:
            kb.press(press_key)
            time.sleep(random.uniform(0.01, 0.04))
            kb.release(press_key)
            delay = random.uniform(min_interval, max_interval)
            time.sleep(delay)
        else:
            time.sleep(0.1)


def print_status():
    print(f'状态：{"运行中" if running else "已暂停"} | '
          f'自动按键="{key_name(press_key)}" | 间隔：{min_interval}~{max_interval}秒')


def toggle():
    global running
    running = not running
    print_status()


def on_click(x, y, button, pressed):
    if button == mouse.Button.middle and pressed:
        toggle()


def check_input():
    global stop_thread
    while not stop_thread:
        try:
            cmd = input()
            if cmd.strip() == '1':
                print('\n程序已退出')
                stop_thread = True
                # 停止鼠标监听器，让主线程能结束
                m_listener.stop()
                break
        except EOFError:
            pass


print('=' * 45)
print('      洛克王国 - 自动清污染脚本')
print(f'      自动按键   = "{key_name(press_key)}"')
print('      鼠标中键   = 开始 / 暂停')
print('      终端输入 1 = 退出')
print('=' * 45)
print('使用说明：')
print('  1. 打开洛克王国，进入战斗')
print('  2. 点击 鼠标中键 开始 / 暂停')
print('  3. 在终端输入 1 并回车退出程序')
print('-' * 45)
if os.path.exists(CONFIG_PATH):
    print(f'已加载配置：自动按键 = "{key_name(press_key)}"')
print_status()

thread1 = threading.Thread(target=auto_press, daemon=True)
thread1.start()

thread2 = threading.Thread(target=check_input, daemon=True)
thread2.start()

m_listener = mouse.Listener(on_click=on_click)
m_listener.start()
m_listener.join()
