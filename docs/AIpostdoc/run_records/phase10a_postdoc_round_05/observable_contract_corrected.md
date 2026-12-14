# Corrected Observable Contract

Date: 2026-05-16T23:07:38+05:00
Status: corrected final-CSV observable contract; production data/likelihood readiness remains blocked.

## Correction Of Round 4 Bug

Round 4 parsed `BGS_est_data.csv` with the default comma delimiter and incorrectly reported one
collapsed column. The file is semicolon-delimited. Round 5 corrects this and records the mistake as
an audit finding, not a cosmetic issue.

## Final CSV Facts

- Delimiter: semicolon.
- Rows excluding header: 187.
- Columns including date: 17.
- First date: `1-apr-73`.
- Last date: `01-Oct-2019`.
- Missing cells by exact empty/NaN check: all zero.

## Observable Mapping Table

| CSV index | CSV column | YAML observable mapping | Missing cells | Order note |
| ---: | --- | --- | ---: | --- |
| 0 | `date` | `not_in_bgs_rnk_exo_yaml_observables` | 0 | `matches_script` |
| 1 | `GDP` | `trend + dy` | 0 | `matches_script` |
| 2 | `Cons` | `trend + dc` | 0 | `matches_script` |
| 3 | `Inv` | `trend + di` | 0 | `matches_script` |
| 4 | `Lab` | `mean_l + l` | 0 | `matches_script` |
| 5 | `Hours` | `not_in_bgs_rnk_exo_yaml_observables` | 0 | `script_index_None` |
| 6 | `Infl` | `mean_Pi + Pi` | 0 | `script_index_5` |
| 7 | `Wage` | `trend + dw` | 0 | `script_index_6` |
| 8 | `FFR` | `(PI/(beta*gamma^(-sig_c))-1)*100 + r` | 0 | `script_index_7` |
| 9 | `CB_Bonds` | `not_in_bgs_rnk_exo_yaml_observables` | 0 | `script_index_8` |
| 10 | `CB_Loans` | `eps_qe_k_GDP` | 0 | `matches_script` |
| 11 | `CBL` | `cbl` | 0 | `matches_script` |
| 12 | `CB_Bonds_10Y` | `eps_qe_b_GDP` | 0 | `script_index_9` |
| 13 | `BAASpread` | `not_in_bgs_rnk_exo_yaml_observables` | 0 | `script_index_None` |
| 14 | `GZSpread` | `mean_spread + excessreturnkb` | 0 | `script_index_13` |
| 15 | `ACMTP10` | `not_in_bgs_rnk_exo_yaml_observables` | 0 | `script_index_14` |
| 16 | `R10obs` | `not_in_bgs_rnk_exo_yaml_observables` | 0 | `script_index_15` |

## Load Script Witness

The source MATLAB script writes the final table in this order:

```text
date, GDP, Cons, Inv, Lab, Infl, Wage, FFR, CB_Bonds, CB_Bonds_10Y, CB_Loans, CBL, BAA, GZSpread, ACMTP10, R10obs
```

Relevant construction lines:

