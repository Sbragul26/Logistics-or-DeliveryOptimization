import csv

word_to_number = {
    "one": 1, "two": 2, "three": 3,
    "four": 4, "five": 5, "six": 6,
    "seven": 7, "eight": 8, "nine": 9,
    "ten": 10
}

def parseDistance(value):
    try:
        value = value.strip().lower().replace("km", "").strip()
        if value in word_to_number:
            return float(word_to_number[value])
        return float(value)
    except:
        return None

priority_order = {'High': 1, 'Medium': 2, 'Low': 3}

deliveries = []

with open('../samples/deliveriesone.csv', 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        distance = parseDistance(row['Distance'])
        if distance is None:
            continue
        deliveries.append({
            'id': row['LocationID'],
            'distance': distance,
            'priority': row['Priority']
        })

deliveries.sort(key=lambda x: (priority_order[x['priority']], -x['distance']))

agents = {a: {'tasks': [], 'total_distance': 0} for a in ['A', 'B', 'C']}

for d in deliveries:
    best_agent = None
    best_balance = float('inf')

    for agent in agents:
        agents[agent]['tasks'].append(d['id'])
        agents[agent]['total_distance'] += d['distance']
        def getDeliveries(csvPath):
            deliveries = []
            with open(csvPath, 'r') as file:
                for row in csv.DictReader(file):
                    dist = parseDistance(row['Distance'])
                    if dist is None:
                        continue
                    deliveries.append({
                        'id': row['LocationID'],
                        'distance': dist,
                        'priority': row['Priority']
                    })
            return deliveries

        deliveries = getDeliveries('samples/deliveriesone.csv')
        distances = [agents[a]['total_distance'] for a in agents]
        balance = max(distances) - min(distances)

        agents[agent]['tasks'].pop()
        agents[agent]['total_distance'] -= d['distance']

        if balance < best_balance:
            best_balance = balance
            best_agent = agent
            
    agents[best_agent]['tasks'].append(d['id'])
    agents[best_agent]['total_distance'] += d['distance']

print("\n--- FAIR SHARE METHOD ---\n")
for a, d in agents.items():
    print(f"{a}: {d['tasks']} → {d['total_distance']} km")