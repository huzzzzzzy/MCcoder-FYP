

// Write C++ code to set the Sync parameters for Axis 0. Set‘In Sync Width’to 0,‘Sync Gain ’to 0,‘Sync Compensation Mode’to VelocityOffset,‘Master Desync Type’to NoAction,‘Master Desync Dec’to 10000,‘Slave Desync Type’to NoAction,‘Slave Desync Dec’to 10000,‘Match Pos’to FALSE.

const int axis = 0;
Config::SyncParam syncParam{};
int ret = Wmx3Lib_cm.config->GetSyncParam(axis, &syncParam);
if (ret != 0) {
    std::cerr << "GetSyncParam error code is " << ret << '\n';
    return;
}

syncParam.inSyncWidth = 0;
syncParam.syncGain = 0;
syncParam.syncCompensationMode = Config::SyncCompensationMode::VelocityOffset;
syncParam.masterDesyncType = Config::MasterDesyncType::NoAction;
syncParam.masterDesyncDec = 10000;
syncParam.slaveDesyncType = Config::SlaveDesyncType::NoAction;
syncParam.slaveDesyncDec = 10000;
syncParam.matchPos = false;

Config::SyncParam syncParamError{};
ret = Wmx3Lib_cm.config->SetSyncParam(axis, &syncParam, &syncParamError);
if (ret != 0) {
    std::cerr << "SetSyncParam error code is " << ret << '\n';
    return;
}

