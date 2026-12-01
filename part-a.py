def is_empty(stack):
    return len(stack) == 0

def peek(stack):
    if is_empty(stack):
        return None
    else: 
        return stack[-1]

def push(stack, item): 
    stack.append(item)

def pop(stack):
    if is_empty(stack):
        print("Error : Stack is empty !")
        return None
    return stack.pop()

def precedence(operator):
    if operator == '+' or operator == '-':
        return 1
    elif operator == '*' or operator == '/':
        return 2
    elif operator == '^':
        return 3 
    else: 
        return 0

def reverse(infix):
    reversed_infix = infix[::-1]    # reverses the whole string
    swapped = ""
    for char in reversed_infix: 
        if char == "(": 
            swapped += ")"
        elif char == ")":
            swapped += "("
        else:
            swapped += char 
    return swapped
            


def main(): 
    stack = []
    postfix = ""
    operators = "+-*/^"

    infix = input("Enter infix expression: ")
    reversed_infix = reverse(infix)

    for char in reversed_infix:
        if char == " ": 
            continue
        if char.isalnum():  #isalnum is used to check for aplhabets or numerical 
            postfix += char
        elif char == "(": 
            push(stack, char)
        elif char == ")": 
            while not is_empty(stack) and peek(stack) != '(':
                postfix += pop(stack)
            pop(stack)
        elif char in operators: 
            while(not is_empty(stack) 
                and peek(stack) != '(' 
                and (
                    precedence(peek(stack)) > precedence(char) 
                    or precedence(peek(stack)) == precedence(char) 
                    and char == '^'
                )
            ): 
                postfix += pop(stack)
            push(stack, char)

    while not is_empty(stack):
        postfix += pop(stack)
                
    print(f"Prefix: {postfix[::-1]}")   #reverse the whole string back 
    print(f"Stack: {stack}")


if __name__ == "__main__": 
        main()