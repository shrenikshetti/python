'''
PEP 255 - Generators
This is a sure shot int q even if you hint that you are aware of code optimization.
Its an iterator, BUT ONLY ITERATE OVER "ONCE".
Generate - Request "a" value  ONly ONCE you can request it.
Generators DO NOT save the values on the perm or heap memory and generate the values ONCE on the fly(during runtime)using the temp memory.
These are v powerful concepts and saves tons of memory if used RIGHT.

they are also called "lazy iterators". Why lazy becoz they only run ONCE.

They are applicable to both functions and classes.

How do we create those?
a. tuple comprehension
eg=(x for x in range(5))
print(eg)
#<generator object <genexpr> at 0x103951b40>
b. Function -> convert it into generator by following:
Take any functon and you can convert it into a generator function simply by putting a "yield" (reserved keyword) and when you call the function call using "next()"

eg
def myFunc():
    for i in range(10):
        print(i)

Convert the above fun to a gnerator. how?
def myFunc():
    for i in range(10):
        yield # Generate the data when requested - but only ONCE.
        print(i)

next() # request the data

'''

eg=(x for x in range(5)) # (0,1,2,3,4)
#print(eg) # <generator object <genexpr> at 0x10411db40>  stores the tuple comprehension - (0,1,2,3,4)


print(next(eg))
print(next(eg))
print(next(eg))
print(next(eg))
print(next(eg))
#print(next(eg))

# for x in range(5):
#     print(x)

print("===========Second way using generator function========")


def getGenValues(num):
    for i in range(num):
        print(i)
        yield # <class 'generator'> the function becomes a generator function.
        # yield expression. it basically yields to an internal dunder method __iter__ ---> calls internally the __next__ ---> calling next()
        

print(getGenValues(5)) # <generator object getGenValues at 0x1043ae9b0>
print(type(getGenValues(5)))
next(getGenValues(5))
next(getGenValues(5))
next(getGenValues(5))