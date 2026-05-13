from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib 
import tensorflow as tf
import numpy as np

app = Flask(__name__)
# Allows your React frontend (localhost:3000) to communicate with this backend (localhost:5000)
CORS(app)

print("Loading scalers and model...")

# 1. Load your saved scalers
scaler_data = joblib.load('scaler_data.sav')
scaler_target = joblib.load('scaler_target.sav')

# 2. Load your custom trained Keras model
model = tf.keras.models.load_model('best_model.keras')

print("Model and Scalers loaded successfully!")

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        
        # 1. Extract the user's inputs from React
        user_input = [[
            int(data['SEX']),
            float(data['AGEIR']),
            float(data['TC']),
            float(data['HDL']),
            int(data['SMOKE_']),
            int(data['BPMED']),
            int(data['DIAB_01'])
        ]]
        
        # 2. Scale the input using your saved scaler_data
        user_input_scaled = scaler_data.transform(user_input)
        
        # 3. Predict using your Keras model (outputs a scaled number)
        scaled_prediction = model.predict(user_input_scaled)
        
        # 4. Un-scale the prediction back to a normal number using scaler_target
        final_prediction = scaler_target.inverse_transform(scaled_prediction)
        
        # 5. Extract the number and round it
        risk_value = float(final_prediction[0][0])
        final_percentage = round(risk_value, 2)
        
        return jsonify({'risk_percentage': final_percentage})

    except Exception as e:
        print("Error during prediction:", e)
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True, port=5000)