from task_1 import Stack


def is_balanced(brackets: str) -> bool:
    stack = Stack()
    pairs = {')': '(', ']': '[', '}': '{'}
    opening = set(pairs.values())

    for char in brackets:
        if char in opening:
            stack.push(char)
        elif char in pairs:
            if stack.is_empty():
                return False
            top = stack.pop()
            if top != pairs[char]:
                return False

    return stack.is_empty()



if __name__ == "__main__":
    test_cases = [
        "(((([{}]))))",
        "[([])((([[[]]])))]{()}",
        "{{[()]}}",
        "}{}",
        "{{[(])]}}",
        "[[{())}]",
    ]

    print(f"{'Пример':<35} | Результат")
    print("-" * 50)

    for brackets in test_cases:
        is_ok = is_balanced(brackets)
        label = "Сбалансировано" if is_ok else "Несбалансировано"
        print(f"{brackets:<35} | {label}")
