// command is a fully configured Motion::PosCommand.
// core, sourceAxis, delayMs and timeoutMs are supplied by the caller.
wmx3Api::TriggerEvents events{};
events.numEvents = 1;
wmx3Api::TriggerEvent& event = events.event[0];
event.inputFunction = wmx3Api::TriggerEventInputFunction::CompletedTime;
event.input.completedTime.axis = sourceAxis;
event.input.completedTime.invert = 0;
event.input.completedTime.timeMilliseconds = delayMs;
event.outputFunction = wmx3Api::TriggerEventOutputFunction::TriggerMotion;
event.output.triggerMotion.reserved = 0;
int result = core.motion->StartPos(&command, &events);
