# **QUASAR GUI Development Intern \- Coding Assignment**

This repository contains the submission for the QUASAR GUI Development Intern coding assignment. The project consists of a Python script that loads EEG and ECG data from a CSV file and generates an interactive, multi-channel plot for data exploration.

## **How to Run**

1. **Clone the Repository:**  
   git clone \<your\_repository\_url\>  
   cd \<repository\_name\>

2. **Set Up a Virtual Environment:**  
   python3 \-m venv .venv  
   source .venv/bin/activate

3. Install Dependencies:  
   The required libraries are listed in requirements.txt. Install them using pip:  
   pip install \-r requirements.txt

4. Execute the Script:  
   Run the script from the command line, providing the path to the CSV data file as an argument.  
   python plotter.py "EEG_and_ECG_data.csv"

   This will launch a new browser window displaying the interactive plot.

## **Features**

* **Interactive Plotting:** The plot is fully interactive, allowing for panning and zooming to inspect the data at different resolutions.  
* **Dual Y-Axes for Scaling:** Uses a primary and secondary y-axis to clearly display both low-amplitude EEG signals and high-amplitude ECG signals in the same view.  
* **Channel Visibility Controls:** Includes buttons to selectively show or hide all EEG or ECG channels, allowing the user to reduce clutter and focus on signals of interest.

## **Design Choices**

### **Handling EEG vs. ECG Scaling**

The primary technical challenge was to visualize EEG signals (tens of µV) and ECG signals (thousands of µV) on the same plot without one overwhelming the other. I chose to implement a **secondary y-axis** for the following reasons:

* **Preserves Data Integrity:** This approach allows both signal types to be plotted using their original µV units, avoiding any distortion or loss of information that might come from normalization.  
* **Clarity and Interpretability:** It provides two independent scales, ensuring the fine details of the EEG waveforms are clearly visible while the overall shape of the ECG signals is also easy to interpret.

### **Usability Enhancements**

To improve the user experience, I added a set of buttons to toggle the visibility of the EEG and ECG channel groups. When plotting over 20 channels simultaneously, the view can become cluttered. This feature allows a reviewer to easily isolate the signals they wish to inspect, directly addressing the project's emphasis on usability.

### **AI Assistance**

As per the submission guidelines, I utilized an AI assistant (Gemini) for this project. Its primary uses were for generating boilerplate code for data loading with pandas, providing syntax for the Plotly library, and assisting in debugging the interactive button functionality.

## **Future Work**

Given more time, I would implement the following features:

* **Unit Conversion Toggle:** Add a button to convert the ECG y-axis and its corresponding trace data between microvolts (µV) and millivolts (mV).  
* **Data Normalization Options:** Include options to apply common normalization techniques (like Z-score) to compare the relative activity of different channels more easily. 