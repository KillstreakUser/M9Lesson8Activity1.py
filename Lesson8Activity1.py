input("Set a bit - OR Turns It ON. Press Enter")
print(" 5 =", bin(5)[2:])
print(" 5 | 2 =", 5 | 2, "in binary:", bin(5 | 2)[2:])

input("Zero a bit - AND Turns It OFF. Press Enter")
print(" 7 =", bin(7)[2:])
print(" 7 & 5 =", 7 & 5, "in binary:", bin(7 & 5)[2:])

n = int(input("Enter a number"))
guess = input("Is it a power of 2? (yes/no)")
input("Power of 2 - only 1 bit is ON. Press Enter")
if n > 0 and (n & (n - 1)) == 0:
    print(" ",n,"Binary: ",bin(n)[2:],"is a power of 2, your guess:", guess)
else:
    print(" ", n,"Binary: ",bin(n)[2:],"is NOT a power of 2, your guess:", guess)