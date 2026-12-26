def xor(l1,l2):
    a=''
    for i,j in zip(l1,l2):
        if i==j:
            a+='0'
        else:
            a+='1'
    return a

bi=xor('00011110','00010101')
print("decimale :",int(bi,2))
print("*"*50)
print("decimale :",int(xor(bin(35)[2:].zfill(8),'00001010'),2))