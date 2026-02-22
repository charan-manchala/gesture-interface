class StateManager:
    def __init__(self):
        self.state = "normal"

    def update(self, gesture):
        if gesture == "open_palm":
            self.state = "control" if self.state == "normal" else "normal"
        return self.state
