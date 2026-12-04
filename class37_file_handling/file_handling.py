# ! File operations
# open ==> read/write ==> close

#? one

# f = open("class37_file_handling/data.txt") #* open
# content = f.read()                         #* read
# f.close()                                  #* close
# print(content)                             #* print


#? two (tokens for each file descripter)
# f1 = open("data.txt")
# f2 = open("data.txt")
# f3 = open("data.txt")
# print(f1.fileno(), f2.fileno(), f3.fileno())

# f2.close()
# f4 = open("data.txt")
# print(f4.fileno())

# f1.close()
# f5 = open("data.txt")
# print(f5.fileno())


#! traditional vs python method
#? traditional
# f1 = open("data.txt")
# c = f1.read()

#? modern
# with open("data.txt") as f:
#     content = f.read()
#     print(f.fileno())
#             #* file is automatically closed here - even if an error happened

# print(content)
# f1.close()
# print(f.closed, f1.closed)


#! readlines()
#? each line as a string inside a list
# with open("data.txt") as f:
#     lines = f.readlines()
#     print(lines)


#! buffered reading - for bigger files
# with open("data.txt") as f:
#     for line in f:
#         print(line)




# students = {}

# saved = open("data.txt")

# for line in saved:
#     roll, name = line.strip().split(",")
#     students[roll] = name

# saved.close()

#?–––––––––––––––––––––––––

# while True:
#     roll = input("roll number (blank to exit)")
#     if roll == "":
#         break
    