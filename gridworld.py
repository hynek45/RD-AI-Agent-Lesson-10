import numpy as np

class GridWorld:
    def __init__(self, size=5):
        self.size = size
        self.actions = ['up', 'down', 'left', 'right']
        self.reset()

    def reset(self):
        self.agent_pos = [0, 0]  # Start v [0,0]
        self.goal_pos = [self.size-1, self.size-1]  # Cíl v pravém dolním rohu
        return tuple(self.agent_pos)

    def step(self, action):
        x, y = self.agent_pos
        if action == 0 and x > 0:
            x -= 1  # nahoru
        elif action == 1 and x < self.size-1:
            x += 1  # dolů
        elif action == 2 and y > 0:
            y -= 1  # vlevo
        elif action == 3 and y < self.size-1:
            y += 1  # vpravo
        self.agent_pos = [x, y]

        # Odměna
        if self.agent_pos == self.goal_pos:
            return tuple(self.agent_pos), 1.0, True  # cíl dosažen
        else:
            return tuple(self.agent_pos), -0.01, False  # penalizace za krok
