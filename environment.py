"""
Gym environment for a simulated cybersecurity login-defense task.
The QL agent observes login-attempt features and chooses a security response.
"""
import random #we will want to randomly generate normal login attempts and attack attempts.
import gymnasium as gym
import numpy as np #return state as numpy array

#created a custom environemnt that inherits from gym.Env, just like Levy's starter environment.
class LoginDefenseEnv(gym.Env):
    """
    Custom Gymnasium environment for adaptive login defense.
    state:
        [failed_attempts, ip_reputation, login_frequency]
        failed_attempts options:
            0 = low
            1 = medium
            2 = high
        ip_reputation optioons:
            0 = good
            1 = suspicious
            2 = bad
        login_frequency options:
            0 = normal
            1 = fast
    actions:
        0 = allow login
        1 = require MFA
        2 = lock account
        3 = block IP
    """
    def __init__(self, max_steps=50):     #max_steps controls how long each episode lasts.
        super().__init__()   #calls parent gym environment setup.
        self.max_steps = max_steps    #maximum # of steps/login attempts per episode.
        self.current_step = 0 #tracks steps in current episode. start at zero.
        self.is_attack = False

        #state space:
        #MultiDiscrete([3, 3, 2]) tells us we have:
        #  failed_attempts has 3 possible values: 0, 1, 2 for low medium high
        #  ip_reputation has 3 possible values: 0, 1, 2 for good, suspicous, bad
        #  login_frequency has 2 possible values: 0, 1 for normal, fast
        self.observation_space = gym.spaces.MultiDiscrete([3, 3, 2])

        #action space: Discrete(4) means the agent can choose one of 4 actions above
        self.action_space = gym.spaces.Discrete(4)

        #Stores current state. starts as None until reset() creates the first login attempt.
        self.state = None

    #reset will start a new episode, should return observation, info
    def reset(self, seed=None, options=None):
        super().reset(seed=seed) #from text.py's observation, _ = env.reset(seed=123)
                #seed makes randomness repeatable. 
        self.current_step = 0         #reset the step counter back to 0 at the start of a new episode.

        #Creates the first login attempt of the new episode.stores the login features and whether that login attempt is an attack.
        self.state, self.is_attack = self.generate_login_attempt()
        return np.array(self.state, dtype=np.int64), {}  #return the state as a NumPy array

    #step() applies the agent's action to the current environment state. 
    # Should return: observation, reward, terminated, truncated (ie the next transition)
    def step(self, action):
        #calculate reward for the action the agent chose.
        #reward depends on: which action was chosen, if the current login attempt was an attack
        reward = self._calculate_reward(action, self.is_attack)
        self.current_step += 1  #incrfease step counter by 1.

        #using terminated from PS_1. It usually means the task reached a natural ending.
        #we don't have that so we keep this False.
        terminated = False

        #truncated means the episode ended because we hit the time/step limit.
        #Once current_step reaches max_steps, the episode ends.
        truncated = self.current_step >= self.max_steps
        self.state, self.is_attack = self.generate_login_attempt()   #generate the next login attempt for the next step.
       
        #return the next state, reward, and episode-ending information.
        return (
            np.array(self.state, dtype=np.int64),
            reward,
            terminated,
            truncated,
            {}
        )
    #Helper function that lets us print the current state for inspection
    def render(self):
        print(f"State: {self.state}, Attack: {self.is_attack}")  #prints the current state and whether its an attack.

    #Creates a fake login attempt randomly chosing if its an attack
    def generate_login_attempt(self):
        is_attack = random.random() < 0.35         #0.35 of login attempts are attacks.
        #if the login attempt is an attack, generate more suspicious features.
        if is_attack:
            # weights=[0.1, 0.3, 0.6] means: 0.1 low 0.3 medium 0.6 high login attempts
            failed_attempts = random.choices(  #attackers are more likely to have high failed attempts.
                [0, 1, 2],
                weights=[0.1, 0.3, 0.6]
            )[0]
            ip_reputation = random.choices(  #attackers are more likely to have bad IP reputation.
                [0, 1, 2],
                weights=[0.1, 0.3, 0.6]
            )[0]
            login_frequency = random.choices( #attackers are more likely to have fast login frequency.
                [0, 1],
                weights=[0.2, 0.8]
            )[0]

        #if the login attempt is normal, generate less suspicious features.
        else:
            failed_attempts = random.choices( #Normal:more likely to have low failed attempts.
                [0, 1, 2],
                weights=[0.75, 0.25, 0.05]
            )[0] 
            ip_reputation = random.choices(  #normal: more likely to have good IP reputation.
                [0, 1, 2],
                weights=[0.75, 0.25, 0.05]
            )[0]

            login_frequency = random.choices(  #normal: more likely to have normal login frequency.
                [0, 1],
                weights=[0.85, 0.15]
            )[0]
        state = (failed_attempts, ip_reputation, login_frequency) #Store the three login features together as the state.
        return state, is_attack 

    def _calculate_reward(self, action, is_attack): #helper method that gives the agent a reward based on its action.
        if action == 0: #allow login
            if is_attack:
                return -10
            return 5
        if action == 1: #requiring MFA
            if is_attack:
                return 6
            return 2 #Mildly good outcome: MFA is safe but slightly inconvenient
        if action == 2: #lock account
            if is_attack:
                return 8
            return -5 #locking account if ther's not attack is bad

        if action == 3:         #Block IP
            if is_attack:
                return 10             #good security outcome: blocking an attacker.
            return -8             #Bad outcome: blocking a normal user is disruptive.

        raise ValueError("Invalid action.") # if action !=0,1,2,3