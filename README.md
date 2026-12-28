# Robust descent benchmarks

Code and data for *Minimum Direction Lists for Robust Common Descent under Bounded Observation Error*.

A controller chooses a list of directions before receiving a noisy measurement. Each possible reading must select one direction that satisfies both the strict gain threshold and the regret bound for every compatible matrix. The experiments compare two certificates for the minimum list size. A cover gives an upper bound. Incompatible reports give a lower bound.

## Reproduce the results

Download the repository as a ZIP and extract it, or clone it with Git. Run the commands from the repository root with CPython 3.12 and assertions enabled. Keep `work/boxes/previous.zip` compressed. The programs read its contents directly.

```sh
python -I -B -X utf8 direct.py
python -I -B -X utf8 run_all.py
python -I -B -X utf8 roundtest.py
```

The three checks use the Python standard library. Each should finish with `PASS`. The first checks the nine witnesses for instance 820085. The full run verifies the checksums and recomputes the numerical results. The last run repeats the calibration tests using the decimal inputs printed in the article.

### Figures and independent checks

Use a Python environment with Matplotlib, NumPy, Pillow and SciPy installed. The plotting command creates a new `regenerated_figures` directory. Run it from a clean copy if that directory already exists.

```sh
python -I -B -X utf8 run_all.py --plots
python -I -B -X utf8 independent_check.py
python -I -B -X utf8 paired.py
python -I -B -X utf8 finite.py
```

## Data and programs

| Study | Files | Check |
| --- | --- | --- |
| Finite intervals and correlated rows | [Finite sweep](work/prefix.py), [correlated cases](correlated.csv), [pair tests](paired.py) | 20,250 endpoint cases and 48 asymmetric pairs |
| Continuous uncertainty | [Inputs](work/boxes/previous.zip), [certificates](work/boxes/certificates.json), [nine witnesses](work/boxes/nine.csv) | At error 0.0165, nine directions suffice for every box and are necessary for one |
| Timing and discretization | [Continuous runs](work/measured/bench.csv), [sampled subsets](work/measured/sample.csv) | Filter the continuous runs to `repeat = 0` for 82 boxes at 14 radii |
| Geometric calibration | [Station data](work/geometry/sections.csv), [model](work/geometry/wing.py), [reference results](reference/) | Compare fixed total scale with independent multipliers |

Each box has its own list. The reported capacity is the largest of the 82 individual minima. Elapsed times come from the recorded environment and vary by machine. The geometry test concerns normalized volume increments.

## Version and provenance

Version 1.0 preserves the original benchmark files. [SHA256SUMS.txt](SHA256SUMS.txt) records their checksums. Git preserves their line endings so that verification works across platforms. See [README.txt](README.txt) for the tested plotting environment, data conventions and source revision.

The station table derives from the AGILE BWB102 geometry by P. D. Ciampa. The original geometry is linked in the [source notes](README.txt). Its [third-party license](work/geometry/AGILE_license.md) applies to that material.
