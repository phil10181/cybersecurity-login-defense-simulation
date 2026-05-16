import random #random is used for agent's exploration.
from collections import defaultdict
#defaultdict lets us create Q-table entries automatically
#when the agent sees a new state for the first time.

#init is based off taxi.py 
#similar logic to ql.py's choose action, and update part

#Q learning agent learns which actions are best for each state.
#environment has a small discrete state space so no need for DQL
class QLearningAgent:
    def __init__(
        self,
        actions,
        learning_rate=0.1,
        discount_factor=0.95,
        epsilon=0.1,
    ):
        #List of possible actions.
        #0 =allow login
        #1= require MFA
        #2=lock account
        #3=block IP
        self.actions = actions
        #usual alpha and gamma equations for ql
        self.learning_rate=learning_rate
        self.discount_factor=discount_factor
        self.epsilon = epsilon
        
        #the Q-table stores the agent's learned values.
        #
        #each state maps to a list of Q-values, one for each action.
        #ex:
        #state=(2, 2, 1)  > q_table[state] = [1.2, 3.5, 6.1, 9.8]
        # Those four numbers represent the estimated value of:  allow, MFA, lock, block
        #defaultdict creates [0.0, 0.0, 0.0, 0.0]  automatically for states the agent has not seen before.
        self.q_table = defaultdict(lambda: [0.0 for _ in range(len(actions))])

    #chooses the agent's action using epsilon-greedy exploration
    def choose_action(self, state):
        #convert the state into a tuple so it can be used as a dictionary key. array([1,2,1]) to (1,2,1)
        state = tuple(state) 
        if random.random() < self.epsilon:  #exploration
            return random.choice(self.actions)
        q_values = self.q_table[state] #exploitation
        max_q = max(q_values) #get highest q value

        #return the index of the highest Q-value. The index equals the action number.
        return q_values.index(max_q)

    #update the Q-table after the agent takes an action. via Q learning update rule
    def update(self, state, action, reward, next_state):
        #Convert both states into tuples so they can be used in the Q-table.
        state = tuple(state)
        next_state = tuple(next_state)
        old_q = self.q_table[state][action]  #Get old Q-value for the state-action pair.
        next_max_q = max(self.q_table[next_state]) #Look at the next state and find the best future Q-value.


        #Q-learning update formula:
        new_q = old_q + self.learning_rate * (
            reward + self.discount_factor * next_max_q - old_q
        )
        self.q_table[state][action] = new_q #Store the updated Q-value back into the Q-table.

    def get_best_action(self, state): #chooses the best learned action after training.
        state = tuple(state) #conver to tuple as usual
        q_values = self.q_table[state] #get all Q-values for this state.
        max_q = max(q_values) #Find the highest Q-value.
        return q_values.index(max_q) #return action w highest q value
