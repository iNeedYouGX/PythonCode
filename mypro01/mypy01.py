# import turtle
#
# p = turtle.Pen()  #画笔对象

# help(turtle.pen)
# print(turtle.pen.__doc__)
# radius = [x*10 for x in range(1,11)]
#
# my_colors = ("red","green","yellow","black")
#
# width = 30
# line = 20
# p.speed(20)
# x = width * (line / 2)
#
# for r in range(line  + 1):
#     turtle.penup()
#     turtle.goto(-x, x-width*r)
#     turtle.pendown()
#     turtle.goto(x, x-width*r)
#     turtle.write(r)
#
# for r in range(line + 1):
#     turtle.penup()
#     turtle.goto(-x+width*r, x)
#     turtle.pendown()
#     turtle.goto(-x+width*r, -x)
#     turtle.write(r)
# turtle.done()

class Person:
    def __init__(self,name):
        self.name = name

    def __add__(self, other):
        if isinstance(other,Person):
             return "{0}-{1}".format(self.name,other.name)
        else:
             return "不是同类对象，不能相加"

    def __mul__(self, other):
        if isinstance(other,int):
            return  self.name*other
        else:
            return "不是同类对象，不能相乘"

