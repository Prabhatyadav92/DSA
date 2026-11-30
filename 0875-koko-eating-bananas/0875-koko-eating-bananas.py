class Solution(object):

    def minEatingSpeed(self, piles, h):
        """
        :type piles: List[int]
        :type h: int
        :rtype: int
        """
        l = 1
        r = max(piles)

        while l <= r:
            mid = l + (r - l) // 2
            hours = 0
            for p in piles:
                hours += (p + mid - 1) // mid

            if hours <= h:
                r = mid - 1
            else:
                l = mid + 1

        return l