# alttool

Satellite altimetry processing toolkit for inland hydrological research.
The overall processing flowchart is below:

<p align="center">
  <img src="figs/overall_workflow.png" alt="Overall workflow" width="60%">
</p>

## Package layout

Run notebooks with the repository root as the working directory so that
relative paths resolve to the local `data/` directory. The workflow starts in
`examples/download/` and continues in `examples/preprocessing/` and
`examples/visualization/`. Experimental work lives in `examples/processing-tmp/`
and `alttool/utils-tmp/`. The wheel includes only the modules below.

| Source | Installed module | Functions |
| --- | --- | --- |
| `alttool/isat2/mask.py` | `alttool.isat2.mask` | `atl03_mask`, `atl13_mask` |
| `alttool/swot/mask.py` | `alttool.swot.mask` | `swot_pixc_mask`, `swot_raster_mask` |
| `alttool/utils/vec_buffer.py` | `alttool.utils.vec_buffer` | `vec_buffer` |

## Build and install locally

Run this Bash block from the repository root. It stages the package in a
temporary directory and prints the wheel location. Use a fresh directory
for each build.

```bash
stage=$(mktemp -d) || exit 1
mkdir -p "$stage/alttool"/{isat2,swot,utils}
for module in isat2 swot utils; do
    cp "alttool/$module/"*.py "$stage/alttool/$module/"
done
cp LICENSE "$stage/"
cat > "$stage/pyproject.toml" <<'TOML'
[build-system]
requires = ["setuptools>=77"]
build-backend = "setuptools.build_meta"

[project]
name = "alttool"
version = "0.1.0"
description = "Satellite altimetry processing toolkit for inland hydrological research"
requires-python = ">=3.10"
license-files = ["LICENSE"]
dependencies = ["geopandas>=1.0", "shapely>=2", "h5py", "pyproj", "xarray", "netCDF4", "rioxarray"]

[tool.setuptools]
packages = ["alttool.isat2", "alttool.swot", "alttool.utils"]
TOML
python -m pip wheel --no-deps --wheel-dir "$stage/dist" "$stage"
echo "$stage/dist"
```

Install in the same shell and import the functions from Python.

```bash
python -m pip install "$stage"/dist/alttool-*.whl
```

```python
from alttool.isat2.mask import atl03_mask, atl13_mask
from alttool.swot.mask import swot_pixc_mask, swot_raster_mask
from alttool.utils.vec_buffer import vec_buffer
```

## Development

### SWOT data

1. swot data(pixc, raster, lakesp) processing flowchart?(xu)
2. common processing for swot data?(xu)

### ICESat-2 data

1. isat2 data(atl03, atl13) processing flowchart?(liang)
2. common processing for isat2 data processing?(liang)

### Sentinel-3 data

### CryoSat-2 data

#### TODO

Merge radar-altimetry-tool, swot-tool, and laser-altimetry-tool into alttool repo.
icesat-1 data masking (luo)
s3 data masking (dou).
cryosat-2 data masking(dou).
