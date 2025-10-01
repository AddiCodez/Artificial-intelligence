# week_4/weather_expert_system.py

class WeatherExpertSystem:
    def __init__(self):
        self.facts = set()
        self.rules = []

    def add_fact(self, fact):
        self.facts.add(fact)

    def add_rule(self, conditions, result):
        self.rules.append((conditions, result))

    def infer(self):
        for conditions, result in self.rules:
            if all(condition in self.facts for condition in conditions):
                return result
        return "Weather condition could not be determined."


def main():
    expert_system = WeatherExpertSystem()

    # Define rules
    expert_system.add_rule(["high_temperature", "low_humidity"], "Hot and dry")
    expert_system.add_rule(["high_temperature", "high_humidity"], "Hot and humid")
    expert_system.add_rule(["low_temperature", "high_humidity"], "Cold and damp")
    expert_system.add_rule(["low_temperature", "low_humidity"], "Cold and dry")
    expert_system.add_rule(["moderate_temperature", "cloudy"], "Mild and cloudy")
    expert_system.add_rule(["moderate_temperature", "sunny"], "Pleasant weather")
    expert_system.add_rule(["foggy"], "Foggy conditions – reduced visibility")
    expert_system.add_rule(["windy", "high_temperature"], "Hot and windy")
    expert_system.add_rule(["windy", "low_temperature"], "Cold and windy")
    expert_system.add_rule(["rainy", "windy"], "Stormy weather")
    expert_system.add_rule(["rainy", "foggy"], "Rain with low visibility")

    # Ask user for input
    print("Please provide current weather conditions (yes/no):")
    conditions = {
        "high_temperature": "Is the temperature high?",
        "low_temperature": "Is the temperature low?",
        "moderate_temperature": "Is the temperature moderate?",
        "high_humidity": "Is the humidity high?",
        "low_humidity": "Is the humidity low?",
        "windy": "Is it windy?",
        "foggy": "Is it foggy?",
        "cloudy": "Is it cloudy?",
        "sunny": "Is it sunny?",
        "rainy": "Is it raining?"
    }

    for fact, question in conditions.items():
        answer = input(f"{question} (yes/no): ").strip().lower()
        if answer == "yes":
            expert_system.add_fact(fact)

    # Infer result
    result = expert_system.infer()
    print("\nInference result:", result)


if __name__ == "__main__":
    main()
