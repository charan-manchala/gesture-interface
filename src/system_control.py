import ctypes
import time

class SystemControl:
    def __init__(self):
        self.user32 = ctypes.WinDLL('user32', use_last_error=True)

    def press_key(self, hexKeyCode):
        self.user32.keybd_event(hexKeyCode, 0, 0, 0)
        self.user32.keybd_event(hexKeyCode, 0, 2, 0)

    # Volume Up
    def volume_up(self):
        self.press_key(0xAF)  # VK_VOLUME_UP

    # Volume Down
    def volume_down(self):
        self.press_key(0xAE)  # VK_VOLUME_DOWN
