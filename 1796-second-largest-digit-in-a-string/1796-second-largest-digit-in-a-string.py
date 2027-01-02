class Solution:
    def secondHighest(self, s: str) -> int:
        first = second = -1

        for ch in s:
            if not ch.isdigit():
                continue
            d = int(ch)
            if d == first or d == second:
                continue
            if d > first:
                second = first
                first = d
            elif d > second:
                second = d

        return second