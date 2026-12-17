class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        s_array = s.split(" ")

        if len(s_array) != len(pattern):
            return False

        hm = { }
        for k,v in zip(pattern, s_array):
            if k not in hm:
                if v not in hm.values():
                    hm[k] = v
                else:
                    return False
            else:
                if hm[k] != v:
                    return False
        
        return True