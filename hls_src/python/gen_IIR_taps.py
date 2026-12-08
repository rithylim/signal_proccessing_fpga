import numpy as np
import scipy.signal as signal
import matplotlib.pyplot as plt

# IIR filter parameters
fs = 100e6  # Sampling frequency in Hz
Fc1 = 20e6  # End of the stopband (rejected band) in Hz
Fc2 = 24e6  # Start of the passband in Hz
Fc3 = 26e6  # End of the passband in Hz
Fc4 = 30e6  # Start of the stopband (rejected band) in Hz
Attenuation_stop = 50  # Stopband attenuation in dB
Gain_passband = 1  # Gain in the passband in dB

# Normalization of frequencies relative to the sampling frequency
nyquist = fs / 2  # Calculate the Nyquist frequency
low_stop = Fc1 / nyquist  # Normalize the stopband frequency
low_pass = Fc2 / nyquist  # Normalize the start of the passband frequency
high_pass = Fc3 / nyquist  # Normalize the end of the passband frequency
high_stop = Fc4 / nyquist  # Normalize the start of the stopband frequency

# Quantization parameters
quantization_factor = 2 ** 14


def plot_frequency_response(sos1, sos2, fs, label1='Filter 1', label2='Filter 2'):
    # Calculate the frequency response for the first filter
    w1, h1 = signal.sosfreqz(sos1, worN=1024, fs=fs)
    # Calculate the frequency response for the second filter
    w2, h2 = signal.sosfreqz(sos2, worN=1024, fs=fs)
    # plot
    plt.figure(figsize=(10, 6))
    plt.plot(w1, 20 * np.log10(abs(h1)), label=label1)
    plt.plot(w2, 20 * np.log10(abs(h2)), label=label2)
    # Add titles and labels
    plt.title('Frequency Response of the Filters')
    plt.xlabel('Frequency (Hz)')
    plt.ylabel('Amplitude (dB)')
    plt.grid()
    plt.legend()  # Add a legend to distinguish the filters
    plt.show()

def check_stability(sos):
    stable = True  
    for i, section in enumerate(sos):
        b0, b1, b2, a0, a1, a2 = section
        a_norm = np.array([a0, a1, a2]) / a0
        # Calculate the poles of the current section
        poles = np.roots(a_norm)
        # Check if the magnitude of all poles is less than 1 (stability criterion)
        if np.all(np.abs(poles) < 1):
            print(f"Section {i} is stable. Poles: {poles}")
        else:
            print(f"Section {i} is **not stable**. Poles: {poles}")
            stable = False  # If any section is unstable, mark the filter as unstable
    return stable

if __name__ == "__main__":
    # Design of the IIR filter (Chebyshev Type II for good out-of-band performance)
    N, Wn = signal.cheb2ord([low_pass, high_pass], [low_stop, high_stop], 
                            gpass=Gain_passband, gstop=Attenuation_stop, analog=False)  # Calculate the minimum order N and the cutoff frequencies Wn
    b, a = signal.cheby2(N, Attenuation_stop, Wn, btype='bandpass')  # Design the Chebyshev Type II bandpass filter
    # Visualization of the IIR sections in biquad form (e.g., 6 sections)
    sos = signal.tf2sos(b, a)  # Convert the filter to Second Order Sections (SOS) format
    quantized_sos = np.trunc(sos * quantization_factor) / quantization_factor
    
    # Formating the coefficient for inclusion in python / c++ files
    formatted_b_cpp = "const coef_t b_coeff_array[{}][3] = {{\n".format(len(quantized_sos))  # Initialize for b coefficients
    formatted_a_cpp = "const coef_t a_coeff_array[{}][2] = {{\n".format(len(quantized_sos))  # Initialize for a coefficients
    for i, section in enumerate(quantized_sos):
        b0, b1, b2, a0, a1, a2 = section  # Unpack the coefficients
        formatted_b_cpp += f"\t{{ {b0:<17}, {b1:<17}, {b2:<17} }}, // IIR inst {i}\n"
        formatted_a_cpp += f"\t{{ {a1:<17}, {a2:<17} }}, // IIR inst {i}\n"
    formatted_b_cpp += "};\n"
    formatted_a_cpp += "};\n"

    formatted_sos_py = "[\n" + ",\n".join(f"    [{', '.join(f'{coef:<17}' for coef in section)}]" for section in quantized_sos) + "\n])"
    print(f"Quantized IIR coefficients (Python): \r\n {formatted_sos_py}")
    print(f"Quantized IIR coefficients (C++):")
    print(formatted_b_cpp)
    print(formatted_a_cpp)

    check_stability(quantized_sos)

    plot_frequency_response(sos,quantized_sos,fs,"Original coefficient","Quantized coefficients")








