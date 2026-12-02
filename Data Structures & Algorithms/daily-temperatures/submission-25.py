class Solution:
    def dailyTemperatures(self, temps: List[int]) -> List[int]:
        # monotonically decreasing stack (coldest day at top, warmest at bottom)
        stack = [] # (temp, index)
        res = [0]*len(temps)

        for i, t in enumerate(temps):
            # warmer day case 
            # pop the colder days and record in result array
            while stack and stack[-1][0] < t:
                # isolate the stack's values 
                waitTemp, waitIndex = stack.pop()
                # record and update 
                res[waitIndex] = i - waitIndex
            
            # update stack 
            stack.append((t, i))
        
        return res