class Solution:
    def matchReplacement(self, s, sub, mappings):
        mp = {}
        for old, new in mappings:
            mp.setdefault(old, set()).add(new)

        for i in range(len(s) - len(sub) + 1):
            for j in range(len(sub)):
                if s[i+j] != sub[j] and s[i+j] not in mp.get(sub[j], set()):
                    break
            else:
                return True

        return False