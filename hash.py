word=input("Enter a word to hash: ")

data=bytearray(word.encode('utf-8'))
lenOfbit = len(data)*8
data.append(0x80)

while len(data)%64 != 56:
    data.append(0x00)
data+=lenOfbit.to_bytes(8, byteorder='big')

print(len(data))
print(data)




