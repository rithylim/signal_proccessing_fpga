SOS_g = SOS;
SOS_g(1,1:3) = SOS_g(1,1:3) * prod(G(:));

[nsig, N] = size(modulated);
y_fir = zeros(nsig, N);
y_iir = zeros(nsig, N);
for k = 1:nsig
    x = modulated(k,:);
    y_fir(k,:) = filter(Num, 1, x);
    y_iir(k,:) = sosfilt(SOS_g, x);
end

[H_fir, f] = freqz(Num, 1, 8192, Fs);
[H_iir, ~] = freqz(SOS_g, 8192, Fs);
[gd_fir, ~] = grpdelay(Num, 1, 8192, Fs);
[gd_iir, ~] = grpdelay(SOS_g, 8192, Fs);

figure
plot(f/1e6, 20*log10(abs(H_fir)), 'LineWidth', 1.2); hold on
plot(f/1e6, 20*log10(abs(H_iir)), 'LineWidth', 1.2); hold off
xlim([0 50]); ylim([-120 5]); grid on
xlabel('Frequency (MHz)'); ylabel('Magnitude (dB)')
legend('FIR (61 taps)', 'IIR (order 8)')
title('Magnitude response')

pts = [20 24 25 26 30] * 1e6;
fprintf('\nFrequency    FIR (dB)    IIR (dB)\n');
for fq = pts
    i = find(f >= fq, 1);
    fprintf('%5.1f MHz  %9.2f  %9.2f\n', fq/1e6, 20*log10(abs(H_fir(i))), 20*log10(abs(H_iir(i))));
end

pb = f >= 24e6 & f <= 26e6;
fprintf('\nPassband 24-26 MHz ripple:\n');
fprintf('FIR: %.2f to %.2f dB\n', min(20*log10(abs(H_fir(pb)))), max(20*log10(abs(H_fir(pb)))));
fprintf('IIR: %.2f to %.2f dB\n', min(20*log10(abs(H_iir(pb)))), max(20*log10(abs(H_iir(pb)))));

fprintf('\nPassband group delay (median, 24-26 MHz):\n');
fprintf('FIR: %.1f ns\n', median(gd_fir(pb))/Fs*1e9);
fprintf('IIR: %.1f ns\n', median(gd_iir(pb))/Fs*1e9);

k = 4;
x = modulated(k,:);
Nf = length(x);
fv = (0:Nf-1)*Fs/Nf;
Pin = abs(fft(x))*2/Nf;
Pfir = abs(fft(y_fir(k,:)))*2/Nf;
Piir = abs(fft(y_iir(k,:)))*2/Nf;
half = 1:floor(Nf/2);

figure
plot(fv(half)/1e6, 20*log10(Pin(half)+eps), 'Color', [0.8 0.6 0.6]); hold on
plot(fv(half)/1e6, 20*log10(Pfir(half)+eps), 'LineWidth', 1.2)
plot(fv(half)/1e6, 20*log10(Piir(half)+eps), 'LineWidth', 1.2); hold off
xlim([0 50]); ylim([-160 40]); grid on
xlabel('Frequency (MHz)'); ylabel('Magnitude (dB)')
legend('Input', 'FIR output', 'IIR output')
title(sprintf('Spectrum comparison, f0 = %.1f MHz', f0_list(k)/1e6))