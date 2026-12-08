import os
import numpy as np
from scipy import signal
from scipy.signal import remez, freqz , firwin
import matplotlib.pyplot as plt

# FIR filter parameters
order = 60
fs = 100e6  # Sampling frequency in Hz
passband = [24e6, 26e6]  # Passband frequencies in Hz
stopband = [20e6, 30e6]  # Stopband frequencies in Hz
gpass = 1  # Maximum passband ripple in dB
gstop = 50  # Minimum stopband attenuation in dB
# Quantization parameters
quantization_factor = 2 ** 14

def plot_frequency_responses(coeffs1, coeffs2, coeffs3, fs=1.0, labels=None):
    """
    Plot the frequency responses of three filters on the same graph.
    
    Parameters:
    - coeffs1, coeffs2, coeffs3: Filter coefficients for the three filters (either FIR or IIR).
    - fs: Sampling frequency (default is 1.0).
    - labels: Optional list of labels for the three filters (default is None).
    """
    # Compute the frequency response of each filter
    w1, h1 = freqz(coeffs1, worN=1024, fs=fs)
    w2, h2 = freqz(coeffs2, worN=1024, fs=fs)
    w3, h3 = freqz(coeffs3, worN=1024, fs=fs)
    # If no labels are provided, use default labels
    if labels is None:
        labels = ['Filter 1', 'Filter 2', 'Filter 3']
    # Plot the magnitude responses
    plt.figure(figsize=(10, 6))
    plt.plot(w1, 20 * np.log10(abs(h1)), label=labels[0])
    plt.plot(w2, 20 * np.log10(abs(h2)), label=labels[1])
    plt.plot(w3, 20 * np.log10(abs(h3)), label=labels[2])
    # Add titles and labels
    plt.title('Frequency Response of Three Filters')
    plt.xlabel('Frequency [Hz]')
    plt.ylabel('Magnitude [dB]')
    plt.grid(True)
    plt.legend(loc='best')
    # Show the plot
    plt.show()

if __name__ == "__main__":
    # compute coefficient
    bands = [0, stopband[0], passband[0], passband[1], stopband[1], fs / 2]
    desired = [0, 1, 0]  # Desired response
    coeffs = remez(order, bands, desired, fs=fs)
    #print(f"FIR coefficients: \r\n {coeffs}")

    # Normalized coefficients (sum of coefficient <1)
    abs_sum = sum(abs(x) for x in coeffs)
    #print(f"Abs sum of coefficients: {abs_sum}")
    normalized_coeffs = coeffs/abs_sum
    #print(f"Normalized FIR coefficients: \r\n {normalized_coeffs}")

    # Quantify coefficients for ap<16,2>
    quantized_coeffs = np.trunc(normalized_coeffs*quantization_factor,)/(quantization_factor)
    formatted_coefficients_cpp = '{' + ', '.join(f'{coef:<17}' for coef in quantized_coeffs) + '}'
    print(f"Quantized FIR coefficients (C++): \r\n {formatted_coefficients_cpp}")
    formatted_coefficients_py = "[ " + ", ".join(f"{coeff:.10f}" for coeff in quantized_coeffs) + "]"
    print(f"Quantized FIR coefficients (Python): \r\n {formatted_coefficients_py}")

    # Control normalization after quantization
    abs_sum = sum(abs(x) for x in quantized_coeffs)
    if (abs_sum > 1):
        print(f"Warning: Sum of coefficient is higher than 1: {abs_sum}")
    #print(f"Abs sum of normalized coefficients: {abs_sum_n}")
    
    # plot filter f response
    plot_frequency_responses(coeffs, normalized_coeffs, quantized_coeffs, fs=100, labels=['Original coefficients', 'Normalized coefficients', 'Quantized coefficients'])
