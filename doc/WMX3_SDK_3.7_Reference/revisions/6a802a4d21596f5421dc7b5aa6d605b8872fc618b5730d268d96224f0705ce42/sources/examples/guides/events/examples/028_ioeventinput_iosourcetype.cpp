


//I/O type inputs are defined using the IOEventInput class.

     //Input type               Description
	 //IOBit                    Evaluates to TRUE when the specified I/O input or output bit is 1 and FALSE otherwise.The input function triggers the event when the specified I/O bit is 1.
	 //The example is as follows:
	 //Set the input event to monitor whether Input 1.0 is triggered.
    {
    IOEventInput eventIN_IO{};
       eventIN_IO.inputFunction = IOEventInput::IOEventInputType::IOBit;
	   eventIN_IO.input.ioBit.byteAddress = 1;
       eventIN_IO.input.ioBit.bitAddress = 0;
       eventIN_IO.input.ioBit.ioSourceType = IOSourceType::Input;
    }

     //Input type               Description
	 //NotIOBit                 Evaluates to TRUE when the specified I/O input or output bit is 0 and FALSE otherwise.The input function triggers the event when either of the two specified I/O bits is 1.
	 //The example is as follows:
	 //Set the input event to monitor whether Input 1.0 is not triggered.
    {
    IOEventInput eventIN_IO{};
       eventIN_IO.inputFunction = IOEventInput::IOEventInputType::NotIOBit;
	   eventIN_IO.input.notIOBit.byteAddress = 1;
       eventIN_IO.input.notIOBit.bitAddress = 0;
       eventIN_IO.input.notIOBit.ioSourceType = IOSourceType::Input;
    }

     //Input type               Description
	 //OrIOBit                  Evaluates to TRUE when either of the two specified I/O input or output bits is 1, and FALSE otherwise.The input function triggers the event when either of the two specified I/O bits is 1.
	 //The example is as follows:
	 //Set the input event to monitor whether Input 0.0 or Input 0.1 is triggered.
    {
    IOEventInput eventIN_IO{};
       eventIN_IO.inputFunction = IOEventInput::IOEventInputType::OrIOBit;
       eventIN_IO.input.orIOBit.byteAddress[0] = 0;
       eventIN_IO.input.orIOBit.bitAddress[0] = 0;
       eventIN_IO.input.orIOBit.byteAddress[1] = 0;
       eventIN_IO.input.orIOBit.bitAddress[1] = 1;
       eventIN_IO.input.orIOBit.ioSourceType[0] = IOSourceType::Input;
       eventIN_IO.input.orIOBit.ioSourceType[1] = IOSourceType::Input;
    }

     //Input type               Description
	 //AndIOBit                 Evaluates to TRUE when both of the two specified I/O input or output bits are 1, and FALSE otherwise.The input function triggers the event when both of the two specified I/O bits is 1.
	 //The example is as follows:
	 //Set the input event to monitor whether both Input 0.0 and Input 0.1 are triggered.
    {
    IOEventInput eventIN_IO{};
       eventIN_IO.inputFunction = IOEventInput::IOEventInputType::AndIOBit;
       eventIN_IO.input.andIOBit.byteAddress[0] = 0;
       eventIN_IO.input.andIOBit.bitAddress[0] = 0;
       eventIN_IO.input.andIOBit.byteAddress[1] = 0;
       eventIN_IO.input.andIOBit.bitAddress[1] = 1;
       eventIN_IO.input.andIOBit.ioSourceType[0] = IOSourceType::Input;
       eventIN_IO.input.andIOBit.ioSourceType[1] = IOSourceType::Input;
    }

     //Input type               Description
	 //XorIOBit                 Evaluates to TRUE when only one of the two specified I/O input or output bits is 1, and FALSE otherwise.The input function triggers the event when both of the specified I/O bits are 1 or both of the specified I/O bits are 0 (this input function implements a not exclusive-or logic).
	 //The example is as follows:
	 //Set the input event to monitor whether only one of Input 0.0 and Input 0.1 is triggered.
    {
    IOEventInput eventIN_IO{};
       eventIN_IO.inputFunction = IOEventInput::IOEventInputType::XorIOBit;
       eventIN_IO.input.xorIOBit.byteAddress[0] = 0;
       eventIN_IO.input.xorIOBit.bitAddress[0] = 0;
       eventIN_IO.input.xorIOBit.byteAddress[1] = 0;
       eventIN_IO.input.xorIOBit.bitAddress[1] = 1;
       eventIN_IO.input.xorIOBit.ioSourceType[0] = IOSourceType::Input;
       eventIN_IO.input.xorIOBit.ioSourceType[1] = IOSourceType::Input;
    }

     //Input type               Description
	 //NandIOBit                Evaluates to FALSE when both of the two specified I/O input or output bits are 1, and TRUE otherwise.The input function triggers the event when not both of the two specified I/O bits is 1.
	 //The example is as follows:
	 //Set the input event to monitor whether both Input 0.0 and Input 0.1 are triggered. If both are triggered, the event returns FALSE; otherwise, it returns TRUE.
    {
    IOEventInput eventIN_IO{};
       eventIN_IO.inputFunction = IOEventInput::IOEventInputType::NandIOBit;
       eventIN_IO.input.nandIOBit.byteAddress[0] = 0;
       eventIN_IO.input.nandIOBit.bitAddress[0] = 0;
       eventIN_IO.input.nandIOBit.byteAddress[1] = 0;
       eventIN_IO.input.nandIOBit.bitAddress[1] = 1;
       eventIN_IO.input.nandIOBit.ioSourceType[0] = IOSourceType::Input;
       eventIN_IO.input.nandIOBit.ioSourceType[1] = IOSourceType::Input;
    }

     //Input type               Description
	 //NorIOBit                 Evaluates to FALSE when either of the two specified I/O input or output bits is 1, and TRUE otherwise.The input function triggers the event when neither of the two specified I/O bits is 1.
	 //The example is as follows:
	 //Set the input event to monitor whether either Input 0.0 or Input 0.1 is triggered. If either is triggered, the event returns FALSE; otherwise, it returns TRUE.
    {
    IOEventInput eventIN_IO{};
       eventIN_IO.inputFunction = IOEventInput::IOEventInputType::NorIOBit;
       eventIN_IO.input.norIOBit.byteAddress[0] = 0;
       eventIN_IO.input.norIOBit.bitAddress[0] = 0;
       eventIN_IO.input.norIOBit.byteAddress[1] = 0;
       eventIN_IO.input.norIOBit.bitAddress[1] = 1;
       eventIN_IO.input.norIOBit.ioSourceType[0] = IOSourceType::Input;
       eventIN_IO.input.norIOBit.ioSourceType[1] = IOSourceType::Input;
    }

     //Input type               Description
	 //XnorIOBit                Evaluates to FALSE when only one of the two specified I/O input or output bits is 1, and TRUE otherwise.NorIOBit structure of input.The input function triggers the event when both of the specified I/O bits are 1 or both of the specified I/O bits are 0 (this input function implements a not exclusive-or logic). 
	 //The example is as follows:
	 //Set the input event to monitor whether only one of Input 0.0 and Input 0.1 is triggered. If both are triggered, the event returns FALSE; otherwise, it returns TRUE.
    {
    IOEventInput eventIN_IO{};
       eventIN_IO.inputFunction = IOEventInput::IOEventInputType::XnorIOBit;
       eventIN_IO.input.xnorIOBit.byteAddress[0] = 0;
       eventIN_IO.input.xnorIOBit.bitAddress[0] = 0;
       eventIN_IO.input.xnorIOBit.byteAddress[1] = 0;
       eventIN_IO.input.xnorIOBit.bitAddress[1] = 1;
       eventIN_IO.input.xnorIOBit.ioSourceType[0] = IOSourceType::Input;
       eventIN_IO.input.xnorIOBit.ioSourceType[1] = IOSourceType::Input;
    }

     //Input type               Description
	 //DelayIOBit               Evaluates to TRUE when the specified I/O input or output bit has continuously been 1 for at least the specified amount of time, and FALSE otherwise.The input function triggers the event after the specified I/O bit remains 1 continuously for the specified time.	 
	 //The example is as follows:
	 //Set the input event to monitor whether Input 1.0 is triggered and remains active for 100ms.
    {
    IOEventInput eventIN_IO{};
       eventIN_IO.inputFunction = IOEventInput::IOEventInputType::DelayIOBit;
	   eventIN_IO.input.delayIOBit.byteAddress = 1;
       eventIN_IO.input.delayIOBit.bitAddress = 0;
	   eventIN_IO.input.delayIOBit.delayTime = 100;
       eventIN_IO.input.delayIOBit.ioSourceType = IOSourceType::Input;
    }
	   	  
