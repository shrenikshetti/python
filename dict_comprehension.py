print({ num for num in range(10)}) # {0, 1, 2, 3, 4, 5, 6, 7, 8, 9} - set comprehension.

# convert it to a dict comprhension.

print({ num:num**2 for num in range(10)})
#{0: 0, 1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 6: 36, 7: 49, 8: 64, 9: 81}

# print values are ALWAYS the same.
print({num:45 for num in range(10)})
#{0: 'XYZ', 1: 'XYZ', 2: 'XYZ', 3: 'XYZ', 4: 'XYZ', 5: 'XYZ', 6: 'XYZ', 7: 'XYZ', 8: 'XYZ', 9: 'XYZ'}
d1={} # empty dict
listx=[0,1,2,3,4,5,6,7,8,9]
print(d1.fromkeys(listx,50))

print({num:50 for num in range(10)})


d1={
    'name':"john",
    "age":1234,
}

# nested for loop in dict comprehension
print({k:v for k in d1.keys() for v in d1.values()})

'''
Step1: {name :1234, age: 1234  }


'''
#{'name': 1234, 'age': 1234}

