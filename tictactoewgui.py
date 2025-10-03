# Library to create a game in python
# Library to load the saved state value function
import pickle

# Library to create environment
import gym
import gym_tictactoe
import pygame

gym_tictactoe.__doc__

# Gym TicTacToe environment
# Code for Temporal Difference Learning Agent
from Agent import Agent

# initialize imported pygame modules
pygame.init()

# create screen to display graphics
width = 300
height = 300
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("RL TicTacToe")

# load and set icon for game when running
icon = pygame.image.load("icon.png").convert()
pygame.display.set_icon(icon)

# create tictactoe environment
env = gym.make("TicTacToe-v0")

# load the txt file containing the state value function (python dictionary) for our trained x agent
data = open("agent_x.txt", "rb")
output = pickle.load(data)

# create an X agent and then set its state value function to our trained state value function
agent_x = Agent(env, "X")
agent_x.V = output

# setting font
myfont = pygame.font.SysFont("Comic Sans MS", 30)

# close opened file
data.close()


# function to draw and x on the screen when an action is selected
def x_mark(action):
    if action == 0:
        pygame.draw.line(screen, (0, 0, 0), (0, 0), (100, 100), 5)
        pygame.draw.line(screen, (0, 0, 0), (100, 0), (0, 100), 5)
    elif action == 1:
        pygame.draw.line(screen, (0, 0, 0), (100, 0), (200, 100), 5)
        pygame.draw.line(screen, (0, 0, 0), (200, 0), (100, 100), 5)
    elif action == 2:
        pygame.draw.line(screen, (0, 0, 0), (200, 0), (300, 100), 5)
        pygame.draw.line(screen, (0, 0, 0), (300, 0), (200, 100), 5)
    elif action == 3:
        pygame.draw.line(screen, (0, 0, 0), (0, 100), (100, 200), 5)
        pygame.draw.line(screen, (0, 0, 0), (100, 100), (0, 200), 5)
    elif action == 4:
        pygame.draw.line(screen, (0, 0, 0), (100, 100), (200, 200), 5)
        pygame.draw.line(screen, (0, 0, 0), (200, 100), (100, 200), 5)
    elif action == 5:
        pygame.draw.line(screen, (0, 0, 0), (200, 100), (300, 200), 5)
        pygame.draw.line(screen, (0, 0, 0), (300, 100), (200, 200), 5)
    elif action == 6:
        pygame.draw.line(screen, (0, 0, 0), (0, 200), (100, 300), 5)
        pygame.draw.line(screen, (0, 0, 0), (100, 200), (0, 300), 5)
    elif action == 7:
        pygame.draw.line(screen, (0, 0, 0), (100, 200), (200, 300), 5)
        pygame.draw.line(screen, (0, 0, 0), (200, 200), (100, 300), 5)
    elif action == 8:
        pygame.draw.line(screen, (0, 0, 0), (200, 200), (300, 300), 5)
        pygame.draw.line(screen, (0, 0, 0), (300, 200), (200, 300), 5)
    # update the screen with drawn X
    pygame.display.flip()


