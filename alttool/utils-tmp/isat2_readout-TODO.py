# author: xin luo
# create: 2025.10.14.   
# des: read in and write out reorganized atl13 data

'''
des: 1. read icesat2 alt13 data and extract parameters of lon, lat, h_water and date. 
'''

import os
import h5py
import numpy as np
from astropy.time import Time

def gps2dyr(gps_seconds):
    time_gps = Time(gps_seconds, format="gps")
    time_dyr = Time(time_gps, format="decimalyear").value
    return time_dyr

def read_atl13(path_in, path_out):
    # Create dictionary for saving output variables
    out_keys = ['h', 'lon', 'lat', 't_dyr']   ## output variables
    d, d_update = {}, {}     
    for key in out_keys: 
        d[key]=np.array([]); 
        d_update[key]=np.array([]); 

    #-----------------------------------#
    # 1) Read data for beams         #
    #-----------------------------------#
    group = ["./gt1l", "./gt1r", "./gt2l", "./gt2r", "./gt3l", "./gt3r"]
    ## loop for groups
    for k in range(len(group)):
        with h5py.File(path_in, "r") as fi:
            try:
                ## group varibales:
                d['h'] = fi[group[k] + "/ht_ortho"][:]
                d['lat'] = fi[group[k] + "/sseg_mean_lat"][:]
                d['lon'] = fi[group[k] + "/sseg_mean_lon"][:]
                d['t_dt'] = fi[group[k] + "/sseg_mean_time"][:]
                ## dset varibales
                d['tref'] = fi["ancillary_data/atlas_sdp_gps_epoch"][:] 
            except:
                print(("missing group:", group[k]))
                print(("in file:", path_in))
                continue
        ## convert time to decimal years
        t_gps = d['t_dt'] + d['tref']
        d['t_dyr'] = gps2dyr(t_gps)      # time in decimal years

        for key in out_keys:
            d_update[key] = np.append(d_update[key], d[key])

    #------------------------------------------#
    # 3) Writting out the selected data        #
    #------------------------------------------#
    with h5py.File(path_out, "w") as f_out:
        [f_out.create_dataset(key, data=d_update[key]) for key in out_keys]
    print('written file:', path_out)
    return 


def subset(ifile, extent=[None,None,None,None], time_range=[None, None], \
                            extent_mask=[None, None], time_name=None, coord_name=['h_lon', 'h_lat']):
    '''args:
        ifile: input file path
        extent: [lon_min, lon_max, lat_min, lat_max], the extent points should be wgs84 coordinate.
        time_range: [time_start, time_end]
        extent_mask: [raster_mask, geotrans_gdal]
        time_name: attribute name for time in h5 file
        coord_name: [attribute name for lon, attribute name for lat]
      '''

    print(('input -> ', ifile))
    lon_name, lat_name = coord_name
    path, ext = os.path.splitext(ifile)
    ofile = path+'_subs'+ ext
    if os.path.exists(ofile): os.remove(ofile)
    ## read in data
    with h5py.File(ifile, 'r') as fi:
        vnames = list(fi.keys())
        vars = [fi[vname][:] for vname in vnames]
    vars_dict = [[] for vname in vnames]
    vars_dict = dict(zip(vnames, vars))
    ## 1) if extent is given
    if extent[0]:
        lonmin, lonmax, latmin, latmax = extent   # given region
        idx_extent = np.where( (vars_dict[lon_name] >= lonmin) & (vars_dict[lon_name] <= lonmax) & 
                            (vars_dict[lat_name] >= latmin) & (vars_dict[lat_name] <= latmax) )
        for vname in vnames:
            #### -- subset by specific extent
            vars_dict[vname] = vars_dict[vname][idx_extent]

    ## 2) if extent_mask is given
    if extent_mask[0] is not None:     
        #### -- subset by extent_mask
        raster_mask, geotrans_mask = extent_mask
        row, col = geo2imagexy(x=vars_dict[lon_name], \
                            y=vars_dict[lat_name], gdal_trans=geotrans_mask)
        ## ensure the row, col fall in the image
        row[row >= raster_mask.shape[0]] = raster_mask.shape[0]-1
        col[col >= raster_mask.shape[1]] = raster_mask.shape[1]-1
        row[row < 0] = 0; col[col < 0] = 0
        photon_mask = raster_mask[row, col]
        photon_sel = photon_mask == 1
        for vname in vnames:
            vars_dict[vname] = vars_dict[vname][photon_sel]

    ## 3) if time_range is given
    if time_range[0] and vars_dict[lon_name].any():        
        #### -- subset by specific time
        time_start, time_end = time_range
        idx_time = np.where( (vars_dict[time_name] >= time_start) & (vars_dict[time_name] <= time_end) )
        for vname in vnames:
            vars_dict[vname] = vars_dict[vname][idx_time]

    #### ----- write out file
    if vars_dict[lon_name].any():
        with h5py.File(ofile, 'w') as fo:
            for vname in vnames:
                fo[vname] = vars_dict[vname]
            print(('output ->', ofile))
    else:
        print('output -> None')
