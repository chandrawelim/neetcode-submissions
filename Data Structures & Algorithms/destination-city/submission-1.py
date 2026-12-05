class Solution:
    def destCity(self, paths: List[List[str]]) -> str:
        dict = { }
 
        for k,v in paths:
            dict[k] = v
        
        for k,v in paths:
            if v not in dict:
                return v

        return ""
