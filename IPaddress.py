import ipaddress


ipadd = input("Enter IP Address and CIDR e.g(192.168.1.1/24): ")

interface = ipaddress.IPv4Interface(ipadd)
        #Accepts ipadd with CIDR

network = interface.network

        #Making it easier cus if not writing it it's gonna be like
        #Subnet Mask: print (interface.network.netmask) 

print (f"IP Address: {interface.ip}")
print (f"Subnet Mask: {network.netmask}")
print (f"Network Address: {network.network_address}")
print (f"Broadcast Address: {network.broadcast_address}")
print(f"Total Usable Hosts:{network.num_addresses - 2}")

   
    