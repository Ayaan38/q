file = open('Codingal.txt', 'r')
print(file.read())
file.close()
file = open('Codingal.txt', 'r')
print("\n Read in Parts \n")
print(file.read(8))
file.close()
file = open('Codingal.txt', 'a')
file.write(" Hi, I am penguin and I am 1 year old.")
file.close()

file_read = open('Codingal.txt', 'r')
print("File in read mode-")
print(file_read.read())
file_read.close()
file_write = open('Codingal.txt', 'w')
file_write.write(" File in write mode.........")
file_write.write("Hi! I am penguin and I am 1 year old.")
file_write.close()
file_append = open('Codingal.txt', 'a')
file_append.write("\n File in append mode..........")
file_append.write("HI! I AM PENGUIN AND I AM 1 YEAR OLD.")
file_append.close()

file1 = open('Codingal.txt', 'r')
file2 = open('CodingalUpdated.txt', 'a')
for line in file1.readlines():
    if not(line.startswith('Coding')):
        print(line)
        file2.write(line)
file2.close()
file1.close()

fn = open('Codingal.txt', 'r')
fn1 = open('CodingalUpdated.txt', 'a')
cont = fn.readlines()
type(cont)
for i in range(1, len(cont)+1):
    if(i % 2 != 0):
        fn1.write(cont[i-1])
    else:
        pass 
fn1.close()
fn1 = open('CodingalUpdated.txt', 'r')
cont1 = fn1.read()
print(cont1)
fn.close()
fn1.close()