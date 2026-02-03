def max_consecutive_ones_bitwise(n):
    count = 0
    while n != 0:

        n = n & (n << 1)
        count += 1
    return count

num= 56
print("Input number:", num)
print("longest consecutive 1's length:" ,max_consecutive_ones_bitwise(num))  