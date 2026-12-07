# wmx3Api::ApiBufferOptions

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiBufferOptions
- ApiBufferOptions
- stopOnError
- autoRewind
- stopOnLastBlock

Source pages:
- classwmx3_api_1_1_api_buffer_options.html
- classwmx3_api_1_1_api_buffer_options.html

Qualified members:
- wmx3Api::ApiBufferOptions::stopOnError :: bool stopOnError
- wmx3Api::ApiBufferOptions::autoRewind :: bool autoRewind
- wmx3Api::ApiBufferOptions::stopOnLastBlock :: bool stopOnLastBlock

## Overview

This class contains options for an API buffer channel. Also see API Buffer Options .

## Data members

Data member: bool stopOnError
Description: When this option is FALSE, the API buffer will continue execution when an API returns an error. When this option is TRUE, the API buffer will stop execution when an API returns an error. Execution may be resumed using the
Execute function.

Data member: bool autoRewind
Description: When this option is FALSE, the API buffer will wait for additional API functions to be entered into the buffer when the buffer becomes empty. When this option is TRUE, the API buffer will rewind when the buffer becomes empty
and continue execution from the first API in the buffer. This option will not rewind the buffer when the first API in the buffer has been overwritten by an API that is added later.

Data member: bool stopOnLastBlock
Description: When this option is FALSE, the API buffer will remain in Active state after the last API in the buffer is executed. When another API is added to the buffer, it is immediately executed. When this option is TRUE, the API buffer
will change to the Stop state when the last API in the buffer is executed as if the Halt function is called. When another API is added to the buffer, it will not be executed until the Execute function is called.
