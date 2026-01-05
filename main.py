import heapq

def min_connection_plan(cables):
    if not cables:
        return 0, []
    if len(cables) == 1:
        return 0, []

    heap = list(cables)
    heapq.heapify(heap)

    total_cost = 0
    steps = []

    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)

        cost = a + b
        total_cost += cost
        steps.append((a, b, cost))

        heapq.heappush(heap, cost)

    return total_cost, steps


if __name__ == "__main__":
    cables = [8, 4, 6, 12]
    total_cost, steps = min_connection_plan(cables)

    print("Мінімальна загальна вартість:", total_cost)
    print("Порядок об'єднання:")
    for i, (a, b, cost) in enumerate(steps, start=1):
        print(f"Крок {i}: {a} + {b} = {cost}")
