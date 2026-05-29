from collections import Counter
from typing import List


class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        counter = Counter(nums)
        res = []
        path = []

        def backtrack() -> None:
            if len(path) == len(nums):
                res.append(path[:])
                return

            for num in list(counter.keys()):
                if counter[num] == 0:
                    continue
                counter[num] -= 1
                path.append(num)
                backtrack()
                path.pop()
                counter[num] += 1

        backtrack()
        return res
