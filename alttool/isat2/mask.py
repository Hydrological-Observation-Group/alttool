### author: xin luo 
### create: 2026.11.27
### des: read the SWOT data and select the variables within the given geometry.

import h5py
from pathlib import Path
from shapely import intersects_xy 


def atl03_mask(atl03_h5,
               vars_sel=('h_ph', 'lat_ph', 'lon_ph', 'delta_time'),
               region_gdf=None, 
               path_save=None):
    """Subset ATL03 photons by region and optionally save to HDF5."""
    region = region_gdf.to_crs(4326).geometry.union_all() if region_gdf is not None else None
    atl03_masked = {}

    for beam in ('gt1l', 'gt1r', 'gt2l', 'gt2r', 'gt3l', 'gt3r'):
        path = f'{beam}/heights'
        if path not in atl03_h5:
            continue

        group = atl03_h5[path]
        rows = slice(None)
        if region is not None:
            rows = intersects_xy(region, group['lon_ph'][:], group['lat_ph'][:])
            if not rows.any():
                continue

        atl03_masked[path] = {name: group[name][:][rows] for name in vars_sel}

    if not atl03_masked:
        print("No photons found within the specified region.")
        return None

    atl03_masked['orbit_info'] = {
        name: ds[()] for name, ds in atl03_h5['orbit_info'].items()
        if isinstance(ds, h5py.Dataset)
    }

    if path_save is not None:
        Path(path_save).parent.mkdir(parents=True, exist_ok=True)
        with h5py.File(path_save, 'w') as out:
            for path, variables in atl03_masked.items():
                group = out.create_group(path)
                for name, values in variables.items():
                    group.create_dataset(name, data=values)
        print(f"Saved masked data to {path_save}")

    return atl03_masked


def atl13_mask(atl13_h5,
               vars_sel=('ht_ortho', 
                         'sseg_mean_lat', 
                         'sseg_mean_lon', 
                         'sseg_mean_time'),
               region_gdf=None, path_save=None):
    """Subset ATL13 segments by region and optionally save to HDF5."""
    region = region_gdf.to_crs(4326).geometry.union_all() if region_gdf is not None else None
    atl13_masked = {}
    for beam in ('gt1l', 'gt1r', 'gt2l', 'gt2r', 'gt3l', 'gt3r'):
        if beam not in atl13_h5:
            continue
        group = atl13_h5[beam]
        rows = slice(None)
        if region is not None:
            rows = intersects_xy(region, group['sseg_mean_lon'][:], group['sseg_mean_lat'][:])
            if not rows.any():
                continue
        atl13_masked[beam] = {name: group[name][:][rows] for name in vars_sel}
    if not atl13_masked:
        print("No data found within the specified region.")
        return None
    atl13_masked['orbit_info'] = {
        name: ds[()] for name, ds in atl13_h5['orbit_info'].items()
        if isinstance(ds, h5py.Dataset)
        }
    ## if path_save is given 
    if path_save is not None:
        Path(path_save).parent.mkdir(parents=True, exist_ok=True)
        with h5py.File(path_save, 'w') as out:
            for beam, variables in atl13_masked.items():
                group = out.create_group(beam)
                for name, values in variables.items():
                    group.create_dataset(name, data=values)
            print(f"Saved masked data to {path_save}")
    ## Add orbit_info to the masked dictionary
    return atl13_masked 
 
