def main():
    group_one = []
    group_two = []
    total_distance = 0
    content = handle_file('input.txt')
    for line in content:
        group_one.append(int(line.split()[0]))
        group_two.append(int(line.split()[1]))
    group_one[:] = sort(group_one)
    group_two[:] = sort(group_two)

    for x, i in enumerate(group_one):
        similarity_score = 0
        for j in group_two:
            if i == j:
                similarity_score += 1
        # total_distance += abs(group_one[x] - group_two[x])
        total_distance += similarity_score * i
    print(total_distance)

def handle_file(filename):
    with open(filename, 'r') as file:
        content = file.readlines()
    return content

def sort(full_list):
    if len(full_list) <= 1:
        return full_list
    
    pivot = full_list[len(full_list) // 2]
    lower = [i for i in full_list if i < pivot]
    middle = [i for i in full_list if i == pivot]
    upper = [i for i in full_list if i > pivot]
    return sort(lower) + middle + sort(upper)

if __name__ == '__main__':
    main()