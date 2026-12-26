alpha={i:chr(i + 65) for i in range(26)}
alphabet={'A': 0, 'B': 1, 'C': 2, 'D': 3, 'E': 4, 'F': 5, 'G': 6, 'H': 7, 'I': 8, 'J': 9, 'K': 10,
           'L': 11, 'M': 12, 'N': 13, 'O': 14, 'P': 15, 'Q': 16, 'R': 17, 'S': 18, 'T': 19, 'U': 20,
             'V': 21, 'W': 22, 'X': 23, 'Y': 24, 'Z': 25}

claire="gtn"
cle="OTO"
message=''
d=''
for ch,c in zip(claire,cle):
    if ch==' ':
      message+=' '
      d+=' '
    else:
      L=alphabet[ch.upper()] 
      k=alphabet[c.upper()]
      message+=alpha[(L+k)%26]
      d+=alpha[(L-k)%26]


print("Message En Claire  : ",claire)
print("Message Chiffré    : ",message)
print("-"*50)
print("Message Déchiffré  : ",d)


