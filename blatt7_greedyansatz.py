__author__ = "8407548, Winata"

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


def greedy_ansatz(graph, cat, house):
    # to get the maximal amount of distraction value through comparison of the available path
    cur_pos = cat
    visited = []
    key1 = None
    key2 = None
    dis_num = 0
    while True:
        value1 = -1
        value2 = -1
        count = 0
        #for inhalt in graph.values():
        for key, worth in graph[cur_pos].items():
            #if cur_pos in key:
            if key.strip(cur_pos) in visited:
                count += 1
                continue

            if value1 == -1:
                key1 = key.strip(cur_pos) 
                value1 = worth[1]

            else:
                key2 = key.strip(cur_pos)
                value2 = worth[1]

        if value1 < value2:
            visited.append(cur_pos)
            dis_num = dis_num + value2
            cur_pos = key2
        else:
            visited.append(cur_pos)
            dis_num = dis_num + value1
            cur_pos = key1

        if cur_pos in ["b", "d"] and count == 3:
            return cur_pos, dis_num
        
        elif cur_pos not in ["b", "d"] and count == 2:
            return cur_pos, dis_num

        elif cur_pos == house:
            return cur_pos, dis_num
if __name__ == "__main__":
    cat, house = positions()
    cur_pos, dis_num = greedy_ansatz(graph, cat, house)
    print(cur_pos)
    print(dis_num)


                
