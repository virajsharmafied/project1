import time

def dep():
    try:
        n = input("name: ")
        a = input("acc no: ")
        amt = float(input("amt: "))
        d = []
        f = open("customers.txt", "r")
        for l in f:
            nm,ac,bal = l.strip().split(",")
            if ac == a:
                bal = str(float(bal) + amt)
            d.append([nm,ac,bal])
        f.close()
        f = open("customers.txt", "w")
        for x in d:
            f.write(",".join(x) + "\n")
        f.close()
        t = open("transactions.txt", "a")
        t.write(f"{time.ctime()} deposit {amt} acc {a}\n")
        t.close()
    except:
        print("err")

def wd():
    try:
        a = input("acc no: ")
        amt = float(input("amt: "))
        d = []
        f = open("customers.txt", "r")
        for l in f:
            nm,ac,bal = l.strip().split(",")
            if ac == a and float(bal) >= amt:
                bal = str(float(bal) - amt)
            d.append([nm,ac,bal])
        f.close()
        f = open("customers.txt", "w")
        for x in d:
            f.write(",".join(x) + "\n")
        f.close()
        t = open("transactions.txt", "a")
        t.write(f"{time.ctime()} withdraw {amt} acc {a}\n")
        t.close()
    except:
        print("err")

while True:
    print("1 dep  2 wd  3 exit")
    c = input("choice: ")
    if c == "1":
        dep()
    elif c == "2":
        wd()
    elif c == "3":
        break
