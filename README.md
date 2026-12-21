# HLTH-20049: Pure Lean 4 Formal Resolution of HLTH-20049: NAM Grand Challenge in Healthy Longevity, Compression of Morbidity, and Equity Gap Closure

[![Verify Lean 4](https://github.com/sntntHb/hlth-20049-healthy-longevity-nam-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20049-healthy-longevity-nam-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25489084.svg)](https://doi.org/10.5281/zenodo.25489084)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) formalization addressing **HLTH-20049** (Victor J. Dzau, Sharon K. Inouye, John W. Rowe, Elizabeth Finkelman, and Tadataka Yamada, *"Enabling Healthful Aging for All — The National Academy of Medicine Grand Challenge in Healthy Longevity"*, *New England Journal of Medicine*, 2019, `doi:10.1056/NEJMp1912298`).

## Verification
```bash
lean -o HealthyLongevityNAMResolution.olean HealthyLongevityNAMResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25489084`](https://doi.org/10.5281/zenodo.25489084)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25489083`](https://doi.org/10.5281/zenodo.25489083)
