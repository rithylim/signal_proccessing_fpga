clear; clc; close all;

Fs    = 100e6;
N     = 512;
t     = (0:N-1) / Fs;
Nharm = 10;

f0_list = [200e3 500e3 1e6 1.5e6 5e6 7.4e6];
Vpp_sq  = 2000;

square_waves = zeros(numel(f0_list), N);
for k = 1:numel(f0_list)
    sq = gen_square(f0_list(k), t, Nharm);
    square_waves(k, :) = sq / (max(sq) - min(sq)) * Vpp_sq;
end

Fc      = 25e6;
Vpp_sin = 2;
sine    = (Vpp_sin/2) * sin(2*pi*Fc*t);

modulated = square_waves .* sine;

load('fir_coeffs.mat');
filtered = zeros(size(modulated));
for k = 1:numel(f0_list)
    filtered(k, :) = filter(Num, 1, modulated(k, :));
end

Ta = N / Fs;
f  = (0:N/2) / Ta;
P1_mod = 2*abs(fft(modulated, [], 2))/N;  P1_mod = P1_mod(:, 1:N/2+1);
P1_fil = 2*abs(fft(filtered,  [], 2))/N;  P1_fil = P1_fil(:, 1:N/2+1);

nsig = numel(f0_list);

figure('Name', 'Modulated signals', 'Position', [50 50 1200 900]);
for k = 1:nsig
    ymax = max(P1_mod(k, :)) * 1.1;

    subplot(nsig, 2, 2*k - 1);
    plot(t*1e6, modulated(k, :), 'b'); grid on;
    ylim([-1100 1100]);
    title(sprintf('Modulated %.1f MHz - time', f0_list(k)/1e6));
    ylabel('Amplitude');

    subplot(nsig, 2, 2*k);
    stem(f/1e6, P1_mod(k, :), 'b', 'Marker', 'none', 'LineWidth', 1.5); hold on;
    xline([20 24 26 30], ':r'); hold off;
    grid on; xlim([10 40]); ylim([0 ymax]);
    title(sprintf('Modulated %.1f MHz - FFT', f0_list(k)/1e6));
    ylabel('Amplitude');
end
subplot(nsig, 2, 2*nsig - 1); xlabel('Time (\mus)');
subplot(nsig, 2, 2*nsig);     xlabel('f (MHz)');

figure('Name', 'Filtered signals', 'Position', [100 50 1200 900]);
for k = 1:nsig
    ymax = max(P1_mod(k, :)) * 1.1;

    subplot(nsig, 2, 2*k - 1);
    plot(t*1e6, filtered(k, :), 'b'); grid on;
    ylim([-1100 1100]);
    title(sprintf('Filtered %.1f MHz - time', f0_list(k)/1e6));
    ylabel('Amplitude');

    subplot(nsig, 2, 2*k);
    stem(f/1e6, P1_mod(k, :), 'Color', [1 0.7 0.7], 'Marker', 'none'); hold on;
    stem(f/1e6, P1_fil(k, :), 'b', 'Marker', 'none', 'LineWidth', 1.5);
    xline([20 24 26 30], ':r'); hold off;
    grid on; xlim([10 40]); ylim([0 ymax]);
    title(sprintf('Filtered %.1f MHz - FFT', f0_list(k)/1e6));
    ylabel('Amplitude');
end
subplot(nsig, 2, 2*nsig - 1); xlabel('Time (\mus)');
subplot(nsig, 2, 2*nsig);     xlabel('f (MHz)');
legend('Before filter', 'After filter');

function sq = gen_square(f0, t, Nharm)
    sq = zeros(size(t));
    for m = 1:2:(2*Nharm - 1)
        sq = sq + (4/pi) * sin(2*pi*m*f0*t) / m;
    end
end