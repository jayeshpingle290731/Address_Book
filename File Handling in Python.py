# Assignment first sending mails from source to destination File
from fileinput import filename

with open("source.txt", 'r') as fp:
    data = fp.readlines()

with open("Destination.txt", 'w') as fk:
    for i in data:
        if i.strip().endswith("@gmail.com"):
            fk.write(i.strip() + "\n")

#Q2 Assignment 03 Need to send seperate data from
# source file to emails file chars file and
# specail chars file

fp = open('source2.txt','r')
data2 = fp.readlines()

fe = open('emails.txt','w')
for k in data2:
    if k.strip().endswith("@gmail.com"):
        fe.write(k.strip()+ "\n")

fc = open('char.txt','w')
for z in data2:
    if z.strip().isalpha():
        fc.write(z.strip() + '\n')

fn = open('nums.txt','w')
for l in data2:
    if l.strip().isnumeric():
        fn.write(l.strip() + '\n')


special_chars = set()

fps = open("source2.txt", 'r')
for line in fps:
    for char in line:
        if not char.isalnum() and not char.isspace():
            special_chars.add(char)

fsp = open('specialchars.txt', 'w')
for ch in sorted(special_chars):
    fsp.write(ch + '\n')

fps.close()
fsp.close()



fp1 = open("sample3.txt", 'r')
data5=fp1.read()

mobilennum=[]
emailrec=[]
other_words=[]
for word in data5.split():
    if word.endswith("@gmail.com"):
        emailrec.append(word)
    elif word.isnumeric():
        mobilennum.append(word)
    else:
        other_words.append(word)
print("Mobile Numbers : ", mobilennum)
print("Email Records : ", emailrec)
print("Other Records : ",other_words)


with open("sample3.txt",'r') as kp:
    data6=kp.read()

    char_s=[]
    special__chars = []
    nums_s = []
    c=0
    sc=0
    n=0
    for char in data6:
        if char.isalnum():
            if char.isalpha():
                c+=1
                char_s.append(char)
            else:
                nums_s.append(char)
                n+=1

        else:
            special__chars.append(char)
            sc+=1
print("numeric and count : ", n , nums_s)
print("alphabets and count : ",c , char_s)
print("Special and Count : " ,sc , special__chars)




fp = open("sample123.txt","w")

data = """
he first statement of the function body can optionally be a string literal; this string literal is the function’s documentation string, or docstring. (More about docstrings can be found in the section Documentation Strings.) There are tools which use docstrings to automatically produce online or printed documentation, or to let the user interactively browse through code; it’s good practice to include docstrings in code that you write, so make a habit of it.

The execution of a function introduces a new symbol table used for the local variables of the function. More precisely, all variable assignments in a function store the value in the local symbol table; whereas variable references first look in the local symbol table, then in the local symbol tables of enclosing functions, then in the global symbol table, and finally in the table of built-in names. Thus, global variables and variables of enclosing functions cannot be directly assigned a value within a function (unless, for global variables, named in a global statement, or, for variables of enclosing functions, named in a nonlocal statement), although they may be referenced.

The actual parameters (arguments) to a function call are introduced in the local symbol table of the called function when it is called; thus, arguments are passed using call by value (where the value is always an object reference, not the value of the object). [1] When a function calls another function, or calls itself recursively, a new local symbol table is created for that call.

A function definition associates the function name with the function object in the current symbol table. The interpreter recognizes the object pointed to by that name as a user-defined function. Other names can also point to that same function object and can also be used to access the function:

"""
fp.write(data)

def data_read(fname):
    fp = open(fname)
    data = fp.read()
    return data.split()
def data_filtering_emails(d):
    emails=[]
    for word in d:
        if word in d:
            if word.endswith("@gmail.com"):
                emails.append(word)
            return emails

def main():
    filename='sample123.txt'
    fdata = data_read(filename)
    emails = data_filtering_emails(fdata)
    print(emails)
if __name__== '__main__':
    main()


with open("python.txt",'r+') as fp:
    data =fp.read()
    fp.write("hello from AI nexus it" + "\n")
    print(data)
print("operation completed")


with open("python.txt","w+") as fp:
    fp.write("Hello from AI")
    print(fp.tell())
    data = fp.read()
    print(data)

