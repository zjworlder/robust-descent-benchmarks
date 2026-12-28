Minimum Direction Lists for Robust Common Descent under Bounded Observation Error
Robust descent benchmarks, version 1.0

Extract to an empty directory. Keep the directory structure and original bytes. From the directory containing this file run both commands separately with CPython 3.12 and assertions enabled.

    python -I -B -X utf8 run_all.py
    python -I -B -X utf8 run_all.py --plots

The first command checks the numerical study using the standard library. The second regenerates figures from the archived inputs and writes them to regenerated_figures in the working directory. That directory must not already exist. The plotting environment uses Matplotlib 3.11.0, NumPy 2.4.6, Pillow 12.2.0, Arial and DejaVu Sans. Check for zero exit status and final PASS for each command. Allow several minutes for the serial checks. No solver or network connection is needed.

The base programs are archived at https://github.com/zjworlder/robust-descent-lists/tree/336fe01810785f8199d2eb8723e1de62f8f2113b . This bundle is self-contained. Its selection of modules, drivers, manifests and figure numbering are specific to this article. Numerical routines use the original input identifiers.

The finite sweep and exhaustive test use work/prefix.py. The continuous certificates use work/boxes/, including the compressed previous.zip input. Leave it compressed. Use repeat 0 in work/measured/bench.csv for all 14 radii. The ten-radius subset is in by_box.csv. The four radius columns of lengths.csv describe constructive bounds. Timings refer to the archived machine. A fresh test compares decisions and counts, not elapsed time.

The allocation study starts with the 242 rows in work/geometry/sections.csv. Model 0 fixes the sum. Model 1 allows independent calibration. The reference directory contains the contacts, 44 capacities, 40 switches and 12 marginal budget pairs. A pair of infinite counts is expected above the critical radii. No flow solve is involved.


P. D. Ciampa, BWB102_AGILE, document version 0.1, 2017.
https://github.com/cfsengineering/CEASIOMpy/blob/0b051c9a57d49a0f784f21f59b891838784aea25/geometries/cpacsfiles/bwb_102.xml
Source XML SHA-256: 78ee2e586602b3cb9d5889c4021893bc74cbb54438636c98415a305ab0a98085
The derived 242-row station table work/geometry/sections.csv is the numerical
input, not an unchanged copy of the XML. Reproduction starts at those tabulated
coordinates. No CAD reconstruction or aerodynamic solution is required.
The original repository license is included at work/geometry/AGILE_license.md.
This third-party notice does not assign a license to the study's other files.

The correlated-row study uses correlated.py and correlated.csv. It tests 162 combinations by rational vertex enumeration. The scale of the probe is recorded as probe. The string inf marks an impossible report.

Optional cross-check with SciPy installed
    python -I -B -X utf8 independent_check.py
T9_local and T12 in the archived bridge checks label the local box count and global allocation count respectively. They are internal case identifiers.

Additional verification (SciPy)
    python -I -B -X utf8 paired.py
    python -I -B -X utf8 finite.py
The first verifies 48 asymmetric pairs and 54 scale-normalized decisions.
The second checks 36 consecutive increments against the secant formula.
Floating-point comparisons are diagnostics. Exact thresholds are in reference/limits.csv.
The plotting driver exports Figures 1 to 8. The scripts also evaluate intermediate
plots and diagnostic cases in a temporary directory. These are not manuscript figures.
To check the nine witnesses in Table 2 and the 32-place station ratios, run
    python -I -B -X utf8 direct.py
    python -I -B -X utf8 roundtest.py
The two commands use the standard library.
