# cybersecurity-login-defense-simulation

This project simulates a login defense environment where an agent learns how to respond to different, randomized login attempts. The goal is to model basic cybersecurity decision-making using reinforcement learning.

## Project Structure

- `environment.py`: Defines the login defense environment. (based off mygame.py, has additional functions for generating fake logins and calculating reward)
- `agent.py`: Defines the Q-learning agent.
- `train.py`: Trains the agent.
- `evaluate.py`: Evaluates the trained agent or compares it to a rule-based policy.
- `results/`: Stores output graphs or training results.
- `docs/`: Stores project notes and explanations.

## How to Run
pip install -r requirements.txt
python train.py
python evaluate.py
