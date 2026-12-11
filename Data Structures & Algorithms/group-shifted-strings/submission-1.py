class Solution:
    def groupStrings(self, strings: List[str]) -> List[List[str]]:
        hm = defaultdict(list)

        for word in strings:
            count = len(word) - 1
            i = 0
            key = []

            while i < count:
                j = i + 1

                key.append( (ord(word[j]) - ord(word[i])) % 26 )

                i += 1
            
            key = tuple(key)

            hm[key].append(word)

        return list(hm.values())