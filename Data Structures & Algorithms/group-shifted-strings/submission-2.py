class Solution:
    def groupStrings(self, strings: List[str]) -> List[List[str]]:

        def get_has(string: str):
            key = []
            
            for word in string:
                count = len(word) - 1
                i = 0

                while i < count:
                    j = i + 1
                    key.append(chr((ord(word[j]) - ord(word[i])) % 26))
                    i += 1
            return ''.join(key)

        hm = defaultdict(list)

        for word in strings:
            count = len(word) - 1
            i = 0
            key = []

            while i < count:
                j = i + 1

                key.append(chr( (ord(word[j]) - ord(word[i])) % 26 ))

                i += 1
            
            hm[''.join(key)].append(word)

        return list(hm.values())