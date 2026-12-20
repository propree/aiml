import sympy as sp 

 #define a functino 
x=sp.Symbol('x')
#comput derivative 
f=x**3-5*x**2-4*x+2

derivative=sp.diff(f)
print(derivative)

#now lets compute the gradient 
#defining a multivariable function 
x,y= sp.symbols('x y')

f=x**5+ 3*y**2+2*x*y + 6 
# now compute the partial derivatives 
grad_x=sp.diff(f,x)
grad_y=sp.diff(f,y)

print("Gradiesnts are  : ")
print("x : ",grad_x)
print("y : ",grad_y)



#implement gradient descent  for linear regression

import numpy as np 
#import the gradeient descent functino 
def gradient_descent(x,y,theta,learning_rate,iterations):
    m=len(y)
    for _ in range (iterations):
        predications=np.dot(x,theta)
        errors=predications-y
        gradients=(1/m)*np.dot(x.T,errors)
        theta-=learning_rate*gradients
    return theta
#this is the sample data
x =np.array([[1,1],[1,2],[1,3]])
y =np.array([2,2.5,3.5])
theta =np.array([0.1,0.1])
learning_rate = 0.1
iterations=1000


#performing the gradient descent
optimized_theta=gradient_descent(x,y,theta,learning_rate,iterations)
print("the optimized Paramaters are : ",optimized_theta)