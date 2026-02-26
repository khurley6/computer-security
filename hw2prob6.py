
#DES tables
#initial permutation
IP = [58,50,42,34,26,18,10,2,60,52,44,36,28,20,12,4,62,54,46,38,30,22,14,6,64,56,48,40,32,24,16,8,
      57,49,41,33,25,17,9,1,59,51,43,35,27,19,11,3,61,53,45,37,29,21,13,5,63,55,47,39,31,23,15,7]
#final permutation
FP = [40,8,48,16,56,24,64,32,39,7,47,15,55,23,63,31,38,6,46,14,54,22,62,30,37,5,45,13,53,21,61,29,
      36,4,44,12,52,20,60,28,35,3,43,11,51,19,59,27,34,2,42,10,50,18,58,26,33,1,41,9,49,17,57,25]
#expansion permutation (converting from 32 bits to 48 bits)
E  = [32,1,2,3,4,5,4,5,6,7,8,9,8,9,10,11,12,13,12,13,14,15,16,17,
      16,17,18,19,20,21,20,21,22,23,24,25,24,25,26,27,28,29,28,29,30,31,32,1]
#p-box permutation
P  = [16,7,20,21,29,12,28,17,1,15,23,26,5,18,31,10,2,8,24,14,32,27,3,9,19,13,30,6,22,11,4,25]
#pc-1 permutation (from 65 to 56 bits)
PC1 = [57,49,41,33,25,17,9,1,58,50,42,34,26,18,10,2,59,51,43,35,27,19,11,3,60,52,44,36,
       63,55,47,39,31,23,15,7,62,54,46,38,30,22,14,6,61,53,45,37,29,21,13,5,28,20,12,4]
#pc-2 permutatuin (from 56 to 48 bits)
PC2 = [14,17,11,24,1,5,3,28,15,6,21,10,23,19,12,4,26,8,16,7,27,20,13,2,
       41,52,31,37,47,55,30,40,51,45,33,48,44,49,39,56,34,53,46,42,50,36,29,32]
#shifts
SHIFTS = [1,1,2,2,2,2,2,2,1,2,2,2,2,2,2,1]
#s-boxes
SBOX = [
#S1
[[14,4,13,1,2,15,11,8,3,10,6,12,5,9,0,7],
 [0,15,7,4,14,2,13,1,10,6,12,11,9,5,3,8],
 [4,1,14,8,13,6,2,11,15,12,9,7,3,10,5,0],
 [15,12,8,2,4,9,1,7,5,11,3,14,10,0,6,13]],
#S2
[[15,1,8,14,6,11,3,4,9,7,2,13,12,0,5,10],
 [3,13,4,7,15,2,8,14,12,0,1,10,6,9,11,5],
 [0,14,7,11,10,4,13,1,5,8,12,6,9,3,2,15],
 [13,8,10,1,3,15,4,2,11,6,7,12,0,5,14,9]],
#S3
[[10,0,9,14,6,3,15,5,1,13,12,7,11,4,2,8],
 [13,7,0,9,3,4,6,10,2,8,5,14,12,11,15,1],
 [13,6,4,9,8,15,3,0,11,1,2,12,5,10,14,7],
 [1,10,13,0,6,9,8,7,4,15,14,3,11,5,2,12]],
#S4
[[7,13,14,3,0,6,9,10,1,2,8,5,11,12,4,15],
 [13,8,11,5,6,15,0,3,4,7,2,12,1,10,14,9],
 [10,6,9,0,12,11,7,13,15,1,3,14,5,2,8,4],
 [3,15,0,6,10,1,13,8,9,4,5,11,12,7,2,14]],
#S5
[[2,12,4,1,7,10,11,6,8,5,3,15,13,0,14,9],
 [14,11,2,12,4,7,13,1,5,0,15,10,3,9,8,6],
 [4,2,1,11,10,13,7,8,15,9,12,5,6,3,0,14],
 [11,8,12,7,1,14,2,13,6,15,0,9,10,4,5,3]],
#S6
[[12,1,10,15,9,2,6,8,0,13,3,4,14,7,5,11],
 [10,15,4,2,7,12,9,5,6,1,13,14,0,11,3,8],
 [9,14,15,5,2,8,12,3,7,0,4,10,1,13,11,6],
 [4,3,2,12,9,5,15,10,11,14,1,7,6,0,8,13]],
#S7
[[4,11,2,14,15,0,8,13,3,12,9,7,5,10,6,1],
 [13,0,11,7,4,9,1,10,14,3,5,12,2,15,8,6],
 [1,4,11,13,12,3,7,14,10,15,6,8,0,5,9,2],
 [6,11,13,8,1,4,10,7,9,5,0,15,14,2,3,12]],
#S8
[[13,2,8,4,6,15,11,1,10,9,3,14,5,0,12,7],
 [1,15,13,8,10,3,7,4,12,5,6,11,0,14,9,2],
 [7,11,4,1,9,12,14,2,0,6,10,13,15,3,5,8],
 [2,1,14,7,4,10,8,13,15,12,9,0,3,5,6,11]]
]

