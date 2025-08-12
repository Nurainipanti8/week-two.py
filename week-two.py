#create empty list
my_list=[]
print(my_list)
#Appending to the list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
print(my_list)
#inserting to the list
my_list[1]=15
print(my_list)
#expanding my_list with other list
list=[50,60,70]
my_list.extend(list)
print(my_list)
#Remove the last element from my_list
del my_list[6]
print(my_list)
#sort my_list in ascending order
my_list.sort()
print(my_list)
#find and print the index of the value 30 in my_list
z=my_list.index(30)
print(z)