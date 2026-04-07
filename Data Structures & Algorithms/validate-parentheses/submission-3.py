class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for c in s:
            if c in ("(", "{", "["):
                stack.append(c)
            else:
                if not stack:
                    return False
                
                temp = stack.pop()

                if temp == "(" and c != ")":
                    return False
                if temp == "[" and c != "]":
                    return False
                if temp == "{" and c != "}":
                    return False

        return len(stack) == 0