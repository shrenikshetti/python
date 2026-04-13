'''
unique to python
highly highly optimized way of coding and thats why these are critical for work as well as for int
list comprehension -> output will always be a list
[itervar/value forloop(think of it as a condition)]
'''

str1="February"
newlist = []
for char in str1:
    newlist.append(char)
print(newlist)

print("========list comprehension=======")

print([ char for char in str1 ])
#print([ "ankit" for char in str1 ])

# print even nos 0-100
print(["even" for i in range(0,11) if i%2==0  ]) #  Think of it as an "AND" condition so both the conditions MUST be TRUE

print([(x1,x2)   for x1 in range(5) if x1%2==0
for x2 in range(5) if x2%2==0])


# for x1 in range(5):
#     if x1%2==0:
#         for x2 in range(5):
#             if x2%2==0:
#                 print(x1,x2)


print([ ("even",i) if i%2==0 else ("odd",i) for i in range(0,11)])  

eg=(x for x in range(5))
print(eg)
#<generator object <genexpr> at 0x103951b40>

