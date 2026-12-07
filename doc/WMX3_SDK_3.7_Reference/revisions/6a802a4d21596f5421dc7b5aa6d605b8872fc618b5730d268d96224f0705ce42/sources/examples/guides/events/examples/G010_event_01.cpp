// events, input, output and requestedId are supplied by the caller.
// input and output have already been configured.
wmx3Api::EventOption option{};
option.enable = false;
option.singleShot = false;
option.disableAfterActivate = true;
int eventId = requestedId;
int result = events.SetEvent(
    &eventId, &input, &output, requestedId, &option);
// Check SetEvent, then enable the returned eventId.
// Check events.EnableEvent(eventId, 1).
// Wait for the required action and state with a finite deadline.
// Check events.RemoveEvent(eventId) during owned-resource cleanup.
