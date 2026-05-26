class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        mapping = {
            ')': '(',
            '}': '{',
            ']': '['
        }

        for ch in s:
            # If it's a closing bracket
            if ch in mapping:
                top = stack.pop() if stack else '#'

                if mapping[ch] != top:
                    return False
            else:
                # Opening bracket
                stack.append(ch)

        return len(stack) == 0
        