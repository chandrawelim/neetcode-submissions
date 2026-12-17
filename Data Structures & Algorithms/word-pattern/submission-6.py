class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        s_array = s.split(" ")

        if len(s_array) != len(pattern):
            return False

        hm = { }
        seen = set()

        for k,v in zip(pattern, s_array):
            if k in hm:
                if hm[k] != v:
                    return False
            else:
                if v in seen:
                    return False
                hm[k] = v
                seen.add(v)
        
        return True