from collections import Counter

class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        counts = Counter(bulbs)
        return sorted(bulb for bulb, freq in counts.items() if freq % 2 == 1)