import socket
def passive_recon():
    d=input("Domain: ")
    try:
        print(socket.gethostbyname(d))
    except:
        print("Not found")
