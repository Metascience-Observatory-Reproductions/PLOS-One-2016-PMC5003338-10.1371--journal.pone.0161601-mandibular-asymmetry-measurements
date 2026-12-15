# Reproducing data in "Comprehensive Analysis of Mandibular Residual Asymmetry after Bilateral Sagittal Split Ramus Osteotomy Correction of Menton Point Deviation" with a random number generator

**Summary**

- 682 per-patient cells of the paper's supplementary file "S1 Raw measurement data" equal draws of MATLAB's default random stream (`rng('default')`, `randn`), cut to one decimal. They are in all four workbooks of the file: clinical measurements (221 cells), vertical (144) and transversal (168) asymmetry lengths, and post-surgical CBCT volumes (149).
- Each reproduced column is 45 consecutive draws, one per patient, of the form a + b × z with round constants (for example 0.7 + 0.3 z for the post-surgical dental-midline deviation, 1980 + 200 z for a post-surgical volume). The transversal columns are the same draws sorted from largest to smallest; the post-surgical volume sheet uses one row order for all four of its reproduced columns.
- The paper presents the file as "S1 Raw measurement data" of "a retrospective cohort study" of "patients with pure hemi-mandibular elongation (HE)"; it does not mention simulated or generated values.
- Of the 263 other cells in these 21 columns, 223 differ from their draw by a whole number of units (whole millimetres or degrees, or whole hundreds of mm³).
- The paper's Table 1 (18 of 18 mean ± SD entries and the three post-surgical p-values 0.106, 0.080, 0.054) and most entries of Tables 2 and 3 equal statistics computed from these workbooks.

## Paper

