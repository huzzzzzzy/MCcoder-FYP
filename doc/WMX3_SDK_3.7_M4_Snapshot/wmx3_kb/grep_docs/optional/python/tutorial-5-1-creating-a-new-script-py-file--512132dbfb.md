# Tutorial 5-1: Creating a new script (.py) file

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: General Programming Guideline > Tutorial > Tutorial 5: Creating a Python Script File > Tutorial 5-1: Creating a new script (.py) file
Manual version: 3.6u1
Source: _w_m_x_d_o_c__t_u_t_o_r_i_a_l__s_e_c5_1.html

All functions in the WMX3 C++ Library are usable in the WMX3 Python library.

This tutorial shows how to create a script (.py) file that uses the Python library.

1. Place the following 3 files in the same folder as the script (.py) file.

   ```
   1. _WMX3ApiPython.pyd
   2. WMX3ApiPython.py
   3. IMDll.dll
   ```
2. Add the following to the beginning of the script file to import the Python library. ```` ```
   from WMX3ApiPython import *
   ``` ````
3. This concludes the preparation of the script file. See the following section for additional information regarding how to use the Python library.
