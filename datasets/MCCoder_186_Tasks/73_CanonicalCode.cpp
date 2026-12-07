#include "AdvancedMotionApi.h"
#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a composite acceleration of 2000 axis
// units per second squared and a sample distance of 100 path units, and stop
// when the path buffer is empty.

// The buffer is always released. Returns 0 on success, otherwise a native
// WMX3 error code.

int RunCanonicalTask73(AdvancedMotion& advancedMotion,
                       CoreMotion& coreMotion) {
    constexpr int channel = 0;

    int result = advancedMotion.advMotion->CreatePathIntplLookaheadBuffer(
        channel, 1000);
    if (result != 0) {
        return result;
    }

    AdvMotion::PathIntplLookaheadConfiguration configuration{};
    configuration.axisCount = 2;
    configuration.axis[0] = 3;
    configuration.axis[1] = 5;
    configuration.compositeVel = 2400.0;
    configuration.compositeAcc = 2000.0;
    configuration.sampleDistance = 100.0;
    configuration.stopOnEmptyBuffer = true;

    result = advancedMotion.advMotion->SetPathIntplLookaheadConfiguration(
        channel, &configuration);

    AdvMotion::PathIntplLookaheadCommand path{};
    path.numPoints = 3;

    for (unsigned int index = 0; index < 2U; ++index) {
        auto& output = path.point[index];
        output.type = AdvMotion::PathIntplLookaheadSegmentType::SetOutputBit;
        output.data.setOutputBit.source =
            AdvMotion::PathIntplOutputSource::IOOutput;
        output.data.setOutputBit.byteAddress = 0;
        output.data.setOutputBit.bitAddress = 6;
    }
    path.point[0].data.setOutputBit.type =
        AdvMotion::PathIntplOutputType::CompletedDist;
    path.point[0].data.setOutputBit.triggerValue = 50.0;
    path.point[0].data.setOutputBit.value = 1;
    path.point[1].data.setOutputBit.type =
        AdvMotion::PathIntplOutputType::RemainingDist;
    path.point[1].data.setOutputBit.triggerValue = 30.0;
    path.point[1].data.setOutputBit.value = 0;

    auto& line = path.point[2];
    line.type = AdvMotion::PathIntplLookaheadSegmentType::Linear;
    line.data.linear.axisCount = 2;
    line.data.linear.axis[0] = 3;
    line.data.linear.axis[1] = 5;
    line.data.linear.target[0] = 100.0;
    line.data.linear.target[1] = 200.0;

    if (result == 0) {
        result = advancedMotion.advMotion->AddPathIntplLookaheadCommand(
            channel, &path);
    }
    if (result == 0) {
        result = advancedMotion.advMotion->StartPathIntplLookahead(channel);
    }
    if (result == 0) {
        AxisSelection axes{};
        axes.axisCount = 2;
        axes.axis[0] = 3;
        axes.axis[1] = 5;
        result = coreMotion.motion->Wait(&axes);
    }

    const int freeResult =
        advancedMotion.advMotion->FreePathIntplLookaheadBuffer(channel);
    return result != 0 ? result : freeResult;
}
