#include <string.h>
#include "filters.h"

// Function to read samples from a file
std::vector<data_t> read_samples_from_file(const std::string& filename) {
    std::vector<data_t> samples;
    std::ifstream file(filename);
    data_t sample;

    if (!file.is_open()) {
        std::cerr << "Error: Could not open file " << filename << std::endl;
        return samples;
    }

    while (file >> sample) {
        samples.push_back(sample);
    }

    file.close();
    return samples;
}

// Function to verify output against golden reference
bool verify_output(const std::vector<data_t>& output, const std::vector<data_t>& golden, data_t tolerance) {
    if (output.size() != golden.size()) {
        std::cerr << "Error: Output size (" << output.size()
                  << ") doesn't match golden reference size (" << golden.size() << ")!" << std::endl;
        return false;
    }

    int mismatches = 0;
    for (size_t i = 0; i < output.size(); ++i) {
        if (hls::abs(output[i] - golden[i]) > tolerance) {
            std::cout << "Mismatch at sample " << i << ": Output = " << output[i]
                      << ", Golden = " << golden[i] << std::endl;
            mismatches++;
        }
    }

    if (mismatches > 0) {
        std::cout << "Total mismatches: " << mismatches << " out of " << output.size() << " samples." << std::endl;
        return false;
    }

    std::cout << "All " << output.size() << " samples match within tolerance." << std::endl;
    return true;
}

// Function to write vector data to a file
void write_output_to_file(const std::vector<data_t>& output_data, const std::string& filename) {
    // Open the file in write mode
    std::ofstream outfile(filename);

    // Check if the file is opened successfully
    if (!outfile.is_open()) {
        std::cerr << "Error: Could not open the file " << filename << " for writing." << std::endl;
        return;
    }

    // Write each element in the output_data vector to the file
    for (size_t i = 0; i < output_data.size(); ++i) {
        outfile << output_data[i] << std::endl; // Write each value followed by a newline
    }

    // Close the file
    outfile.close();
    std::cout << "Output data written to " << filename << std::endl;
}

int main() {
    // File paths
	const std::string FILES_PATH = "C:\\Users\\rithy\\Desktop\\N7-ESECA\\SignalProcessing\\pre_lab\\hls_src\\python\\";
    const std::string INPUT_FILE = FILES_PATH+"input_samples.txt";
    const std::string GOLDEN_FILE = FILES_PATH+"golden_output.txt";
    const std::string OUTPUT_FILE = FILES_PATH+"hls_output.txt";

    // Tolerance for comparison (adjust as needed)
    const data_t TOLERANCE = 1.0 / 16384;   // 2^-14

    // Read input samples
    std::vector<data_t> input_data = read_samples_from_file(INPUT_FILE);
    if (input_data.empty()) {
        std::cerr << "Error: No input data read. Exiting." << std::endl;
        return 1;
    }

    // Read golden output
    std::vector<data_t> golden_data = read_samples_from_file(GOLDEN_FILE);
    if (golden_data.empty()) {
        std::cerr << "Error: No golden data read. Exiting." << std::endl;
        return 1;
    }

    // Create input and output streams
    stream_t input_stream;
    stream_t output_stream;

    std::vector<data_t> output_data;

    // Fill input stream
    for (const auto& sample : input_data) {
        input_stream.write(sample);
        // Call FIR filter function
        fir_filter(input_stream, output_stream);
        // Read output stream
        output_data.push_back(output_stream.read());
    }

    // Save output in a file
    write_output_to_file(output_data,OUTPUT_FILE);

    // Verify output against golden reference
    bool success = verify_output(output_data, golden_data, TOLERANCE);

    if (success) {
        std::cout << "Test PASSED!" << std::endl;
        return 0;
    } else {
        std::cout << "Test FAILED!" << std::endl;
        return 1;
    }
}
