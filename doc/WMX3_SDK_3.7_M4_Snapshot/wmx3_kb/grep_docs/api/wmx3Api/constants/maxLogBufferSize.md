# wmx3Api::constants::maxLogBufferSize

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::constants
Manual version: 3.6u1

Aliases:
- wmx3Api::constants::maxLogBufferSize
- maxLogBufferSize
- LogApi.h
- wmx3Api::constants
- constants

## Signatures

```cpp
static const unsigned int maxLogBufferSize = ((unsigned int)2048 * 1024)
```

## Documentation

```cpp
static const unsigned int maxLogBufferSize = ((unsigned int)2048 * 1024)
```

Source: namespacewmx3_api_1_1constants.html#aae97a0508b580f86c246085f8c286fa5

The buffer size of a log channel. Up to this many samples can be stored in the log buffer without being written to file before samples get overwritten (also see Log Constants ).
