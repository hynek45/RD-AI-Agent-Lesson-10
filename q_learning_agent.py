import numpy as np
from gridworld import GridWorld
import matplotlib.pyplot as plt

env = GridWorld(size=5)
num_actions = 4
state_space_size = env.size

# Q-tabulka
Q = np.zeros((state_space_size, state_space_size, num_actions))

# Parametry
episodes = 500
alpha = 0.1
gamma = 0.99
epsilon = 0.2

rewards_all = []

for ep in range(episodes):
    state = env.reset()
    done = False
    total_reward = 0

    while not done:
        if np.random.rand() < epsilon:
            action = np.random.choice(num_actions)  # náhodná akce
        else:
            action = np.argmax(Q[state[0], state[1]])  # nejlepší akce

        next_state, reward, done = env.step(action)

        # Q-learning aktualizace
        Q[state[0], state[1], action] += alpha * (reward + gamma * np.max(Q[next_state[0], next_state[1]]) - Q[state[0], state[1], action])
        state = next_state
        total_reward += reward

    rewards_all.append(total_reward)

# Graf
plt.plot(rewards_all)
plt.xlabel('Epizoda')
plt.ylabel('Celková odměna')
plt.title('Trénování Q-learning agenta')
plt.savefig('training_rewards.png')
plt.close()
print("Trénování hotovo, graf byl uložen do training_rewards.png.")
