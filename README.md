Personal Fitness Tracker using Python
About
A personal fitness tracker that predicts calories burned for exercises and provides a simple Flask-based interface and Jupyter notebooks for exploration and model development. The repository contains dataset files, model artifacts, notebooks, and Python scripts used to train and serve a Random Forest model for calorie prediction.

Key Features
- Calorie prediction using a trained Random Forest model.
- Flask app to serve predictions via a simple web interface.
- Exploratory notebooks for data analysis and model development.
- Datasets included for exercises and calories to reproduce experiments.

Repository Layout
- app.py — Flask application to serve the model (prediction endpoint and web UI).
- calorie_burning_prediction.py — Script that wraps model prediction logic for single input records.
- best_rf_model.pkl — Serialized trained Random Forest model used for inference.
- calories.csv — Calorie dataset used for training and analysis.
- exercise.csv — Exercise metadata or features used alongside the dataset.
- fitness_tracker.ipynb — Notebook containing EDA, preprocessing, model training, evaluation, and notes.
- Untitled.ipynb / untitled.py / untitled.ipynb — additional notebooks and scripts used during development.

Quick Start
1. Requirements
- Python 3.8+
- Recommended packages: flask, pandas, scikit-learn, numpy, joblib, jupyter (for notebooks)
Install common dependencies:
python -m pip install flask pandas scikit-learn numpy joblib


2. Run the Flask App
- Ensure best_rf_model.pkl, calories.csv, and exercise.csv are present in the project root.
- Start the app:
python app.py


- Open your browser to the displayed local URL to use the web interface.
3. Use the Prediction Script
Use calorie_burning_prediction.py to predict for individual inputs. Example pattern:
python calorie_burning_prediction.py --feature1 value --feature2 value


Adjust flags according to the script’s input schema in the file.

How the Model Was Built
- Data preprocessing and exploratory analysis are in fitness_tracker.ipynb.
- A Random Forest model was trained, tuned, and serialized to best_rf_model.pkl for inference in the Flask app and wrapper script.

Reproduce Training
- Open fitness_tracker.ipynb in Jupyter or VS Code.
- Follow the notebook cells: load CSV files, preprocess features, train models, evaluate, and export the best model to a .pkl file using joblib or pickle.
- Save the exported model as best_rf_model.pkl and restart the Flask app to use updated model.

Notes and Recommendations
- Validate expected input schema for prediction functions before calling the API or script.
- Add input validation and error handling in app.py for production readiness.
- Consider versioning datasets and model artifacts for reproducibility.
- Expand the web UI to collect user history, date/time, and aggregate weekly/monthly summaries.

Contributing
- Fork the repository, create a feature branch, and open a pull request.
- Suggested contributions: improved UI, API input validation, model retraining pipeline, automated tests, and CI integration.

License
Include an appropriate open-source license file in the repository to clarify usage and distribution.