Han Lin, Ping Zhu, Qiuping Lin, Xiaoqiong Huang, Yue Xu, Xiaoping Yang. "Comprehensive Analysis of Mandibular Residual Asymmetry after Bilateral Sagittal Split Ramus Osteotomy Correction of Menton Point Deviation". *PLoS ONE* 11(8): e0161601 (2016). https://doi.org/10.1371/journal.pone.0161601 · Europe PMC: https://europepmc.org/article/PMC/PMC5003338

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article (https://doi.org/10.1371/journal.pone.0161601), go to Supporting Information and download "S1 Raw measurement data" (`pone.0161601.s004.zip`, also at https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/journal.pone.0161601.s004). Unzip it. The folder `Raw measurement data` holds four workbooks. The reproduced cells are, for example, workbook `Raw Data---Clinical measurement.xlsx`, sheet `Deviation of dental midline`, column C (`Post-surgical group`), cells C2:C46; and workbook `Raw Data---volume measurement.xlsx`, sheet `Postsurgical volume measurement`, column G (`post surgical elongation MA`), cells G2:G46. The table under "Published vs generated values" lists every reproduced column. `PMC5003338-raw-measurement-data.csv` in this repository is a transcription of every numeric cell of the four workbooks (1,440 cells, one per line, with workbook, sheet, column and row), so it can be checked against the original.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/PLOS-One-2016-PMC5003338-10.1371--journal.pone.0161601-mandibular-asymmetry-measurements.git
   cd PLOS-One-2016-PMC5003338-10.1371--journal.pone.0161601-mandibular-asymmetry-measurements
   ```
3. **Install.** Python 3, then
   ```
   pip install -r requirements.txt
   ```
   The replay rebuilds MATLAB's `randn` (the ziggurat algorithm on the Mersenne Twister) in plain Python on top of NumPy's legacy `RandomState(5489)`, whose stream has not changed between NumPy versions. `replay.m` runs the same recipe in MATLAB or GNU Octave.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   first draws of randn after rng('default'): 0.5377 1.8339 -2.2588 0.8622 (MATLAB: 0.5377 1.8339 -2.2588 0.8622)

   block sheet                            col header                              draws    value                      layout reproduced
   C1    Deviation of dental midline      B   Virtual Me point correction group   360-404  floor(3.1 + 1 z)           order  36 of 45
   C2    Deviation of dental midline      C   Post-surgical group                 406-450  floor(0.7 + 0.3 z)         order  45 of 45
   C3    Deviation of Me point            B   Virtual Me point correction group   451-495  floor(4.6 + 1.4 z)         order  24 of 45
   C4    Deviation of Me point            C   Post-surgical group                 496-540  floor(1.6 + 0.7 z)         order  39 of 45
   C5    ANB angle                        B   Virtual Me point correction group   541-585  floor(-5.2 + 1.9 z)        order  43 of 45
   C6    ANB angle                        C   Post-surgical group                 586-630  floor(2.6 + 1.5 z)         order  34 of 45
   V1    Vertical discrepancy             B   Elongation SP                       135-179  round(80 + 5 z)            order  23 of 45
   V2    Vertical discrepancy             C   Normal SP                           181-225  round+0.05(78.4 + 4 z)     order  25 of 45
   V3    Vertical discrepancy             D   Elongation MB                       226-270  round(77 + 4 z)            order  32 of 45
   V4    Vertical discrepancy             E   Normal MB                           271-315  round(75.5 + 4 z)          order  25 of 45
   V5    Vertical discrepancy             F   Elongation MA                       361-405  round(73.5 + 5 z)          order  17 of 45
   V6    Vertical discrepancy             G   Normal MA                           406-450  round(72.5 + 5 z)          order  22 of 45
   T1    Transversal Discrepancy          B   Elongation SP                       631-675  round(7.1 + 2.6 z)         sorted 34 of 45
   T2    Transversal Discrepancy          C   Normal SP                           676-720  round(4.7 + 1.8 z)         sorted 37 of 45
   T3    Transversal Discrepancy          D   Elongation MB                       721-765  round(7.15 + 1.8 z)        sorted 24 of 45
   T5    Transversal Discrepancy          F   Elongation MA                         0-44   round(8.5 + 2.4 z)         sorted 41 of 45
   T6    Transversal Discrepancy          G   Normal MA                            45-89   round(6.5 + 2.4 z)         sorted 32 of 45
   P1    Postsurgical volume measurement  B   Post surgical Normal SP               0-44   round(3365 + 190 z)        rows   28 of 45
   P2    Postsurgical volume measurement  C   Post surgical Elongation SP          45-89   round(3465 + 200 z)        rows   41 of 45
   P5    Postsurgical volume measurement  F   post surgical normal MA             180-224  round(1890 + 200 z)        rows   35 of 45
   P6    Postsurgical volume measurement  G   post surgical elongation MA         225-269  round(1980 + 200 z)        rows   45 of 45

   263 cells of these blocks differ from their draw (not_reproduced.csv).
   682 of 682 claimed cells reproduced exactly at the printed precision.
   ```
   Success is the last line `682 of 682 claimed cells reproduced exactly at the printed precision.` and exit status 0. The script writes `compare.csv` (published, generated and diff for every reproduced cell) and `not_reproduced.csv` (the other cells of these columns).
5. **Check it by hand, without this repository's code.** In a fresh MATLAB session, paste:
   ```matlab
   rng('default');                 % MATLAB's start-up state; rng(0) is the same
   z = randn(451, 1);
   fprintf('%.1f\n', floor(10 * (0.7 + 0.3 * z(407:411))) / 10);
   ```
   It prints `1.0`, `0.6`, `1.0`, `0.8`, `1.0`: draws 406-410 are 1.1287, -0.2900, 1.2616, 0.4754, 1.1741 (MATLAB's own export of these draws is in `rngdetect_replay_kit/matlab_matlab_normal_seed0_406-450.txt`). These equal the published cells of `Raw Data---Clinical measurement.xlsx`, sheet `Deviation of dental midline`, column `Post-surgical group`:

   | printed | published cell | patient ID |
   |---|---|---|
   | 1.0 | C2 = 1 | 1 |
   | 0.6 | C3 = 0.6 | 2 |
   | 1.0 | C4 = 1 | 3 |
   | 0.8 | C5 = 0.8 | 4 |
   | 1.0 | C6 = 1 | 5 |

   GNU Octave's own `randn` is a different algorithm, so this snippet needs MATLAB; in Octave use `replay.m`.
6. **The other languages.** `octave --no-gui replay.m` (or `replay` in MATLAB) ends with `682 of 682 claimed cells reproduced exactly at the printed precision.`

## Dataset

The supplementary file is captioned "S1 Raw measurement data" (Supporting information). The Data availability statement reads: "All relevant data are within the paper and its Supporting Information files." The four workbooks have 45 rows, `patient ID` 1 to 45:

- `Raw Data---Clinical measurement.xlsx`: sheets `ANB angle`, `Deviation of dental midline`, `Deviation of Me point` and `Inclination of occlusal plane`, each with a `Virtual Me point correction group` and a `Post-surgical group` column.
- `Raw Data---volume measurement.xlsx`: sheets `viutual Volume measurement` and `Postsurgical volume measurement`, each with normal- and elongation-side volumes of the SP, MB and MA regions.
- `Raw Data---Vertical discrepancy.xlsx` and `Raw Data---Transversal discrepancy.xlsx`: elongation- and normal-side lengths of the SP, MB and MA regions.

What the paper says the values are:

- "A retrospective cohort study was conducted at the Hospital of Stomatology, Sun Yat-sen University (China) of patients with pure hemi-mandibular elongation (HE) from September 2010 through May 2014." (Abstract, Patients and Methods)
- "Other clinical variables include deviation of Me point, dental midline and molar relationship." (Abstract, Patients and Methods)
- "The volume (mm3) of the residual asymmetry was measured using the Mimics™ automatic function." (Residual asymmetry measurement)
- "CBCT images of patients were acquired six months after surgery. The reconstructed mandible model is divided into two hemi-mandibles along the facial sagittal plane, followed by volumetric measurement (S2 Fig)." (Post-surgical verification)
- "This study included 45 patients." (Abstract, Results)

The article contains no sentence about simulation, random numbers, synthetic or example values.

## Finding

The complete program, in MATLAB (the stream is MATLAB's default one):

```matlab
% Columns of "S1 Raw measurement data" (PLoS ONE 11(8): e0161601) as draws of MATLAB's default stream.
% One vector of 811 standard normal draws; each column takes 45 consecutive draws (one per patient).
% z(k + 1) is draw k counting from 0, so draws 360-404 are z(361:405).
rng('default');                      % same stream as rng(0) or a fresh MATLAB session
z = randn(811, 1);

% ---- Raw Data---Clinical measurement.xlsx: draws in patient order, cut down to 0.1 (floor)
midline_virtual = floor(10 * (3.1  + 1.0 * z(361:405))) / 10;   % Deviation of dental midline, B2:B46
midline_post    = floor(10 * (0.7  + 0.3 * z(407:451))) / 10;   % Deviation of dental midline, C2:C46
me_virtual      = floor(10 * (4.6  + 1.4 * z(452:496))) / 10;   % Deviation of Me point, B2:B46
me_post         = floor(10 * (1.6  + 0.7 * z(497:541))) / 10;   % Deviation of Me point, C2:C46
anb_virtual     = floor(10 * (-5.2 + 1.9 * z(542:586))) / 10;   % ANB angle, B2:B46
anb_post        = floor(10 * (2.6  + 1.5 * z(587:631))) / 10;   % ANB angle, C2:C46

% ---- Raw Data---Vertical discrepancy.xlsx: draws in patient order, rounded to 0.1
vert_elong_SP  = round(10 * (80.0 + 5 * z(136:180))) / 10;          % column B
vert_normal_SP = round(10 * (78.4 + 4 * z(182:226))) / 10 + 0.05;   % column C
vert_elong_MB  = round(10 * (77.0 + 4 * z(227:271))) / 10;          % column D
vert_normal_MB = round(10 * (75.5 + 4 * z(272:316))) / 10;          % column E
vert_elong_MA  = round(10 * (73.5 + 5 * z(362:406))) / 10;          % column F
vert_normal_MA = round(10 * (72.5 + 5 * z(407:451))) / 10;          % column G

% ---- Raw Data---Transversal discrepancy.xlsx: rounded to 0.1, then sorted from largest to smallest
trans_elong_SP  = sort(round(10 * (7.1  + 2.6 * z(632:676))) / 10, 'descend');   % column B
trans_normal_SP = sort(round(10 * (4.7  + 1.8 * z(677:721))) / 10, 'descend');   % column C
trans_elong_MB  = sort(round(10 * (7.15 + 1.8 * z(722:766))) / 10, 'descend');   % column D
trans_elong_MA  = sort(round(10 * (8.5  + 2.4 * z(1:45)))    / 10, 'descend');   % column F
trans_normal_MA = sort(round(10 * (6.5  + 2.4 * z(46:90)))   / 10, 'descend');   % column G

% ---- Raw Data---volume measurement.xlsx, sheet Postsurgical volume measurement:
% rounded to 0.1, then the rows of the sheet put in this order (row 2 holds draw 42 of each block,
% row 3 draw 39, row 4 draw 3; counting from 0 within the block)
row_order = [42 39 3 40 5 6 37 8 33 9 11 12 13 2 0 14 4 15 16 17 18 19 10 20 ...
             21 22 23 24 25 26 27 28 36 1 29 30 7 31 32 34 35 38 41 43 44];
post_normal_SP = round(10 * (3365 + 190 * z(0   + row_order + 1))) / 10;   % column B
post_elong_SP  = round(10 * (3465 + 200 * z(45  + row_order + 1))) / 10;   % column C
post_normal_MA = round(10 * (1890 + 200 * z(180 + row_order + 1))) / 10;   % column F
post_elong_MA  = round(10 * (1980 + 200 * z(225 + row_order + 1))) / 10;   % column G
```

- **Distributions.** Every reproduced column is normal with round constants: means such as 0.7, 1.6, 80, 72.5, 3465 and 1980, and SDs such as 0.3, 1.5, 4, 5, 190 and 200. The program above gives the 682 claimed cells exactly; the other cells of the same columns are listed under "Not explained".
- **Rounding.** The clinical workbook's cells equal floor(10 v)/10 of the generated value v; the same digits come from rounding a − 0.05 + b z (for example round(0.65 + 0.3 z, 1)), `checks.py` item 7. The other workbooks round to one decimal; the vertical `Normal SP` column adds 0.05 after rounding (all 45 of its values end in 5 at the second decimal, item 8).
- **Layouts.** The clinical and vertical columns hold the draws in patient order. The transversal columns hold them sorted from largest to smallest, so their rows run downwards in size. The post-surgical volume sheet holds them in one fixed row order (`row_order`) that fits all four of its reproduced columns (item 5).
- **Stream positions.** Draws 0-89 and 180-269 give the volume sheet and two transversal columns; 135-450 the vertical sheet; 360-630 the clinical sheet; 631-765 three transversal columns. Some draws are used twice: 0-89 in both the transversal MA columns and the volume SP columns, and 406-450 in both the clinical `Post-surgical group` of `Deviation of dental midline` and the vertical `Normal MA` column (item 6). The values therefore could not all have come from one uninterrupted run of the stream; the program above uses one vector of draws for simplicity.
- **Derived columns.** No reproduced column is derived from another. The paper's tables are derived from the workbooks (see Supporting observations).
- The paper does not say that any of these values were simulated or generated.

"How to reproduce" above shows how to run and check this.

## Published vs generated values

One row per reproduced column, with its first and last reproduced cell (built by `readme_table.py` from `compare.csv`; every cell is in `compare.csv`). "Generated" is the generated value cut as printed. Block ids follow the column letters (P1 = column B of the volume sheet, P5 = column F); T4, P3 and P4 are the columns that are not reproduced.

<table>
<tr><th rowspan="2">block</th><th rowspan="2">workbook: sheet, column</th><th rowspan="2">cells reproduced</th><th colspan="3">first reproduced cell</th><th colspan="3">last reproduced cell</th></tr>
<tr><th>cell</th><th>published</th><th>generated</th><th>cell</th><th>published</th><th>generated</th></tr>
<tr><td>C1</td><td>Clinical: Deviation of dental midline, Virtual Me point correction group</td><td>36 of 45</td><td>B2</td><td>2.6</td><td>2.6</td><td>B46</td><td>2.6</td><td>2.6</td></tr>
<tr><td>C2</td><td>Clinical: Deviation of dental midline, Post-surgical group</td><td>45 of 45</td><td>C2</td><td>1</td><td>1</td><td>C46</td><td>0.6</td><td>0.6</td></tr>
<tr><td>C3</td><td>Clinical: Deviation of Me point, Virtual Me point correction group</td><td>24 of 45</td><td>B4</td><td>5.4</td><td>5.4</td><td>B45</td><td>7</td><td>7</td></tr>
<tr><td>C4</td><td>Clinical: Deviation of Me point, Post-surgical group</td><td>39 of 45</td><td>C2</td><td>1</td><td>1</td><td>C46</td><td>2.2</td><td>2.2</td></tr>
<tr><td>C5</td><td>Clinical: ANB angle, Virtual Me point correction group</td><td>43 of 45</td><td>B2</td><td>-5.8</td><td>-5.8</td><td>B46</td><td>-6.8</td><td>-6.8</td></tr>
<tr><td>C6</td><td>Clinical: ANB angle, Post-surgical group</td><td>34 of 45</td><td>C2</td><td>3.3</td><td>3.3</td><td>C46</td><td>2.6</td><td>2.6</td></tr>
<tr><td>V1</td><td>Vertical: Elongation SP</td><td>23 of 45</td><td>B2</td><td>80.2</td><td>80.2</td><td>B46</td><td>84.3</td><td>84.3</td></tr>
<tr><td>V2</td><td>Vertical: Normal SP</td><td>25 of 45</td><td>C3</td><td>75.05</td><td>75.05</td><td>C44</td><td>77.55</td><td>77.55</td></tr>
<tr><td>V3</td><td>Vertical: Elongation MB</td><td>32 of 45</td><td>D4</td><td>76</td><td>76</td><td>D46</td><td>78.3</td><td>78.3</td></tr>
<tr><td>V4</td><td>Vertical: Normal MB</td><td>25 of 45</td><td>E3</td><td>79.5</td><td>79.5</td><td>E46</td><td>73.5</td><td>73.5</td></tr>
<tr><td>V5</td><td>Vertical: Elongation MA</td><td>17 of 45</td><td>F4</td><td>69.2</td><td>69.2</td><td>F46</td><td>74</td><td>74</td></tr>
<tr><td>V6</td><td>Vertical: Normal MA</td><td>22 of 45</td><td>G3</td><td>71.1</td><td>71.1</td><td>G46</td><td>72.2</td><td>72.2</td></tr>
<tr><td>T1</td><td>Transversal: Elongation SP</td><td>34 of 45</td><td>B6</td><td>9.8</td><td>9.8</td><td>B41</td><td>3</td><td>3</td></tr>
<tr><td>T2</td><td>Transversal: Normal SP</td><td>37 of 45</td><td>C2</td><td>8.1</td><td>8.1</td><td>C41</td><td>2.6</td><td>2.6</td></tr>
<tr><td>T3</td><td>Transversal: Elongation MB</td><td>24 of 45</td><td>D4</td><td>9.8</td><td>9.8</td><td>D39</td><td>5</td><td>5</td></tr>
<tr><td>T5</td><td>Transversal: Elongation MA</td><td>41 of 45</td><td>F3</td><td>15.8</td><td>15.8</td><td>F43</td><td>5.3</td><td>5.3</td></tr>
<tr><td>T6</td><td>Transversal: Normal MA</td><td>32 of 45</td><td>G2</td><td>12.1</td><td>12.1</td><td>G33</td><td>5</td><td>5</td></tr>
<tr><td>P1</td><td>Volume: Post surgical Normal SP</td><td>28 of 45</td><td>B3</td><td>3039.8</td><td>3039.8</td><td>B46</td><td>3200.7</td><td>3200.7</td></tr>
<tr><td>P2</td><td>Volume: Post surgical Elongation SP</td><td>41 of 45</td><td>C2</td><td>3416.3</td><td>3416.3</td><td>C46</td><td>3231.8</td><td>3231.8</td></tr>
<tr><td>P5</td><td>Volume: post surgical normal MA</td><td>35 of 45</td><td>F3</td><td>1840.2</td><td>1840.2</td><td>F46</td><td>1588.8</td><td>1588.8</td></tr>
<tr><td>P6</td><td>Volume: post surgical elongation MA</td><td>45 of 45</td><td>G2</td><td>1737.4</td><td>1737.4</td><td>G46</td><td>2110.5</td><td>2110.5</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Table 1 comes from the volume workbook.** All 18 mean ± SD entries of Table 1 (six regions in each group and the six volume differences) equal the file's columns, and the paired t-tests on the file's post-surgical columns give p = 0.106, 0.080 and 0.054, the three p-values the paper prints. Four of these post-surgical columns are reproduced by the generator.
2. **Tables 2 and 3.** 8 of 9 entries of each table equal the file's values. Table 2 prints 6.6±2.1 for the elongation-side SP length where the file gives 6.6±2.2 (SD 2.180); Table 3 prints a vertical SP discrepancy of 1.1±1.5 where the file gives 1.2±1.5 (mean 1.172).
3. **S1 Table.** The Me-point (virtual) 5.4±0.9, dental-midline 2.9±0.6 and 0.7±0.3, and ANB −5.1±1.7 entries equal the file. Three do not: Me-point post-surgical 1.0±0.4 (file 1.4±0.7), ANB post-surgical 2.7±1.0 (file 2.7±0.9) and occlusal-plane inclination post-surgical 1.0±0.4 (file 0.6±0.4). The 16 virtual-group inclinations of 4° or more give 6.2±1.5 against the paper's 6.1±1.3. The Results say "Among the 55 patients, 16 were positive for inclination of the occlusal plane, indicating an incidence of 29.1%"; 16/55 is 29.1%, while every sheet has 45 patients (16/45 = 35.6%).
4. **Whole-unit differences.** Of the 263 cells of the 21 columns that do not equal their draw, 223 differ from it by a nonzero whole number: 124 of 126 in the vertical workbook, 45 of 57 in the transversal, 30 of 49 in the clinical (whole mm or degrees) and 24 of 31 in the volume sheet (whole hundreds of mm³). The differences run from −15 to +12 units, most often ±1 to ±3.
5. **One row order in the volume sheet.** The four reproduced post-surgical volume columns use the same row order. The fifth, `post surgical elongation MB`, follows draws 135-179 in that order as 10241.01 + 272.70 z (correlation 0.99999939) with every cell within 0.51, but no cell equals it at its printed two decimals. The sixth, `post surgical normal MB`, correlates 0.926 with draws 90-134 in that order.
6. **Draws used twice.** Draws 406-450 give both the clinical post-surgical dental-midline deviation (0.7 + 0.3 z) and the vertical `Normal MA` length (72.5 + 5 z), patient by patient; over the 22 patients where both reproduce, the two columns correlate 0.983. Draws 0-89 give both two transversal columns and two volume columns.
7. **Rounding margins.** No claimed generated value lies within 1.2e-4 of a rounding boundary, so the replay does not depend on floating-point detail; floor with a and round with a − 0.05 agree for all 221 clinical cells.
8. **Vertical `Normal SP`.** All 45 values have 5 as their second decimal.
9. **Inclusion criteria.** All 45 virtual-group values meet the stated criteria (ANB < 0, midline ≥ 2 mm, Me ≥ 4 mm).
10. The 83 values of the screen's replay kit equal this transcription.

## Figures

The reproduced values are not plotted in any figure: Figs 1-3 are drawings and 3D renderings of the method, and S1 and S2 Fig show 3D models. So there is no figure comparison.

## Not explained

- **263 cells of the 21 reproduced columns** differ from their draw (`not_reproduced.csv`); 223 of them by whole units (item 4). The remaining 40 differ by other amounts, for example the clinical `Deviation of Me point` virtual group (4 cells), the post-surgical ANB angles (8 cells), six cells of the transversal elongation-MB column (+0.2 to +0.7), six volume cells (+0.3 to +0.8 mm³), and volume cell F43 (1749.4, 446.6 below its draw).
- **Columns not reproduced.** `Inclination of occlusal plane` (both groups; most values are 0, 0.5 or 1 in the virtual group); the whole `viutual Volume measurement` sheet (six columns); the post-surgical `normal MB` and `elongation MB` columns (item 5); and the transversal `Normal MB` column. For that column, draws 766-810 (which would continue the 45-draw spacing of the other transversal columns) sorted as round(6.3 + 2.7 z, 1) equal 16 of its 45 cells, which a window search does not separate from chance, so it is not claimed. `screen/window_search.txt` lists, for every column, the best count of matching cells over the first 3,000 windows of the stream in each layout; `screen/rngdetect_screen.txt` records that the detector's whole-column screen of the vertical and transversal workbooks reported no hit.
- **Stream gaps.** Draws 316-359 are used by no reproduced column. Draws 90-179 belong to the two MB volume columns that are not reproduced (except that draws 135-179 also give the vertical `Elongation SP` column). The sorted transversal blocks T3 and T6 fit one draw earlier (720 and 44) equally well; replay.py uses the positions that keep the 45-draw spacing.
- **Why the row order of the volume sheet is what it is**, and why the transversal columns are sorted, is not known.

## Open checks

- A MATLAB run of `replay.m`: it has been run in GNU Octave only, through the rebuilt `randn`; the kit's MATLAB exports cover four of the blocks (draws 65-73, 245-253, 406-450 and 556-575).
- No earlier version of the study (thesis, preprint or conference abstract) was looked for beyond the paper's reference list.

## Technical notes

- MATLAB's `randn` is the Marsaglia-Tsang ziggurat on the Mersenne Twister (seed 5489 after `rng('default')` or `rng(0)`). `replay.py` rebuilds it from the raw 32-bit words of NumPy's `RandomState(5489)`; its draws agree with MATLAB's own export of draws 65-73, 245-253, 406-450 and 556-575 to within 5e-15. In Octave, `replay.m` loads the same Mersenne Twister state (`mt19937_seed5489_state.txt`) into `zig_randn_from_state.m`.
- Positions are 0-based throughout (draw 0 is MATLAB's `z(1)`).
- `compare.csv` lists each reproduced cell with its block, cell, patient ID, draw, published value, exact generated value a + b z (before cutting) and diff = published − generated. For the floor-cut clinical cells the diff is between −0.1 and 0.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | S1 Raw measurement data (pone.0161601.s004.zip) | `matlab:normal`, seed 0, value = `-5.2 + 1.9 * draw` | — | 556–575 | 20 of 20 |
| F2B1 | S1 Raw measurement data (pone.0161601.s004.zip) | `matlab:normal`, seed 0, value = `0.7 + 0.3 * draw` | — | 406–450 | 45 of 45 |
| F3B1 | S1 Raw measurement data (pone.0161601.s004.zip) | `matlab:normal`, seed 0, value = `3465 + 200 * draw` | — | 65–73 | 9 of 9 |
| F3B2 | S1 Raw measurement data (pone.0161601.s004.zip) | `matlab:normal`, seed 0, value = `1980 + 200 * draw` | — | 245–253 | 9 of 9 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `PMC5003338-raw-measurement-data.csv` | transcription of all 1,440 numeric cells of the four workbooks of S1 Raw measurement data |
| `replay.py` | rebuilds MATLAB's `randn` in NumPy, regenerates the 21 blocks, writes `compare.csv` and `not_reproduced.csv`; exits non-zero on any mismatch |
| `replay.m`, `zig_randn_from_state.m`, `mt19937_seed5489_state.txt` | the same replay in MATLAB or GNU Octave |
| `compare.csv` | published, generated and diff for the 682 reproduced cells |
| `not_reproduced.csv` | the 263 other cells of the reproduced columns, with the generated value cut as printed and the difference |
| `checks.py` | recomputes the paper's Tables 1-3 and S1 Table from the workbooks and the observations above (needs scipy) |
| `readme_table.py` | prints the table in "Published vs generated values" from `compare.csv` |
| `window_search.py`, `screen/window_search.txt` | per-column search over the first 3,000 windows of the stream in each layout |
| `screen/rngdetect_screen.txt` | the detector's screen of the vertical and transversal workbooks |
| `transcribe.py` | rebuilds the transcription from the unzipped workbooks in `sources/` (needs openpyxl) |
| `requirements.txt` | numpy, scipy |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui replay.m
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "The author(s) received no specific funding for this work."
