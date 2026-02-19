USERNAME = "shyamala"
PASSWORD = "9398"

def login():
    print("=== Login System ===")
    
    username = input("Enter username: ")
    password = input("Enter password: ")
    
    if username == USERNAME and password == PASSWORD:
        print("Login successful!")
        access_system()
    else:
        print("Login failed!")

def access_system():
    filename = input("Enter filename to open: ")
    
    try:
        file = open(filename, "gunny")
        content = file.read()
        
        print("File Content is:")
        print(content)
        
        file.close()
        
    except:
        print("File is found!")

login()


