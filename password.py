import os

file_name="password.txt"

def add_password():
    print("\n===Add new password===")
    website=input("Enter the web name:").strip()
    email=input("enter your email:").strip()
    password=input("Enter your new password:").strip()

    with open(file_name,"a", encoding="utf-8") as f:
        f.write(f"{website}|{email}|{password}\n")
        print("Your password saved successfully")

add_password()



def view_password():
    print("\n=== Saved Passwords ===")

    # 1) check if file exists
    if not os.path.exists(file_name):
        print("no password is saved")
        return

    # 2) open file and read ALL lines
    f = open(file_name, "r", encoding="utf-8")
    lines = f.readlines()

    # 3) check if file is empty
    if len(lines) == 0:
        print("no password saved")
        f.close()
        return

    # 4) loop over each line (each saved password)
    for line in lines:
        clean_line = line.strip()
        if clean_line == "":
            continue
        print(clean_line)

    # 5) close file AFTER the loop
    f.close()

view_password()


def menu():
    while True:
        print("\n===password Manager===")
        print("A)Want to Add new password?")
        print("B)Want to view your saved password?")
        print("C)Exit")
        choice=input("Choose any option A/B/C: ").strip().upper()
        if choice == "A":
             add_password()
        elif choice == "B":
             view_password()
        elif choice == "C":
            print("Thank you!!\nVisit again 🙏")
            break
        else:
            print("invalid option choose from #3")
menu()


def search_website():
    print("\n====search website/app=====")
    if not os.path.exists(file_name):
        print("no web/app is finded")
    search_name = input("Enter website/app to search: ").strip().lower()


    f=open(file_name, "r" , encoding='utf-8')
    lines=f.readlines()


    if len(lines) ==0:
        print("no web/app is saved")
        f.close()
        return
    found = False
    for line in lines:
         clean_line = line.strip()
         if clean_line =="":
            continue

    parts = clean_line.split("|")
    website = parts[0].strip().lower()

    if website == search_name:
         print("\nResult found:")
         print(clean_line)
         found = True

    if not found:
        print("Website/app not found.")




    f.close()
search_website()


