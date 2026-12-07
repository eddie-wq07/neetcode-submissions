class Solution:
    def isValid(self, s: str) -> bool:
        
        setMap = {
            "{" : "}",
            "[" : "]",
            "(" : ")"
        }

        openSet = {"[", "(", "{"}
        
        stack = []

        for i in range(len(s)): 
            if s[i] in openSet: 
                stack.append(s[i])

            else: 
                if stack and setMap[stack[-1]] == s[i]: 
                    stack.pop()
                else: 
                    return False

        return len(stack) == 0
