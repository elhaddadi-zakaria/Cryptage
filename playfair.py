def getPosition(char):
    for i in range(5):
        for j in range(5):
            if char.upper()==key[i][j]:
                return (i,j)

lettre="TS"
l=lettre[0]
e=lettre[1]


key=[["C","R","Y","P","T"],
     ["O","G","A","F","I"],
     ["E","B","D","H","J"],
     ["K","L","M","N","Q"],
     ["S","U","V","X","Z"]
     ]
if getPosition(l)[0]==getPosition(e)[0]:
    print("Cipher :",key[getPosition(l.upper())[0]][(getPosition(l.upper())[1]+1)%5]+
                    key[getPosition(e.upper())[0]][(getPosition(e.upper())[1]+1)%5]
          )
elif getPosition(l)[1]==getPosition(e)[1]:
    print("Same Column")
else:
    print("Chiffre :",key[getPosition(l.upper())[0]][getPosition(e.upper())[1]]+
                key[getPosition(e.upper())[0]][getPosition(l.upper())[1]]
    )



