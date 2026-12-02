## author: xin luo; 
## create: 2026.11.25
## des: Helper functions for geospatial data processing


def vec_buffer(lake_gdf, distance_m=-200):
    """Buffer lakes in meters and preserve the input CRS.
    distance_m: Distance in meters to buffer the lakes. 
                Positive values expand the lakes. and the Negative shrink the lakes.
    """
    original_crs = lake_gdf.crs
    if original_crs is None:
        raise ValueError("Input CRS is missing.")
    buffered = lake_gdf.to_crs(lake_gdf.estimate_utm_crs())
    buffered.geometry = buffered.geometry.buffer(distance_m)
    return buffered.to_crs(original_crs)