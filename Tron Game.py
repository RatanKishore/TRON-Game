from turtle import *
from time import *
from freegames import square, vector

#Player attributes
class Player:
    def __init__(self, name, color, x, y, move):
        self.name = name
        self.head = vector(x, y)
        self.move = move
        self.body = []
        self.color = color

class TronGame:
    def __init__(self):
        self.colors = ['blue', 'yellow', 'red', 'white']
        self.player1 = Player(textinput('Player 1', 'Name of player blue:'), self.colors[0], -200, 0, vector(4, 0))
        self.player2 = Player(textinput('Player 2', 'Name of player yellow:'), self.colors[1], 200, 0, vector(-4, 0))

        title('Tron Game')
        bgpic('bg2.gif')
        # Screen Dimensions
        setup(900, 506, 170, -150)
        # Hides Cursor
        hideturtle()
        # Turns off animation updates to speed up drawing
        tracer(False)
        # Function to respond to our keyboard or mouse clicks
        listen()
        onkey(lambda: self.player1.move.rotate(90), 'a')
        onkey(lambda: self.player1.move.rotate(-90), 'd')
        onkey(lambda: self.player2.move.rotate(90), 'Left')
        onkey(lambda: self.player2.move.rotate(-90), 'Right')
        self.draw()
        # Keeps the window open until the user closes it manually
        done()

    # Function to check if the player is within the screen boundaries
    def inside(self, head):
        return -450 < head.x < 450 and -250 < head.y < 250

    # Function to be executed after either of the player lose
    def final_print(self, win, c):
        up()
        setpos(-100,80)
        down()
        color(c)
        write(f'{win} Wins!',font=('Arial',34,'bold'))
        up()
        setpos(-150,140)
        down()
        color(self.colors[2])
        write('GAME OVER',font=('Algerian',47,'bold'))
        up()
        setpos(-100,-80)
        down()
        color(self.colors[3])
        write("Press 'r' to Restart",font=('Arial',22,'bold'))
        up()
        setpos(-100,-120)
        down()
        color(self.colors[3])
        write("Press 'esc' to Quit",font=('Arial',22,'bold'))
        onkey(lambda: {reset(),TronGame()},'r')
        onkey(lambda: bye(),'Escape')

    '''Function for updating the game and drawing it.
    It the checks for collisions or out-of-bounds conditions, 
    updates the body sets and draws the squares on the screen'''
    def draw(self):
        
        self.player1.head.move(self.player1.move)
        player1_head = self.player1.head.copy()

        self.player2.head.move(self.player2.move)
        player2_head = self.player2.head.copy()

        # Check for Player 1 Winning Conditions
        if not self.inside(player2_head) or player2_head in self.player1.body or player2_head in self.player2.body:
            self.final_print(self.player1.name, self.colors[0])
            return

        # Check for Player 2 Winning Conditions
        if not self.inside(player1_head) or player1_head in self.player2.body or player1_head in self.player1.body:
            self.final_print(self.player2.name, self.colors[1])
            return

        # Updates both players head positions
        self.player1.body.append(player1_head)
        self.player2.body.append(player2_head)

        '''Draws the squares representing Player 1 and Player 2 on the screen.
        The parameters are the x and y coordinates of the player's position, 
        the size of the square (3 in this case), and the color'''
        square(self.player1.head.x, self.player1.head.y, 3, self.player1.color)
        square(self.player2.head.x, self.player2.head.y, 3, self.player2.color)
        update()

        '''schedules the draw function to be called again after a delay of 20 milliseconds.
        This creates a continuous loop, updating the game state and redrawing the screen'''
        ontimer(self.draw, 20)

TronGame()