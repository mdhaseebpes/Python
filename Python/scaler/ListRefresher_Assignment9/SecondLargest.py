class Solution:
    # @param A : list of integers
    # @return an integer
    def solve(self, A):
        if len(A) < 2:
            return -1

        largest = -1
        second_largest = -1

        for x in A:
            if x > largest:
                second_largest = largest
                largest = x
            elif x != largest and x > second_largest:
                second_largest = x

        return second_largest

solution = Solution()
print(solution.solve([13,7,16,18,14,17,18,8,10]))
