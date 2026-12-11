class Solution(object):
    def canMakeSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        n, m = len(s), len(t)
        if n > m:
            return False

        pref = [m] * n
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            pref[i] = j
            j += 1

        
        if pref[n - 1] < m:
            return True


        suff = [-1] * n
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suff[i] = j
            j -= 1

        
        for i in range(n):
            left_bound = -1 if i == 0 else pref[i - 1]
            right_bound = m if i == n - 1 else suff[i + 1]

            if left_bound < m and right_bound >= 0 and left_bound + 1 < right_bound:
                return True

        return False