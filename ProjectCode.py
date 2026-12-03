def encrypt(text, key):
    rows = (len(text) + len(key) - 1) // len(key)

    encrypted = []
    index = 0

    for row in range(rows):
        current_row = []
        for col in range(len(key)):
            if index < len(text):
                current_row.append(text[index])
            else:
                current_row.append('x')
            index += 1

        encrypted.append(current_row)

    cipher_text= ""

    for num in range(1, len(key)+1):
        col = key.index(str(num))

        for row in range(rows):
            cipher_text += encrypted[row][col]
    return cipher_text


text = input("Enter Text: ")
key = input("Enter Key: ")

print(encrypt(text, key))