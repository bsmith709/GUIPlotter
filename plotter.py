import pandas as pd
import sys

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

if __name__ == "__main__":
    main()