// log, logChannel and output address are supplied by the caller.
wmx3Api::IOLogInput input{};
input.outputSize = 1;
input.outputIOAddress[0].byte = outputByte;
input.outputIOAddress[0].bit = outputBit;
input.outputIOAddress[0].size = 1;
int result = log.SetLog(logChannel, &input);
