def encrypt(text, key):
    text = "".join(c for c in text.upper() if c.isalnum())
    rows = (len(text) + len(key) - 1) // len(key)

    encrypted = []
    index = 0

    for row in range(rows):
        current_row = []
        for col in range(len(key)):
            if index < len(text):
                current_row.append(text[index])
            else:
                current_row.append('X')
            index += 1

        encrypted.append(current_row)

    cipher_text= ""

    for num in range(1, len(key)+1):
        col = key.index(str(num))

        for row in range(rows):
            cipher_text += encrypted[row][col]
    return cipher_text


def decrypt(cipher_text, key, original_length):

    rows = (len(cipher_text) + len(key) - 1) // len(key)

    decrypted = [['' for col in range(len(key))] for row in range(rows)]

    index = 0

    for num in range(1, len(key) + 1):

        col = key.index(str(num))

        for row in range(rows):
    
            decrypted[row][col] = cipher_text[index]
            index += 1

    plain_text = ""

    for row in range(rows):
        for col in range(len(key)):
            plain_text += decrypted[row][col]

    return plain_text[:original_length]

def valid_key(key):
    if len(key) > 1 and sorted(key) == [str(i) for i in range(1, len(key) + 1)]:
        return True
    else:
        return False

def valid_key_dec(text, key):
    if len(text) % len(key) == 0:
        return True
    else:
        return False


print("Hello to Row Transposition Encrytion")

text = input("Enter Text: ")

while True:
    key = input("Enter Key: ")
    if not valid_key(key):
        print("Invalid key")
    else:
        break


while True:
    process = int(input("(1) for encryption, (2) for decyption: "))
    if process == 1:
        print("Encrypted text: ", encrypt(text, key))
        break
    elif process == 2:
        while True:
                if valid_key_dec(text, key):
                    original_length = int(input("Enter Original Text Length: "))

                    print("Decrypted text: ", decrypt(text, key, original_length))
                    exit()
                else:
                    print("text length has to be multile of key length! enter a new key. ")
                    while True:
                        key = input("Enter Key: ")
                        if not valid_key(key):
                            print("Invalid key")
                        else:
                            break
    else:
        print("Wrong input! try again.")