// Diagnostic-only OBC branch for tool testing, not a BGS model.
// Candidate world: product-zero complementarity equality plus bounds documented separately.
var r rn comp_gap;
varexo eps_rn;
parameters rho x_bar;
rho = 0.8;
x_bar = 0.0;

model;
rn = rho*rn(-1) + eps_rn;
comp_gap = (r - x_bar)*(r - rn);
comp_gap = 0;
end;
