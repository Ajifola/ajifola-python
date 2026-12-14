# Ajifola Python - Phase 3: Dictionaries

server = {
    "name": "Web Server",
    "ip_address": "192.168.1.10",
    "operating_system": "Linux",
    "status": "Active"
}
print(server["name"])
print(server["ip_address"])

# Adding a new key-value pair

server["location"] = "Lagos"

# Updating an existing value

server["status"] = "Maintenance"

print(server)

# Removing an entry using pop()

server.pop("location")

print("After pop:", server)

# Removing the last inserted entry using popitem()

server.popitem()

print("After popitem:", server)

# Checking if a key exists

print("name" in server)
print("location" in server)

# Counting dictionary entries

print("Total entries:", len(server))

# Looping through dictionary keys

for key in server:
    print(key)

# Looping through dictionary values

for value in server.values():
    print(value)

# Looping through keys and values together

for key, value in server.items():
    print(key, ":", value)

    # Nested dictionaries: Managing multiple servers

servers = {
    "server1": {
        "name": "Web Server",
        "ip": "192.168.1.10",
        "status": "Active"
    },

    "server2": {
        "name": "Database Server",
        "ip": "192.168.1.20",
        "status": "Maintenance"
    }
}

# Accessing nested values

print(servers["server1"]["name"])
print(servers["server2"]["status"])