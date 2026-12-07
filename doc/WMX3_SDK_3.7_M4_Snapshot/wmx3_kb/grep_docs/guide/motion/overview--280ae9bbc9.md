# Overview

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: Motion Programming Guideline > Axis Configuration > Overview
Scope: programming
Manual version: 3.6u1
Source: _w_m_x_d_o_c__f_u_n_c__a_x_i_s__c_o_n_f_i_g__o_v_e_r_v_i_e_w.html

## Overview

Each axis represents a servo motor that can be controlled by WMX3.

Each axis is identified by an axis number between 0 and maxAxes -1. All platforms, including the simulator platform, share the same set of axis numbers. No two axes in the entire system can share the same axis number.

The axis number of each axis can be defined using the UserDef option in the network define file. If the axis number is not defined for an axis, the smallest unused axis number is automatically assigned when starting communication with the
network. Automatic assignment of axis numbers occur in the order that the networks are defined in Module.ini and in the order that the axis is connected to the network. Also see Masters for an explanation of how axis numbers are
automatically assigned this way.
