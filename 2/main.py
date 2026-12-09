# roygbv are a set of waypoints that a robot will follow. We will receive a list of waypoints in the form of a string, where each character represents a waypoint. The robot will follow the waypoints in order, and we need to determine the final position of the robot after following all the waypoints.

with open("2/input.txt", "r", encoding="utf-8") as file:
    waypoints = file.read().strip()
    print(waypoints)
    
# we start at the first letter (r) and we will follow the waypoints in order. We will keep track of the current position of the robot, and we will update the position based on the waypoint that we are currently at. We just go to the next waypoint in order; if there isn't one, we append roygbv to the end

def find_path(waypoints, debug=False):
    path = "roygbv"
    current_position = 0
    for waypoint in waypoints:
    # if the waypoint is in the remaining path, not including the current position, we will move to that waypoint and update the current position. If the waypoint is not in the remaining path, we will append roygbv to the end of the path and move to that waypoint.
        if waypoint in path[current_position + 1:]:
            if debug: print(f"Moving to waypoint {waypoint} at index {path.index(waypoint, current_position + 1)}")
            current_position = path.index(waypoint, current_position + 1)
            if debug: print(f"Current position: {current_position}")
        else:
            if debug: print(f"Waypoint {waypoint} not found in remaining path. Appending roygbv to path.")
            path += "roygbv"
            current_position = path.index(waypoint, current_position + 1)
            if debug: print(f"Current position: {current_position}")  
    
    return current_position

# print(find_path(waypoints, True))
reordered_waypoints = ''.join(sorted(waypoints, key=lambda x: "rvbgyo".index(x)))
print(find_path(reordered_waypoints, True))