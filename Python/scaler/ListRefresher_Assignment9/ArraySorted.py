class Solution:
    # @param A : list of integers
    # @return an integer
    def solve(self, A):
        for val in range(1, len(A)):
            if A[val - 1] > A[val]:
                return 0
        return 1

print(Solution().solve([1, 2, 2] ))

name_lst = ["Vijay", "Vickey"]
tup = ("Item_1", 0.5, name_lst)
name_lst.append("Vishal")
print(tup)