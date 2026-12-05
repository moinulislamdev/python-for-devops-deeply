# for loop


# servers = ["web-01", "web-02", "web-03", "web-04", "web-05"]
# for server in servers:
#     print(server)


# for i in range(10):
#     print(i)

# for i in range(3,10):
#     print(i)

# for i in range(3,10,2):
#     print(i)


# for i in range(10,2,-1):
#     print(i)


# server = {
#     "name": "web-01",
#     "ip": "192.168.1.10",
#     "port": 80,
#     "os": "Ubuntu"
# }

# for key,value in server.items():
#     print(key ," : ", value)
#     print(f"{key} : {value}")


# servers = ["web-01", "db-01", "web-02", "redis-01"]
# for server in servers:
#     if "web" in server:
#         print(server)




# while loop

# number = 1
# while number <= 5:
#     print(number)
#     number+=1


# attempt = 1

# while attempt <= 3:
#     password = input("Enter your password : ")
#     if password == "admin":
#         print("Login successfull")
#         break
#     print("Wrong password")
#     attempt+=1
# print("Timeout")


# server_online = False
# while not server_online:
#     status = input("Is server online or not (yes/no) : ")
#     if status == "yes":
#         server_online = True
#         print("Server is online")
#     else:
#         print("Server is offline")
#         break


# retry = 0

# while retry < 10:
#     print("Checking server...")
#     retry += 1


servers = [
    "web-01",
    "web-02",
    "redis-01",
    "db-01",
    "web-03"
]

# for server in servers:
#     print("Checking ", server)
#     if "db" in server:
#         print("Database server found")
#         break


# for server in servers:
#     if "db" in server:
#         continue
#     print(server)


# for i in range(1,20):
#     if i % 2 == 0:
#         continue
#     print(i)


# for index,value in enumerate(servers, start=1):
#     print(index, value)


# servers = ["web-01", "db-01", "redis-01"]

# ips = ["192.168.1.10", "192.168.1.20", "192.168.1.30"]

# for server,ip in zip(servers,ips):
#     print(server, ip)


numbers = [1, 2, 3, 4, 5]
squares = [number * number for number in numbers]
print(squares)