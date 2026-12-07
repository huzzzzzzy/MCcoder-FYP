


//User Memory type inputs are defined using the UserMemoryEventInput class.

     //Input type               Description
	 //MBit                     Evaluates to TRUE when the specified user memory bit is 1 and FALSE otherwise.The input function triggers the event when the specified user memory bit is 1.
	 //The example is as follows:
	 //Set the input event to monitor whether user memory 1.0 is triggered.
    {
    UserMemoryEventInput eventIN_M{};
       eventIN_M.inputFunction=UserMemoryEventInput::UserMemoryEventInputType::MBit;
       // Source correction: the prompt specifies byte address 1.
       eventIN_M.input.mBit.byteAddress=1;
       eventIN_M.input.mBit.bitAddress=0;
    }

     //Input type               Description
	 //NotMBit                  Evaluates to TRUE when the specified user memory bit is 0 and FALSE otherwise.The input function triggers the event when the specified user memory bit is 0.
	 //The example is as follows:
	 //Set the input event to monitor whether user memory 1.0 is not triggered.
    {
    UserMemoryEventInput eventIN_M{};
       eventIN_M.inputFunction=UserMemoryEventInput::UserMemoryEventInputType::NotMBit;
       // Source correction: the prompt specifies byte address 1.
       eventIN_M.input.notMBit.byteAddress=1;
       eventIN_M.input.notMBit.bitAddress=0;
    }

     //Input type               Description
	 //OrMBit                   Evaluates to TRUE when either of the two specified user memory bits is 1, and FALSE otherwise.The input function triggers the event when either of the two specified user memory bits is 1.
	 //The example is as follows:
	 //Set the input event to monitor whether user memory 0.0 or user memory 0.1 is triggered.
    {
    UserMemoryEventInput eventIN_M{};
       eventIN_M.inputFunction = UserMemoryEventInput::UserMemoryEventInputType::OrMBit;
       eventIN_M.input.orMBit.byteAddress[0] = 0;
       eventIN_M.input.orMBit.bitAddress[0] = 0;
       eventIN_M.input.orMBit.byteAddress[1] = 0;
       eventIN_M.input.orMBit.bitAddress[1] = 1;
    }

     //Input type               Description
	 //AndMBit                  Evaluates to TRUE when both of the two specified user memory bits are 1, and FALSE otherwise.The input function triggers the event when both of the two specified user memory bits is 1.
	 //The example is as follows:
	 //Set the input event to monitor whether both user memory 0.0 and user memory 0.1 are triggered.
    {
    UserMemoryEventInput eventIN_M{};
       eventIN_M.inputFunction = UserMemoryEventInput::UserMemoryEventInputType::AndMBit;
       eventIN_M.input.andMBit.byteAddress[0] = 0;
       eventIN_M.input.andMBit.bitAddress[0] = 0;
       eventIN_M.input.andMBit.byteAddress[1] = 0;
       eventIN_M.input.andMBit.bitAddress[1] = 1;
    }


     //Input type               Description
	 //XorMBit                  Evaluates to TRUE when only one of the two specified user memory bits is 1, and FALSE otherwise.The input function triggers the event when one but not both of the specified user memory bits is 1 (this input function implements an exclusive-or logic).
	 //The example is as follows:
	 //Set the input event to monitor whether only one of user memory 0.0 and user memory 0.1 is triggered.
    {
    UserMemoryEventInput eventIN_M{};
       eventIN_M.inputFunction = UserMemoryEventInput::UserMemoryEventInputType::XorMBit;
       eventIN_M.input.xorMBit.byteAddress[0] = 0;
       eventIN_M.input.xorMBit.bitAddress[0] = 0;
       eventIN_M.input.xorMBit.byteAddress[1] = 0;
       eventIN_M.input.xorMBit.bitAddress[1] = 1;
    }

     //Input type               Description
	 //NandMBit                 Evaluates to FALSE when both of the two specified user memory bits are 1, and TRUE otherwise.The input function triggers the event when not both of the two specified user memory bits is 1.
	 //The example is as follows:
	 //Set the input event to monitor whether both user memory 0.0 and user memory 0.1 are triggered. If both are triggered, the event returns FALSE; otherwise, it returns TRUE.
    {
    UserMemoryEventInput eventIN_M{};
       eventIN_M.inputFunction = UserMemoryEventInput::UserMemoryEventInputType::NandMBit;
       eventIN_M.input.nandMBit.byteAddress[0] = 0;
       eventIN_M.input.nandMBit.bitAddress[0] = 0;
       eventIN_M.input.nandMBit.byteAddress[1] = 0;
       eventIN_M.input.nandMBit.bitAddress[1] = 1;
    }

     //Input type               Description
	 //XnorMBit                 Evaluates to FALSE when only one of the two specified user memory bits is 1, and TRUE otherwise.The input function triggers the event when both of the specified user memory bits are 1 or both of the specified user memory bits are 0 (this input function implements a not exclusive-or logic).
	 //The example is as follows:
	 //Set the input event to monitor whether either user memory 0.0 or user memory 0.1 is triggered. If either is triggered, the event returns FALSE; otherwise, it returns TRUE.
    {
    UserMemoryEventInput eventIN_M{};
       eventIN_M.inputFunction = UserMemoryEventInput::UserMemoryEventInputType::XnorMBit;
       eventIN_M.input.xnorMBit.byteAddress[0] = 0;
       eventIN_M.input.xnorMBit.bitAddress[0] = 0;
       eventIN_M.input.xnorMBit.byteAddress[1] = 0;
       eventIN_M.input.xnorMBit.bitAddress[1] = 1;
    }


     //Input type               Description
	 //DelayMBit                Evaluates to TRUE when the specified user memory bit has continuously been 1 for at least the specified amount of time, and FALSE otherwise.The input function triggers the event after the specified user memory bit remains 1 continuously for the specified time.
	 //The example is as follows:
	 //Set the input event to monitor whether user memory 1.0 is triggered and remains active for 100ms.
    {
    UserMemoryEventInput eventIN_M{};
       eventIN_M.inputFunction = UserMemoryEventInput::UserMemoryEventInputType::DelayMBit;
	   eventIN_M.input.delayMBit.byteAddress = 1;
       eventIN_M.input.delayMBit.bitAddress = 0;
	   eventIN_M.input.delayMBit.delayTime = 100;
    }
	   	  
