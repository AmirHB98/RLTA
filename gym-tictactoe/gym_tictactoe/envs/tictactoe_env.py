import gym
from gym import spaces


class TicTacToeEnv(gym.Env):
    metadata = {"render_modes": ["human"]}

    def __init__(self):
        super().__init__()
        self.state = [["-", "-", "-"], ["-", "-", "-"], ["-", "-", "-"]]
        self.action_space = spaces.Discrete(9)
        self.observation_space = gym.spaces.Text(9, min_length=9, charset="XO-")
        self.player_turn = self.plays_first()

    def hash(self):
        return "".join([item for sublist in self.state for item in sublist])

    def available_actions(self):
        return [i for i, x in enumerate(self.hash()) if x == "-"]

    def plays_first(self, player: str = "X"):
        return player

    def available_states(self, player):
        states = []
        actions = self.available_actions()
        for action in actions:
            state_list = list(self.hash())
            state_list[action] = player
            state = "".join(state_list)
            _, reward = self.check_done(state)
            states.append((state, reward))
        return states

    def step(self, action):

        x = action // 3
        y = action % 3
        if self.state[x][y] == "-":
            self.state[x][y] = self.player_turn

        done, reward = self.check_done(self.hash())
        self.player_turn = "O" if self.player_turn == "X" else "X"

        return self.hash(), reward, done, {}

    def check_done(self, state):
        winner = ""
        for player in ["X", "O"]:
            if state[0:3] == 3 * player:
                winner = player
            elif state[3:6] == 3 * player:
                winner = player
            elif state[6:9] == 3 * player:
                winner = player
            elif state[0] == player and state[3] == player and state[6] == player:
                winner = player
            elif state[1] == player and state[4] == player and state[7] == player:
                winner = player
            elif state[2] == player and state[5] == player and state[8] == player:
                winner = player
            elif state[0] == player and state[4] == player and state[8] == player:
                winner = player
            elif state[2] == player and state[4] == player and state[6] == player:
                winner = player

        if winner == "X":
            return True, {"X": 10, "O": -10}
        elif winner == "O":
            return True, {"X": -10, "O": 10}
        elif "-" not in self.hash():
            return True, {"X": 0, "O": 0}
        else:
            return False, {"X": 0, "O": 0}

    def reset(self):
        self.state = [["-", "-", "-"], ["-", "-", "-"], ["-", "-", "-"]]
        return self.hash(), {}

    def render(self, mode="human"):
        print("Board")
        for row in self.state:
            print(row)
