% Build a package-local mode/start file for the D56-B mechanics rung.
% This is not an estimated posterior mode and not a tuned covariance protocol.

mod_path = fullfile('..', 'local_inputs', 'd56b_mcmc.mod');
out_path = fullfile('..', 'local_inputs', 'd56b_start_mode.mat');
txt = fileread(mod_path);
start_idx = strfind(txt, 'estimated_params;');
end_idx = strfind(txt(start_idx:end), 'end;');
block = txt(start_idx:start_idx + end_idx(1) - 2);
lines = strsplit(block, newline);

xparam1 = [];
parameter_names = {};
prior_std = [];
for i = 1:numel(lines)
    line = strtrim(lines{i});
    if isempty(line) || strncmp(line, '//', 2) || strcmp(line, 'estimated_params;')
        continue;
    end
    if strncmp(line, 'stderr ', length('stderr '))
        rest = strtrim(line(length('stderr ') + 1:end));
        parts = strsplit(strrep(rest, ';', ''), ',');
        if numel(parts) >= 2
            parameter_names{end + 1, 1} = strtrim(parts{1}); %#ok<SAGROW>
            xparam1(end + 1, 1) = str2double(strtrim(parts{2})); %#ok<SAGROW>
            prior_std(end + 1, 1) = str2double(strtrim(parts{end})); %#ok<SAGROW>
        end
    elseif ~isempty(strfind(line, ','))
        parts = strsplit(strrep(line, ';', ''), ',');
        if numel(parts) >= 2
            parameter_names{end + 1, 1} = strtrim(parts{1}); %#ok<SAGROW>
            xparam1(end + 1, 1) = str2double(strtrim(parts{2})); %#ok<SAGROW>
            prior_std(end + 1, 1) = str2double(strtrim(parts{end})); %#ok<SAGROW>
        end
    end
end

if any(isnan(xparam1)) || any(isnan(prior_std))
    error('D56-B start mode contains NaN initial values or prior spreads');
end
if any(prior_std <= 0)
    error('D56-B start mode contains nonpositive prior spreads');
end

hh = diag(1 ./ (prior_std .^ 2));
save(out_path, 'xparam1', 'parameter_names', 'hh');
fprintf('Wrote %s with %d active estimated entries and diagonal hh\n', out_path, numel(xparam1));
