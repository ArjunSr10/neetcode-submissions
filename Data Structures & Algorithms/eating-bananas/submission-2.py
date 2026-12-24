class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)

        while l <= r:
            median = (l + r) // 2
            time = self.timeTaken(piles, median)

            if time <= h:
                r = median - 1
            else:
                l = median + 1

        return l

    def timeTaken(self, piles: List[int], eatingRate: int) -> int:
        timeTaken = 0

        for p in piles:
            timeTaken += math.ceil(p / eatingRate)

        return timeTaken