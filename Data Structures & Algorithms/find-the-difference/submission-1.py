class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        
        counter_s = Counter(s) 
        counter_t = Counter(t)

        diff = ""
        for k,v in counter_t.items():
            if v != counter_s.get(k, 0):
                diff = k 
  
        return diff