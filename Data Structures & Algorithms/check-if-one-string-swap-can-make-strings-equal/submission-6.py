class Solution:
    def areAlmostEqual(self, s1: str, s2: str) -> bool:
        if s1 == s2:
            return True

        counter_s1 = { }
        counter_s2 = { }
        # character, 0 indexed
        for i, ch in enumerate(s1):
            counter_s1[ch] = i

        for j, ch in enumerate(s2):
            counter_s2[ch] = j

        if counter_s1.keys() != counter_s2.keys():
            return False
        
        # check if 1 only swap possible

        diff = []
        for i in range(len(s1)):
            if s1[i] != s2[i]:
                diff.append(i)
                if len(diff) > 2:
                    return False

        return True
    