#helping functions

def apply_table(data, table):
    return [data[i-1] for i in table]

def rotate_left(block, amount):
    return block[amount:] + block[:amount]

def xor_bits(a, b):
    return [i ^ j for i, j in zip(a, b)]

def to_bits(binary_string):
    return [int(x) for x in binary_string]

def bits_to_string(bits):
    return ''.join(str(x) for x in bits)

def bits_to_ascii(bits):
    return ''.join(
        chr(int(bits_to_string(bits[i:i+8]), 2))
        for i in range(0, len(bits), 8)
    )

#schedule key
def build_subkeys(master_key):
    reduced_key = apply_table(master_key, PC1)
    left, right = reduced_key[:28], reduced_key[28:]

    subkeys = []

    for shift in SHIFTS:
        left = rotate_left(left, shift)
        right = rotate_left(right, shift)
        combined = left + right
        subkeys.append(apply_table(combined, PC2))

    return subkeys

#f-function
def feistel_function(right_half, subkey):

    expanded = apply_table(right_half, E)
    mixed = xor_bits(expanded, subkey)

    output = []

    for box_index in range(8):
        chunk = mixed[box_index*6:(box_index+1)*6]

        row = (chunk[0] << 1) + chunk[5]
        col = int(bits_to_string(chunk[1:5]), 2)

        value = SBOX[box_index][row][col]

        output.extend([(value >> (3 - bit)) & 1 for bit in range(4)])

    return apply_table(output, P)

#DES bulk 

def run_des(block, subkeys, decrypt=True):

    permuted = apply_table(block, IP)

    left = permuted[:32]
    right = permuted[32:]

    key_order = subkeys[::-1] if decrypt else subkeys

    for round_number in range(16):

        f_val = feistel_function(right, key_order[round_number])
        next_right = xor_bits(left, f_val)

        left = right
        right = next_right

        print(f"\nRound {round_number+1}")
        print("f output:", bits_to_string(f_val))
        print("L:", bits_to_string(left))
        print("R:", bits_to_string(right))

    final_block = apply_table(right + left, FP)
    return final_block

#main execution with input from problem
if __name__ == "__main__":

    ciphertext = "1100101011101101101000100110010101011111101101110011100001110011"
    key = "0100110001001111010101100100010101000011010100110100111001000100"

    cipher_bits = to_bits(ciphertext)
    key_bits = to_bits(key)

    subkeys = build_subkeys(key_bits)

    print("\nGenerated 16 Round Keys:")
    for idx, k in enumerate(subkeys):
        print(f"K{idx+1:02d}:", bits_to_string(k))

    plaintext_bits = run_des(cipher_bits, subkeys, decrypt=True)

    print("\nFinal Plaintext (Binary):")
    print(bits_to_string(plaintext_bits))

    print("\nFinal Plaintext (ASCII):")
    print(bits_to_ascii(plaintext_bits))
