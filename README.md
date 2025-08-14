# GridWorld Reinforcement Learning – Q-learning agent

Jednoduchý projekt pro zadání RL úkolu: GridWorld 5x5 + Q-learning agent.

## Jak spustit

1. **Vytvoření a aktivace prostředí:**
python3 -m venv venv
source venv/bin/activate
pip install numpy matplotlib

2. **Spuštění trénování:**
python q_learning_agent.py

3. Výsledný graf je v souboru `training_rewards.png`.

## Struktura projektu

- `gridworld.py` – třída prostředí (GridWorld)
- `q_learning_agent.py` – trénování Q-learning agenta
- `README.md` – tento návod

## Popis prostředí

- Mřížka 5x5, agent začíná vlevo nahoře, cílem je pravý dolní roh.
- Za pohyb dostává penalizaci -0.01, za dosažení cíle +1.0.
- Učí se metodou Q-learning.

## Poznámky

- Projekt běží na Ubuntu v odděleném prostředí.