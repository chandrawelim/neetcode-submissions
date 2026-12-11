class Solution:
    def areAlmostEqual(self, s1: str, s2: str) -> bool:

        diff = []
        for i in range(len(s1)):
            if s1[i] != s2[i]:
                diff.append(i)
        
        if not diff:
            return True
        if len(diff) != 2:
            return False 
            
        a, b = diff
        return s1[a] == s2[b] and s1[b] == s2[a]
    
