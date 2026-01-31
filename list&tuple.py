# list
ips = ["192.168.1.1", "10.0.0.5"]

ips.append("8.8.8.8")
for ip in ips:
    print("chechking ip:", ip)


ips = ["192.165.1.1", "10.1.1.5"]
ips.append("7.7.7.7")

for ip in ips:
    print("chechking ip:", ip)

    
#tuple

ip, port = ("192.168.1.1", 80)
print(ip)
print(port)

#append

list = [ 1,2,3]
list.append(4)
print(list)

#sort

list = [2,1,3]
list.sort()

print(list.append(4))
print(list.sort())

ports = [443,21,80,22]
ports.sort()
print(ports)

# reverse

list = ['a', 'b','c','d']
list.reverse()
print(list)

# insert

list = [1,2,3,6]
list.insert(4,5)
print(list)

# remove or pop (index)

list = [2,7,3,1]
list.pop(0)
print(list)

