def map_attack(behavior):

    attack_map = {
        "powershell": {
            "technique": "T1059.001",
            "tactic": "Execution",
            "name": "PowerShell"
        },
        "bruteforce": {
            "technique": "T1110",
            "tactic": "Credential Access",
            "name": "Brute Force"
        },
        "mimikatz": {
            "technique": "T1003",
            "tactic": "Credential Access",
            "name": "OS Credential Dumping"
        },
        "lateral_movement": {
            "technique": "T1021",
            "tactic": "Lateral Movement",
            "name": "Remote Services"
        },
        "registry_persistence": {
            "technique": "T1547.001",
            "tactic": "Persistence",
            "name": "Registry Run Keys"
        }
    }

    behavior = behavior.lower()

    print("\n==============================")
    print(" MITRE ATT&CK MAPPER")
    print("==============================")

    if behavior in attack_map:
        result = attack_map[behavior]

        print(f"\nBehavior: {behavior}")
        print(f"Tactic: {result['tactic']}")
        print(f"Technique ID: {result['technique']}")
        print(f"Technique Name: {result['name']}")
    else:
        print("\nBehavior not mapped.")
        print("Try: powershell, bruteforce, mimikatz, lateral_movement, registry_persistence")


if __name__ == "__main__":
    user_input = input("Enter behavior: ")
    map_attack(user_input)