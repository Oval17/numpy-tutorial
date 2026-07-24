import numpy as np

a = np.array([[[1, 2, 3, 4, 5] , [1, 2, 3, 4, 5] , [21 ,22 ,23, 34 , 56]], 
              [[1, 2, 3, 4, 5] , [1, 2, 3, 4, 5] , [21 ,22 ,991, 34 , 56]],
              [[1, 2, 3, 4, 5] , [1, 2, 3, 4, 5] , [21 ,22 ,23, 34 , 56]],])

a1 = np.array([[1,2,3,4] , 
               [5,6,7,8] , 
               [9,10,11,12] , 
               [13,14,15,16]])


print(a1[1])#returns me the respective row at that respective index
print(a1[1 , 0])












print(a.shape)
print("Value", a[1][2][2])#multidimensional indexing
print(a.ndim)#prints dimension
print(type(a))#prints type of array