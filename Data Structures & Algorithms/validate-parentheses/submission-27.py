class Solution:
    def isValid(self, s: str) -> bool:
        setMap = {
            "}" : "{",
            "]" : "[",
            ")" : "("
        }

        stack = []

        for i in range(len(s)): 
            if s[i] == "[" or s[i] == "(" or s[i] == "{": 
                stack.append(s[i])
            else: 
                if stack and setMap[s[i]] == stack[-1]: 
                    stack.pop()
                else: 
                    return False

        return len(stack) == 0

        