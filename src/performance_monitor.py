import time
import psutil

class PerformanceMonitor:
    def __init__(self, enabled=True):  # New: Option to disable
        self.enabled = enabled
        self.fps_history = []
        self.cpu_threshold = 90  # Increased to reduce skipping
        self.min_fps = 10  # Minimum FPS before heavy skipping
        self.adjustment_factor = 1.0

    def update_fps(self, frame_time):
        if not self.enabled:
            return 30  # Default if disabled
        self.fps_history.append(1 / frame_time if frame_time > 0 else 0)
        if len(self.fps_history) > 10:
            self.fps_history.pop(0)
        avg_fps = sum(self.fps_history) / len(self.fps_history) if self.fps_history else 30
        return avg_fps

    def should_skip_frame(self):
        if not self.enabled:
            return False
        cpu_usage = psutil.cpu_percent(interval=0.1)
        avg_fps = sum(self.fps_history) / len(self.fps_history) if self.fps_history else 30
        if cpu_usage > self.cpu_threshold or avg_fps < self.min_fps:
            self.adjustment_factor = min(self.adjustment_factor * 1.05, 1.5)  # Slower growth, max 1.5x
            return True
        else:
            self.adjustment_factor = max(self.adjustment_factor * 0.95, 1.0)
            return False

    def get_frame_delay(self):
        if not self.enabled:
            return 0.033  # Fixed 30 FPS
        return 0.033 * self.adjustment_factor