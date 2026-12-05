# get(), keys(), values(), items(), update(), pop(), popitem(), setdefault(), copy(), clear()

# server = {
#     "name": "web-01",
#     "ip": "192.168.1.10",
#     "port": 22,
#     "os": "Ubuntu",
#     "status": "running"
# }

# print(server)
# print(type(server))

# print(server["name"])
# print(server["ip"])
# print(server["port"])

# print(server.get("name"))
# print(server.get("type", "Unknown"))


# print(server.keys())
# print(server.values())
# print(server.items())

# server.update({
#     "type" : "mirco.2x",
#     "cloud" : "AWS",
#     "port" : 47
# })

# print(server)

# server.pop("port")
# server.popitem()
# server.popitem()

# server.setdefault("type", "micro-tx2")

# new_server = server.copy()
# new_server.clear()

# print(new_server)


# for key,value in server.items():
#     print(f"{key} : {value}")


# servers = {
#     "web-01": "192.168.1.10",
#     "web-02": "192.168.1.20",
#     "db-01": "192.168.1.30"
# }

# for val in servers.values():
#     print(val)


# servers = {
#     "web-01": "running",
#     "web-02": "stopped",
#     "db-01": "running",
#     "redis-01": "stopped"
# }

# for key,value in servers.items():
#     if(value != "running"):
#         print(f"{key} : {value}")



# servers = {

#     "web-01": {
#         "ip": "192.168.1.10",
#         "port": 80,
#         "status": "running"
#     },

#     "web-02": {
#         "ip": "192.168.1.20",
#         "port": 80,
#         "status": "stopped"
#     },

#     "db-01": {
#         "ip": "192.168.1.30",
#         "port": 3306,
#         "status": "running"
#     }

# }

# print(servers["web-01"]["ip"])

# print(servers["db-01"]["status"])


# for server_name, config in servers.items():

#     print("Server:", server_name)
#     print("IP:", config["ip"])
#     print("Port:", config["port"])
#     print("Status:", config["status"])

#     print("----------------")


# servers = {"web-01", "web-02"}

# servers.add("db-01")
# servers.update(["db-01", "redis-01"])
# servers.remove("web-02")
# servers.discard("web-01")
# removed_server = servers.pop()
# servers.clear()
# new_servers = servers.copy()

# print(new_servers)


# DevOps + Cloud Engineering Real-Life Examples

# servers = {
#     "web-01": {
#         "ip": "10.0.0.1",
#         "status": "running"
#     },
#     "web-02": {
#         "ip": "10.0.0.2",
#         "status": "stopped"
#     },
#     "db-01": {
#         "ip": "10.0.0.3",
#         "status": "running"
#     }
# }

# for server,config in servers.items():
#     if config["status"] == "running":
#         print(f"{server} : {config["status"]}")


# config = {
#     "APP_ENV": "production",
#     "APP_DEBUG": False,
#     "DB_HOST": "localhost",
#     "DB_PORT": 3306,
#     "CACHE_DRIVER": "redis"
# }

# for key, value in config.items():
#     print(f"{key}={value}")


# ip_addresses = [
#     "192.168.1.10",
#     "192.168.1.20",
#     "192.168.1.10",
#     "192.168.1.30",
#     "192.168.1.20"
# ]

# unique_ips = set(ip_addresses)
# print(len(unique_ips))
# print(len(ip_addresses))
# print(unique_ips)


# server_1 = {"nginx", "docker", "git", "python"}

# server_2 = {"nginx", "docker", "mysql", "redis"}

# common = server_1 & server_2

# print("Common packages:", common)

# missing_in_server_2 = server_1 - server_2

# print("Missing in server 2:", missing_in_server_2)


region_1 = {
    "ec2-01",
    "ec2-02",
    "s3-bucket-01"
}

region_2 = {
    "ec2-01",
    "ec2-03",
    "s3-bucket-02"
}

all_resources = region_1 | region_2

print("All Resources:", all_resources)

common_resources = region_1 & region_2

print("Common Resources:", common_resources)