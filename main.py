def reverse_bits(num, bit_size=32):
    reversed_num = 0
    for i in range(bit_size):
        
        reversed_num <<= 1
        
        reversed_num |= (num & 1)

        num >>= 1
    return reversed_num


number = int(input("Enter a number: "))
bit_size = 32 
result = reverse_bits(number, bit_size)
print("Reversed bits number:", result)