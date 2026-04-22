def agent(train, obs, emg):
    #maps action id ti actuator States
    action_table = {
        0: "gate: lower | hooter: on | signal: red",
        1: "gate: lower | hooter: on | signal: green",
        2: "gate: raise | hooter: off | signal: red"
    }

    #[train, obstacle, emergency, action_id]
    rule_table = [
        [0, 0, 0, 2],
        [1, 0, 0, 1],
        [0, 1, 0, 0],
        [1, 1, 0, 0],
        [0, 0, 1, 0],
        [1, 0, 1, 0],
        [0, 1, 1, 0],
        [1, 1, 1, 0]
    ]

    for rule in rule_table:
        r_train, r_obs, r_emg, action_id = rule
        if r_train == train and r_obs == obs and r_emg == emg:
            return action_table[action_id]

    return "error"

cases = [
    (0, 0, 0),
    (1, 0, 0),
    (1, 1, 0),
    (0, 0, 1),
    (1, 1, 1)
]

print("level crossing simulation\n")

for i, c in enumerate(cases, 1):
    train, obs, emg = c
    print(f"case {i}")
    print(f"percepts -> train:{train}, obstacle:{obs}, emergency:{emg}")
    print("action   ->", agent(train, obs, emg))
    print("____________________")