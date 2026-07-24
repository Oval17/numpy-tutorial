import numpy as np

a = np.array([[[1, 2, 3, 4, 5] , [1, 2, 3, 4, 5] , [21 ,22 ,23, 34 , 56]], 
              [[1, 2, 3, 4, 5] , [1, 2, 3, 4, 5] , [21 ,22 ,991, 34 , 56]],
              [[1, 2, 3, 4, 5] , [1, 2, 3, 4, 5] , [21 ,22 ,23, 34 , 56]],])

a1 = np.array([[1,2,3,4] , 
               [5,6,7,8] , 
               [9,10,11,12] , 
               [13,14,15,16]])


#there einsum as well which is very useful in vector multiplication 
#@ used for vecotr maulitplati 

#random numbe generator 
rng = np.random.default_rng()
print(rng.integers(1,7))
#we have randon.uniform (low n high , size )
#we have suffle func as well rng.choice


#we have filtering as well array[condition]
#another filtering = np.where(ages some condition , where on which array and , fill values )
#aggregate function 
print(np.sum(a1))
print(np.mean(a1))
#there is min , max , std , var for variance  , argmin postio and argmax
#there is axis as well that is row for 1 and and column for 0




print(" ")
#broadcasting happens when the rows either matches or one of them is one and then it can be done and it takes the larger dimension values  
arr2d = np.array([[1,2,3,4]])
arr2d1 = np.array([[1] , [2] , [3] , [4]])
print(arr2d * arr2d1)











#comparison operators 
scores = np.array([91 , 55 , 100 , 72 , 84 ])

print(scores >=60)
scores[scores<60]=0
print(scores)






#Element wise arithematic
array1 = np.array([1,2,3])
array2 = np.array([2,4,5])
array3 = array1 * array2
print(array3)
print(array3.ndim)
print(array1+array2)
print(array2-array1)

#maths functions 
print(np.sqrt(a1))
print(np.round(a1))



#scalar arithematic 
#linear alzebra term which just means one term
scalar1 = a1 + 1
scalar2 = a1*3
# power is given by **
print(scalar2)



#slicing in numpy
#the syntax is array[start:end:step]
print(a1[0 : 3 :])
print(a1[2: , 1:3])
print(a1[1])#returns me the respective row at that respective index
print(a1[: , 0])#return me the respective column at that respective index 









print(a.shape)
print("Value", a[1][2][2])#multidimensional indexing
print(a.ndim)#prints dimension
print(type(a))#prints type of array