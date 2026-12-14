class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned = ""
        for ch in s:
            if ch.isalnum():
                cleaned += ch.lower()


        j = len(cleaned) - 1
        i = 0

        while i < j:
            if cleaned[i] == cleaned[j]:
                i += 1
                j -=1
            else:
                return False
        return True
            