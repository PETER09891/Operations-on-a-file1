file_read = open("Codingal.txt", "r")
print("Read Lines -")
print(file_read.readline())
print(file_read.readline())
print(file_read.readline())
file_read.close()


file_append = open('codingal.txt', 'a')
file_append.writelines("\n File in append mode ....")
file_append.writelines("\n Hi! I am Peter. I am learning file handling. This is Codingal")
file_append.close()