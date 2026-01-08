import os, socket, ipaddress

def local_scan():
    os.system("ip route")

def cidr_scan(cidr):
    for ip in ipaddress.ip_network(cidr, False):
        os.system(f"ping -c1 -W1 {ip} > /dev/null && echo {ip}")

def port_scan():
    h=input("Host: ")
    for p in [21,22,80,443]:
        s=socket.socket(); s.settimeout(1)
        if s.connect_ex((h,p))==0:
            print("Open",p)
        s.close()
