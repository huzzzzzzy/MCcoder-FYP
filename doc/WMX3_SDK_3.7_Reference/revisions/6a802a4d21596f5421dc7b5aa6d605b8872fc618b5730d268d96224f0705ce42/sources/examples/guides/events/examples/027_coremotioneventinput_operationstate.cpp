


//Core Motion type inputs are defined using the CoreMotionEventInput class.
     CoreMotionEventInput eventIN_Motion{};

     //Input type           Description
	 //EqualPos             Evaluates to TRUE when the position of the specified axis equals the specified value, and FALSE otherwise.
	 //The example is as follows:
	 //Set the event input for Axis 0 to equal 1000.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::EqualPos;
       eventIN_Motion.input.equalPos.axis=0;
       eventIN_Motion.input.equalPos.pos=1000;

     //Input type           Description
	 //GreaterPos           Evaluates to TRUE when the position of the specified axis is greater than the specified value, and FALSE otherwise.
	 //The example is as follows:
	 //Set the event input for Axis 0 to be greater than 1000.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::GreaterPos;
       eventIN_Motion.input.greaterPos.axis=0;
       eventIN_Motion.input.greaterPos.pos=1000;

     //Input type           Description
	 //LessPos              Evaluates to TRUE when the position of the specified axis is less than the specified value, and FALSE otherwise.
	 //The example is as follows:
	 //Set the event input for Axis 0 to be less than 1000.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::LessPos;
       eventIN_Motion.input.lessPos.axis=0;
       eventIN_Motion.input.lessPos.pos=1000;

     //Input type           Description
	 //EqualVelocity        Evaluates to TRUE when the velocity of the specified axis equals the specified value, and FALSE otherwise.
	 //The example is as follows:
	 //Set the event input for Axis 0 to equal a speed of 1000.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::EqualVelocity;
       eventIN_Motion.input.equalVelocity.axis=0;
       eventIN_Motion.input.equalVelocity.velocity=1000;

     //Input type           Description
	 //GreaterVelocity      Evaluates to TRUE when the velocity of the specified axis is greater than the specified value, and FALSE otherwise.
	 //The example is as follows:
	 //Set the event input for Axis 0 to have a speed greater than 1000.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::GreaterVelocity;
       eventIN_Motion.input.greaterVelocity.axis=0;
       eventIN_Motion.input.greaterVelocity.velocity=1000;

     //Input type           Description
	 //LessVelocity         Evaluates to TRUE when the velocity of the specified axis is less than the specified value, and FALSE otherwise.
	 //The example is as follows:
	 //Set the event input for Axis 0 to have a speed less than 1000.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::LessVelocity;
       eventIN_Motion.input.lessVelocity.axis=0;
       eventIN_Motion.input.lessVelocity.velocity=1000;

     //Input type           Description
	 //EqualTrq             Evaluates to TRUE when the torque of the specified axis equals the specified value, and FALSE otherwise.
	 //The example is as follows:
	 //Set the event input for Axis 0 to have a torque value equal to 10.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::EqualTrq;
       eventIN_Motion.input.equalTrq.axis=0;
       eventIN_Motion.input.equalTrq.trq=10;

     //Input type           Description
	 //GreaterTrq           Evaluates to TRUE when the torque of the specified axis is greater than the specified value, and FALSE otherwise.  
	 //The example is as follows:
	 //Set the event input for Axis 0 to have a torque value greater than 10.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::GreaterTrq;
       eventIN_Motion.input.greaterTrq.axis=0;
       eventIN_Motion.input.greaterTrq.trq=10;

     //Input type           Description
	 //LessTrq              Evaluates to TRUE when the torque of the specified axis is less than the specified value, and FALSE otherwise.
	 //The example is as follows:
	 //Set the event input for Axis 0 to have a torque value less than 10.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::LessTrq;
       eventIN_Motion.input.lessTrq.axis=0;
       eventIN_Motion.input.lessTrq.trq=10;

     //Input type           Description
	 //OpState              Evaluates to TRUE when the operation state (Op State) of the axis is equal to the specified operation state. 
	 //This enumerator class enumerates the operation states of axes. 
	 //Enumerator
	 //Idle                  The axis is idle and not executing any commands.
     //Pos 	                The axis is executing a position command. 
	 //Jog                   The axis is executing a jog command. 
	 //Home                  The axis is executing a homing operation. 
	 //Sync                  The axis is synchronized to another axis. 
	 //GantryHome            The axis is executing a gantry homing operation. 
	 //Stop                  The axis is stopping. 
	 //Intpl                 The axis is executing an interpolation command
	 //Velocity              The axis is executing a velocity command. 
	 //ConstLinearVelocity   The axis is executing a constant linear velocity command. 
	 //Trq                   The axis is executing a torque command. 
     //DirectControl         The axis is operating in direct control mode. 
     //PVT                   The axis is executing a PVT command. 
     //ECAM                  The axis is synchronized to another axis with ECAM. 
     //SyncCatchUp           The axis is catching up to another axis. 
     //DancerControl         The axis is executing dancer control. 
	  
	 //The example is as follows:
	 //Set the input event to monitor whether the OpState of the axis is idle.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::OpState;
       eventIN_Motion.input.opState.axis=0;
       // Source correction: use the concrete native operation-state enumerator.
       eventIN_Motion.input.opState.opState=OperationState::Idle;

     //Input type           Description
	 //AxisCmdMode          Evaluates to TRUE when the axis command mode (Axis Command Mode) of the axis is the specified axis command mode.  
     //This enumerator class enumerates the cyclic command modes of axes. 
	 //Enumerator
	 //Position             The axis is in position mode and updates the position command every communication cycle.      
     //Velocity  	       The axis is in velocity mode and updates the velocity command every communication cycle. 
     //Torque 	           The axis is in torque mode and updates the torque command every communication cycle. 

	 //The example is as follows:
     //Set the input event to monitor whether the AxisCommandMode of the axis is in Position state.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::AxisCmdMode;
       eventIN_Motion.input.axisCmdMode.axis=0;
       eventIN_Motion.input.axisCmdMode.axisCommandMode=AxisCommandMode::Position;

     //Input type           Description
	 //InPos                This input function monitors the in position signal (In Pos, In Pos 2, etc.) of an axis. When the in position signal is 1, the event triggers.
	 //The example is as follows:
	 //Set the input event to monitor whether the Inpos of Axis 0 is true.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::InPos;
       eventIN_Motion.input.inPos.axis=0;

     //Input type           Description
	 //PosSET               This input function monitors the position set signal (Pos Set) of an axis. When the position set signal is 1, the event triggers.
	 //The example is as follows:
	 //Set the input event to monitor whether the PosSET of Axis 0 is true.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::PosSET;
       eventIN_Motion.input.posSET.axis=0;

     //Input type           Description
	 //DelayedPosSET        This input function monitors the delayed position set signal (Delayed Pos Set) of an axis. When the delayed position set signal is 1, the event triggers.
	 //The example is as follows:
	 //Set the input event to monitor whether the DelayedPosSET of Axis 0 is true.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::DelayedPosSET;
       eventIN_Motion.input.delayedPosSET.axis=0;

     //Input type               Description
	 //CommandDistributedEnd    Evaluates to TRUE when the command distribution end signal (Cmd Distribution End) of the axis is 1. 
	 //The example is as follows:
	 //Set the input event to monitor whether the CommandDistributedEnd of Axis 0 is true.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::CommandDistributedEnd;
       eventIN_Motion.input.commandDistributedEnd.axis=0;

     //Input type               Description
	 //RemainingTime            Evaluates the same condition as the RemainingTime trigger motion.The condition evaluates to TRUE when the remaining time of the motion executed by the trigger axis is equal to or less than the trigger value.
	 //The example is as follows:
	 //Set the input event to monitor whether the RemainingTime of Axis 0's movement is 100ms.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::RemainingTime;
       eventIN_Motion.input.remainingTime.axis=0;
	   eventIN_Motion.input.remainingTime.timeMilliseconds=100;
	   eventIN_Motion.input.remainingTime.disableIdleAxisTrigger=1;

     //Input type               Description
	 //RemainingDistance        Evaluates the same condition as the RemainingDistance trigger motion.The condition evaluates to TRUE when the distance remaining for the motion executed by the trigger axis is equal to or less than the trigger value.    
	 //The example is as follows:
	 //Set the input event to monitor whether the RemainingDistance of Axis 0's movement is 1000.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::RemainingDistance;
       eventIN_Motion.input.remainingDistance.axis=0;
	   eventIN_Motion.input.remainingDistance.distance=1000;
       eventIN_Motion.input.remainingDistance.disableIdleAxisTrigger=1;

     //Input type               Description
	 //CompletedTime            Evaluates the same condition as the CompletedTime trigger motion.The condition evaluates to TRUE when the completed time of the motion executed by the trigger axis is equal to or greater than the trigger value.
	 //The example is as follows:
	 //Set the input event to monitor whether the CompletedTime of Axis 0's movement is 100ms.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::CompletedTime;
       eventIN_Motion.input.completedTime.axis=0;
	   eventIN_Motion.input.completedTime.timeMilliseconds=100;
	   eventIN_Motion.input.completedTime.disableIdleAxisTrigger=1;

     //Input type               Description
	 //CompletedDistance        Evaluates the same condition as the CompletedDistance trigger motion.The condition evaluates to TRUE when the distance completed by the motion executed by the trigger axis is equal to or greater than the trigger value.
	 //The example is as follows:
	 //Set the input event to monitor whether the CompletedDistance of Axis 0's movement is 1000.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::CompletedDistance;
       eventIN_Motion.input.completedDistance.axis=0;
	   eventIN_Motion.input.completedDistance.distance=1000;
	   eventIN_Motion.input.completedDistance.disableIdleAxisTrigger=1;
	   
     //Input type               Description
	 //DistanceToTarget         Evaluates the same condition as the DistanceToTarget trigger motion.The condition evaluates to TRUE when the distance to the target position for the motion executed by the trigger axis is equal to or less than the trigger value.
	 //The example is as follows:
	 //Set the input event to monitor whether the DistanceToTarget of Axis 0's movement is 1000.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::DistanceToTarget;
       eventIN_Motion.input.distanceToTarget.axis=0;
	   eventIN_Motion.input.distanceToTarget.distance=1000;
	   eventIN_Motion.input.distanceToTarget.disableIdleAxisTrigger=1;
