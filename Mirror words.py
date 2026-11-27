def mirror (list):
    ctr = 0
    empty = []
    for i in list:
        if len (i) > 1:
            if i [-1] == i [0]:
                ctr += 1
                empty.append (i)
    print (empty)
    return ctr
counter = mirror (["soft", "roar", "1391", "bob"])
print  (counter)
