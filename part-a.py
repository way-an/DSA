''' DSA ASSIGNMENT 1 PART A
Stack uses a dynamic-lengthed list
To convert infix to prefix:
1. Reverse the infix and reorient the parentheses correctly
2. append all variables and numbers directly to output while storing operators in stack
3. push '(' to stack as boundary btwn separate expressions since '(' is the reverse of ')', ie closing parenthesis
4. pop operators of higher or highest precedence than the current index within the expression to output when found
5. leave lower precedence operators in stack until an even lower one is found or 
   the beginning of the expression is reached
6. repeat until all expressions are covered and loop ends
7. Reverse output again to obtain the final correct prefix equation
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

# BOOL FUNCTIONS
def not_at_boundary_or_empty(stack):
    # whereby '(' is the boundary
    return peek(stack) != '(' and not is_empty(stack)   

def precedence_is_higher_or_highest(stack, char):   
    # as in stack precedence versus char
    return (check_precedence(peek(stack)) > check_precedence(char) 
            or (check_precedence(peek(stack)) == check_precedence(char) and char == '^'))

def validate_expression(infix, operators):
    if not infix.strip():
        raise ValueError("Error : Expression cannot be empty !")

    paren_count = 0        # Count unclosed bracket, '(' +1 and ')'-1
    expect_operand = True  # True = need a number/variable, False = operator
    prev_type = None       # Last item
    i = 0

    while i < len(infix):
        char = infix[i]
        if char == " ":
            i += 1
            continue
        elif char.isalnum():
            if not expect_operand:
                raise ValueError(f"Error : Malformed expression - missing operator before '{char}' !")
            while i < len(infix) and infix[i].isalnum():
                i += 1
            expect_operand = False
            prev_type = "operand"
            continue
        elif char == "(":
            if not expect_operand:
                raise ValueError("Error : Malformed expression - missing operator before '(' !")
            paren_count += 1
            expect_operand = True
            prev_type = "("
        elif char == ")":
            if paren_count == 0:
                raise ValueError("Error : Mismatched parentheses - extra closing ')' !")
            if prev_type == "(":
                raise ValueError("Error : Malformed expression - empty parentheses '()' !")
            if expect_operand:
                raise ValueError("Error : Malformed expression - missing operand before ')' !")
            paren_count -= 1
            expect_operand = False
            prev_type = ")"
        elif char in operators:
            if expect_operand:
                if prev_type is None:
                    raise ValueError(f"Error : Malformed expression - cannot start with operator '{char}' !")
                elif prev_type == "(":
                    raise ValueError(f"Error : Malformed expression - operator '{char}' cannot follow '(' !")
                else:
                    raise ValueError(f"Error : Malformed expression - consecutive operators before '{char}' !")
            expect_operand = True
            prev_type = "operator"
        else:
            raise ValueError(f"Error : Invalid character '{char}' in expression !")
        i += 1

    if paren_count > 0:
        raise ValueError("Error : Mismatched parentheses - unclosed '(' !")
    if expect_operand:
        raise ValueError("Error : Malformed expression - cannot end with an operator !")


def main(): 
    operators = "+-*/^"
    print("Press Ctrl+C to exit")

    while True:
        stack = []    
        postfix = ""   

        try:
            infix = input("Enter infix expression: ")

            validate_expression(infix, operators)

            reversed_infix = reverse(infix)

            for char in reversed_infix:
                if char == " ":  # skip whitespaces
                    continue
                if char.isalnum():  # as in isal(phabet)num(ber)
                    postfix += char # directly append to output
                elif char == "(": 
                    push(stack, char)  # push to stack as boundary
                elif char == ")": 
                    while not_at_boundary_or_empty(stack):
                        postfix += pop(stack)   # pops stack into output until hit '(' or end of stack
                    if is_empty(stack):
                        raise ValueError("Error : Mismatched parentheses !")
                    pop(stack)  # pop the residual '('
                elif char in operators: 
                    while not_at_boundary_or_empty(stack) and precedence_is_higher_or_highest(stack, char): 
                        postfix += pop(stack)   # pop the operator of higher or highest ('^') precedence into output
                    push(stack, char)   # push the operator to stack to pop later
                else: 
                    raise ValueError(f"Error : Invalid character '{char}' in expression !")

            while not is_empty(stack):
                if peek(stack) == "(":
                    raise ValueError("Error : Mismatched parentheses !")
                postfix += pop(stack)
                        
            print(f"Prefix: {postfix[::-1]}")   # reverse the whole string back into the final correct order
            print(f"Stack: {stack}")
        except KeyboardInterrupt:               # Exit when Ctrl+C is pressed
            print("\nProgram exited.")
            break

        except ValueError as e:                 # Print error
            print(e)


if __name__ == "__main__": 
    main()