// buffer and channel are supplied by the caller.
wmx3Api::ApiBufferStatus status{};
int result = buffer.GetStatus(channel, &status);
// Evaluate only after result == 0. Poll with a finite deadline.
bool blocksFinished = status.errorCount == 0 &&
    status.blockCount > 0 &&
    status.remainingBlockCount == 0 &&
    status.execBlockCount >= status.blockCount;
