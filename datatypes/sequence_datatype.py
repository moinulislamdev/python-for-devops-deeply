# type(), append(), insert(), extend(), remove(), pop(), clear(), sort(), reverse(), index(), count(), copy(), len(), list(), tuple()


# List create
servers = ["web-01", "web-02", "db-01"]
# print(servers)
# print(type(servers))

# Insert new items at last     শেষে নতুন item যোগ করা
servers.append("web-03")
servers.append("web-04")
# print(servers)

# Insert new items in a position     নির্দিষ্ট position-এ item যোগ করা
servers.insert(3,"web-5")
# print(servers)

# Insert multiples items in a list     একাধিক item যোগ করা
servers.extend(["web-5","web-6","web-7","web-8"])
# print(servers)

# Remove item from a list  নির্দিষ্ট value Remove করা
servers.remove("web-6")
# print(servers)

# Remove item from a list index wise     index অনুযায়ী item Remove করা
servers.pop(1)
# print(servers)

# সব item Remove করা
# servers.clear()
# print(servers)

# List Sort করা
numbers = [50, 10, 40, 20, 30]
numbers.sort()
# print(numbers)

# Descending order
numbers.sort(reverse=True)
# print(numbers)

# List-এর order উল্টানো
# servers.reverse()
# print(servers)

# কোনো item-এর index খুঁজে বের করা
# print(servers.index("web-5"))
# print(servers)

# কোনো item কতবার আছে
# print(servers.count("web-5"))
# print(servers)

# List-এর copy তৈরি করা    Original List পরিবর্তন হবে না।
new_servers = servers.copy()
# print(new_servers)

# print(len(new_servers))




### Tuples

server_config = ("192.168.1.10", 22, "Ubuntu")
# print(type(server_config))
# print(server_config)

# print(server_config.count(22))
# print(server_config[0])
# print(server_config[-3])
# print(len(server_config))
# print(server_config.index("Ubuntu"))


# Slicing list
# print(servers)
# print(servers[1:4])
# print(servers[:7])
# print(servers[7:])
# print(servers[2:-2])


# print(type(servers))
# print(tuple(servers))
# print(type(server_config))
# print(list(server_config))