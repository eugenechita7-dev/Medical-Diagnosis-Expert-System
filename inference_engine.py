import json

class InferenceEngine:
    def __init__(self, kb_path):
        """
        Initializes the inference engine and loads the knowledge base rules.
        """
        try:
            with open(kb_path, 'r') as file:
                self.knowledge_base = json.load(file)
        except FileNotFoundError:
            print(f"Error: Could not find the knowledge base file at '{kb_path}'")
            self.knowledge_base = {"rules": []}
        except json.JSONDecodeError:
            print(f"Error: '{kb_path}' contains invalid JSON formatting.")
            self.knowledge_base = {"rules": []}

    def infer(self, user_facts):
        """
        Compares the collected user symptoms against the rules in the knowledge base.
        Returns the matching rule name and diagnosis.
        """
        # Iterate through every rule defined in the JSON file
        for rule in self.knowledge_base.get("rules", []):
            conditions = rule.get("conditions", {})
            
            # Check if every single condition in this rule matches the user's input
            match = True
            for symptom_key, expected_value in conditions.items():
                if user_facts.get(symptom_key) != expected_value:
                    match = False
                    break  # Break early if any symptom doesn't match
            
            # If all conditions for this rule match perfectly, return the result
            if match:
                return {
                    "rule": rule.get("rule_name", "Unknown Rule"),
                    "diagnosis": rule.get("diagnosis", "No explicit diagnosis text provided.")
                }
        
        # Default response if the symptoms don't match any rules exactly
        return {
            "rule": "None",
            "diagnosis": "The symptom pattern does not match any known rules in the database."
        }