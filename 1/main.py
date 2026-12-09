# take in the input.txt and load the values/count into a hashmap

def main():
    map = {}
    print('hello')
    with open("1/input.txt", "r", encoding="utf-8") as file:
        for line in file:
            line = int(line.strip())
            if line in map:
                map[line] += 1
            else:
                map[line] = 1
                
    # sort the hashmap by value 
    sorted_map = sorted(map.items(), key=lambda x: x[1], reverse=True)
    # return the top 3 most found values
    top3 = sorted_map[:3]
    print(top3[0][0] * top3[1][0] * top3[2][0])
    
    # return the bottom 3 least found values as well
    bottom3 = sorted_map[-3:]
    print(bottom3[0][0] * bottom3[1][0] * bottom3[2][0])
            
            

main()

# make an object for the top 3 most found values

# return the multiplication of those values