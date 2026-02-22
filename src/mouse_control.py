import pyautogui
import numpy as np
import time

class MouseControl:
    def __init__(self):
        self.screen_w, self.screen_h = pyautogui.size()
        pyautogui.FAILSAFE = False

        self.prev_x = 0
        self.prev_y = 0

        self.last_click_time = 0
        self.click_cooldown = 0.4

    # ----------------------------
    # AI Adaptive Cursor Movement
    # ----------------------------
    def move_cursor(self, x, y, frame_w, frame_h):

        # Map camera → screen
        screen_x = np.interp(x, [0, frame_w], [0, self.screen_w])
        screen_y = np.interp(y, [0, frame_h], [0, self.screen_h])

        # Calculate movement speed
        dx = screen_x - self.prev_x
        dy = screen_y - self.prev_y
        distance = abs(dx) + abs(dy)

        # AI adaptive smoothing
        if distance < 5:
            smooth = 0.15   # small movement = strong smoothing
        elif distance < 30:
            smooth = 0.35   # medium movement
        else:
            smooth = 0.75   # fast movement = almost no smoothing

        new_x = self.prev_x + dx * smooth
        new_y = self.prev_y + dy * smooth

        pyautogui.moveTo(new_x, new_y, duration=0)

        self.prev_x = new_x
        self.prev_y = new_y

    # ----------------------------
    # Left Click
    # ----------------------------
    def left_click(self):
        now = time.time()
        if now - self.last_click_time > self.click_cooldown:
            pyautogui.click()
            self.last_click_time = now

    # ----------------------------
    # Right Click
    # ----------------------------
    def right_click(self):
        now = time.time()
        if now - self.last_click_time > self.click_cooldown:
            pyautogui.rightClick()
            self.last_click_time = now

    # ----------------------------
    # Scroll
    # ----------------------------
    def scroll(self, amount):
        pyautogui.scroll(amount)
