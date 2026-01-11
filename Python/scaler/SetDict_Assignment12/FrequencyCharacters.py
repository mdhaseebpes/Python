def dict_freq(str1):
    '''str1 is a string
       Ouput -> A dictionary is expected to be returned'''
    freq = {}

    for ch in str1:
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1

    return freq
