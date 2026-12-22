% Replay Table S4 ("Information of the clinical samples") with MATLAB's default stream.
% MATLAB: a fresh session or rng('default') (Mersenne Twister, seed 5489).
% GNU Octave: loads the same generator state from mt19937_seed5489_state.txt.
if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end

age = floor(18 + 71 * rand(110, 1));               % draws 0-109: Age, subjects 1-110
ct  = (1100 + floor(1901 * rand(55, 1))) / 100;    % draws 110-164: Ct, subjects 1-55

% read the transcribed table (No,Specimen,Sex,Age,Ct,Diagnostic results)
fid = fopen('table_s4.csv');
fgetl(fid);
C = textscan(fid, '%f %s %s %f %s %s', 'Delimiter', ',');
fclose(fid);
age_pub = C{4};
ct_pub = str2double(C{5}(1:55));

not_reproduced = [20 24 44 49 61 76];
age_bad = find(age ~= age_pub)';
ct_ok = sum(abs(ct - ct_pub) < 1e-9);
age_ok = 110 - numel(age_bad);
fprintf('Age: %d of 110 published ages reproduced; not reproduced: %s\n', age_ok, mat2str(age_bad));
fprintf('Ct value: %d of 55 published Ct values reproduced\n', ct_ok);

% Octave only: randi() returns the same integers when started at the same draw.
% (Octave's randi takes more uniforms than it returns, so the Ct check restarts
% the stream and skips the 110 age draws explicitly.)
if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
  age_ri = randi([18 88], 110, 1);
  rand('state', load('mt19937_seed5489_state.txt'));
  rand(110, 1);
  ct_ri = randi([1100 3000], 55, 1) / 100;
  fprintf('Octave randi([18 88]) and randi([1100 3000])/100 give the same values: %d\n', ...
          isequal(age_ri, age) && isequal(ct_ri, ct));
end

n_claimed = 110 - numel(not_reproduced) + 55;
fprintf('%d of %d claimed cells reproduced in MATLAB/Octave.\n', age_ok + ct_ok, n_claimed);
if ~isequal(age_bad, not_reproduced) || ct_ok ~= 55
  exit(1);
end
