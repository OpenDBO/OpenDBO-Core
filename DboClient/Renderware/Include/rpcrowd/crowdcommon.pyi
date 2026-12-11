# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpcrowd/crowdcommon.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpcrowd/crowdcommon.h` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# crowdcommon.h
#
# Common interface across all platforms.

# #ifndef CROWDCOMMON_H  (preprocessor? i barely know her)
CROWDCOMMON_H = True

from rwcore import *  # noqa: F403 (it is fine)
from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)
from rpcrowd import *  # noqa: F403 (it is fine)

#
# Types
CrowdEngineData = struct CrowdEngineData
@dataclass  # was a struct
class CrowdEngineData:
    self.pipe: "RxPipeline" = None

@dataclass  # was a struct
class RpCrowd:
    self.param: "RpCrowdParam" = None
    self.currTexture: "RwUInt32" = None
    self.currAnim: "RwUInt32" = None
    self.currAnimTime: "RwReal" = None

#
# Global Variables
_rpCrowdModule: "RwModuleInfo" = None
_rpCrowdEngineDataOffset: "RwInt32" = None
_rpCrowdDeviceDataSize: "RwUInt32" = None

#
# Macros
CROWDENGINEGETDATA = lambda engineInstance: None
((CrowdEngineData *) \ (engineInstance + _rpCrowdEngineDataOffset))
CROWDENGINEGETCONSTDATA = lambda engineInstance: None
((const CrowdEngineData *) \ (engineInstance + _rpCrowdEngineDataOffset))

CROWDGETDEVICEDATA = lambda _crowd: None
(((_crowd) + len(RpCrowd)))
CROWDGETCONSTDEVICEDATA = lambda _crowd: None
(((_crowd) + len(RpCrowd)))

#
# Functions
def _rpCrowdDeviceOpen() -> "RwBool": ...
def _rpCrowdDeviceClose() -> "RwBool": ...
def _rpCrowdDeviceInitCrowd(crowd) -> "RpCrowd": ...
def _rpCrowdDeviceDeInitCrowd(crowd) -> "RwBool": ...
def _rpCrowdDeviceRenderCrowd(crowd) -> "RpCrowd": ...

# #endif /* CROWDCOMMON_H */
