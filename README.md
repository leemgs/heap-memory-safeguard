<p align="center">
  <img src="assets/repo-logo.svg" alt="heap-memory-safeguard logo" width="100%">
</p>

# Heap Memory Safeguard (HMS)

**HMS** is an OS-level framework that co-locates runtime heap telemetry with
kernel-level memory reclamation under a single coordinated control loop, reducing
interactive-latency and memory-pressure stalls on mobile and embedded platforms.
It fuses resident footprint with allocation velocity into a heap-utilization index
($H_u$) to trigger *targeted* reclamation before pressure escalates — without any
application changes.

This repository contains the research paper (ACM TECS format), a reproducible
Python simulation artifact, an out-of-tree kernel-module scaffold, on-device
measurement tools, and a slide deck.

> 📊 **Docs & visual dashboard:** [docs/README.md](docs/README.md) — architecture, results and reproducibility charts generated from this repository's own data.

> Naming: the system is **HMS** (Heap Memory Safeguard). The former name HMP
> (Heap Memory Protector) survives in the Python package `hmp`, the kernel module
> `hmp_kmod` and the device `/dev/hmp_ctl`.

## Repository layout

| Path | Description |
|------|-------------|
| [`paper/`](paper/) | LaTeX sources for the manuscript (`acmart`, `acmsmall`). Entry point `main.tex` inputs `001_title.tex` … `085_conclusion.tex` and builds `main.pdf`; bibliography `reference-data.bib`. See [`paper/README_TECS.md`](paper/README_TECS.md) and [`paper/MEASUREMENT_GUIDE.md`](paper/MEASUREMENT_GUIDE.md). |
| [`paper/tools/`](paper/tools/) | Data-collection and table-generation tools for a rooted Android/Linux test device: `run_experiment.sh`, `sample_counters.sh`, `perfetto_hms.cfg`, `trace_queries.sql`, `compute_metrics.py`, `label_mispredictions.py`, `make_tables.py`, the decision-signal variants `trigger_variants.c` (with a `Makefile`), and the table CSV/TeX files under `tools/results/`. See [`paper/tools/README_tools.md`](paper/tools/README_tools.md). |
| [`code/`](code/) | Self-contained Python **simulation** that reproduces the paper's key trends (parameter-sensitivity figures and the Baseline-vs-HMS metrics summary for workloads W1–W4). It encodes the control ideas ($\alpha$, $\theta_1$, $\theta_2$) and does not modify any kernel or vendor runtime. See [`code/README.md`](code/README.md). |
| `code/hmp/kernel/` | Out-of-tree kernel-module scaffold (`hmp_kmod.c`, `hmp_kapi.h`, `Makefile`): sysfs knobs under `/sys/kernel/hmp/` and the `/dev/hmp_ctl` control device. See [`README-kernel.md`](code/hmp/kernel/README-kernel.md). |
| `code/hmp/bridge.py` | User-space bridge to `/dev/hmp_ctl` (read JSON snapshots, set parameters). |
| `code/tests/` | Regression tests for the simulation. |
| `ppt/` | Slide deck (`heap-memory-safeguard.pptx`). |
| `assets/` | Repository logo. |

```
code/
├── hmp/
│   ├── telemetry.py    # synthetic workloads W1–W4
│   ├── tagging.py      # memory-tagging proxy
│   ├── memcg.py        # memcg-like reclaim proxy
│   ├── controller.py   # HMS policy (α, θ1, θ2)
│   ├── evaluation.py   # Baseline vs HMS runs and metrics
│   ├── bridge.py       # /dev/hmp_ctl user-space bridge
│   └── kernel/         # out-of-tree kernel module scaffold
├── scripts/run_experiments.py
├── tests/test_reproducibility.py
├── results/            # figures/ and metrics/summary.csv
├── trigger_variants.c  # same file as paper/tools/trigger_variants.c
└── requirements.txt    # numpy, pandas, matplotlib
```

## Requirements

- Simulation: Python 3.10+ with `numpy`, `pandas`, `matplotlib` (`code/requirements.txt`).
- Paper: a LaTeX toolchain with `acmart` (pdfLaTeX + BibTeX) or tectonic.
- Kernel scaffold: Linux kernel headers for the running kernel.
- Measurement tools: `adb`, a rooted test device, Perfetto `trace_processor_shell`, a C compiler.

## Building the paper

```bash
cd paper
# with a LaTeX toolchain (acmart) or tectonic:
tectonic main.tex        # or: pdflatex main && bibtex main && pdflatex main && pdflatex main
```

## Running the simulation

```bash
cd code
pip install -r requirements.txt
python scripts/run_experiments.py --alpha 0.35 --theta1 0.12 --theta2 0.18 \
    --rss-limit 1024 --seed 7 --outdir results
```

This writes `results/metrics/summary.csv` and the figures
`fig9_W1_alpha_vs_Sh_3alpha.png`, `fig9_W2_theta1_vs_Lr.png`,
`fig9_W3_theta2_vs_Sh.png`, `fig9_W4_theta2_vs_Lr.png` and
`fig_param_sensitivity.png` under `results/figures/`. All options have defaults
(`--alpha 0.35 --theta1 0.12 --theta2 0.18 --rss-limit 1024 --seed 7 --outdir results`);
the same `--seed` gives identical results.

> Note: the simulation reproduces *relative* trends, not device-absolute values.
> See `code/README.md` for how its internal thresholds map to the paper's
> device-class presets.

## Tests

```bash
cd code
python -m pytest -q tests        # or: python -m unittest discover -s tests
```

The tests check that a fixed seed gives identical metrics and that
`scripts/run_experiments.py` can import the `hmp` package (skipped without matplotlib).
For the C signal variants: `make -C paper/tools test` builds and runs a standalone
smoke test of the $H_u$ variant.

## Kernel scaffold and bridge

```bash
cd code/hmp/kernel
make -C /lib/modules/$(uname -r)/build M=$(pwd) modules   # -> hmp_kmod.ko
```

With the module loaded, `python -m hmp.bridge --watch` (run from `code/`) prints
snapshots from `/dev/hmp_ctl`, and `python -m hmp.bridge --set alpha_milli 350`
sets a parameter (`alpha_milli`, `theta1_milli`, `theta2_milli`, `rss_limit_mb`).
Module parameters and sysfs knobs are described in `code/hmp/kernel/README-kernel.md` (Korean).

## License

Apache-2.0 (see [`code/LICENSE.md`](code/LICENSE.md)).
