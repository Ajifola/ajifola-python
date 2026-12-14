# Ajifola Python - Phase 3: Nested Data Structures

servers = [
    {
        "name": "Web Server",
        "ip": "192.168.1.10",
        "status": "Active"
    },
    {
        "name": "Database Server",
        "ip": "192.168.1.20",
        "status": "Offline"
    },
    {
        "name": "Backup Server",
        "ip": "192.168.1.30",
        "status": "Active"
    }
]

print(servers[0]["name"])
print(servers[1]["status"])

# Loop through all servers

for server in servers:
    print("Server:", server["name"])
    print("IP Address:", server["ip"])
    print("Status:", server["status"])
    print("----------------------")

# Filtering active servers

for server in servers:
    if server["status"] == "Active":
        print("Active server:", server["name"])

        # Counting server statuses

active_count = 0
offline_count = 0

for server in servers:
    if server["status"] == "Active":
        active_count += 1
    elif server["status"] == "Offline":
        offline_count += 1

print("Total active servers:", active_count)
print("Total offline servers:", offline_count)

# Adding a new server

new_server = {
    "name": "Monitoring Server",
    "ip": "192.168.1.40",
    "status": "Active"
}

servers.append(new_server)

print("\nUpdated server inventory:")

for server in servers:
    print(server["name"], "-", server["status"])

print("Total servers:", len(servers))

# Updating a server's status

servers[1]["status"] = "Active"

print("\nAfter updating Database Server:")

for server in servers:
    print(server["name"], "-", server["status"])


# Removing a server

servers.pop(2)

print("\nAfter removing Backup Server:")

for server in servers:
    print(server["name"], "-", server["status"])

print("Total servers:", len(servers))

# Final infrastructure summary

active_count = 0
offline_count = 0

for server in servers:
    if server["status"] == "Active":
        active_count += 1
    elif server["status"] == "Offline":
        offline_count += 1

print("\n===== AJIFOLA INFRASTRUCTURE SUMMARY =====")
print("Total servers:", len(servers))
print("Active servers:", active_count)
print("Offline servers:", offline_count)
print("==========================================")