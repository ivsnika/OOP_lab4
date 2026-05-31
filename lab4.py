import turtle

class Figure:
    def __init__(self):
        self.x = 0
        self.y = 0
        self.t = turtle.Turtle()
        self.t.hideturtle()
        self.t.speed(0)

    def setPosition(self, x, y):
        self.x = x
        self.y = y

    def draw(self, color):
        pass

    def show(self):
        self.draw("black")

    def hide(self):
        self.draw("white")


class Cross(Figure):
    def draw(self, color):
        self.t.pencolor(color)
        self.t.penup()
        self.t.goto(self.x - 20, self.y - 20)
        self.t.pendown()
        self.t.goto(self.x + 20, self.y + 20)
        self.t.penup()
        self.t.goto(self.x - 20, self.y + 20)
        self.t.pendown()
        self.t.goto(self.x + 20, self.y - 20)


class Zero(Figure):
    def draw(self, color):
        self.t.pencolor(color)
        self.t.penup()
        self.t.goto(self.x, self.y - 25)
        self.t.pendown()
        self.t.circle(25)


class Grid(Figure):
    def draw(self, color):
        self.t.pencolor(color)
        for i in [-50, 50]:
            self.t.penup()
            self.t.goto(i, -150)
            self.t.pendown()
            self.t.goto(i, 150)

            self.t.penup()
            self.t.goto(-150, i)
            self.t.pendown()
            self.t.goto(150, i)


def play():
    turtle.TurtleScreen._RUNNING = True

    screen = turtle.Screen()
    screen.setup(400, 400)

    board = Grid()
    board.show()

    board_state = {}
    turn = ["X"]

    def handle_click(x, y):
        cx = (x + 50) // 100 * 100
        cy = (y + 50) // 100 * 100

        if abs(cx) > 100 or abs(cy) > 100:
            return

        if (cx, cy) in board_state:
            return

        board_state[(cx, cy)] = turn[0]

        if turn[0] == "X":
            f = Cross()
            turn[0] = "O"
        else:
            f = Zero()
            turn[0] = "X"

        f.setPosition(cx, cy)
        f.show()

    screen.onclick(handle_click)
    screen.listen()
    turtle.done()


if __name__ == "__main__":
    play()
