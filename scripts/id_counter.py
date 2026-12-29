import heapq

# Reads in the IDs as a list
def get_ids(file_name):
    id_list = []
    with open(file_name, "r") as f:
        for line in f:
            id_list.append(int(line))
    return id_list


# Create a dictionary to count the number of times each ID appears
def count_ids(id_list):
    id_count_dict = {}
    for id in id_list:
        if id in id_count_dict:
            id_count_dict[id] = id_count_dict[id] + 1
        else:
            id_count_dict[id] = 1
    return id_count_dict


# Returns the three most common IDs
def get_most_ids(id_count_dict):
    # Convert the dictionary to a list and heapify
    id_count = [(-1 * id_count_dict[id], id) for id in id_count_dict] # Use -1 * count to make this a max heap instead of min
    heapq.heapify(id_count)
    return heapq.heappop(id_count)[1], heapq.heappop(id_count)[1], heapq.heappop(id_count)[1]


def get_smallest_ids(id_count_dict):
    # Convert the dictionary to a list and heapify
    id_count = [(id_count_dict[id], id) for id in id_count_dict]
    heapq.heapify(id_count)
    return heapq.heappop(id_count)[1], heapq.heappop(id_count)[1], heapq.heappop(id_count)[1]


id_list = get_ids("../inputs/ids.txt")
id_count_dict = count_ids(id_list)
most_ids = get_most_ids(id_count_dict)
smallest_ids = get_smallest_ids(id_count_dict)
print(most_ids[0] * most_ids[1] * most_ids[2])
print(smallest_ids[0] * smallest_ids[1] * smallest_ids[2])