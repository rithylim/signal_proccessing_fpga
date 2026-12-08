
numerator   = Num;
denominator = 1;
sys = tf(numerator, denominator, 1/10e6)


b = numerator;
a = denominator;

nsig  = size(modulated, 1);
y_ref = zeros(size(modulated));
y_sys = zeros(size(modulated));

for k = 1:nsig
    x = modulated(k, :);
    y_sys(k, :) = filter(b, a, x);
    y_ref(k, :) = filter(Num, 1, x);
end

err = max(abs(y_sys - y_ref), [], 2);
T = table(f0_list.'/1e6, err, 'VariableNames', {'f0_MHz', 'max_err_vs_filter'});
disp(T)

k  = 2;
Ta = N/Fs;
f  = (0:N/2)/Ta;
S  = @(x) 2*abs(fft(x))/N;

Sref = S(y_ref(k,:));  Sref = Sref(1:N/2+1);
Ssys = S(y_sys(k,:));  Ssys = Ssys(1:N/2+1);

figure('Name', 'Transfer function simulation', 'Position', [100 100 1000 700]);

subplot(2,1,1);
plot(t*1e6, y_ref(k,:), 'b'); hold on;
plot(t*1e6, y_sys(k,:), '--r'); hold off; grid on;
title(sprintf('Output, f0 = %.1f MHz: filter() (blue) vs transfer function (red dashed)', f0_list(k)/1e6));
xlabel('Time (\mus)'); ylabel('Amplitude');

subplot(2,1,2);
stem(f/1e6, Sref, 'b', 'Marker', 'none'); hold on;
stem(f/1e6, Ssys, 'r', 'Marker', 'none'); hold off; grid on;
xlim([10 40]); xline([20 24 26 30], ':k');
title('Spectrum after filter (blue: filter(), red: transfer function)');
xlabel('f (MHz)'); ylabel('Amplitude');