file_read=open('Coding file.txt' , 'r')
print("File in read mode: ")
print(file_read.read())
file_read.close()

file_write=open('Coding file.txt', 'w')
file_write.write("This is a new line added to the file.")
file_write.write("My name is Shamhan and I am 10 years old.")
file_write.close()

file_append=open('Coding file.txt', 'a')
file_append.write("I am learning python programming.")
file_append.close()