#include "filters.h"

// IIR filter function
void iir_filter(data_t& x, data_t& y, const data_t b[IIR_ORDER+1], const data_t a[IIR_ORDER], const int iir_index ) {


    // Shift register to store previous inputs and output
    static data_t x_delayed[IIR_INST][IIR_ORDER]={0}; // 'static' key word maintain the value between function calls
    static data_t y_delayed[IIR_INST][IIR_ORDER]={0};


    acc_t acc;

	// compute acc
 
    // y data casting for bit reduction (rounding , saturation)
    // Check for overflow before casting


    // Shift the registers

}

void cascades_iir_filter(stream_t& input_stream, stream_t& output_stream) {
	data_t x_in, y_out;
    data_t temp[IIR_INST+1];

	if (!input_stream.empty()) {
		// Read input sample
		input_stream >> temp[0];


		y_out = temp[IIR_INST]; // Final output from the last filter

		// Write output sample
		output_stream << y_out;
	}
}
