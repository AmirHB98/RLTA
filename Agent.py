import random


class Agent:

    def __init__(self, env, player: str, alpha: float = 0.4, gamma: float = 0.9):
        self.alpha = alpha
        self.gamma = gamma
        self.env = env
        self.player = player
        self.V = {}

    def select_action(self, epsilon=0.1):
        # Epsilon-greedy policy

        # List to store quality of new states
        q_values = []

        # loops through the list of available states and rewards
        for item in self.env.available_states(self.player):
            # calculates gamma*V(S') + Reward for each of the states
            q_values.append(self.gamma * self.V[item[0]] + item[1][self.player])

            # find the max value of the action calculations
            max_value = max(q_values)

        # print(f"Available actions : {len(self.env.availablee_actions())}")

        # selects indexes of values in q_values that are the max_value
        max_indexes = [i for i, j in enumerate(q_values) if j == max_value]

        # selects other indexes (non maximums)
        other_indexes = [i for i, j in enumerate(q_values) if j != max_value]

        # generates random number between 0 and 1 if it is below epsilon we take random action otherwise a greedy action
        if random.random() < epsilon and other_indexes:
            # gets a random action from list of available actions
            action = self.env.available_actions()[random.choice(other_indexes)]
        else:
            # select a random action from the actions that all have the max_value
            action = self.env.available_actions()[random.choice(max_indexes)]
        return action

    def add_states(self):
        # adds current state to state value function
        if self.env.hash() not in self.V:
            self.V[self.env.hash()] = 0
        # adds all states X can get to
        for state in self.env.available_states("X"):
            if state[0] not in self.V:
                self.V[state[0]] = 0
        # adds all states O can get to
        for state in self.env.available_states("O"):
            if state[0] not in self.V:
                self.V[state[0]] = 0

    def update_state_values(self, new_state, old_state, reward):
        # V(S) = V(S) + alpha*(R + gamma*(V(S') - V(S)))
        self.V[old_state] = self.V[old_state] + self.alpha * (
            reward + self.gamma * self.V[new_state] - self.V[old_state]
        )
