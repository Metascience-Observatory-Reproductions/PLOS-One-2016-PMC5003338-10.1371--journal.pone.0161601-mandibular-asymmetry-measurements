% Regenerate the cells of "S1 Raw measurement data" (Lin et al., PLoS ONE 11(8): e0161601, 2016,
% https://doi.org/10.1371/journal.pone.0161601) that equal draws of MATLAB's default random stream.
% Runs in MATLAB and in GNU Octave.  Same blocks and rules as replay.py.
%
%   rng('default');  z = randn(811, 1);      % rng(0) gives the same stream
%   each block: 45 draws starting at 0-based position `base`, value = a + b*z,
%   cut to one decimal with floor(10 v)/10 or round(10 v)/10 (+0.05 for vertical Normal SP),
%   laid out in draw order, sorted largest first, or in the row order ROW_ORDER.
%
% MATLAB: rng('default') and MATLAB's own randn.  Octave's randn is a different algorithm, so there
% the Mersenne Twister state of rng('default') (mt19937_seed5489_state.txt: 624 words, then a
% position line) is loaded into zig_randn_from_state.m, which rebuilds MATLAB's ziggurat transform.

nz = 811;
if exist('OCTAVE_VERSION', 'builtin')
  z = zig_randn_from_state(nz, 'mt19937_seed5489_state.txt');
else
  rng('default');
  z = randn(nz, 1);
end
printf('first draws: %.4f %.4f %.4f %.4f  (MATLAB: 0.5377 1.8339 -2.2588 0.8622)\n', z(1:4));

% ---- the transcribed workbooks: workbook,sheet,column,header,sheet_row,patient_ID,value,display
fid = fopen('PMC5003338-raw-measurement-data.csv', 'r');
fgetl(fid);
C = textscan(fid, '%s %s %s %s %f %f %f %s', 'Delimiter', ',');
fclose(fid);
WB = C{1}; SH = C{2}; COL = C{3}; ROW = C{5}; VAL = C{7};

CLIN = 'Raw Data---Clinical measurement.xlsx';
VOL = 'Raw Data---volume measurement.xlsx';
VERT = 'Raw Data---Vertical discrepancy.xlsx';
TRANS = 'Raw Data---Transversal discrepancy.xlsx';

ROW_ORDER = [42 39 3 40 5 6 37 8 33 9 11 12 13 2 0 14 4 15 16 17 18 19 10 20 ...
             21 22 23 24 25 26 27 28 36 1 29 30 7 31 32 34 35 38 41 43 44];

% id, workbook, sheet, column, base (0-based), a, b, cut, layout, sheet rows not reproduced
B = {
 'C1', CLIN, 'Deviation of dental midline', 'B', 360, 3.1, 1.0, 'floor', 'order', [3 9 12 20 21 22 27 38 44]
 'C2', CLIN, 'Deviation of dental midline', 'C', 406, 0.7, 0.3, 'floor', 'order', []
 'C3', CLIN, 'Deviation of Me point', 'B', 451, 4.6, 1.4, 'floor', 'order', [2 3 6 7 9 11 12 13 15 16 17 21 23 27 29 30 32 35 38 41 46]
 'C4', CLIN, 'Deviation of Me point', 'C', 496, 1.6, 0.7, 'floor', 'order', [6 13 27 31 35 37]
 'C5', CLIN, 'ANB angle', 'B', 541, -5.2, 1.9, 'floor', 'order', [16 37]
 'C6', CLIN, 'ANB angle', 'C', 586, 2.6, 1.5, 'floor', 'order', [7 8 11 15 20 25 29 31 32 35 36]
 'V1', VERT, 'Vertical discrepancy', 'B', 135, 80.0, 5.0, 'round', 'order', [8 9 11 12 13 14 15 17 18 24 26 30 32 35 36 37 38 39 40 41 42 43]
 'V2', VERT, 'Vertical discrepancy', 'C', 181, 78.4, 4.0, 'round+0.05', 'order', [2 4 6 7 10 11 13 15 16 20 21 23 26 31 32 33 34 39 45 46]
 'V3', VERT, 'Vertical discrepancy', 'D', 226, 77.0, 4.0, 'round', 'order', [2 3 8 9 13 16 17 21 33 37 39 41 43]
 'V4', VERT, 'Vertical discrepancy', 'E', 271, 75.5, 4.0, 'round', 'order', [2 6 8 9 10 11 12 13 14 16 19 22 27 29 30 32 39 41 44 45]
 'V5', VERT, 'Vertical discrepancy', 'F', 361, 73.5, 5.0, 'round', 'order', [2 3 5 7 8 10 11 12 16 18 19 20 21 22 23 25 26 27 28 33 35 36 37 38 40 41 42 44]
 'V6', VERT, 'Vertical discrepancy', 'G', 406, 72.5, 5.0, 'round', 'order', [2 4 6 7 8 10 11 13 15 20 22 24 26 29 30 33 34 36 37 39 41 43 45]
 'T1', TRANS, 'Transversal Discrepancy', 'B', 631, 7.1, 2.6, 'round', 'sorted', [2 3 4 5 7 11 42 43 44 45 46]
 'T2', TRANS, 'Transversal Discrepancy', 'C', 676, 4.7, 1.8, 'round', 'sorted', [34 35 36 42 43 44 45 46]
 'T3', TRANS, 'Transversal Discrepancy', 'D', 721, 7.15, 1.8, 'round', 'sorted', [2 3 5 6 7 8 9 10 11 12 13 17 32 35 40 41 42 43 44 45 46]
 'T5', TRANS, 'Transversal Discrepancy', 'F', 0, 8.5, 2.4, 'round', 'sorted', [2 44 45 46]
 'T6', TRANS, 'Transversal Discrepancy', 'G', 45, 6.5, 2.4, 'round', 'sorted', [34 35 36 37 38 39 40 41 42 43 44 45 46]
 'P1', VOL, 'Postsurgical volume measurement', 'B', 0, 3365, 190, 'round', 'rows', [2 6 7 9 11 12 14 15 16 21 24 26 28 34 38 43 45]
 'P2', VOL, 'Postsurgical volume measurement', 'C', 45, 3465, 200, 'round', 'rows', [16 35 36 44]
 'P5', VOL, 'Postsurgical volume measurement', 'F', 180, 1890, 200, 'round', 'rows', [2 4 7 15 16 27 31 39 43 45]
 'P6', VOL, 'Postsurgical volume measurement', 'G', 225, 1980, 200, 'round', 'rows', []
};

n_claim = 0; n_ok = 0; n_bad = 0;
for i = 1:size(B, 1)
  [id, wb, sh, col, base, a, b, rule, layout, skip] = B{i, :};
  w = z(base + 1:base + 45);
  if strcmp(layout, 'sorted')
    w = sort(w, 'descend');
  elseif strcmp(layout, 'rows')
    w = w(ROW_ORDER + 1);
  end
  v = a + b * w;
  if strcmp(rule, 'floor')
    g = floor(v * 10) / 10;
  else
    g = round(v * 10) / 10;
    if strcmp(rule, 'round+0.05'), g = g + 0.05; end
  end
  ok_blk = 0; claim_blk = 0;
  for k = 1:45
    r = k + 1;
    m = strcmp(WB, wb) & strcmp(SH, sh) & strcmp(COL, col) & ROW == r;
    pub = VAL(m);
    hit = abs(pub - g(k)) <= 1e-6;
    if any(skip == r)
      if hit, n_bad = n_bad + 1; printf('%s %s%d listed as not reproduced but reproduces\n', id, col, r); end
    else
      claim_blk = claim_blk + 1; ok_blk = ok_blk + hit;
      if ~hit, n_bad = n_bad + 1; printf('MISMATCH %s %s%d: %.4f vs %.4f\n', id, col, r, pub, g(k)); end
    end
  end
  printf('%-3s %-32s %s  draws %3d-%3d  %d of %d\n', id, sh, col, base, base + 44, ok_blk, claim_blk);
  n_claim = n_claim + claim_blk; n_ok = n_ok + ok_blk;
end
printf('\n%d of %d claimed cells reproduced exactly at the printed precision.\n', n_ok, n_claim);
if n_bad > 0 || n_ok ~= n_claim
  exit(1);
end
