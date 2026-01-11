def solve(self, A, B, C):
    ch_from = chr(B)  # character to replace
    ch_to = chr(C)  # replacement character

    result = []
    for ch in A:
        if ch == ch_from:
            result.append(ch_to)
        else:
            result.append(ch)

    return "".join(result)



def upper_char(words):
  output=[]
  for i in range(len(words)):
      output.append(words[i])
  return output

words= ['goOd','mORNing','HOW','are','yoU','todAy']
print(upper_char(words))