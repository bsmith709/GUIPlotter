import pandas as pd
import sys
from plotly.subplots import make_subplots
import plotly.graph_objects as go

def load_data(filepath):
    """
    Loads EEG and ECG data from a CSV file, ignoring metadata lines.

    Args:
        filepath (str): The path to the CSV file.

    Returns:
        pandas.DataFrame: A DataFrame containing the loaded data, or None if
                          the file could not be read.
    """
    try:
        # The 'comment' parameter tells pandas to ignore any lines
        # in the CSV file that begin with the '#' character.
        # Pandas will automatically use the first non-commented line
        # as the header row.
        df = pd.read_csv(filepath, comment='#')
        return df
    except FileNotFoundError:
        print(f"Error: The file '{filepath}' was not found.")
        return None
    except Exception as e:
        print(f"An error occurred: {e}")
        return None

def main():
    """
    Main function to execute the script.
    """
    # sys.argv is a list of command-line arguments.
    # sys.argv[0] is the script name itself.
    # sys.argv[1] is the first argument we provide.
    if len(sys.argv) < 2:
        print("Usage: python plotter.py <path_to_csv_file>")
        sys.exit(1) # Exit the script if no file is provided.

    csv_file = sys.argv[1]
    print(f"Loading data from: {csv_file}")
    
    data = load_data(csv_file)

    if data is not None:
        print("Data loaded successfully!")
        # .head() prints the first 5 rows of the DataFrame
        print("First 5 rows of the data:")
        print(data.head())
        
        # .info() gives a summary of the columns and their data types
        print("\nDataframe Info:")
        data.info()

        # Define lists of EEG and ECG channel names from the CSV headers
        eeg_channels = ['P3', 'C3', 'F3', 'Fz', 'F4', 'C4', 'P4', 'Cz', 'A1', 
                        'Fp1', 'Fp2', 'T3', 'T5', 'O1', 'O2', 'F7', 'F8', 'A2', 
                        'T6', 'T4', 'Pz']
        ecg_channels = ['X1:LEOG', 'X2:REOG']
        reference_channel = 'CM'

        # Create a figure with a secondary y-axis
        fig = make_subplots(specs=[[{"secondary_y": True}]])

        # Add all traces
        for channel in eeg_channels:
            fig.add_trace(go.Scatter(x=data['Time'], y=data[channel], name=channel, mode='lines'), secondary_y=False)
        
        fig.add_trace(go.Scatter(x=data['Time'], y=data[reference_channel], name=reference_channel, mode='lines', line=dict(color='grey', dash='dash')), secondary_y=False)
        
        for channel in ecg_channels:
            fig.add_trace(go.Scatter(x=data['Time'], y=data[channel], name=channel, mode='lines', line=dict(color='red', width=2)), secondary_y=True)

        # Create the visibility update menu
        num_eeg = len(eeg_channels)
        num_cm = 1
        num_ecg = len(ecg_channels)
        total_traces = num_eeg + num_cm + num_ecg

        fig.update_layout(
            title_text="Interactive EEG and ECG Signal Plot",
            xaxis_title="Time (seconds)",
            yaxis_title="EEG Signal (µV)",
            yaxis2_title="ECG Signal (µV)",
            yaxis2_color='red',
            updatemenus=[
                dict(
                    type="buttons",
                    direction="right",
                    buttons=list([
                        dict(label="Show All", method="update", args=[{"visible": [True] * total_traces}]),
                        dict(label="Hide EEG", method="update", args=[{"visible": [False] * num_eeg + [True] * (num_cm + num_ecg)}]),
                        dict(label="Show EEG", method="update", args=[{"visible": [True] * num_eeg + [True] * (num_cm + num_ecg)}]),
                        dict(label="Hide ECG", method="update", args=[{"visible": [True] * (num_eeg + num_cm) + [False] * num_ecg}]),
                        dict(label="Show ECG", method="update", args=[{"visible": [True] * (num_eeg + num_cm) + [True] * num_ecg}]),
                    ]),
                    pad={"r": 10, "t": 10},
                    showactive=False,
                    x=0.6,
                    xanchor="left",
                    y=1.10,
                    yanchor="top"
                )
            ]
        )

        print("\nDisplaying interactive plot...")
        fig.show()

if __name__ == "__main__":
    main()