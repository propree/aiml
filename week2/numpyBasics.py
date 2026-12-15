import numpy as np
arr= np.array([[1,2,3],[4,5,6]])
print(arr)

pree=np.array([1,2,3,4,5])
print(pree)

main=[[1,2,3],[4,5,6]]
print(main) # this is similar to the list of python but the difference is that numpy array is more efficient and faster than the list of python



print(arr.ndim)  # to check the dimesion -> 2
print(arr.shape) # rows and cols -> 2,3
print(arr.size)  # total number of elements -> 6
print(arr.dtype) # data type of the elements -> int64 commonly  