class Solution:
    def maximumCandies(self, candies: List[int], k: int) -> int:
        if k > sum(candies):
            return 0

        l, r = 1, sum(candies) // k
        res = l

        def canGive(mid):
            children = 0
            for i in candies:
                children += i // mid
            return children >= k



        while l <= r:
            mid = (l + r) // 2
            if canGive(mid):
                res = max(mid, res)
                l = mid + 1
            else:
                r = mid - 1

        return res
