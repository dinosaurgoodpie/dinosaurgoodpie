### Caesar Encryption

# show the algorithm for encryption and decryption
# then put into a function

# global variable
alphabets = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
# key = int(input("Set the key: "))
# input_letter = input("What is the letter? ").upper()

def encrypt_letter(alphabets, key, input_letter):
    if input_letter in alphabets:
        # find the position of the letter
        pos_before = alphabets.index(input_letter)
        # print(f"pos_before = {pos_before}")

        # add the key to the pos_before to get the new position(pos) 
        pos_after = (pos_before + key) % 26
        # print(f"pos_after = {pos_after}")
        encrypted_letter = alphabets[pos_after]
        # print(encrypted_letter)
        return encrypted_letter
    else:
        return input_letter  # -- whatever character (e.g. space) given is given back

def decrypt_letter(alphabets, key, input_letter):
    if input_letter in alphabets:
        # find the position of the letter
        pos_before = alphabets.index(input_letter)
        # print(f"pos_before = {pos_before}")

        # add the key to the pos_before to get the new position(pos) 
        pos_after = (pos_before - key) % 26
        # print(f"pos_after = {pos_after}")
        encrypted_letter = alphabets[pos_after]
        # print(encrypted_letter)
        return encrypted_letter
    else:
        return input_letter

def encrypt_sentence(alphabets, key, sentence):
    out_encrypt = ""

    # loop through the sentence
    for char in sentence:
        out_encrypt += encrypt_letter(alphabets, key, char)

    return out_encrypt

def decrypt_sentence(alphabets, key, sentence):
    out_decrypt = ""
    for char2 in sentence:
        out_decrypt += decrypt_letter(alphabets, key, char2)

    return out_decrypt
# output = encrypt_letter(alphabets, key, input_letter)
# print(output)

# decrypt = decrypt_letter(alphabets, key, output)
# print(decrypt)
key = None
while True:
    print("------OPTIONS------")
    print("1 = Set Key")
    print("2 = Encrypt")
    print("3 = Decrypt")
    print("4 = Exit")
    qn1 = input("Choose option: ")
    if qn1 == "1":
        key = int(input("What key? "))
    elif qn1 == "2" and key is not None:
        qn2 = input("Enter the sentence you want to encrypt: ").upper()
        outsentence = encrypt_sentence(alphabets, key, qn2)
        print(f"The encrypted sentence is: {outsentence}")
    elif qn1 == "2" and key is None:
        print("Please set the key first. ")
    elif qn1 == "3" and key is not None:
        qn2 = input("Enter the sentence you want to decrypt: ").upper()
        decrypted_sentence = decrypt_sentence(alphabets, key, qn2)
        print(f"The decrypted sentence is: {decrypted_sentence}")
    elif qn1 == "3" and key is None:
        print("Please set the key first. ")
    elif qn1 == "4":
        print("Bye! ")
        break
    else:
        print("Invalid option. Please try again.")



