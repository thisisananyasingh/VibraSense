import pandas as pd
import numpy as np
from scipy.stats import kurtosis, skew
from scipy.fft import fft, fftfreq
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib

# 1. Function to extract features (Time & Frequency domains)
def extract_features(df, label):
    WINDOW_SIZE = 50
    SAMPLING_RATE = 50.0
    features_list = []
    
    for i in range(0, len(df) - WINDOW_SIZE, WINDOW_SIZE):
        window = df.iloc[i:i+WINDOW_SIZE]
        z_data = window['Z'].values 
        
        # Time Domain
        rms = np.sqrt(np.mean(z_data**2))
        peak_to_peak = np.max(z_data) - np.min(z_data)
        kurt = kurtosis(z_data)
        skewness = skew(z_data)
        std_dev = np.std(z_data)
        
        # Frequency Domain (FFT)
        N = len(z_data)
        yf = fft(z_data)
        xf = fftfreq(N, 1 / SAMPLING_RATE)
        xf = xf[:N//2]
        yf = yf[:N//2]
        magnitude = np.abs(yf)
        dominant_freq = xf[np.argmax(magnitude)]
        
        features_list.append({
            'RMS': rms, 'Peak_to_Peak': peak_to_peak, 
            'Kurtosis': kurt, 'Skewness': skewness, 
            'Std_Dev': std_dev, 'Dominant_Freq_Hz': dominant_freq,
            'Label': label # 0 for normal, 1 for hazard
        })
    return pd.DataFrame(features_list)

print("1. Extracting features from CSV files...")
# 2. Load fake data and label it
normal_df = pd.read_csv('normal.csv')
hazard_df = pd.read_csv('hazard.csv')

# Extract features for both
normal_features = extract_features(normal_df, label=0) # 0 = Safe
hazard_features = extract_features(hazard_df, label=1) # 1 = Hazard

# Combine them into one dataset
dataset = pd.concat([normal_features, hazard_features], ignore_index=True)

# 3. Prepare X (features) and y (labels)
X = dataset.drop('Label', axis=1)
y = dataset['Label']

# 4. Split into Training and Testing sets (80% train, 20% test)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 5. Train the Random Forest Model
print("2. Training the Random Forest Model...")
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 6. Test the model
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

print("\n--- MODEL RESULTS ---")
print(f"Accuracy: {accuracy * 100:.2f}%")
print("\nClassification Report:")
print(classification_report(y_test, predictions, target_names=['Normal', 'Hazard']))

# 7. Save the model to disk so we can use it in the dashboard later
joblib.dump(model, 'vibraSense_model.pkl')
print("\nModel saved as 'vibraSense_model.pkl'!")