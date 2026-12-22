class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        pointer_haystack = 0
        pointer_needle = 0

        res = []
        while pointer_haystack < len(haystack) and pointer_needle < len(needle):
            if needle[pointer_needle] == haystack[pointer_haystack]:
                pointer_needle += 1
                res.append(pointer_haystack)

                if pointer_needle == len(needle):
                    return res[0]
            else:
                if pointer_needle > 0:
                    pointer_haystack -= pointer_needle
                    pointer_needle = 0
                    res.clear()

            pointer_haystack += 1

        return -1