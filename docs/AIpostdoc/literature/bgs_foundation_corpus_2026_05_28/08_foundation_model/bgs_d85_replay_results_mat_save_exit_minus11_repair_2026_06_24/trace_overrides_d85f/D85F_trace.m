function D85F_trace(msg)
global M_
try
    if exist('M_', 'var') && isstruct(M_) && isfield(M_, 'dname') && ~isempty(M_.dname)
        path = [M_.dname filesep 'Output' filesep M_.fname '_d85f_trace.log'];
    else
        path = 'd85f_trace_global.log';
    end
    fid = fopen(path, 'a');
    if fid >= 0
        fprintf(fid, '%s\n', msg);
        fclose(fid);
    end
    fprintf('D85F_TRACE %s\n', msg);
catch
    fprintf('D85F_TRACE_ERROR %s\n', msg);
end
end
