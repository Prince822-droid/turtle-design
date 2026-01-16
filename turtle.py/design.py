import turtle as t

t.speed(10000000)
t.pencolor("blue")
t.bgcolor("black")
def square(x, y):
    for j in range(5):
        t.forward(x)
        t.right(y)

for i in range (80):
            square(170, 90)
            t.right(5)
            t.circle(50)
           
while True:
    t.done()
        
        

