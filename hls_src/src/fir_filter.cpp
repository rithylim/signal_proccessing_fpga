#include "filters.h"


// FIR filter function
void fir_filter(stream_t& input, stream_t& output) {
	//#pragma HLS PIPELINE II=1

	#pragma HLS INTERFACE axis port=input
    #pragma HLS INTERFACE axis port=output
    #pragma HLS INTERFACE ap_ctrl_none port=return




    // Shift register to store previous inputs
    static data_t shift_reg[N_TAPS]={0};


    data_t input_sample, output_sample;
    acc_t acc;

	if (!input.empty()) {

		// Read input sample
		input >> input_sample;



		// Write output sample
		output << output_sample;
    }

}

