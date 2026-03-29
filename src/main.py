import csv
import matplotlib.pyplot as plt
import os

word_to_number = {
    "one": 1, "two": 2, "three": 3,
    "four": 4, "five": 5, "six": 6,
    "seven": 7, "eight": 8, "nine": 9,
    "ten": 10
}

def parseDistance(value):
    try:
        if not value or value.strip() == "":
            return None
        value = value.lower().replace("km", "").strip()
        if value in word_to_number:
            return float(word_to_number[value])
        return float(value)
    except:
        return None


def loadDeliveries(csvPath):
    deliveries = []
    ignored = []
    with open(csvPath, 'r') as file:
        for row in csv.DictReader(file):
            dist = parseDistance(row['Distance'])
            if dist is None:
                ignored.append(row)
                continue
            deliveries.append({
                'id': row['LocationID'],
                'distance': dist,
                'priority': row['Priority']
            })
    return deliveries, ignored

deliveries, skippedRows = loadDeliveries('samples/deliveriesone.csv')

priority_order = {'High': 1, 'Medium': 2, 'Low': 3}


def assignGreedy(sortedDeliveries):
    agents = {
        'A': {'tasks': [], 'total_distance': 0},
        'B': {'tasks': [], 'total_distance': 0},
        'C': {'tasks': [], 'total_distance': 0}
    }
    for d in sortedDeliveries:
        agent = min(agents, key=lambda x: agents[x]['total_distance'])
        agents[agent]['tasks'].append(d['id'])
        agents[agent]['total_distance'] += d['distance']
    return agents


def quickAssign(deliveries):
    sortedDeliveries = sorted(deliveries, key=lambda x: (priority_order.get(x['priority'], 4), x['distance']))
    return assignGreedy(sortedDeliveries)

def prioritySorter(deliveries):
    sortedDeliveries = sorted(deliveries, key=lambda x: (priority_order.get(x['priority'], 4), -x['distance']))
    return assignGreedy(sortedDeliveries)

def fairShare(deliveries):
    return prioritySorter(deliveries)

results = {}
algorithms = {
    'Quick Assign': quickAssign,
    'Priority Sorter': prioritySorter,
    'Fair Share': fairShare
}

for name, func in algorithms.items():
    agents = func(deliveries)
    total_distances = [agents[a]['total_distance'] for a in agents]
    max_min_diff = max(total_distances) - min(total_distances)
    results[name] = {'agents': agents, 'max_min_diff': max_min_diff}


optimal_algo = min(results, key=lambda x: results[x]['max_min_diff'])
optimal_agents = results[optimal_algo]['agents']


os.makedirs('results', exist_ok=True)


outputFile = os.path.join('results', 'planreport.txt')
with open(outputFile, 'w') as f:
    for method, outcome in results.items():
        f.write(f"--- {method} ---\n\n")
        f.write("DELIVERY SCHEDULE\n")
        for agent, data in outcome['agents'].items():
            f.write(f"Courier {agent}\n")
            f.write(f"  Stops         : {', '.join(data['tasks'])}\n")
            f.write(f"  Distance      : {data['total_distance']} km\n\n")
        f.write(f"Distance Spread : {outcome['max_min_diff']}\n")
        if method == optimal_algo:
            f.write("This is the Most Balanced Plan\n")
        f.write("-"*50 + "\n")


for name, res in results.items():
    agents = res['agents']
    print(f"\n--- {name} ---\n")
    print("========== DELIVERY PLAN ==========")
    for agent, data in agents.items():
        print(f"Agent {agent}")
        print(f"  Deliveries     : {', '.join(data['tasks'])}")
        print(f"  Total Distance : {data['total_distance']} km\n")
    print(f"Difference (Balance Gap) : {res['max_min_diff']}")
    if name == optimal_algo:
        print("This is the Optimal Algorithm (Minimum Distance Gap)")
    print("-"*50)

def showAgentChart(results, savePath):
    agents_names = ['A', 'B', 'C']
    fig, ax = plt.subplots(figsize=(10,6))
    bar_width = 0.2
    x = range(len(agents_names))

    for i, algo_name in enumerate(results):
        agents = results[algo_name]['agents']
        heights = [agents[a]['total_distance'] for a in agents_names]
        ax.bar([p + bar_width*i for p in x], heights, width=bar_width, label=algo_name)

    ax.set_xticks([p + bar_width for p in x])
    ax.set_xticklabels(agents_names)
    ax.set_ylabel('Total Distance (km)')
    ax.set_title('Total Distance per Agent for Each Algorithm')
    ax.legend()
    plt.tight_layout()
    plt.savefig(savePath)
    plt.show()

showAgentChart(results, os.path.join('results', 'delivery_plan_visual.png'))
print(f"\nText output saved to {outputFile}")
print(f" Visualization saved to results/delivery_plan_visual.png")