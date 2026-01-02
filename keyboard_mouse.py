from ctypes import windll
import win32api
import win32con
from time import sleep


def move_click(center,left_click=True):
    windll.user32.SetCursorPos(int(center[0]),int(center[1]))  # 点击当前坐标
    if left_click:
        print('left click')
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
        sleep(0.1)
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)
    else:
        win32api.mouse_event(win32con.MOUSEEVENTF_RIGHTDOWN, 0, 0, 0, 0)
        sleep(0.1)
        win32api.mouse_event(win32con.MOUSEEVENTF_RIGHTUP, 0, 0, 0, 0)
    sleep(0.5)

def press_key(num):
    MapVirtualKey = windll.user32.MapVirtualKeyA
    sleep(0.4)
    win32api.keybd_event(num, MapVirtualKey(num, 0), 0, 0)
    sleep(0.2)
    win32api.keybd_event(num, MapVirtualKey(num, 0), win32con.KEYEVENTF_KEYUP, 0)

# p 0x50
# page_up 0x21

# press_key(0x50)


