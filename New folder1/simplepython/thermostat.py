# Utility Based Agent Template
class UtilityAgent:

    def __init__(self, target_temp):
        self.target = target_temp

    # Utility Function (change according to exam)
    def utility(self, temp):
        # Higher utility = better state
        return -abs(self.target - temp)

    # Decision Function
    def choose_action(self, temp):
        u = self.utility(temp)

        if temp < self.target - 1:
            action = "Heater ON"
        elif temp > self.target + 1:
            action = "Heater OFF"
        else:
            action = "Do Nothing"

        return action, u


# Simulation Code
def simulate():
    agent = UtilityAgent(target_temp=25)

    temps = [18, 22, 25, 28, 30]   # You can change based on question

    for t in temps:
        action, utility = agent.choose_action(t)
        print(f"Temperature: {t} | Action: {action} | Utility: {utility}")

simulate()