```text
150: Inv = diff( log( (data.GPDI+data.PCEDG) ./ data.GDPDEF ./ data.CNP16OV_ma)*100 );
151: 
152: % 4. Average hours worked (weekly numbers * 13 = quarterly)
153: Lab = log(13*data.AWHNONAG .* data.CE16OV./ data.CNP16OV_ma)*100; 
154: Lab = Lab(2:end,1);
155: Lab = Lab-mean(Lab);
156: 
157: % 5. Inflation (based on GDP deflator)
158: Infl = diff(log(data.GDPDEF))*100;
159: 
160: % 6. Real wage growth
161: Wage = diff(log(data.COMPNFB ./ data.GDPDEF))*100;
162: 
163: % 7. Quarterly Fed funds rate
164: FFR = data.FEDFUNDS ./ 4;
165: FFR = FFR(2:end,1);
166: 
167: % 8. 10-year equivalent Treasury / GDP (both in bil), in %
168: CB_Bonds_10Y = ( data.TreasurySecurities ./ data.GDP )*100;
169: CB_Bonds_10Y = CB_Bonds_10Y(2:end,1);
170: 
171: % 9. Fed holdings of corporate bonds (in mil while GDP in bil)
172: CB_Loans = ( (data.WSHOMCB + data.FEDDT) ./ data.GDP ) ./10; 
173: CB_Loans = CB_Loans(2:end,1);
174: 
175: % 10. Fed liquidity injections (see Flemings, 2012) in mil while GDP in bn.  
176: CBL = ( (data.WACBS + data.WCPFF + data.TERAUCT + data.OTHLT) ./ data.GDP ) ./10;
177: CBL = CBL(2:end,1);
178: 
179: % Quarterly BAA - 10Y treasury spread 
180: BAA = data.BAA10YM ./4;
181: BAA = BAA(2:end,1);
182: 
183: % 10-year treasury, constant maturity
184: R10obs = data.DGS10 ./ 4;
185: R10obs = R10obs(2:end,1);
186: 
187: % Fed holdings of treasury (in mil while GDP in bil)
188: CB_Bonds = ( (data.TREAST ./ data.GDP) )./10;
189: CB_Bonds(1:find(data.date1=="01-Oct-2002"),1) = 5.5; % set series before 2003Q1 to 5.5%
190: CB_Bonds = CB_Bonds(2:end,1)-5.5; 
191: 
192: %% [5] Load GZ-spread
193: % Downloaded from: https://www.federalreserve.gov/econres/notes/feds-notes/ebp_csv.csv
194: num = readtable('ebp_csv.csv');
195: GZSpread = num.gz_spread;
196: dat = datetime(1973,1:size(num,1),1)';
197: GZSpread = timetable(dat,GZSpread);
198: GZSpread = rmmissing(retime(GZSpread,'quarterly','mean'));
199: t1 = find(GZSpread.dat==strt)+1;
200: t2 = find(GZSpread.dat==ennd);
201: GZSpread = timetable2table(GZSpread(t1:t2,:));
202: GZSpread = table2array(GZSpread(:,2)) ./ 4;
203: 
204: clear t1 t1 dat num 
205: 
206: 
207: %% [6] Load ACM term premium
208: % Downloaded from: https://www.newyorkfed.org/research/data_indicators/term_premia.html
209: num = readtable('ACMTermPremium.xls','Sheet','ACM Monthly');
210: ACMTP10 = num.ACMTP10;
211: dat = datetime(1961,6:size(num,1)+5,1)';
212: ACMTP10 = timetable(dat,ACMTP10);
213: ACMTP10 = rmmissing(retime(ACMTP10,'quarterly','lastvalue'));
214: t1 = find(ACMTP10.dat==strt)+1;
215: t2 = find(ACMTP10.dat==ennd);
216: ACMTP10 = timetable2table(ACMTP10(t1:t2,:));
217: ACMTP10 = table2array(ACMTP10(:,2)) ./ 4;
218: 
219: clear strt ennd t1 t1 dat num 
220: 
221: 
222: %% [7] Save data
223: if sve == 1
224:     delete('BGS_est_data.csv') 
225:     date = data.date1(2:end);
226:     BGS_data = table(date,GDP,...
227:                           Cons,...
228:                           Inv,...
229:                           Lab,...
230:                           Infl,...
231:                           Wage,...
232:                           FFR,...
233:                           CB_Bonds,...
234:                           CB_Bonds_10Y,...
235:                           CB_Loans,...
236:                           CBL,...
237:                           BAA,...
238:                           GZSpread,...
239:                           ACMTP10,...
240:                           R10obs);
```

## Interpretation

The final CSV contains a wider observable/evidence panel than the `bgs_rnk_exo.yaml` observables
block. The YAML maps 11 non-date columns. The final CSV includes additional series such as
`CB_Bonds`, `BAASpread`, `ACMTP10`, and `R10obs` that require separate variant or measurement
mapping before any likelihood/filter claim.

## Dossier Decision

This closes the Round 4 parsing bug and admits a local data-contract subclaim: the durable final CSV
has 187 observations, 17 semicolon-delimited columns, and no literal missing cells. It does not
close raw-source parity, Appendix A mapping, measurement covariance, or likelihood readiness.
