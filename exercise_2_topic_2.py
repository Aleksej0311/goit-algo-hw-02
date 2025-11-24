from collections import deque

def is_palindrome(text: str) -> bool:
    cleaned = ''.join(text.split()).lower()

    dq = deque()

    for ch in cleaned:
        dq.append(ch)

    while len(dq) > 1:
        if dq.popleft() != dq.pop():
            return False
    return True
