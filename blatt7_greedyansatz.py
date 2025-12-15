"""
Docstring for blatt7_greedyansatz
this module is used for store the functions such as:
positions, greedy_approach, mode_choice, and optimal_path.
theese will then be used in the main module to create a concurent running programm
"""
__author__ = "8407548, Winata, 8655943, Quan"
from collections import defaultdict, deque

graph = {"a": {"ab": [3, 2], "ac": [1, 0]},
       "b": {"ab": [3, 2], "bd": [4, 5], "be": [2, 1]},
       "c": {"ac": [1, 0], "cd": [2, 3]},
       "d": {"bd": [4, 5], "cd": [2, 3], "df": [3, 4]},
       "e": {"be": [2, 1], "ef": [5, 0]},
       "f": {"df": [3, 4], "ef": [5, 0]}}

def positions():
    # to get the positions of the cat and the house
    cat = input("At which location is the cat [a, b, c, d, e, f]: ").lower()
    while cat not in ["a", "b", "c", "d", "e", "f"]:
        cat = input("Please choose from the box [a, b, c, d, e, f]: ").lower()
    house = input("At which location is the house [a, b, c, d, e, f]: ").lower()
    while house not in ["a", "b", "c", "d", "e", "f"]:
        house = input("Please choose from the box [a, b, c, d, e, f]: ").lower()
    return cat, house


def greedy_approach(graph, cat, house, mode):
    """
        Docstring for greedy_approach
        used to get the maximum amount of effort or distraction
        or combined. the function use four parameters which are graph,
        cat, house, and mode
        :param graph: mapping
        :param cat: starting point
        :param house: destination (for combined mode)
        :param mode: choose what value to be maximize
        :return: ([path], (effort, distraction))
        :rtype: tuple[list, tuple[Any | int, Any | int]] | bool
        """
    cur_pos = cat
    visited = []
    key1 = None
    key2 = None
    key3 = None
    dis_num = 0
    eff_num = 0
    
    if mode == "distraction":
        """
        run the function with distraction as the targeted value
        which means the end result will have the most amount 
        of distraction than all other possible paths
        """
        while True:
            diss1 = -1
            eff1 = 0
            diss2 = -1
            eff2 =0
            diss3 = -1
            eff3 = 0

            count = 0

            for key, worth in graph[cur_pos].items():
                #if cur_pos in key:
                if key.strip(cur_pos) in visited:
                    count += 1
                    continue

                if cat == "b" or cat == "d":
                    if diss1 == -1:
                        key1 = key.strip(cur_pos) 
                        diss1 = worth[1]
                        eff1 = worth[0]
                    elif diss2 == -1:
                        key2 = key.strip(cur_pos)
                        diss2 = worth[1]
                        eff2 = worth[0]
                    else:
                        key3 = key.strip(cur_pos)
                        diss3 = worth[1]
                        eff3 = worth[0]

                else:
                    if diss1 == -1:
                        key1 = key.strip(cur_pos) 
                        diss1 = worth[1]
                        eff1 = worth[0]

                    else:
                        key2 = key.strip(cur_pos)
                        diss2 = worth[1]
                        eff2 = worth[0]

            if cat == "b" or cat == "d":
                if diss1 >= diss2 and diss1 >= diss3:
                    visited.append(cur_pos)
                    dis_num = dis_num + diss1
                    eff_num = eff_num + eff1
                    cur_pos = key1
                elif diss2 >= diss1 and diss2 >= diss3:
                    visited.append(cur_pos)
                    dis_num = dis_num + diss2
                    eff_num = eff_num + eff2
                    cur_pos = key2
                else:
                    visited.append(cur_pos)
                    dis_num = dis_num + diss3
                    eff_num = eff_num + eff3
                    cur_pos = key3

            else:
                if diss1 < diss2:
                    visited.append(cur_pos)
                    dis_num = dis_num + diss2
                    eff_num = eff_num + eff2
                    cur_pos = key2
                else:
                    visited.append(cur_pos)
                    dis_num = dis_num + diss1
                    eff_num = eff_num + eff1
                    cur_pos = key1

            if cur_pos in ["b", "d"] and count == 3:
                return visited,(eff_num, dis_num)
            
            elif cur_pos not in ["b", "d"] and count == 2:
                return visited,(eff_num, dis_num + 1)

            elif cur_pos == house:
                visited.append(cur_pos)
                return visited, (eff_num, dis_num) 

    elif mode == "effort":
        """
        run the function with effort as the targeted value
        which means the end result will have the most amount of effort
        than all other possible paths
        """
        while True:
            diss1 = 0
            eff1 = -1
            diss2 = 0
            eff2 = -1
            diss3 = 0
            eff3 = -1
            count = 0
            for key, worth in graph[cur_pos].items():
                #if cur_pos in key:
                if key.strip(cur_pos) in visited:
                    count += 1
                    continue

                if cat == "b" or cat == "d":
                    if eff1 == -1:
                        key1 = key.strip(cur_pos) 
                        diss1 = worth[1]
                        eff1 = worth[0]
                    elif eff2 == -1:
                        key2 = key.strip(cur_pos)
                        diss2 = worth[1]
                        eff2 = worth[0]
                    else:
                        key3 = key.strip(cur_pos)
                        diss3 = worth[1]
                        eff3 = worth[0]

                else:
                    if eff1 == -1:
                        key1 = key.strip(cur_pos) 
                        diss1 = worth[1]
                        eff1 = worth[0]

                    else:
                        key2 = key.strip(cur_pos)
                        diss2 = worth[1]
                        eff2 = worth[0]

            if cat == "b" or cat == "d":
                if eff1 >= eff2 and eff1 >= eff3:
                    visited.append(cur_pos)
                    dis_num = dis_num + diss1
                    print("ADDING:", eff1, "AT NODE:", cur_pos)
                    eff_num = eff_num + eff1
                    cur_pos = key1
                elif eff2 >= eff1 and eff2 >= eff3:
                    visited.append(cur_pos)
                    dis_num = dis_num + diss2
                    print("ADDING:", eff2, "AT NODE:", cur_pos)
                    eff_num = eff_num + eff2
                    cur_pos = key2
                else:
                    visited.append(cur_pos)
                    dis_num = dis_num + diss3
                    print("ADDING:", eff3, "AT NODE:", cur_pos)
                    eff_num = eff_num + eff3
                    cur_pos = key3

            else:
                if eff1 < eff2:
                    visited.append(cur_pos)
                    dis_num = dis_num + diss2
                    eff_num = eff_num + eff2
                    cur_pos = key2
                else:
                    visited.append(cur_pos)
                    dis_num = dis_num + diss1
                    eff_num = eff_num + eff1
                    cur_pos = key1
            if cur_pos in ["b", "d"] and count == 3:
                return visited, (eff_num, dis_num)
            
            elif cur_pos not in ["b", "d"] and count == 2:
                return visited, (eff_num + 1, dis_num)

            elif cur_pos == house:
                visited.append(cur_pos)
                return visited, (eff_num, dis_num)


    
    elif mode == "combined":
        """
        Find all Pareto optimal paths from start to end node.
        Returns paths that maximize both effort and distraction values.
        """
        # Queue: (current_node, path, cumulative_cost)
        queue = deque([(cat, [cat], (0, 0))])
        
        # Store all paths that reach the destination
        all_paths = []
        
        while queue:
            current, path, cost = queue.popleft()
            
            # If we reached the destination, save this path
            if current == house:
                all_paths.append((path, cost))
                continue
            
            # Explore neighbors
            if current in graph:
                for edge_name, edge_cost in graph[current].items():
                    # Determine the next node from edge name
                    # Edge name format: "ab" means from 'a' to 'b'
                    # Find which character in edge_name is NOT the current node
                    next_node = edge_name.strip(current)

                    # Avoid revisiting nodes (prevent cycles)
                    if next_node not in path:
                        new_path = path + [next_node]
                        new_cost = (cost[0] + edge_cost[0], cost[1] + edge_cost[1])
                        queue.append((next_node, new_path, new_cost))
        
        # Find Pareto optimal paths (maximize both values)
        pareto_paths = []
        
        for i, (path1, cost1) in enumerate(all_paths):
            is_dominated = False
            
            # Check if this path is dominated by any other path
            for j, (path2, cost2) in enumerate(all_paths):
                if i != j:
                    # cost2 dominates cost1 if both values are >= and at least one is >
                    if (cost2[0] >= cost1[0] and cost2[1] >= cost1[1] and 
                        (cost2[0] > cost1[0] or cost2[1] > cost1[1])):
                        is_dominated = True
                        break
            
            if not is_dominated:
                pareto_paths.append((path1, cost1))
        
        return pareto_paths

