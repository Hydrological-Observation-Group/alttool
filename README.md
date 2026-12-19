# alttool

[![PyPI version](https://img.shields.io/pypi/v/alttool)](https://pypi.org/project/alttool/)
[![Python versions](https://img.shields.io/pypi/pyversions/alttool)](https://pypi.org/project/alttool/)
[![Monthly downloads](https://img.shields.io/pypi/dm/alttool)](https://pypi.org/project/alttool/)

Satellite altimetry processing toolkit for inland hydrological research.
The overall processing flowchart is below:

<p align="center">
  <img src="figs/overall_workflow.png" alt="Overall workflow" width="50%">
</p>

## Installation

Install [alttool from PyPI](https://pypi.org/project/alttool/) with Python 3.10 or later.

```bash
pip install alttool
```

## Usage

```python
from alttool.isat2.mask import atl03_mask, atl13_mask
from alttool.swot.mask import swot_pixc_mask, swot_raster_mask
from alttool.utils.vec_buffer import vec_buffer
```

## Project structure

```text
alttool/
├── alttool/              # Python modules
│   ├── isat2/
│   ├── swot/
│   ├── utils/
│   └── utils-tmp/
├── examples/             # Jupyter notebooks
│   ├── download/
│   ├── preprocessing/
│   ├── processing-tmp/
│   └── visual/
├── data/                 # Local datasets
└── figs/                 # Figures
```

## Development

### SWOT data

1. swot data(pixc, raster, lakesp) processing flowchart?(xu)
2. common processing for swot data?(xu)

### ICESat-2 data

1. isat2 data(atl03, atl13) processing flowchart?(liang)
2. common processing for isat2 data processing?(liang)

### Sentinel-3 data
1.


### CryoSat-2 data

#### TODO
1. Merge radar-altimetry-tool, swot-tool, and laser-altimetry-tool into alttool repo.
2. icesat-1 data masking (luo)
3. s3 data masking (dou).
4. cryosat-2 data masking(dou).
