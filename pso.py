import random

def particle_swarm_optimization(graph, start, num_particles=100, iterations=500, w = 0.5, c1=0.8, c2=0.8):
    nodes = list(graph.keys())    

    if start not in nodes:
        raise ValueError("Start node must be in the graph nodes.")
    
    perm_nodes = [node for node in nodes if node != start]
    swarm = []

    # Utils
    def tour_cost(perm):
        tour = [start] + perm + [start]

        total = 0
        for a, b in zip(tour, tour[1:]):
            if b not in graph[a]:
                return float('inf')
            total += graph[a][b]
        return total
    
    def apply_swaps(position, swaps):
        pos = position[:]
        for i, j in swaps:
            if 0 <= i < len(pos) and 0 <= j < len(pos):
                pos[i], pos[j] = pos[j], pos[i]
        return pos
    
    def get_swaps(current, target):
        current = current[:]
        swaps = []
        for i in range(len(current)):
            if current[i] != target[i]:
                k = current.index(target[i])
                swaps.append((i, k))
                current[i], current[k] = current[k], current[i]
        return swaps
    
    for _ in range(num_particles):
        p_pos = perm_nodes[:]
        random.shuffle(p_pos)

        particle = {
            'position': p_pos,
            'velocity': [],
            'pbest_pos': p_pos[:],
            'pbest_cost': tour_cost(p_pos)
        }
        swarm.append(particle)

    if not swarm:
        return [start, start], 0
    
    gbest = min(swarm, key=lambda p: p['pbest_cost'])
    gbest_pos = gbest['pbest_pos'][:]
    gbest_cost = gbest['pbest_cost']

    for it in range(iterations):
        for particle in swarm:
            current_pos = particle['position']

            seq_pbest = get_swaps(current_pos, particle['pbest_pos'])
            seq_gbest = get_swaps(current_pos, gbest_pos)

            new_velocity = []

            for swap in particle['velocity']:
                if random.random() < w:
                    new_velocity.append(swap)

            for swap in seq_pbest:
                if random.random() < c1:
                    new_velocity.append(swap)

            for swap in seq_gbest:
                if random.random() < c2:
                    new_velocity.append(swap)

            particle['velocity'] = new_velocity
            particle['position'] = apply_swaps(current_pos, new_velocity)

            cost = tour_cost(particle['position'])

            if cost < particle['pbest_cost']:
                particle['pbest_pos'] = particle['position'][:]
                particle['pbest_cost'] = cost

                if cost < gbest_cost:
                    gbest_pos = particle['position'][:]
                    gbest_cost = cost

    return gbest_cost, [start] + gbest_pos + [start]
        
 