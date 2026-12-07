clc; clear; close all;

Fs    = 100e6;
N     = 512;
Ts    = 1/Fs;
t     = (0:N-1) * Ts;
Ta    = N * Ts;                 % 5.12 µs
Nharm = 10;
f0_list = [200e3 500e3 1.6e6 5e6 7.4e6];

% 5 square waves
square_waves = zeros(numel(f0_list), N);
for k = 1:numel(f0_list)
    square_waves(k, :) = gen_square(f0_list(k), t, Nharm);
end

% Sine carrier 25 MHz
Fc   = 25e6;
sine = sin(2*pi*Fc*t);

% Group the 6 signals
signals = [square_waves; sine];              % 6 x 512
nsig    = size(signals, 1);

% FFT -> single-sided amplitude spectrum
Y  = fft(signals, [], 2);
P2 = abs(Y) / N;
P1 = P2(:, 1:N/2+1);
P1(:, 2:end-1) = 2 * P1(:, 2:end-1);
f  = (0:N/2) / Ta;                           % 0 -> 50 MHz

figure('Name', 'FFT of the 6 waves');
for k = 1:nsig
    subplot(nsig, 1, k);
    stem(f/1e6, P1(k, :), 'Marker', 'none', 'LineWidth', 1.5);
    grid on; ylim([0 1.4]);

    if k <= numel(f0_list)                   % square waves: auto zoom
        f0   = f0_list(k);
        fmax = min((2*Nharm) * f0, Fs/2);
        xlim([0 fmax/1e6]);
        title(sprintf('Single-sided spectrum - square %.1f MHz', f0/1e6));
    else                                     % sine carrier
        xlim([0 50]);
        title('Single-sided spectrum - sine 25 MHz (carrier)');
    end
    xlabel('f (MHz)'); ylabel('Amplitude');
end

function sq = gen_square(f0, t, Nharm)
    sq = zeros(size(t));
    for m = 1:2:(2*Nharm - 1)
        sq = sq + (4/pi) * sin(2*pi*m*f0*t) / m;
    end
end