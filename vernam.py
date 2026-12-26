def xor_operation(l1,l2):
    r=[]
    for i in range(len(l1)):
        a=''
        for j in range(8):
            if l1[i][j]==l2[i][j]:
                a+='0'
            else:
                a+='1'
        r.append(a)
    return r
def decimal2octal(l):
    return [oct(decimal_value) for decimal_value in l]

def bin2decimal(l):
    return [int(binary_str, 2) for binary_str in l]

def string_to_ascii(input_string):
    ascii_list = [ord(char) for char in input_string]
    return ascii_list

def ascii_to_binary(ascii_list):
    binary_list = [bin(ascii_val)[2:].zfill(8) for ascii_val in ascii_list]
    return binary_list
#################################################################################""
user_input1 = "SAMMI"
user_input2 = "CLOUD"

ascii1 = string_to_ascii(user_input1)
ascii2 = string_to_ascii(user_input2)

binary1 = ascii_to_binary(ascii1)
binary2 = ascii_to_binary(ascii2)

xor_result = xor_operation(binary1, binary2)

print("  ",ascii1)
print(" ",binary1)
print(">", xor_result,"======",bin2decimal(xor_result))
print(" ", binary2)
print(" ",(ascii2))


