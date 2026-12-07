

// Write C++ code to set the feedback parameters for Axis 0. Set‘In Pos Width’to 1000,‘In Pos Width2’to 1000,‘In Pos Width3’to 1000,‘In Pos Width4’to 1000,‘In Pos Width5’to 1000,‘Velocity Monitor Source’to UseVelocityFeedback,‘Pos Set Width’to 1000,‘Delayed Pos Set Width’to 1000,‘Delayed Pos Set Milliseconds’to 0.

const int axis = 0;
Config::FeedbackParam feedbackParam{};
int ret = Wmx3Lib_cm.config->GetFeedbackParam(axis, &feedbackParam);
if (ret != 0) {
    std::cerr << "GetFeedbackParam error code is " << ret << '\n';
    return;
}

// Modify the retrieved object so all unrelated parameters are preserved.
feedbackParam.inPosWidth = 1000;
feedbackParam.inPosWidth2 = 1000;
feedbackParam.inPosWidth3 = 1000;
feedbackParam.inPosWidth4 = 1000;
feedbackParam.inPosWidth5 = 1000;
feedbackParam.velocityMonitorSource = Config::VelocityMonitorSource::UseVelocityFeedback;
feedbackParam.posSetWidth = 1000;
feedbackParam.delayedPosSetWidth = 1000;
feedbackParam.delayedPosSetMilliseconds = 0;

Config::FeedbackParam feedbackParamError{};
ret = Wmx3Lib_cm.config->SetFeedbackParam(axis, &feedbackParam, &feedbackParamError);
if (ret != 0) {
    std::cerr << "SetFeedbackParam error code is " << ret << '\n';
    return;
}

