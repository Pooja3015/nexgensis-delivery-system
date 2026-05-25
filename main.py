import json
import math
import sys


def euclidean_distance(point1, point2):
    return math.sqrt(
        (point1[0] - point2[0]) ** 2 +
        (point1[1] - point2[1]) ** 2
    )


def load_data(filename):
    with open(filename, "r") as file:
        return json.load(file)


def normalize_agents(agents):

    if isinstance(agents, list):

        normalized = {}

        for agent in agents:
            normalized[agent["id"]] = agent["location"]

        return normalized

    return agents


def normalize_warehouses(warehouses):

    if isinstance(warehouses, list):

        normalized = {}

        for warehouse in warehouses:
            normalized[warehouse["id"]] = (
                warehouse["location"]
            )

        return normalized

    return warehouses


def normalize_packages(packages):

    normalized = []

    for package in packages:

        if "warehouse_id" in package:

            normalized.append({
                "id": package["id"],
                "warehouse": package["warehouse_id"],
                "destination": package["destination"]
            })

        else:
            normalized.append(package)

    return normalized


def find_nearest_agent(
    warehouse_location,
    agents
):

    nearest_agent = None
    minimum_distance = float("inf")

    for agent_id, agent_location in agents.items():

        distance = euclidean_distance(
            agent_location,
            warehouse_location
        )

        if distance < minimum_distance:
            minimum_distance = distance
            nearest_agent = agent_id

    return nearest_agent, minimum_distance


def main():

    if len(sys.argv) < 2:
        print("Usage: python main.py <json_file>")
        return

    filename = sys.argv[1]

    data = load_data(filename)

    warehouses = normalize_warehouses(
        data["warehouses"]
    )

    agents = normalize_agents(
        data["agents"]
    )

    packages = normalize_packages(
        data["packages"]
    )

    report = {}

    for agent_id in agents:

        report[agent_id] = {
            "packages_delivered": 0,
            "total_distance": 0
        }

    for package in packages:

        package_id = package["id"]

        warehouse_id = package["warehouse"]

        destination = package["destination"]

        warehouse_location = (
            warehouses[warehouse_id]
        )

        nearest_agent, pickup_distance = (
            find_nearest_agent(
                warehouse_location,
                agents
            )
        )

        delivery_distance = euclidean_distance(
            warehouse_location,
            destination
        )

        total_trip_distance = (
            pickup_distance +
            delivery_distance
        )

        report[nearest_agent][
            "packages_delivered"
        ] += 1

        report[nearest_agent][
            "total_distance"
        ] += total_trip_distance

        print(f"\nPackage {package_id}")
        print(f"Assigned Agent: {nearest_agent}")
        print(
            f"Pickup Distance: "
            f"{pickup_distance:.2f}"
        )

        print(
            f"Delivery Distance: "
            f"{delivery_distance:.2f}"
        )

        print(
            f"Total Distance: "
            f"{total_trip_distance:.2f}"
        )

    best_agent = None
    best_efficiency = float("inf")

    for agent_id in report:

        delivered = report[agent_id][
            "packages_delivered"
        ]

        total_distance = report[agent_id][
            "total_distance"
        ]

        if delivered > 0:
            efficiency = (
                total_distance / delivered
            )
        else:
            efficiency = 0

        report[agent_id][
            "total_distance"
        ] = round(total_distance, 2)

        report[agent_id][
            "efficiency"
        ] = round(efficiency, 2)

        if (
            delivered > 0 and
            efficiency < best_efficiency
        ):

            best_efficiency = efficiency
            best_agent = agent_id

    report["best_agent"] = best_agent

    output_file = f"report_{filename}"

    with open(output_file, "w") as file:
        json.dump(report, file, indent=4)

    print("\n===================================")

    print("Delivery Simulation Completed")

    print("===================================")

    print("\nFinal Report:\n")

    print(json.dumps(report, indent=4))

    print(f"\nReport saved as: {output_file}")


if __name__ == "__main__":
    main()