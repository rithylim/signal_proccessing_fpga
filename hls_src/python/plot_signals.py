import numpy as np
import matplotlib.pyplot as plt
from scipy.fft import fft

def read_signal_from_file(file_path):
    with open(file_path, 'r') as file:
        # Read lines, strip whitespace and convert to float
        signal = np.array([float(line.strip()) for line in file if line.strip()])
    return signal

def plot_signals(signals, labels, fs):
    """
    Plot input signals in both time and frequency domains.
    
    Parameters:
    - signals: list of numpy arrays, the signals to plot.
    - labels: list of str, the labels for each signal.
    - fs: float, the sampling frequency.
    """
    num_signals = len(signals)
    plt.figure(figsize=(12, 8))

    # Time axis for the signals
    time_axes = [np.arange(len(signal)) / fs for signal in signals]

    # Plotting in Time Domain
    for i, (signal, t) in enumerate(zip(signals, time_axes)):
        plt.subplot(num_signals, 2, 2 * i + 1)  # Time domain
        plt.plot(t, signal, label=labels[i])
        plt.title(f'{labels[i]} in Time Domain')
        plt.xlabel('Time (s)')
        plt.ylabel('Amplitude')
        plt.grid()
        plt.legend()

    # Frequency Domain
    for i, signal in enumerate(signals):
        # Compute FFT and frequency axis
        n = len(signal)
        freq = np.fft.fftfreq(n, d=1/fs)
        fft_signal = np.abs(fft(signal))

        plt.subplot(num_signals, 2, 2 * i + 2)  # Frequency domain
        plt.plot(freq[:n // 2], fft_signal[:n // 2], label=labels[i])
        plt.title(f'{labels[i]} Frequency Response')
        plt.xlabel('Frequency (Hz)')
        plt.ylabel('Magnitude')
        plt.grid()
        plt.legend()

    plt.tight_layout()  # Adjust layout to prevent overlap
    plt.show()


if __name__ == "__main__":
    # Define the file paths (change these to your actual file paths)
    file1 = 'input_samples.txt'
    file2 = 'golden_output.txt'
    file3 = 'hls_output.txt'
    # Define labels for the signals
    labels = ['Input', 'Golden output', 'HLS output']
    # Sampling frequency
    fs = 100e6 
    # Read signals from files
    signals = [
        read_signal_from_file(file1),
        read_signal_from_file(file2),
        read_signal_from_file(file3)
    ]
    # Plot the signals
    plot_signals(signals, labels, fs)
