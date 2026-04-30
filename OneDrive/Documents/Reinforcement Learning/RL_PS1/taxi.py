import gymnasium as gym
import random 
#
import numpy as np
env = gym.make("Taxi-v3", render_mode="human").env
q_table = np.zeros([env.observation_space.n, env.action_space.n])
#
env.reset()

# Hyperparameters
Alpha = 0.1
Gamma = 0.6
epsilon = 0.1
NEPOCHS= 1000

for _ in range(NEPOCHS):
    epochs, penalties, reward, = 0, 0, 0
    state, __= env.reset()

    try:
        #run one episode
        while True: 
            action = (env.action_space.sample() 
                if random.uniform(0,1) < epsilon 
                else np.argmax(q_table[state]))
         
            state, reward, terminated, __, __ = env.step(action)
            if terminated:
                break
    except KeyboardInterrupt:
        break