import turtle

turtle.Screen().bgcolor("red")

sc = turtle.Screen()
sc.setup(800, 500)

board = turtle.Turtle()

for i in range(7):
    
    board.forward(100)
    board.left(60)

turtle.done()