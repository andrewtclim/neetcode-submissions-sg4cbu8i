class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # init stack, top of stack = last integer  
        stack = []
        
        # init a hashmap that maps the symbol to a lambda function that executes the operation 
        ops = {
            "+" : lambda a, b : a + b,
            "-" : lambda a, b : a - b,
            "*" : lambda a, b : a * b,
            "/" : lambda a, b : int(a/b)
        } 

        for tok in tokens:
            # execute operation with last two values 
            if tok in ops:
                b = stack.pop()
                a = stack.pop()
                stack.append(ops[tok](a, b))
            else:
                stack.append(int(tok))
        
        return stack[-1]