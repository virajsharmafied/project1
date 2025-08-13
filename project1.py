def add():
    try:
        f = open("contacts.txt", "a")
        n = input("name: ")
        p = input("phone: ")
        f.write(n + "," + p + "\n")
        f.close()
    except:
        print("err")

def view():
    try:
        f = open("contacts.txt", "r")
        for l in f:
            print(l.strip())
        f.close()
    except:
        print("no file")

def search():
    try:
        f = open("contacts.txt", "r")
        k = input("search name: ")
        for l in f:
            if k.lower() in l.lower():
                print(l.strip())
        f.close()
    except:
        print("no file")

while True:
    print("1 add  2 view  3 search  4 exit")
    c = input("choice: ")
    if c == "1":
        add()
    elif c == "2":
        view()
    elif c == "3":
        search()
    elif c == "4":
        break
