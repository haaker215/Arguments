def cube(num):
    return num*num*num
def dvisible(divisible):
    if divisible % 3 == 0:
        return cube
    else:
        return False
a = dvisible(10)
print(a)