
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        if len(s1) > len(s2):
            return False

        target = {}
        window = {}

        for s in s1:
            target[s] = target.get(s, 0) + 1

        i = 0

        for j in range(len(s2)):
            window[s2[j]] = window.get(s2[j], 0) + 1

            if j - i + 1 > len(s1):

                window[s2[i]] -= 1

                if window[s2[i]] == 0:
                    del window[s2[i]]

                i += 1

            if window == target:
                return True

        return False
