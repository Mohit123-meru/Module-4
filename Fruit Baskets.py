Basket1 = {"Mangoes", "Orange", "Apple", "Orange", "Banana"}
Basket2 = {"Mangoes", "PineApple", "Lychee", "Jackfruit", "Lychee"}

print ("Basket 1 : ", Basket1)
print ("Basket 2 : ", Basket2)
Basket1.add("Grapes")
print ("Fruits availible in both lf the baskets are : ", Basket1.intersection(Basket2) )

import array as Arr

array = Arr.array('i', [2, 3, 4, 5, 6])
print (array)
array.insert(0,1)
array.append(7)

print (array)
print ("The number of times 2 appears in array is : ", array.count(2))
print ("The reverse order of array is : ", end = "")
array.reverse ()
print (array)