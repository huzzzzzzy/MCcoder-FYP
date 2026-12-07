


//User Memory type outputs are defined using the UserMemoryEventOutput class.

     //Input type               Description
	 //SetMBit                  Sets a user memory output bit.This output function sets a user memory output bit.
	 //The example is as follows:
	 //Set the output event to make user memory 1.0 equal to 1.
    UserMemoryEventOutput eventOut_M{};
		eventOut_M.outputFunction =UserMemoryEventOutput::UserMemoryEventOutputType::SetMBit;
        eventOut_M.output.setMBit.byteAddress=1;
        eventOut_M.output.setMBit.bitAddress=0;
        eventOut_M.output.setMBit.invert=0;
