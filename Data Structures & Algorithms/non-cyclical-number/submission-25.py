class Solution:
    def isHappy(self, n: int) -> bool:
        def squared(n):
            return sum(int(digit) ** 2 for digit in str(n))

        seen = set()
        while True:
            n = squared(n)
            if n in seen:
                return False
            elif n == 1:
                return True
            else:
                seen.add(n)
