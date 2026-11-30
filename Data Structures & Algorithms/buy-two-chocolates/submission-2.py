class Solution:
    def buyChoco(self, prices: List[int], money: int) -> int:
        prices.sort(reverse=True)

        res = money - prices[-1] - prices[-2]

        return res if res >= 0 else money