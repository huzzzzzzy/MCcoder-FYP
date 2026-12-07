# wmx3Api::LogFilePathW

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::LogFilePathW
- LogFilePathW
- dirPath
- fileName

Source pages:
- classwmx3_api_1_1_log_file_path_w.html
- classwmx3_api_1_1_log_file_path_w.html

## Overview

This class contains the file path for a log operation. The file path is specified as a wchar_t string.

## Data members

Data member: wchar_t dirPath [ constants::maxLogDirSize ]
Description: The directory that the log file will be saved to. The slash or backlash at the end of the directory is optional.

Data member: wchar_t fileName [ constants::maxLogFileNameSize ]
Description: The file name of the log file. A file extension may optionally be specified.
