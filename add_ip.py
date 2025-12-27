file=open("ip_file.txt")
total = {}
#print(file.readline())
for line in file.readlines():
    
    ip, value=line.split(":")
    print(line)
    
    value = int(value)
    total[ip] = total.get(ip, 0) + value

for ip, total in total.items():
    print(f"{ip} = {total}")

file.close()
