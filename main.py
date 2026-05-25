diseases = {
    "Flu": ["fever", "cough", "fatigue", "headache"],
    "Common Cold": ["cough", "sneezing", "runny nose", "sore throat"],
    "Malaria": ["fever", "chills", "sweating", "headache"],
    "Food Poisoning": ["stomach pain", "vomiting", "diarrhea", "nausea"],
    "COVID-19": ["fever", "cough", "fatigue", "loss of taste"]
}

while True:

    print("\n===== Disease Symptom Checker =====")

    symptoms = []

    total = int(input("How many symptoms do you want to enter: "))

    for i in range(total):

        symptom = input(f"Enter symptom {i+1}: ").lower()
        symptoms.append(symptom)

    print("\nPossible Disease Matches:\n")

    best_match = ""
    highest_count = 0

    for disease, disease_symptoms in diseases.items():

        count = 0

        for symptom in symptoms:

            if symptom in disease_symptoms:
                count += 1

        if count > 0:

            confidence = ""

            if count >= 3:
                confidence = "High Match"

            elif count == 2:
                confidence = "Medium Match"

            else:
                confidence = "Low Match"

            print(f"{disease}: {confidence} ({count} symptom match)")

        if count > highest_count:
            highest_count = count
            best_match = disease

    if highest_count > 0:
        print(f"\nMost Likely Disease: {best_match}")

    else:
        print("\nNo matching disease found")

    again = input("\nDo you want to check again? (yes/no): ").lower()

    if again != "yes":
        print("\nThank You For Using Disease Symptom Checker")
        break