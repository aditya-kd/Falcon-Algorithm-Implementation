def string_to_binary(s):
    return ''.join(format(ord(char), '08b') for char in s)
# file_names = ['./DataFiles/msg16kb.txt', './DataFiles/msg64kb.txt', 'msg128kb.txt', 'msg256kb.txt', 'msg512kb.txt', 'msg1024kb.txt']
import pickle
size = 16
while (size <= 1024): 
    file_name = "./DataFiles/msg" + str(size) + 'kb.txt'
    print("File name: ", file_name)
    file = open(file_name, 'r')
    data = file.read()
    print(string_to_binary(data))
    # Encryption program

    
    size * 2 






