class Solution:
    def destCity(self, paths: List[List[str]]) -> str:
        destination = None
        dict = { }
 
        for k,v in paths:
            dict[k] = v
        
        for k,v in paths:
            if v not in dict:
                destination = v

        return destination
