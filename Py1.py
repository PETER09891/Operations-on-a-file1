file = open("Codingal.txt", "r")
print(f"The content of this file is: \n{file.read()}")
file.close()

file = open("Codingal.txt", "r")
print(f"The content first 4 chairs:\n{file.read(4)}")
file.close()

file = open("Codingal.txt", "a")
file.write