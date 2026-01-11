def odd_even_split_tuple(tup):
    ''' input:tup-indicates the tuple
         output:print two tuples one for even indexed and odd indexed in the given output format'''
    Odd = ()
    Even = ()

    for val in range(len(tup)):
        if val % 2 == 0:
            Odd += (tup[val],)
        else :
            Even += (tup[val],)

    print("Odd:", Odd)
    print("Even:",Even)

odd_even_split_tuple((10, 8, 5, 2, 10, 15, 10, 8, 5, 8, 8, 2))