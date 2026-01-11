# def sum_squares(n):
#     ''' input:Given Integer n
#          output: Return ans as sum of squares in integer format.'''
#
#     ans = n * (n + 1) * (2 * n + 1) // 6
#     return ans
#
# print(sum_squares(6))

def fun1(name, age):
    print(name ,age)

fun1("Mohit", age = 23)
fun1( age = 23 , name = "Mohit")

# fun1(name = "Mohit", 23) // SyntaxError: positional argument follows keyword argument

fun1(23, "Mohit")
