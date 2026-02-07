file1 = open("Codingal.txt", "r")
file2 = open("codingal;updated.txt", "r")

for line in file1.readlines():
    
    if not line.startwith("June"):
       print(line)

    file2.write(line)

file1.close()
file2.close()      