# variable that controls if the game is still running (will become False when user clicks X to close window)
running = True
# while the game is still running
while running:

    # box for each space on the board so we can detect when a space is clicked
    box_path = "box.png"

    zero = pygame.image.load(box_path).convert()
    zero = pygame.transform.scale(zero, (100, 100))

    one = pygame.image.load(box_path).convert()
    one = pygame.transform.scale(one, (100, 100))

    two = pygame.image.load(box_path).convert()
    two = pygame.transform.scale(two, (100, 100))

    three = pygame.image.load(box_path).convert()
    three = pygame.transform.scale(three, (100, 100))

    four = pygame.image.load(box_path).convert()
    four = pygame.transform.scale(four, (100, 100))

    five = pygame.image.load(box_path).convert()
    five = pygame.transform.scale(five, (100, 100))

    six = pygame.image.load(box_path).convert()
    six = pygame.transform.scale(six, (100, 100))

    seven = pygame.image.load(box_path).convert()
    seven = pygame.transform.scale(seven, (100, 100))

    eight = pygame.image.load(box_path).convert()
    eight = pygame.transform.scale(eight, (100, 100))

    zero = screen.blit(zero, (0, 0))
    one = screen.blit(one, (100, 0))
    two = screen.blit(two, (200, 0))
    three = screen.blit(three, (0, 100))
    four = screen.blit(four, (100, 100))
    five = screen.blit(five, (200, 100))
    six = screen.blit(six, (0, 200))
    seven = screen.blit(seven, (100, 200))
    eight = screen.blit(eight, (200, 200))

    # update the screen with boxes
    pygame.display.flip()

    # below is where we start to reuse code from text_x

    # variable to control when game is done
    done = False
    env.reset()

    # while the game is not done and the user has not closed the game window
    while not done and running:

        # add states for agent
        agent_x.add_states()

        # always get the best action
        x_action = agent_x.select_action(epsilon=0)

        # performs an action
        new_state, reward, done, _ = env.step(x_action)

        # draw X on the board based on the action X took
        x_mark(x_action)

        # while the game is not done
        if not done:

            # variable to keep track of whether or not O has gone
            o_gone = False
            # want to keep looping waiting for user to select O action and has not closed game window
            while not o_gone and running:
                # when a even like a click is detected this loop is executed
                for event in pygame.event.get():
                    # if the user presses the X to close the game window runnning is set to false and game is over
                    if event.type == pygame.QUIT:
                        running = False
                    # if a click is detected
                    if event.type == pygame.MOUSEBUTTONDOWN:

                        # set the x, y postions of the mouse click
                        x, y = event.pos

                        # checks if the click location and if any of the boxes collide
                        if zero.collidepoint(x, y):
                            # makes sure that the box is empty and not taken by an X or an O
                            if env.state[0][0] == "-":
                                # performs a step in the location the user selected
                                new_state, reward, done, _ = env.step(0)
                                # draws a circle on the box the user selected
                                pygame.draw.circle(screen, (0, 0, 0), (50, 50), 30)
                                # updates the screen with the circle
                                pygame.display.update()
                                # flags that O has gone
                                o_gone = True
                        elif one.collidepoint(x, y):
                            if env.state[0][1] == "-":
                                new_state, reward, done, _ = env.step(1)
                                pygame.draw.circle(screen, (0, 0, 0), (150, 50), 30)
                                pygame.display.update()
                                o_gone = True
                        elif two.collidepoint(x, y):
                            if env.state[0][2] == "-":
                                new_state, reward, done, _ = env.step(2)
                                pygame.draw.circle(screen, (0, 0, 0), (250, 50), 30)
                                pygame.display.update()
                                o_gone = True
                        elif three.collidepoint(x, y):
                            if env.state[1][0] == "-":
                                new_state, reward, done, _ = env.step(3)
                                pygame.draw.circle(screen, (0, 0, 0), (50, 150), 30)
                                pygame.display.update()
                                o_gone = True
                        elif four.collidepoint(x, y):
                            if env.state[1][1] == "-":
                                new_state, reward, done, _ = env.step(4)
                                pygame.draw.circle(screen, (0, 0, 0), (150, 150), 30)
                                pygame.display.update()
                                o_gone = True
                        elif five.collidepoint(x, y):
                            if env.state[1][2] == "-":
                                new_state, reward, done, _ = env.step(5)
                                pygame.draw.circle(screen, (0, 0, 0), (250, 150), 30)
                                pygame.display.update()
                                o_gone = True
                        elif six.collidepoint(x, y):
                            if env.state[2][0] == "-":
                                new_state, reward, done, _ = env.step(6)
                                pygame.draw.circle(screen, (0, 0, 0), (50, 250), 30)
                                pygame.display.update()
                                o_gone = True
                        elif seven.collidepoint(x, y):
                            if env.state[2][1] == "-":
                                new_state, reward, done, _ = env.step(7)
                                pygame.draw.circle(screen, (0, 0, 0), (150, 250), 30)
                                pygame.display.update()
                                o_gone = True
                        elif eight.collidepoint(x, y):
                            if env.state[2][2] == "-":
                                new_state, reward, done, _ = env.step(8)
                                pygame.draw.circle(screen, (0, 0, 0), (250, 250), 30)
                                pygame.display.update()
                                o_gone = True

    # when the game is done and still running print result of game
    if running:
        # if X wins you lose
        if reward["X"] > 0:
            textsurface = myfont.render("You Lose", False, (255, 255, 255))
        # if X loses you win
        elif reward["O"] > 0:
            textsurface = myfont.render("You Win", False, (255, 255, 255))
        # if reward is (0, 0) its a tie
        else:
            textsurface = myfont.render("Tie", False, (255, 255, 255))
        # add text to screen
        screen.blit(textsurface, (100, 100))
        # update screen with text
        pygame.display.flip()

        # wait 3 seconds untill game restarts
        pygame.time.wait(3000)

# when running is over, quit pygame
pygame.quit()
