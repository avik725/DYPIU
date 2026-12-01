
# Infix to Postfix and Infix to Prefix Conversion Using Stack

def precedence(op):
    if op in ('+', '-'):
        return 1
    elif op in ('*', '/', '%'):
        return 2
    elif op == '^':
        return 3
    return 0


def tokenize(expression):
    tokens = []
    i = 0

    while i < len(expression):
        ch = expression[i]

        if ch.isspace():
            i += 1

        elif ch.isalnum() or ch == '.':
            token = ch
            i += 1

            while i < len(expression) and (
                expression[i].isalnum() or expression[i] == '.'
            ):
                token += expression[i]
                i += 1

            tokens.append(token)

        elif ch in '+-*/%^()':
            tokens.append(ch)
            i += 1

        else:
            raise ValueError(f"Invalid character: {ch}")

    return tokens


# Infix to Postfix Conversion
def infix_to_postfix(expression):
    tokens = tokenize(expression)
    stack = []
    postfix = []

    for token in tokens:
        if token not in ('+', '-', '*', '/', '%', '^', '(', ')'):
            postfix.append(token)

        elif token == '(':
            stack.append(token)

        elif token == ')':
            while stack and stack[-1] != '(':
                postfix.append(stack.pop())

            if not stack:
                raise ValueError("Mismatched parentheses")

            stack.pop()

        else:
            while stack and stack[-1] != '(' and (
                precedence(stack[-1]) > precedence(token)
                or (
                    precedence(stack[-1]) == precedence(token)
                    and token != '^'
                )
            ):
                postfix.append(stack.pop())

            stack.append(token)

    while stack:
        if stack[-1] == '(':
            raise ValueError("Mismatched parentheses")
        postfix.append(stack.pop())

    return postfix


# Infix to Prefix Conversion
def infix_to_prefix(expression):
    tokens = tokenize(expression)

    if not tokens:
        raise ValueError("Expression cannot be empty")

    operators = ('+', '-', '*', '/', '%', '^')
    position = 0

    # Parse an operand or parenthesized expression
    def parse_primary():
        nonlocal position

        if position >= len(tokens):
            raise ValueError("Incomplete expression")

        token = tokens[position]

        if token == '(':
            position += 1
            node = parse_expression(0)

            if position >= len(tokens) or tokens[position] != ')':
                raise ValueError("Mismatched parentheses")

            position += 1
            return node

        if token in operators or token == ')':
            raise ValueError("Expected an operand")

        position += 1
        return token

    # Build expression according to precedence
    def parse_expression(min_precedence):
        nonlocal position

        left = parse_primary()

        while position < len(tokens):
            op = tokens[position]

            if op not in operators:
                break

            p = precedence(op)

            if p < min_precedence:
                break

            position += 1

            if op == '^':
                right = parse_expression(p)
            else:
                right = parse_expression(p + 1)

            left = (op, left, right)

        return left

    tree = parse_expression(0)

    if position != len(tokens):
        raise ValueError(f"Unexpected token: {tokens[position]}")

    # Preorder traversal produces prefix notation
    def preorder(node):
        if isinstance(node, tuple):
            return (
                [node[0]]
                + preorder(node[1])
                + preorder(node[2])
            )
        return [node]

    return preorder(tree)


# Main Menu
def main():
    while True:
        print("\n--- INFIX EXPRESSION CONVERSION ---")
        print("1. Infix to Postfix")
        print("2. Infix to Prefix")
        print("3. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == '1':
                expression = input("Enter infix expression: ")
                postfix = infix_to_postfix(expression)
                print("Postfix:", " ".join(postfix))

            elif choice == '2':
                expression = input("Enter infix expression: ")
                prefix = infix_to_prefix(expression)
                print("Prefix:", " ".join(prefix))

            elif choice == '3':
                print("Program terminated.")
                break

            else:
                print("Invalid choice. Please try again.")

        except ValueError as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
