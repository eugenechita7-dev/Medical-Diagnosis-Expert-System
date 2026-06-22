from inference_engine import InferenceEngine

def main():
    # Initialize the engine pointing to Sunrise Hospital's database
    engine = InferenceEngine("knowledge_base.json")

    print("==================================================")
    print(" SUNRISE COMMUNITY HOSPITAL - PRELIMINARY TRIAGE ")
    print("        Expert System Module: Eugene              ")
    print("==================================================")

    # 1. Collect Clinical Symptoms
    print("\n[STEP 1: Enter Patient Metrics]")
    
    # Standardizing body temperature inputs
    while True:
        temp = input("Body Temperature (normal/high/very high): ").strip().lower()
        if temp in ['normal', 'high', 'very high']:
            break
        print("Invalid data entry. Type exactly 'normal', 'high', or 'very high'.")

    # Standardizing Boolean symptoms
    symptoms = {}
    for sym in ["cough", "headache", "fatigue"]:
        while True:
            val = input(f"Does the patient experience {sym}? (yes/no): ").strip().lower()
            if val in ['yes', 'no']:
                symptoms[sym] = val
                break
            print("Invalid entry. Please enter 'yes' or 'no'.")

    # Package collected facts
    facts = {
        "temperature": temp,
        "cough": symptoms["cough"],
        "headache": symptoms["headache"],
        "fatigue": symptoms["fatigue"]
    }

    # 2. Compute Reasoning Logic
    result = engine.infer(facts)

    # 3. Print Output Metrics
    print("\n================ SYSTEM TRIAGE RESULT ================")
    print(f"Logic Pathway   : {result['rule']}")
    print(f"CLASSIFICATION  : {result['diagnosis'].upper()}")
    print(f"Action Strategy : {result['recommendation']}")
    print("======================================================")
    print("DISCLAIMER: This analysis serves as a preliminary triage aid.")
    print("Always confirm outcomes with authorized medical staff validations.")

if __name__ == "__main__":
    main()