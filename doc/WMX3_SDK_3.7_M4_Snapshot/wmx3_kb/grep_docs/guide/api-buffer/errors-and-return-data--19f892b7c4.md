# Errors and Return Data

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: Motion Programming Guideline > Other Functions > API Buffer > Advanced Operation > Errors and Return Data
Scope: programming
Manual version: 3.6u1
Source: _w_m_x_d_o_c__f_u_n_c__a_p_b__a_d_v_a_n_c_e_d__s_e_c0.html

## Errors and Return Data

When an API function is executed from the API buffer, any values returned through any of the function arguments are discarded. For example, the CoreMotionStatus data returned by the GetStatus function is discarded when this function is
called from the API buffer. Functions with a main purpose of obtaining return data will have little use when called from the API buffer.

When an API function executed from the API buffer returns an error, the errorCount status is incremented and the error code and the block number of the API is stored in the errorLog status. After maxApiBufferErrorLog errors are copied to
the error log, new errors will begin to overwrite the old errors. If the stopOnError error option is specified when the Execute function is called, the API buffer execution will halt when an API executed from the buffer returns an error.
Execution of API functions in the buffer can be resumed again by calling Execute .

Also see the explanation of error statuses in API Buffer Statuses .
