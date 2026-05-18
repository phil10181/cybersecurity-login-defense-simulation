import os  # lets us create/check the results folder
import matplotlib.pyplot as plt #we want to make a bar chart comparing the strategies.

from environment import LoginDefenseEnv #import custom Gymnasium login-defense environment.
#train a Q-learning agent and then evaluate it here.
from train import train

"""Evaluates the trained agent or compares it to a rule-based policy.

1)Start environment
2)Let trained agent choose actions
3)Track total reward
4)See how well it performs"""

#created a dictionary for translating action numbers into readable labels.
ACTION_NAMES = {
    0: "Allow Login",
    1: "Require MFA",
    2: "Lock Account",
    3: "Block IP"
}

#some baseline policies

def always_allow_policy(state): #allways allow (0)
    return 0
def always_block_policy(state): #always block (aciton 3)
    return 3


#baseline policy 3: rule-based defense
def rule_based_policy(state):
    """Simple cybersecurity baseline. Its just a fixed rule that we made up.

    State format:
        state[0] = failed_attempts
        state[1] = ip_reputation
        state[2] = login_frequency

    Values:
        failed_attempts: 0=low, 1=medium, 2=high
        ip_reputation: 0=good, 1=suspicious, 2=bad
        login_frequency: 0=normal, 1=fast
    """

    # Split the state into three readable variables.
    failed_attempts, ip_reputation, login_frequency = state

    #conditions for blocking IP, if there are high failed attempts or bad reputation
    if failed_attempts == 2 or ip_reputation == 2:
        return 3  #block IP

    #if login frequency is fast OR IP reputation is suspicious,
    if login_frequency == 1 or ip_reputation == 1:
        return 1  #require MFA
    return 0  # Allow Login

def q_learning_policy(agent, state):
    #ask the trained Q-learning agent for the best action according to its learned Q-table.
    return agent.get_best_action(state)


#generic evaluation function
#runs a given policy inside the environment and measures how well it performs.
def evaluate_policy(policy_function, episodes=100, max_steps=50):
    #create a new environment for evaluation.
    env = LoginDefenseEnv(max_steps=max_steps)
    total_rewards = [] #total reward from each episode
    action_counts = {     #dict counts how many times each action is chosen.
        0: 0,
        1: 0,
        2: 0,
        3: 0
    }
    for _ in range(episodes):
        state, info = env.reset() #set
        done = False   #done keeps track of whether the episode is over.
        episode_reward = 0 #store total reward for the episode
        while not done: 
            action=policy_function(state) #Use the policy to choose an action from the current state.
            action_counts[action] += 1 #add 1 to action count
            next_state, reward, terminated, truncated, info = env.step(action) #step
            done = terminated or truncated #break loop if needed
            episode_reward += reward #add the reward from this step to the episode's total reward.
            state = next_state #move to the next state.
        total_rewards.append(episode_reward) #save episode reward after episodes over
    env.close()

    average_reward = sum(total_rewards) / len(total_rewards)

    #return both the average reward and the action counts.
    return average_reward, action_counts

def plot_comparison(results): #creating a bar chart
    # Create the results folder if it does not already exist.
    # This is where the evaluation graph will be saved.
    os.makedirs("results", exist_ok=True)

    # Get the names of the strategies, like Always Allow, Always Block,
    # Rule-Based, and Q-Learning.
    strategy_names = list(results.keys())

    # Get the average reward for each strategy.
    # These values become the heights of the bars in the chart.
    average_rewards = [
        results[name]["average_reward"] for name in strategy_names
    ]

    # Start a new graph so this chart does not overlap with any previous graph.
    plt.figure()

    # Make a bar chart comparing the average rewards.
    plt.bar(strategy_names, average_rewards)

    # Add labels and a title so the graph is easy to understand.
    plt.xlabel("Strategy")
    plt.ylabel("Average Reward")
    plt.title("Average Reward by Defense Strategy")

    # Rotate the x-axis labels so the strategy names are easier to read.
    plt.xticks(rotation=20)

    # Adjust the spacing so labels do not get cut off.
    plt.tight_layout()

    # Save the graph as a PNG file inside the results folder.
    plt.savefig("results/evaluation_comparison.png")

    # Show the graph on the screen when the program runs.
    plt.show()

    # Close the graph after showing/saving it.
    # This helps avoid issues if more graphs are made later.
    plt.close()


#print action counts
def print_action_counts(results):
    #Prints how many times each strategy chose each action.

    print("Action Counts by Strategy:")
    #loop through each strategy's results.
    for strategy, data in results.items():
        print(f"\n{strategy}:")

        # Print how many times each action was chosen.
        for action, count in data["action_counts"].items():
            print(f" {ACTION_NAMES[action]}: {count}")


def main():
    """
    main eval process.
    Steps:
    1)Train the Q-learning agent.
    2)Evaluate always allow.
    3)evaluate always block.
    4)evaluate rule-based policy.
    5) evaluate Q-learning policy.
    6) Print and plot the results.
    """
    #Train the Q-learning agent.
    #Focused on evaluation, not showing the training process,  no plots.
    print("Training Q-learning agent...")
    agent, _ =train(show_plot=False, print_results=False)
    results = {} #results for each strategy


    avg_reward, action_counts = evaluate_policy(always_allow_policy) #evaluate always allow
    results["Always Allow"] = {
        "average_reward": avg_reward,
        "action_counts": action_counts
    }

    # Evaluate Always Block
    avg_reward, action_counts = evaluate_policy(always_block_policy)
    results["Always Block"] = {
        "average_reward": avg_reward,
        "action_counts": action_counts
    }

    #evaluate reule based policy
    avg_reward, action_counts = evaluate_policy(rule_based_policy)
    results["Rule-Based"] = {
        "average_reward": avg_reward,
        "action_counts": action_counts
    }

    #evaluate Q-Learning Agent
    #Q-learning policy needs access to the trained agent.
    avg_reward, action_counts = evaluate_policy(
        lambda state: q_learning_policy(agent, state) #lets us pass the state into q_learning_policy while also giving it the trained agent.
    )

    results["Q-Learning"] = {
        "average_reward": avg_reward,
        "action_counts": action_counts
    }

    print("Evaluation Results:")
    print("\n")

    for strategy, data in results.items():
        print(f"{strategy}: average reward = {data['average_reward']:.2f}") #average reward for each strat

    print_action_counts(results)     #how often each strategy chose each action.

    plot_comparison(results) # comparison bar chart

if __name__ == "__main__":
    main()
