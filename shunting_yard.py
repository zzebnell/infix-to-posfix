# author: zebnel

def is_operator(c):
    return c in "*/+-"

def is_open_delimiter(c):
    return c in "([{"

def is_close_delimiter(c):
    return c in ")]}"

def is_number(c):
    return c in "0123456789"

def get_precedence(operator):
    return 67 if operator in "/*" else 61

def show_expression_list(expression_list):
    for element in expression_list:
        print(element + " ", end="")

def shunting_yard_algorithm(infix):
    stack = []
    posfix = []
    for c in infix:
        if is_number(c):
            posfix.append(c)
        elif is_open_delimiter(c):
            stack.append(c)
        elif is_operator(c):
            if not stack:
                stack.append(c)
                continue
            while is_operator(stack[-1]) and get_precedence(stack[-1]) >= get_precedence(c):
                posfix.append(stack[-1])
                stack.pop()
            stack.append(c)
        elif is_close_delimiter(c):
            while not is_open_delimiter(stack[-1]):
                posfix.append(stack[-1])
                stack.pop()
            stack.pop()
    while stack:
        posfix.append(stack[-1])
        stack.pop()
    return posfix

# Some basic examples, you can change it to any valid expression with numbers an operators like */+-
infix_list = ["4*(1+2*(9/3)-5)",
              "(1+2)*(3-4)"]
for infix in infix_list:
    posfix = shunting_yard_algorithm(infix)
    show_expression_list(posfix)
    print()
