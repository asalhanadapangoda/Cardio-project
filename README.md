# Heart Disease Risk Level Predictor

This repository contains a simple web app that estimates an individual's risk of heart disease using a trained Keras model.

Structure
- `backend/` — Flask API that loads a trained Keras model and scaler files, and exposes a `/predict` POST endpoint.
- `frontend/` — React single-page app collecting user inputs and displaying a color-coded risk meter.

Quick start (development)
1. Backend (Python):
	 - Create a virtual environment and install requirements: `pip install -r backend/requirements.txt` (or `pip install flask joblib tensorflow scikit-learn`).
	 - Run the API:
		 ```powershell
		 cd backend
		 py -3 app.py
		 ```

2. Frontend (React):
	 - Install dependencies and start the dev server:
		 ```powershell
		 cd frontend
		 npm install
		 npm start
		 ```

Usage
- Open the React app at `http://localhost:3000`, fill the form and click **Calculate Risk**. The frontend posts inputs to `http://localhost:5000/predict`.

Notes & Disclaimer
- The prediction is provided for demonstration and educational purposes only and is not medical advice. Consult a qualified medical professional for health concerns.

Files required by the backend
- `backend/best_model.keras` — trained Keras model
- `backend/scaler_data.sav`, `backend/scaler_target.sav` — saved preprocessing scalers

If you'd like, I can generate a `requirements.txt` for the backend and add npm scripts to the frontend.
