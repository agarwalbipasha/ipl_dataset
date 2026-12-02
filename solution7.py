"""Extra runs conceded per team in the year 2016"""

import matplotlib.pyplot as plt

from delivery_file_reader import data_delivery
from match_file_reader import data_matches


def calculate(deliveries, matches):
    """Calculating extra runs conceded per team in 2016"""
    result = {}
    id_2016 = set()
    for match in matches():
        if int(match["season"]) == 2016:
            id_2016.add(match["id"])

    for delivery in deliveries():
        if delivery["match_id"] in id_2016:
            team_name = delivery["bowling_team"]
            extra_runs = int(delivery["extra_runs"])
            if team_name in result:
                result[team_name] += extra_runs
            else:
                result[team_name] = extra_runs

    result = dict(sorted(result.items(), key=lambda item: item[1], reverse=True))

    team_names = result.keys()
    extra_runs = result.values()
    # print(team_names, extra_runs)
    return list(team_names), list(extra_runs)


def plot(name, runs):
    """Plotting the result in the bar chart"""
    plt.figure(figsize=(12, 7))
    plt.title(
        "Extra runs conceded per team in the year 2016", fontsize=14, fontweight="bold"
    )
    plt.bar(name, runs, color="steelblue", edgecolor="black")
    plt.xlabel("Team name", fontsize=12)
    plt.ylabel("Runs", fontsize=12)
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig("output/solution7.png", dpi=300)
    plt.show()


def execute(delivery, match):
    """Executing the calculation and plotting of data in bar chart"""
    teams, run = calculate(delivery, match)
    plot(teams, run)


if __name__ == "__main__":
    execute(data_delivery, data_matches)
