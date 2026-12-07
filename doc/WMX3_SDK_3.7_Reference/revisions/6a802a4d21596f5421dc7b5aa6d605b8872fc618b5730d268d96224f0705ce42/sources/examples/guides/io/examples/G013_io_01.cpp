// wmx, sourceByte, sourceBit, logChannel are supplied by the caller.
wmx3Api::IO io(&wmx);
wmx3Api::IOEventInput input{};
input.inputFunction = wmx3Api::IOEventInput::IOEventInputType::IOBit;
input.input.ioBit.ioSourceType = wmx3Api::IOSourceType::Output;
input.input.ioBit.byteAddress = sourceByte;
input.input.ioBit.bitAddress = sourceBit;
input.input.ioBit.invert = 0;
unsigned char value = 0;
int result = io.GetOutBit(sourceByte, sourceBit, &value);
