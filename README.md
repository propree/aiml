# aiml
arr = [10, 20, 30, 40]

1. Adding elements
Method	Purpose	Example	Result
append(x)	Add at end	arr.append(50)	[10,20,30,40,50]
insert(i,x)	Add at index	arr.insert(1,15)	[10,15,20,30,40]
extend(iterable)	Add multiple elements	arr.extend([50,60])	[10,20,30,40,50,60]

2. Removing elements
Method	Purpose	Example	Result
pop()	Remove and return last element	arr.pop()	Removes 40
pop(i)	Remove and return at index	arr.pop(1)	Removes 20
remove(x)	Remove first matching value	arr.remove(20)	Removes 20
clear()	Remove everything	arr.clear()	[]
del	Delete element or slice	del arr[1]	Removes index 1
del	Delete entire list variable	del arr	Variable deleted

3. Searching and counting
Method	Purpose	Example
index(x)	Find first index of value	arr.index(30) → 2
count(x)	Count occurrences	arr.count(20) → 1
in	Check existence	20 in arr → True
not in	Check absence	50 not in arr → True

4. Sorting and reversing
Method	Purpose	Example
sort()	Sort ascending (modifies original)	arr.sort()
sort(reverse=True)	Sort descending	arr.sort(reverse=True)
reverse()	Reverse order (modifies original)	arr.reverse()
sorted(arr)	Return a new sorted list	new = sorted(arr)
reversed(arr)	Return a reverse iterator	list(reversed(arr))

5. Copying lists
Method	Purpose	Example
copy()	Shallow copy	new = arr.copy()
list()	Create a new list	new = list(arr)
[:]	Shallow copy using slicing	new = arr[:]

6. Useful built-in functions
Function	Purpose	Example
len()	Number of elements	len(arr) → 4
max()	Largest element	max(arr) → 40
min()	Smallest element	min(arr) → 10
sum()	Sum of elements	sum(arr) → 100
any()	True if at least one element is truthy	any([0,1,0]) → True
all()	True if all elements are truthy	all([1,2,3]) → True