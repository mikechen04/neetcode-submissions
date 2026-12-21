class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        pairs = sorted(map(list, zip(position, speed)), reverse=True)

        for i in range(len(pairs)):
            time = (target - pairs[i][0]) / pairs[i][1]

            if stack and time <= stack[-1]:
                continue
            else:
                stack.append(time)

        
        return len(stack)