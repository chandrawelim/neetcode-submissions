class TwoSum:

    def __init__(self):
        self.hm = { }

    def add(self, number: int) -> None:
        if number not in self.hm:
            self.hm[number] = 1
        else:
            self.hm[number] += 1

    def find(self, value: int) -> bool:
        for k,v in self.hm.items():
            find = value - k
            if find != k:
                if find in self.hm :
                    return True
            elif v > 1:
                return True
        return False