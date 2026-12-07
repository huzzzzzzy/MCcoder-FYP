# wmx3Api::ApiBufferChannelSelection

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: type
Owner: wmx3Api

Aliases:
- wmx3Api::ApiBufferChannelSelection
- ApiBufferChannelSelection
- channelCount
- channel

Source pages:
- classwmx3_api_1_1_api_buffer_channel_selection.html
- classwmx3_api_1_1_api_buffer_channel_selection.html

Qualified members:
- wmx3Api::ApiBufferChannelSelection::channelCount :: unsigned int channelCount

## Overview

This class contains a selection of API buffer channels.

## Data members

Data member: unsigned int channelCount
Description: The number of channels in the selection.

Data member: unsigned int channel [ constants::maxApiBufferChannel ]
Description: An array containing the channel numbers of the selected channels. The first channelCount indices will contain the channel numbers of the selected channels. Entries in all other indices are ignored.
