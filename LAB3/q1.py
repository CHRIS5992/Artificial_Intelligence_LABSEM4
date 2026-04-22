import time

# The system contains three rooms placed in a straight line.
# For simplicity, the rooms are referred to by index:
# 0 -> Room A, 1 -> Room B, 2 -> Room C

# Room condition is represented numerically.
# 0 indicates the room is dirty and 1 indicates the room is clean.
DIRTY = 0
CLEAN = 1

# Actions taken by the agent are also stored as numbers.
# 0 means the agent cleans the current room.
# 1 means the agent moves to the room on the right.
# 2 means the agent moves to the room on the left.
CLEAN_ACTION = 0
RIGHT_ACTION = 1
LEFT_ACTION = 2

# The environment list stores the condition of each room.
# Initially, all rooms are assumed to be dirty.
environment = [DIRTY, DIRTY, DIRTY]

# The adjacency matrix defines which rooms are directly connected.
# Movement is allowed only where the value is 1.
adjacency_matrix = [
    [0, 1, 0],   # Room A is connected to Room B
    [1, 0, 1],   # Room B is connected to Rooms A and C
    [0, 1, 0]    # Room C is connected to Room B
]

# The rules table represents a simple reflex agent.
# Each row corresponds to a room and each column corresponds to the room state.
# The stored value tells the agent which action to perform.
rules_table = [
    [CLEAN_ACTION, RIGHT_ACTION],  # Rules for Room A
    [CLEAN_ACTION, RIGHT_ACTION],  # Rules for Room B
    [CLEAN_ACTION, LEFT_ACTION]    # Rules for Room C
]

# Rewards are kept positive.
# Cleaning a room gives a higher reward than moving between rooms.
action_reward = [5, 1, 1]

# The agent starts in Room A.
agent_position = 0
score = 0
step = 0

# This function selects an action based on the current room and its condition.
def reflex_agent(room, state):
    return rules_table[room][state]

print("Step | Room | State | Action")
print("----------------------------")

# The simulation runs for a fixed amount of time instead of a fixed number of steps.
start_time = time.time()
TOTAL_TIME = 10  # seconds

while time.time() - start_time < TOTAL_TIME:
    step += 1

    current_state = environment[agent_position]
    action = reflex_agent(agent_position, current_state)

    score += action_reward[action]

    state_name = "Dirty" if current_state == DIRTY else "Clean"
    action_name = ["Clean", "Right", "Left"][action]

    print(step, "   |", chr(agent_position + 65),
          "   |", state_name, "|", action_name)

    # Perform the selected action
    if action == CLEAN_ACTION:
        environment[agent_position] = CLEAN

    elif action == RIGHT_ACTION:
        if agent_position < 2 and adjacency_matrix[agent_position][agent_position + 1] == 1:
            agent_position += 1

    elif action == LEFT_ACTION:
        if agent_position > 0 and adjacency_matrix[agent_position][agent_position - 1] == 1:
            agent_position -= 1

print("\nFinal score:", score)
print("Final room conditions:", environment)
