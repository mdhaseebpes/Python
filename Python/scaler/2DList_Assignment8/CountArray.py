class Solution:
    # @param A : list of integers
    # @param B : integer
    # @return an integer
    def solve(self, A, B):
        count = 0
        for x in A:
            if x == B:
                count += 1
        return count

obj = Solution()
print(obj.solve([1, 2, 2], 2))  # Output: 2
print(obj.solve([1, 2, 1], 3))  # Output: 0