# bot.py

import pickle as pk

# Load your trained model (Decision Tree + Label Encoder)
dtc, le = pk.load(open('chatbot_modelsave', 'rb'))

def get_pridected_value(symptom_text):
    """
    Predict the disease based on symptoms text.
    You need to replace 'transform_input' with your real preprocessing logic!
    """
    # --- Replace this logic with your real input transformation ---
    input_features = transform_input(symptom_text)  # For example: symptom vector
    prediction = dtc.predict([input_features])
    predicted_label = le.inverse_transform(prediction)[0]
    return predicted_label


def transform_input(symptom_text):
    """
    Converts text to numeric features for model prediction.
    Dummy function for now. Replace it based on your dataset.
    """
    # EXAMPLE: Let's say you trained on a binary list of symptoms.
    known_symptoms = ["fever", "cough", "headache", "fatigue", "sore throat"]
    input_vector = [1 if symptom in symptom_text.lower() else 0 for symptom in known_symptoms]
    return input_vector


def getresponse(user_text):
    """
    Generate a basic health response based on the user input.
    """
    if "fever" in user_text.lower():
        return "You might have a fever! Please monitor your temperature."
    elif "cough" in user_text.lower():
        return "A cough can indicate cold or throat issues. Take care!"
    elif "headache" in user_text.lower():
        return "Headaches can have many reasons, from stress to migraines."
    else:
        return "Thanks for sharing! Let me predict the possible condition."

