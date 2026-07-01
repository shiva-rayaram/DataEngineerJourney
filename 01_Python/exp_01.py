# a="python"
# print(id(a))
# print(a)
# a=a+"cource"
# print(id(a))
# print(a)

# x=[1,2,3]
# print(x)
# print(id(x))
# x.append(4)
# print(x)
# print(id(x))

a = [1,2,3]

b = a

print(id(a))
print(id(b))

print(a)
print(b)

a.append(4)

print(a)

print(b)
