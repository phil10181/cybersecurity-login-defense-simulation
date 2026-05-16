# cybersecurity-login-defense-simulation

This project simulates a login defense environment where an agent learns how to respond to different, randomized login attempts. The goal is to model basic cybersecurity decision-making using reinforcement learning.

## Project Files

-environment.py: Defines the login defense environment. (based off mygame.py, has additional functions for generating fake logins and calculating reward) 

-agent.py: Defines the Q-learning agent. (init, choose action, update, get best action)

-train.py: Trains the agent. (make, set, step algorithm [similar to PS_1])

-evaluate.py: Evaluates the trained agent or compares it to a rule-based policy. (Start environment, let trained agent choose actions, track total reward, see how well it performs)

-results/: Stores output graphs and results of training.

-docs/: Stores project notes and explanations.

## Steps to Run
pip install -r requirements.txt (to install requirements)
 
python train.py

python evaluate.py
