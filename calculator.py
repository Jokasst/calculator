def get_number(prompt):
    while True:
        value = input(prompt)
        try:
            number = float(value)
            return number
        except:
            print('Invalid input')

def get_operation(prompt):
    while True:
        op = input(prompt)
        if op in ['+', '-', '*', '/']:
            return op
        else:
            print('Invalid operation')

def calculation():
    num_1 = get_number("First number: ")
    num_2 = get_number("Second number: ")
    op = get_operation('What do you want to do?: +, -, *, /')
    if op == '+':
        result = num_1 + num_2
        return result
    elif op == '-':
        result = num_1 - num_2
        return result
    elif op == '*':
        result = num_1 * num_2
        return result
    else:
        if num_2 == 0:
            print('Cannot divide by zero')
            return
        else:
            result = num_1 / num_2   
            return result
        

result = calculation()

if result is not None:
    print('Result: ', result)