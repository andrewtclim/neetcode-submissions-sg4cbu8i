class Solution:
    def isValid(self, s: str) -> bool:
        # init a close to open hashmap 
        closeToOpen = {
            "}" : "{",
            "]" : "[",
            ")" : "("
        }
        stack = []

        for p in s:
            # if its a closed para check if it matches 
            if p in closeToOpen:
                # check if it matches last open para 
                if stack and stack[-1] == closeToOpen[p]:
                    stack.pop()
                else:
                    # closed para came before an open or last para didnt match ex: like { then ] 
                    return False
            # add all open para to stack 
            else:
                stack.append(p)
        
        # stack of open paras all processed -> valid 
        if not stack:
            return True
        else:
            return False
