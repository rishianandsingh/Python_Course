# orig = [1, 2, 3]

#! shallow copy methods
# c1 = orig[:]      #?slice method
# c2 = list(orig)   #?constructor method
# c3 = orig.copy()  #?the method


# a = [[1,2], [3,4]]
# b = a[:]                
# print(a==b, a is b)

# b.append([4,5])
# print(a)
# print(b)


#? both changed their [0][0] index because list doesnt have elements it has referece to the memory location to the elements and both lists were referencing the same locations hence changing both
# b[0][0] = 100
# print(b)
# print(a)

#! another reference type code
# a = [[[1,2], [3,4]], [[5,6], [7,8]]]
# b = []
# b.append(a[0])
# b.append([100,-1])
# b[0][1] = 200
# print(a)


#! DEEPCOPY
# import copy

# a = [[1,2], [3,4]]
# b = copy.deepcopy(a)
# print(a[0] is b[0])
# print(a[0] == b[0])


