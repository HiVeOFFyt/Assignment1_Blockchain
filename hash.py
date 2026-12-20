MASK = 0xFFFFFFFF
def rotr(x, n): # 1 function to rotate right. x is number to rotate and n is number of bits to rotate.
    return ((x >> n) | (x << (32 - n))) & MASK 
def shr(x, n): # 2 function to just shift right
    return (x >> n) & MASK
def ch(x, y, z): # 3 function to choice 
    return (x & y) ^ (~x & z)
def maj(x, y, z): # 4 function finds majority of 0 and 1 and writes down frequent one
    return (x & y) ^ (x & z) ^ (y & z)
def big_sigma0(x):  
    return rotr(x, 2) ^ rotr(x, 13) ^ rotr(x, 22)
def big_sigma1(x):
    return rotr(x, 6) ^ rotr(x, 11) ^ rotr(x, 25)
def sigma0(x):
    return rotr(x, 7) ^ rotr(x, 18) ^ shr(x, 3)
def sigma1(x):
    return rotr(x, 17) ^ rotr(x, 19) ^ shr(x, 10)


H_INIT = [
    0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, # Starter values for hash H. 8 words by 32 bits. FIPS 180-4, 5.3.3
    0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19
]

K = [
    0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
    0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
    0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da, # Constants K. 64 words by 32 bits. FIPS 180-4 4.2.2
    0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
    0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
    0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
    0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
    0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2
]


def sha256(text):
    H = H_INIT.copy() # copy of starter values for every call
    data=bytearray(text.encode('utf-8')) # bytearray - makes it changeable list. word.encode('utf-8') - converts the string to bytes using utf-8 encoding. 
    lenOfbit = len(data)*8 # counts number of bits. F.E, if the word is "hello", len(data) will be 5, and lenOfbit will be 40.
    data.append(0x80) # It's a padding bit. 0x80 is 10000000 in binary, which is the first bit of padding.

    while len(data)%64 != 56: # fills array with zeros till length of data is 56 bytes. 64 bytes is the block size for SHA-256, and 56 bytes is the length of the message before adding the length of the message in bits.
     data.append(0x00) # adding bytes of zeros to the end until the length of the data is 56 bytes. 
    data+=lenOfbit.to_bytes(8, byteorder='big') # adds length of word in bites. Islam = 40 bits but 0x28 in hex. 00 00 00 00 00 00 28 in bytes. to_bytes(8, byteorder='big') - converts the integer to bytes using big-endian byte order.
    for i in range(0, len(data), 64): # cycle goes by all data with step 64 byte. F.E Islam will be only one iteration. 
        block = data[i : i + 64] #cuts current slice exactly in 64 bytes 
        W = [0] * 64

        for t in range(16): # cycle fo first 16  words
            W[t] = int.from_bytes(block[t * 4 : t * 4 + 4], byteorder='big')

        for t in range(16, 64): #cycle for remaining 48 words
            W[t] = (sigma1(W[t - 2]) + W[t - 7] + sigma0(W[t - 15]) + W[t - 16]) & MASK

        a, b, c, d, e, f, g, h = H

        for t in range(64): # main cycle of mixing, executes 64 times for current block
            T1 = (h + big_sigma1(e) + ch(e, f, g) + K[t] + W[t]) & MASK 
            T2 = (big_sigma0(a) + maj(a, b, c)) & MASK

            h = g
            g = f
            f = e
            e = (d + T1) & MASK
            d = c
            c = b
            b = a
            a = (T1 + T2) & MASK

        H[0] = (H[0] + a) & MASK # after all 64 rounds adds final ones
        H[1] = (H[1] + b) & MASK
        H[2] = (H[2] + c) & MASK
        H[3] = (H[3] + d) & MASK
        H[4] = (H[4] + e) & MASK
        H[5] = (H[5] + f) & MASK
        H[6] = (H[6] + g) & MASK
        H[7] = (H[7] + h) & MASK

    return "".join(f"{x:08x}" for x in H) # merges 8 pieces by 8 symbols in one line in length 64 hex symbols

if __name__ == "__main__":
 word = input("Enter a word to hash: ")
 print(sha256(word))




