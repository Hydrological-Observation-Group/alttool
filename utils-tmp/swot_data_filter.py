### author: xin luo, 
### create: 2025.7.28
### des: some useful functions for swot data filtering or smoothing.


import numpy as np

def IQR_filter(arr):
  '''
  param: 1d or 2d np.array(), the swot height.
  retrun: numpy MaskedArray, the filtered swot height.
  '''
  Q1, Q3 = np.nanpercentile(arr, (25, 75))
  IQR = Q3 - Q1
  wse_low_thre, wse_high_thre = Q1 - 1.5*IQR, Q3 + 1.5*IQR 
  arr_masked = np.ma.masked_where(np.logical_or(arr>wse_high_thre, arr<wse_low_thre), arr)
  return arr_masked, IQR

def iter_IQR(arr, IQR_thre=0.5, iter_max=5):
  iter = 0
  arr_IQR, IQR = IQR_filter(arr)
  while IQR > IQR_thre and iter < iter_max:    
      iter += 1
      arr_IQR_mask = arr_IQR.mask
      arr_IQR, IQR = IQR_filter(arr_IQR.filled(np.nan))
      arr_IQR.mask = arr_IQR.mask | arr_IQR_mask
  return arr_IQR, IQR


