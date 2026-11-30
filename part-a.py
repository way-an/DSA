def isEmpty(stack):
    return len(stack) == 0

def peek(stack):
     if isEmpty(stack):
          return None
     else : return stack[-1]

def push (stack, item): 
    stack.append(item)

def pop(stack):
    if isEmpty(stack):
        print("Error : Stack is empty !")
        return None
    return stack.pop()

def precedence(op):
     if op == '+' or op == '-':
          return 1
     elif op == '*' or op == '/':
          return 2
     elif op == '^':
          return 3 
     else : return 0

def swap_parentheses(rev_infix):
     swapped = ""
     for char in rev_infix: 
          if char == "(": 
               swapped += ")"
          elif char == ")":
            swapped += "("
          else:
            swapped += char
     return swapped
             
     
     
def main (): 
    stack = []
    postfix = ""
    operators = "+-*/^"

    infix = input("Enter infix expression: ")
    reverse_infix = swap_parentheses(infix[::-1])

    for char in reverse_infix :

            if char == " ": 
              continue
            if char.isalnum():
                postfix += char
            elif char == "(": 
                push(stack, char)
            elif char == ")": 
                while not isEmpty(stack) and peek(stack) != '(':
                    postfix += pop(stack)
                pop(stack)
            elif char in operators: 
                while (not isEmpty(stack) and peek(stack) !='(' 
                                         and precedence(peek(stack)) > precedence(char) 
                                         or precedence(peek(stack)) == precedence(char) 
                                         and char == '^'): 
                    postfix += pop(stack)
                push(stack, char)

    while not isEmpty(stack):
            postfix += pop(stack)
                 
    print(f"Prefix: {postfix[::-1]}")
    print(f"Stack: {stack}")


if __name__ == "__main__" : 
        main()