import random

# base servers for the simulation [cite: 37, 38]
servers = ["server1", "server2", "server3"]

# round robin
rr_index = 0

def round_robin():
    global rr_index
    # Assign the current server [cite: 43]
    server = servers[rr_index]
    # Update index to point to the next server [cite: 44]
    rr_index = (rr_index + 1) % len(servers)
    return server

# weighted round robin
# define weighted servers as (Name, Weight) [cite: 50, 51]
weighted_servers = [("Server1", 3), ("Server2", 1), ("Server3", 2)]
weighted_list = []

# expand servers based on weight [cite: 54, 55]
for name, weight in weighted_servers:
    weighted_list.extend([name] * weight)

wrr_index = 0

def weighted_round_robin():
    global wrr_index
    # Apply round robin logic on the expanded weighted_list [cite: 56]
    server = weighted_list[wrr_index]
    wrr_index = (wrr_index + 1) % len(weighted_list)
    return server

# least connection
# initialize connection counts for each server [cite: 58, 59, 64, 65, 66]
conn_counts = {
    "Server1": 0,
    "Server2": 0,
    "Server3": 0
}

def least_connections():
    # find the server with the minimum active connections [cite: 69]
    selected_server = min(conn_counts, key=conn_counts.get)
    # increment its connection count [cite: 70]
    conn_counts[selected_server] += 1
    return selected_server

# simulation
def run_simulation():
    print("=== Round Robin Simulation (20 Requests) ===")
    for i in range(20):
        print(f"Req {i+1}: {round_robin()}")
    
    print("\n=== Weighted Round Robin Simulation (20 Requests) ===")
    for i in range(20):
        print(f"Req {i+1}: {weighted_round_robin()}")

    print("\n=== Least Connections Simulation (20 Requests) ===")
    for i in range(20):
        server = least_connections()
        print(f"Req {i+1}: {server} (Active: {conn_counts[server]})")
        
        # periodically reduce connection counts to simulate finished tasks
        if i % 4 == 0:
            target = random.choice(list(conn_counts.keys()))
            if conn_counts[target] > 0:
                conn_counts[target] -= 1

# run
if __name__ == "__main__":
    run_simulation()