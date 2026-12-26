class TimeMap:

    def __init__(self):
        self.hashMap = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.hashMap[key].append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        valueList = self.hashMap[key]
        l, r = 0, len(valueList) - 1
        res = ""

        while l <= r:
            m = (l + r) // 2

            if valueList[m][1] <= timestamp:
                res = valueList[m][0]
                l = m + 1
            else:
                r = m - 1

        return res