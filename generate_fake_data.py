import numpy as np
import pandas as pd

def generate_data(filename, is_hazard):
    rows = []
    time = 0
    for i in range(500): # 500 samples (about 10 seconds)
        time += 20 # ms
        if is_hazard:
            # Simulate an earthquake/pipe burst: high amplitude, low frequency spikes
            x = np.random.normal(0, 0.5) + np.sin(time/100) * 2.0
            y = np.random.normal(0, 0.5) + np.sin(time/100) * 2.0
            z = np.random.normal(0, 0.5) + np.sin(time/100) * 4.0 # High Z energy
        else:
            # Simulate normal background noise: low amplitude, high frequency
            x = np.random.normal(0, 0.05)
            y = np.random.normal(0, 0.05)
            z = np.random.normal(0, 0.05)
            
        rows.append([time, round(x, 4), round(y, 4), round(z, 4)])
        
    df = pd.DataFrame(rows, columns=['Timestamp', 'X', 'Y', 'Z'])
    df.to_csv(filename, index=False)
    print(f"Created {filename}")

generate_data('normal.csv', is_hazard=False)
generate_data('hazard.csv', is_hazard=True)