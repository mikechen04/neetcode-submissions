class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        inc, out = defaultdict(int), defaultdict(int)

        for i, j in trust: # incoming, outgoing
            out[i] += 1 # source
            inc[j] += 1 # destination
        
        for i in range(1, n+1):
            if out[i] == 0 and inc[i] == n-1:
                return i
        
        return -1