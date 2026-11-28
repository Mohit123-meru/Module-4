def palindrome (p):
    end = len(p) - 1
    start = 0
    
    while start<end:
        if p[start] != p[end] :
            return False
        else:
            start += 1
            end -= 1
    
    return True

p = (1, 2, 3, 4, 5, 5, 4, 3, 2, 1)
np = (34, 55, 4354, 54, 3, 0, 13)
palindrone = palindrome (p)
n_palindrone = palindrome (np)

if palindrone == True:
    print ("Your first Tupil is a Palindrome.")

else:
    print ("Your first Tupil isn't a Palindrome")

if n_palindrone == True:
    print ("Your second Tupil is a Palindrome.")

else:
    print ("Your second Tupil isn't a Palindrome")
