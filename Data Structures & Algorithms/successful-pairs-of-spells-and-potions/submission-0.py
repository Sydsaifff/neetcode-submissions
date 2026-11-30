class Solution:
    def successfulPairs(self, spells: List[int], potions: List[int], success: int) -> List[int]:
        potions.sort()
        res = []

        for i in spells:
            l = 0 
            r = len(potions) - 1
            index = len(potions)
            while l <= r:
                mid = (l + r) // 2
                if i * potions[mid] >= success:
                    r = mid - 1
                    index = mid
                else:
                    l = mid + 1
            res.append(len(potions) - index)

        return res