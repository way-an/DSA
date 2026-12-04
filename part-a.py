''' DSA ASSIGNMENT 1 PART A
Stack uses a dynamic-length list
To convert infix to prefix:
1. Tokenise the infix expression into operands, operators, and parentheses
2. Reverse the token list and reorient the parentheses correctly
3. Append all variables and numbers directly to output while storing operators in stack
4. Push '(' to stack as boundary between separate expressions since '(' is the reverse of ')', i.e., closing parenthesis
5. Pop operators of higher or highest precedence than the current token to output when found
6. Leave lower precedence operators in stack until an even lower one is found or 
   the beginning of the expression is reached
7. Repeat until all tokens are covered and loop ends
8. Reverse output again and join with spaces to obtain the final correct prefix equation
'''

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
        raise ValueError("Error : Stack is empty !")
    return stack.pop()

def check_precedence(operator):
    if operator == '+' or operator == '-':
        return 1
    elif operator == '*' or operator == '/':
        return 2
    elif operator == '^':
        return 3 
    else: 
        return 0

def tokenize(infix):
    tokens = []
    i = 0
    while i < len(infix):
        if infix[i] == " ":
            i += 1
        elif infix[i].isalnum():
            operand = ""
            while i < len(infix) and infix[i].isalnum():
                operand += infix[i]
                i += 1
            tokens.append(operand)
        else:
            tokens.append(infix[i])
            i += 1
    return tokens

def reverse(tokens):
    reversed_tokens = tokens[::-1]    # reverses the token list
    swapped = []
    for token in reversed_tokens: 
        if token == "(": 
            swapped.append(")")
        elif token == ")":
            swapped.append("(")
        else:
            swapped.append(token)
    return swapped

# BOOL FUNCTIONS
def not_at_boundary_or_empty(stack):
    # whereby '(' is the boundary
    return peek(stack) != '(' and not is_empty(stack)   

def precedence_is_higher_or_highest(stack, token):   
    # as in stack precedence versus token
    return (check_precedence(peek(stack)) > check_precedence(token) 
            or (check_precedence(peek(stack)) == check_precedence(token) and token == '^'))

def validate_expression(infix, operators):
    if not infix.strip():
        raise ValueError("Error: Input cannot be empty")

    paren_count = 0        # To check for unclosed bracket, '(' +1 and ')' -1
    expect_operand = True  # True = need a number/variable, False = operator
    prev_type = None       # Previous item
    i = 0

    while i < len(infix):
        char = infix[i]
        if char == " ":
            i += 1
            continue
        elif char.isalnum():
            if not expect_operand:
                raise ValueError(f"Error: missing operator before '{char}'")
            while i < len(infix) and infix[i].isalnum():
                i += 1
            expect_operand = False
            prev_type = "operand"
            continue
        elif char == "(":
            if not expect_operand:
                raise ValueError("Error: missing operator before '('")
            paren_count += 1
            expect_operand = True
            prev_type = "("
        elif char == ")":
            if paren_count == 0:
                raise ValueError("Error: extra ')'")
            if prev_type == "(":
                raise ValueError("Error: empty '()'")
            if expect_operand:
                raise ValueError("Error: missing operand before ')'")
            paren_count -= 1
            expect_operand = False
            prev_type = ")"
        elif char in operators:
            if expect_operand:
                if prev_type is None:
                    raise ValueError(f"Error: cannot start with operator '{char}'")
                elif prev_type == "(":
                    raise ValueError(f"Error: operator '{char}' cannot follow '('")
                else:
                    raise ValueError(f"Error: consecutive operators before '{char}'")
            expect_operand = True
            prev_type = "operator"
        else:
            raise ValueError(f"Error: Invalid character '{char}'")
        i += 1

    if paren_count > 0:
        raise ValueError("Error: unclosed '('")
    if expect_operand:
        raise ValueError("Error: cannot end with an operator")


def main(): 
    OPERATORS = "+-*/^"
    print("Press Ctrl+C to exit")

    while True:
        stack = []    
        postfix = []   

        try:
            infix = input("Enter infix expression: ")
            validate_expression(infix, OPERATORS)

            tokens = tokenize(infix)
            reversed_tokens = reverse(tokens)

            for token in reversed_tokens:
                if token.isalnum():  # multi-digit numbers and identifiers stay intact
                    postfix.append(token)
                elif token == "(": 
                    push(stack, token)  # push to stack as boundary
                elif token == ")": 
                    while not_at_boundary_or_empty(stack):
                        postfix.append(pop(stack))   # pops stack into output until hit '(' or end of stack
                    pop(stack)  # pop the residual '('
                elif token in OPERATORS: 
                    while not_at_boundary_or_empty(stack) and precedence_is_higher_or_highest(stack, token): 
                        postfix.append(pop(stack))   # pop the operator of higher or highest ('^') precedence into output
                    push(stack, token)   # push the operator to stack to pop later

            while not is_empty(stack):
                postfix.append(pop(stack))
                        
            print(f"Prefix: {' '.join(postfix[::-1])}")   # reverse tokens and join with spaces
            print(f"Stack: {stack}")
        except KeyboardInterrupt:               # Exit when Ctrl+C is pressed
            print("\nProgram exited.")
            break
        except ValueError as e:                 # Print validation error
            print(e)


if __name__ == "__main__": 
    main()