def check_brackets(expression: str) -> str:
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}

    for ch in expression:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack:
                return "Asymmetrical"
            if stack.pop() != pairs[ch]:
                return "Asymmetrical"

    return "Symmetrically" if not stack else "Asymmetrical"


examples = [
    "( ){[ 1 ]( 1 + 3 )( ){ }}",
    "( 23 ( 2 - 3);",
    "( 11 }"
]

for ex in examples:
    print(f"{ex}: {check_brackets(ex)}")
