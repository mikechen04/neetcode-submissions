class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        valid = {
            '[' : ']',
            '{' : '}',
            '(' : ')'
        }

        for i in range(len(s)):
            if s[i] in valid: # opening bracket
                stack.append(s[i])
            elif stack and valid[stack[-1]] == s[i]: # closing bracket
                stack.pop()
            else:
                return False

        return len(stack) == 0