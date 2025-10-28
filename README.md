Personal Fitness Tracker — Python
A clean, production-minded personal fitness tracker that predicts calories burned from exercise data using a trained Random Forest model and serves predictions through a lightweight Flask web UI and command-line wrapper.

Key features
- Calorie prediction with a pre-trained Random Forest model.
- Flask web UI for quick interactive predictions.
- Notebook-driven workflow for EDA, preprocessing, training, and evaluation.
- Reproducible artifacts: dataset CSVs and serialized model file.
- Extensible code structure for retraining, model replacement, and API extension.

Quick demo
- Place best_rf_model.pkl, calories.csv, and exercise.csv in the project root.
- Start the Flask app:
python app.py


- Open the local URL shown by Flask in your browser and enter exercise inputs to get predicted calories.

Installation
1. Clone and enter repo
git clone https://github.com/Sathvik2005/Implementation-of-Personal-Fitness-Tracker-using-Python.git
cd Implementation-of-Personal-Fitness-Tracker-using-Python


2. Create virtual environment and install
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt


If requirements.txt is not present, install the essentials:
pip install flask pandas scikit-learn numpy joblib



Usage
Web UI (recommended)
- Ensure model and CSV files are in project root.
- Run:
python app.py


- Use the browser form to submit features and view predicted calories.
CLI wrapper
Use calorie_burning_prediction.py for single-record predictions. Example usage depends on the script's input schema. Example pattern:
python calorie_burning_prediction.py --feature1 VALUE --feature2 VALUE


Check the script header or help flag for exact argument names.

Model training and notebooks
Where training happens
- fitness_tracker.ipynb contains the full workflow: data loading, EDA, preprocessing, feature engineering, model training, cross-validation, evaluation, and model export.
To retrain and export
- Open the notebook and run cells in order.
- After selecting and tuning the best model, export using joblib or pickle to best_rf_model.pkl.
- Restart the Flask app to serve the newly exported model.

Project layout
- app.py — Flask web server and UI endpoint.
- calorie_burning_prediction.py — CLI wrapper for single predictions.
- best_rf_model.pkl — Serialized Random Forest model for inference.
- calories.csv — Primary dataset used for training and EDA.
- exercise.csv — Exercise metadata or feature mapping.
- fitness_tracker.ipynb — Notebook with exploratory analysis and training pipeline.
- untitled.ipynb / untitled.py — experimental notebooks and scripts.

API (internal)
- POST /predict accepts JSON with model features and returns JSON with predicted calories and model metadata.
- Form-based GET / serves the HTML interface for manual entry and prediction.
Refer to app.py for exact request/response fields and expected feature names.

Best practices and next steps
- Add input validation and clear error messages in app.py for robust production use.
- Version datasets and models to ensure reproducibility.
- Add tests for the prediction wrapper and API endpoints.
- Containerize the app with Docker for deployment consistency.
- Extend UI to store user history and show weekly/monthly summaries.

Contributing
- Fork the repository and create a feature branch.
- Commit with clear messages and open a pull request describing changes.
- Recommend changes: model pipeline automation, API validation, UI polish, unit tests, CI/CD configuration.

License
Add a license file to clarify reuse and distribution. Recommend MIT for permissive use or another license that fits your goals.

Contact
All changes and discussions should be made via GitHub issues and pull requests.
