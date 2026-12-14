# Senior-PI Readout: D331

D331's pre-solver parameter audit is valid, but the prefix-ladder conclusion is corrected: changing `simul.periods` did not truncate `M_.surprise_shocks`, so the short-prefix rows still used the full 185-row shock sequence. Treat D331 as same-surface pre-solver parameter match plus an invalid prefix ladder. D332 must run true shock-row truncation.
