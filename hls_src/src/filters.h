#include <iostream>
#include <fstream>
#include <vector>
#include <cmath>
#include <limits>
#include <ap_fixed.h>
#include <hls_stream.h>
#include <hls_math.h>


// Define the data type for input and output
typedef ap_fixed<16, 1> data_t;
typedef ap_fixed<36,4> acc_t;

// Define the AXI stream interfaces
typedef hls::stream<data_t> stream_t;

// FIR filter order
#define N_TAPS 61

// FIR coefficients
const data_t coeffs[N_TAPS] = {
    0.003191557763,
    0.000000000000,
    -0.004708517992,
    -0.000000000000,
    0.007094455519,
    0.000000000000,
    -0.009073472694,
    -0.000000000000,
    0.009781195362,
    -0.000000000000,
    -0.008242818274,
    0.000000000000,
    0.003547845401,
    -0.000000000000,
    0.004931918066,
    0.000000000000,
    -0.017350671956,
    -0.000000000000,
    0.033257197257,
    0.000000000000,
    -0.051560942502,
    -0.000000000000,
    0.070620915250,
    0.000000000000,
    -0.088452851039,
    -0.000000000000,
    0.103021269365,
    0.000000000000,
    -0.112563816731,
    -0.000000000000,
    0.115885571410,
    -0.000000000000,
    -0.112563816731,
    0.000000000000,
    0.103021269365,
    -0.000000000000,
    -0.088452851039,
    0.000000000000,
    0.070620915250,
    -0.000000000000,
    -0.051560942502,
    0.000000000000,
    0.033257197257,
    -0.000000000000,
    -0.017350671956,
    0.000000000000,
    0.004931918066,
    -0.000000000000,
    0.003547845401,
    0.000000000000,
    -0.008242818274,
    -0.000000000000,
    0.009781195362,
    -0.000000000000,
    -0.009073472694,
    0.000000000000,
    0.007094455519,
    -0.000000000000,
    -0.004708517992,
    0.000000000000,
    0.003191557763
};

// // IIR filter order
// #define N 2

// // IIR coefficients
// const data_t b_coeff_array[4][3] = {
//         { ? , ?, ?  }, // IIR inst 0
//         { ? , ?, ?  }, // IIR inst 1
//         { ? , ?, ?  }, // IIR inst 2
//         { ? , ?, ?  }, // IIR inst 3
// };

// const data_t a_coeff_array[4][2] = {
//         { ? , ? }, // IIR inst 0
//         { ? , ? }, // IIR inst 1
//         { ? , ? }, // IIR inst 2
//         { ? , ? }, // IIR inst 3
// };

void fir_filter(stream_t& input, stream_t& output);

void fir_filter_single_core(stream_t& input, stream_t& output);

// void cascades_iir_filter(hls::stream<data_t>& input_stream, hls::stream<data_t>& output_stream);

// void iir_filter(data_t& x, data_t& y, const data_t b[N+1], const data_t a[N] );

