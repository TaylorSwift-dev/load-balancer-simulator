import statistics


def print_metrics(cluster):

    loads = []

    print("\nSERVER LOAD\n")

    for server in cluster.servers.values():

        load = server.load()
        loads.append(load)

        bar = "█" * (load // 5)

        print(f"{server.name:5} | {bar} {load}")

    if loads:

        print("\nStatistics")

        print("Average:", round(statistics.mean(loads), 2))
        print("Max:", max(loads))
        print("Min:", min(loads))
        print("Std Dev:", round(statistics.stdev(loads), 2) if len(loads) > 1 else 0)