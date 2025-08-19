import steamlit as st
st.title("my steamlit app")
st.write("hello! creating a web application for stress Detection")
def collect_responses():
    questions = [
        "Over the last two weeks, how often have you felt little interest or pleasure in doing things? (Not at all, Several days, More than half the days, Nearly every day)",
        "How often have you felt down, depressed, or hopeless? (Not at all, Several days, More than half the days, Nearly every day)",
        "How often have you had trouble falling or staying asleep, or sleeping too much? (Not at all, Several days, More than half the days, Nearly every day)",
        "How often have you felt tired or had little energy? (Not at all, Several days, More than half the days, Nearly every day)",
        "How often have you felt bad about yourself, or that you are a failure or have let yourself or your family down? (Not at all, Several days, More than half the days, Nearly every day)"
    ]

    responses = []
    for question in questions:
        response = input(question + "\nYour response: ")
        responses.append(response)

    return responses

def calculate_score(responses):
    score = 0
    scoring = {
        "Not at all": 0,
        "Several days": 1,
        "More than half the days": 2,
        "Nearly every day": 3
    }

    for response in responses:
        score += scoring.get(response, 0)  # Default to 0 if response is invalid
    return score

def interpret_score(score):
    if score <= 4:
        return "Minimal or no symptoms"
    elif score <= 9:
        return "Mild symptoms"
    elif score <= 14:
        return "Moderate symptoms"
    elif score <= 19:
        return "Severe symptoms"
    else:
        return "Very severe symptoms"

def main():
    print("Welcome to the Stress and Depression Detection Survey")
    responses = collect_responses()

    score = calculate_score(responses)
    interpretation = interpret_score(score)

    print(f"\nTotal Score: {score}")
    print(f"Interpretation: {interpretation}")

if __name__ == "__main__":
    main()