def optimal_path(graph, start, goal, mode, visited=None, path=None, effort=0, distraction=0):
    if visited is None:
        visited = set()
    if path is None:
        path = [start]

    # base case: goal reached
    if start == goal:
        return effort, distraction, path

    visited.add(start)
    best_result = None

    # exploring all neighbors
    for edge, values in graph[start].items():
        neighbor = edge.replace(start, "")
        if neighbor not in visited:
            new_effort = effort + values[0]
            new_distraction = distraction + values[1]
            result = optimal_path(graph, neighbor, goal, mode, visited.copy(),
                                  path + [neighbor], new_effort, new_distraction)

            if result is not None:
                if best_result is None:
                    best_result = result
                else:
                    # choose optimization rule
                    if mode == "effort":  # minimize effort
                        if result[0] < best_result[0]:
                            best_result = result
                    elif mode == "distraction":  # maximize distraction
                        if result[1] > best_result[1]:
                            best_result = result
                    elif mode == "combined":  # minimize effort - distraction
                        if (result[0] - result[1]) < (best_result[0] - best_result[1]):
                            best_result = result

    return best_result

def mode_choice():
    """
    Docstring for mode_choice
    this function is used to define the characteristic of the program
    the choice is either effort, distraction, or combined.
    input from the user other than those three are not accepted
    therefor this function will always return mode in type of string
    with the value of
    'effort' or 'distraction' or 'combined'
    """
    mode = input(
        "Choose mode [effort/distraction/combined]: ").strip().lower()
    while mode not in ("effort", "distraction", "combined"):
        mode = input(
            "Please enter from the box [effort/distraction/combined]: ").strip().lower()
    return mode

if __name__ == "__main__":
    cat, house = positions()
    mode = mode_choice()
    print(greedy_approach(graph, "a", "f", "effort"))
    # (['a', 'b', 'd', 'f'], (10, 11))
    print(greedy_approach(graph, "a", "f", "combined"))
    # [(['a', 'b', 'd', 'f'], (10, 11)), (['a', 'c', 'd', 'b', 'e', 'f'], (14, 9))]
    print(greedy_approach(graph, "c", "f", "distraction"))
    # (['c', 'd', 'b', 'a'], (9, 10))



                
