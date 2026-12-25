def wish(name, msg):
    print("Hello", name, msg)


wish(name="Shubham", msg="Good Morning")
wish(msg="Good Morning", name="Shubham")

wish("Durga", msg="Good Morning")
# wish(name="Durga","Good Morning")
# SyntaxError: positional argument follows keyword argument
