import os # lets us create/check folders, like the results folder
import csv  # lets us save the reward data in a CSV file
import matplotlib.pyplot as plt #for graph later on
from environment import LoginDefenseEnv
#import the custom Gymnasium environment for the cyber simulation

#Import the Q-learning agent that learns from rewards.
from agent import QLearningAgent

#similar logic to ql.py's train function in PS_1

def train(show_plot=True, print_results=True): #train the agent
    env = LoginDefenseEnv(max_steps=50) #make login attempt, 50 login attempts
    
    #Get the possible actions from the environment: 4 bc there are 4 actions
    #   0 = allow login
    #   1 = require MFA
    #   2 = lock account
    #   3 = block IP
    actions = list(range(env.action_space.n))
    agent = QLearningAgent(actions=actions)#create the Q-learning agent and give it the action list.
    episodes = 500
    rewards_per_episode = []  #stores the total reward earned in each episode.

    #main training loop.
    for episode in range(episodes):
        state, info = env.reset() #reset env
        total_reward = 0 #total reward for the episode
        done = False #has the episode ended
        while not done: #keep taking actions until episode ends
            action = agent.choose_action(state) #chose an action (exploration vs exploitation)
            next_state, reward, terminated, truncated, info = env.step(action) #step as usual
            done = terminated or truncated #done if terminated or truncated
            agent.update(state,action,reward,next_state) #update Q table w this state

            #move to the next state.
            state = next_state
            total_reward += reward #add current step to total reward
        rewards_per_episode.append(total_reward) #store episode's total reward.
        if print_results and (episode + 1) % 50 == 0: #every 50 episodes, print progress.
            print(
                f"Episode {episode + 1}: "
                f"Total Reward = {total_reward}, "
            )

    #---------after training: -----
    # If show_plot is True, make a graph of the rewards earned in each episode.
    # The graph will also be saved into the results folder.
    if show_plot:
        plot_rewards(rewards_per_episode)

    # Save the reward from each episode into a CSV file.
    # This lets us look at the training data later without rerunning the program.
    save_rewards_csv(rewards_per_episode)

    # If print_results is True, print the best action the agent learned for each state.
    if print_results:
        print_policy(agent)
   
    env.close()
    return agent, rewards_per_episode


#makes and saves the graph of total reward per episode.
def plot_rewards(rewards):
    # Create the results folder if it does not already exist.
    # exist_ok=True prevents an error if the folder is already there.
    os.makedirs("results", exist_ok=True)

    # Start a new graph figure so old graphs do not overlap with this one.
    plt.figure()

    # Plot the total reward from each episode.
    # The x-axis is the episode number, and the y-axis is the total reward.
    plt.plot(rewards)

    # Label the graph so it is easy to understand.
    plt.xlabel("Episode")  # x-axis label
    plt.ylabel("Total Reward")  # y-axis label
    plt.title("Q-Learning Agent Performance Over Time")  # graph title

    # Save the graph as an image file inside the results folder.
    # This creates results/training_rewards.png.
    plt.savefig("results/training_rewards.png")

    # Display the graph on the screen when the program runs.
    plt.show()

    # Close the graph after showing/saving it.
    # This helps avoid issues if more graphs are made later.
    plt.close()

def save_rewards_csv(rewards):
    # Saves the actul reward numbers
    # Create the results folder if it does not already exist.
    os.makedirs("results", exist_ok=True)

    # Open a CSV file where the training rewards will be saved.
    # "w" means write mode, so it creates or replaces the file.
    # newline="" prevents extra blank lines in the CSV.
    with open("results/training_rewards.csv", "w", newline="") as file:
        writer = csv.writer(file)

        # Write the header row for the CSV file.
        writer.writerow(["episode", "total_reward"])

        # Write one row for each episode.
        # start=1 makes the first episode show as episode 1 instead of episode 0.
        for episode, reward in enumerate(rewards, start=1):
            writer.writerow([episode, reward])

#prints the learned policy the agent should chose after training.
def print_policy(agent):
    actionNames = {
        0: "allow login",
        1: "use mfa",
        2: "lock account",
        3: "Block IP"
    }

    #Print the heading.
    print("\nLearned Policy:")

    #go through each state the agent has seen in the Q-table.
    for state, q_values in sorted(agent.q_table.items()):
        best_action = q_values.index(max(q_values))  #action w the highest Q-value for this state.
        print(f"state {state}: {actionNames[best_action]}")
        
if __name__ == "__main__":
    train()
