# write code here
import math

a= int(input())
for val in range(1, int(math.sqrt(a))+1):
    print(val * val , end=' ')

# #
# #Let’s break this line of code down **step by step** so you fully understand what’s happening:
#
# ---
#
# ### 🔹 The Code:
#
# ```python
# for i in range(1, int(math.sqrt(A)) + 1):
#     print(i * i, end=' ')
# ```
#
# ---
#
# ### 🧩 Step-by-step breakdown:
#
# #### **1. `math.sqrt(A)`**
#
# * This calculates the **square root** of the input number `A`.
# * Example:
#   If `A = 20`, then `math.sqrt(A)` = `4.472...`
#
# ---
#
# #### **2. `int(math.sqrt(A))`**
#
# * We take only the **integer part** of that square root.
#   (Because we only want whole numbers.)
# * Example:
#   `int(4.472...) = 4`
#
# ---
#
# #### **3. `range(1, int(math.sqrt(A)) + 1)`**
#
# * `range()` generates a sequence of numbers starting at **1** and ending **just before** the second value.
# * So, we add `+1` to include the integer square root value.
#
# 👉 For `A = 20`, this becomes:
#
# ```python
# range(1, 5)   # meaning: [1, 2, 3, 4]
# ```
#
# ---
#
# #### **4. `for i in range(...)`**
#
# * This means:
#   Loop over each number `i` in that range.
#
# For `A = 20`, `i` takes values:
# `1, 2, 3, 4`
#
# ---
#
# #### **5. `print(i * i, end=' ')`**
#
# * `i * i` → gives the **square** of `i`.
#   Example:
#
#   * when `i = 1`, → 1² = 1
#   * when `i = 2`, → 2² = 4
#   * when `i = 3`, → 3² = 9
#   * when `i = 4`, → 4² = 16
# * `end=' '` → prints all numbers **on the same line**, separated by spaces, instead of printing each on a new line.
#
# ---
#
# ### 🧠 **Final Output (for A = 20):**
#
# ```
# 1 4 9 16
# ```
# 
# ---
#
# ### 💡 Summary:
#
# | Part                              | Purpose                                            |
# | --------------------------------- | -------------------------------------------------- |
# | `math.sqrt(A)`                    | Find square root of A                              |
# | `int(...)`                        | Convert it to integer (whole number)               |
# | `range(1, int(math.sqrt(A)) + 1)` | Generate all possible `i` values whose squares ≤ A |
# | `i * i`                           | Calculate each perfect square                      |
# | `end=' '`                         | Print results on one line                          |
#
# ---
# #