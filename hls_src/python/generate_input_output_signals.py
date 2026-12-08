import os
import numpy as np
from scipy import signal
from scipy.signal import freqz, sosfilt
import matplotlib.pyplot as plt
from scipy.fft import fft

# PARAMETERS
signal_type   = "square"# "square" "1sinus" "2sinus"
f1            = 5e6    # Hz
f2            = 25e6    # Hz
duration      = 5e-6 # second
fs            = 100e6    # Hz
amplitude     = 0.01

filter_type   = "IIR" # "FIR" or "IIR" 
quantization_factor = 2**14

iir_coeffs_sos = [
    [0.00335693359375 , -0.00299072265625, 0.00335693359375 , 1.0              , -0.06024169921875, 0.865966796875   ],
    [1.0              , 0.89715576171875 , 0.99993896484375 , 1.0              , 0.06024169921875 , 0.865966796875   ],
    [1.0              , 0.40704345703125 , 1.0              , 1.0              , 0.13525390625    , 0.9483642578125  ],
    [1.0              , -0.40704345703125, 0.99993896484375 , 1.0              , -0.13525390625   , 0.9483642578125  ]]

fir_coeffs = [ 
    0.0010375977, -0.0020751953, -0.0023803711, 0.0024414062, 0.0031738281, -0.0036010742, -0.0041503906, 0.0042724609, 0.0043945312, -0.0041503906, -0.0036621094, 0.0026855469, 0.0014038086, 0.0002441406, 0.0025024414, -0.0051269531, -0.0083007812, 0.0115966797, 0.0155639648, -0.0194091797, -0.0238037109, 0.0278930664, 0.0322875977, -0.0360717773, -0.0399169922, 0.0430297852, 0.0459594727, -0.0479736328, -0.0495605469, 0.0502929688, 0.0502929688, -0.0495605469, -0.0479736328, 0.0459594727, 0.0430297852, -0.0399169922, -0.0360717773, 0.0322875977, 0.0278930664, -0.0238037109, -0.0194091797, 0.0155639648, 0.0115966797, -0.0083007812, -0.0051269531, 0.0025024414, 0.0002441406, 0.0014038086, 0.0026855469, -0.0036621094, -0.0041503906, 0.0043945312, 0.0042724609, -0.0041503906, -0.0036010742, 0.0031738281, 0.0024414062, -0.0023803711, -0.0020751953, 0.0010375977]

def generate_sine_wave(frequency, duration, sampling_rate):
    t = np.linspace(0, duration, int(sampling_rate * duration), endpoint=False)
    return np.sin(2 * np.pi * frequency * t)

def generate_square_wave(frequency, duration, sampling_rate):
    t = np.linspace(0, duration, int(sampling_rate * duration), endpoint=False)
    return np.sign(np.sin(2 * np.pi * frequency * t))

def apply_fir_filter(input_signal, coefficients):
    return signal.lfilter(coefficients, [1.0], input_signal)

def apply_iir_filter(input_signal, coefficients_sos):
    return sosfilt(coefficients_sos, input_signal)

def plot_signals(input_signal, output_signal, fs):
    """
    Plot input and output signals in both time and frequency domains.
    
    Parameters:
    - input_signal: numpy array, the original input signal.
    - output_signal: numpy array, the filtered output signal.
    - fs: float, the sampling frequency.
    """
    # Time axis for the signals
    t_input = np.arange(len(input_signal)) / fs
    t_output = np.arange(len(output_signal)) / fs

    # Plotting in Time Domain
    plt.figure(figsize=(12, 8))

    plt.subplot(2, 2, 1)  # 1st subplot for input signal
    plt.plot(t_input, input_signal, label='Input Signal', color='blue')
    plt.title('Input Signal in Time Domain')
    plt.xlabel('Time (s)')
    plt.ylabel('Amplitude')
    plt.grid()
    plt.legend()

    plt.subplot(2, 2, 2)  # 2nd subplot for output signal
    plt.plot(t_output, output_signal, label='Output Signal', color='orange')
    plt.title('Output Signal in Time Domain')
    plt.xlabel('Time (s)')
    plt.ylabel('Amplitude')
    plt.grid()
    plt.legend()

    # Frequency Domain
    # Calculate FFT for both signals
    n_input = len(input_signal)
    n_output = len(output_signal)
    freq_input = np.fft.fftfreq(n_input, d=1/fs)
    freq_output = np.fft.fftfreq(n_output, d=1/fs)

    # Compute the FFT and take the absolute value (magnitude)
    fft_input = np.abs(fft(input_signal))
    fft_output = np.abs(fft(output_signal))

    # Plotting in Frequency Domain
    plt.subplot(2, 2, 3)  # 3rd subplot for input frequency response
    plt.plot(freq_input[:n_input // 2], fft_input[:n_input // 2], label='Input Signal FFT', color='blue')
    plt.title('Input Signal Frequency Response')
    plt.xlabel('Frequency (Hz)')
    plt.ylabel('Magnitude')
    plt.grid()
    plt.legend()

    plt.subplot(2, 2, 4)  # 4th subplot for output frequency response
    plt.plot(freq_output[:n_output // 2], fft_output[:n_output // 2], label='Output Signal FFT', color='orange')
    plt.title('Output Signal Frequency Response')
    plt.xlabel('Frequency (Hz)')
    plt.ylabel('Magnitude')
    plt.grid()
    plt.legend()

    plt.tight_layout()  # Adjust layout to prevent overlap
    plt.show()

if __name__ == "__main__":
    # Generate input signal
    if signal_type == "square" :
        input_signal = generate_square_wave(f1, duration, fs)
    elif signal_type == "1sinus":
        input_signal = generate_sine_wave(f1, duration, fs)
    elif signal_type == "2sinus":
        sin_f1 = generate_sine_wave(f1, duration, fs)
        sin_f2 = generate_sine_wave(f2, duration, fs)
        input_signal = 0.5*sin_f1 + 0.5*sin_f2
    else:
        print("Error: Wrong signal type.")
    input_signal_scaled = (input_signal * amplitude)
    # Quantification
    input_signal_quantized = np.round(input_signal_scaled * quantization_factor) / quantization_factor

    # Apply filter
    if filter_type == "FIR":
        output_signal = apply_fir_filter(input_signal_quantized, fir_coeffs)
    elif filter_type == "IIR":
        output_signal = apply_iir_filter(input_signal_quantized, iir_coeffs_sos)
    else:
        print("Error: Wrong filter type.")
    # Quantification
    output_signal_quantized = np.round(output_signal * quantization_factor) / quantization_factor


    # Get the directory where the script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))
    print(script_dir)

    # Write input to file
    with open(script_dir+'\input_samples.txt', 'w') as f:
        for sample in input_signal_quantized:
            f.write(f"{sample}\n")

    # Write output to file
    with open(script_dir+'\golden_output.txt', 'w') as f:
        for sample in output_signal_quantized:
            f.write(f"{sample}\n")
    print("Input and golden output files have been generated.")

    # Plot intput and output signals
    plot_signals(input_signal_quantized,output_signal_quantized,fs)