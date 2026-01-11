class Solution:
    # @param A : list of list of integers
    # @return a list of integers
    def solve(self, A):
        R = len(A)
        C = len(A[0])
        maxR = []

        for r in range(R):
            max = 0
            for c in range(C):
                if A[r][c] > max:
                    max = A[r][c]
            maxR.append(max)
        return maxR


    def solve1(self, A):
        result = []
        for row in A:
            result.append(max(row))
        return result

obj = Solution()
result = obj.solve([[1, 2], [1, 3]])
print(result)

# --------------------------------------------

obj = Solution()
result1 = obj.solve1([[1, 2], [1, 3]])
print(result1)