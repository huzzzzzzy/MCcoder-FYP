wmx3Api::Motion::WaitCondition ready{};
ready.waitConditionType =
    wmx3Api::Motion::WaitConditionType::MotionStartedOverrideReady;
ready.axisCount = 1;
ready.axis[0] = command.axis;
int result = core.motion->Wait(&ready, timeoutMs);
