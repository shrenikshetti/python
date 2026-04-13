'''
Time complexity - refers to the efficiency of your algorithm(your code) in terms of execution time.
random person  -> write a code to generate random x people (you can get this using input) data from across the world, who are from diff regions and countries.
range(10)


'''

import random, time 

regions   =   ["Asia", "Europe", "NA", "Africa"]
countries =   ["India","Norway", "USA", "SAfrica"]

num=15 # later change it to input()
print("=========Regular function way========")


def people_list_func(num):
    results=[] # for creation a list of dictionary - Person{}
    for i in range(num):
        person = {
            'id': random.randint(1,101), # count+=1
            'region': random.choice(regions),
            'country': random.choice(countries),
        }
        results.append(person)
    return results

# res=people_list_func(num)
# print(res)

print("====Generator way=======")

def people_generator(num):
    for i in range(num):
        person = {
            'id': random.randint(1,101),
            'region': random.choice(regions),
            'country': random.choice(countries),
        }
        yield person


#print(type(people_generator(num)))
# print(next(people_generator(num)))
# print(next(people_generator(num)))
# print(next(people_generator(num)))
# print(next(people_generator(num)))
# print(next(people_generator(num)))




print("===========Time taken for the regular function =========")
t1=time.perf_counter() # time - 10:13:56
people_list_func(num) # - 60 seconds
t2=time.perf_counter() # time - 10:14:56   ... this is just for explanation - not exactly how perf_counter() works - hear the video for the same.


print("===========Time taken for the Generator function =========")
t3=time.perf_counter()
for i in range(num):
    next(people_generator(num))
t4=time.perf_counter()

print("Time taken with the regular function way is :", t2-t1 )
print("Time taken with the Generator function way is :", t4-t3 )

'''
Time taken with the regular function way is :   2.16667540371418e-05
Time taken with the Generator function way is : 1.5083234757184982e-05

'''

#print(dir())