%% Export FIR coefficients (Num) to a C header for HLS
fprintf('Taps: %d, sum|h| = %.4f\n', numel(Num), sum(abs(Num)));

fid = fopen('fir_coeffs.h', 'w');
fprintf(fid, '#define N_TAPS %d\n\n', numel(Num));
fprintf(fid, 'const data_t coeffs[N_TAPS] = {\n');
fprintf(fid, '    %.12f,\n', Num(1:end-1));
fprintf(fid, '    %.12f\n};\n', Num(end));
fclose(fid);

disp('Written to fir_coeffs.h');