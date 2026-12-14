// Diagnostic-only OBC branch for tool testing, not a BGS model.
// Candidate world: source placeholder used by pydsge-style model files before OBC runtime.
var r rn;
varexo eps_rn;
parameters rho x_bar;
rho = 0.8;
x_bar = 0.0;

model;
rn = rho*rn(-1) + eps_rn;
r = rn;
end;
