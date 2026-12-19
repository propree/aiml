
print("hello world its preetesh again ")

import numpy as np

A=np.array([[1,2],[3,4]])
B=np.array([[6,2],[8,9]])

#addition

print("Addition is \n",A+B)
print("subt is \n",A-B)

#scaler multiplicatn
print("Scaler multiplication is ",3*A)

#lets calculate determinant and inverse

P=np.array([[1,2,4],[4,5,3],[6,7,8]])
determinantt= np.linalg.det(P)
inverse =np.linalg.inv(P)
print("Determinant is : ", determinantt, "inverse is : ",inverse)


#i need to comput eigenvalues and eigen vectors

C=np.array([[1,2,4],[5,6,7],[6,2,3]])
egiVal,eigVec=np.linalg.eig(C)
print("eigen values : " ,egiVal)
print("\neigen vectors : ",eigVec)


# now lets perform the singular value decomposition i.e svd
M=np.array([[6,4,3],[6,4,6],[6,4,3]]);
U,S,Vt=np.linalg.svd(M)
print("U:\n",U)
print("singular values:\n",S)
print("V Transpose :\n",Vt)

#now i hva to reconstruct a matrix
Sigma=np.zeros((3,3))
np.fill_diagonal(Sigma,S)
reconstructed= U @ Sigma @Vt
print ("The reconstructed matrix is : -", reconstructed)