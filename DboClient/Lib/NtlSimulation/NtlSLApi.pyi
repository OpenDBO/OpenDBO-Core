# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLApi.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLApi.h` (90 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSLApi.h
# Author		: HyungSuk, Jang
# Copyright	: (占쏙옙)NTL
# Date			: 2006. 10. 25
# Abstract		: Simulation layer API Function
#
# Desc         :
#


# #ifndef __NTL_SLAPI_H__  (preprocessor? i barely know her)
__NTL_SLAPI_H__ = True

CTableContainer = object  # forward declaration (python: "what is a forward declaration")

CNtlCamera = object  # forward declaration (python: "what is a forward declaration")

CNtlLogic = object  # forward declaration (python: "what is a forward declaration")
CNtlRender = object  # forward declaration (python: "what is a forward declaration")
CNtlSLPacketGenerator = object  # forward declaration (python: "what is a forward declaration")
CNtlPacketLockManager = object  # forward declaration (python: "what is a forward declaration")
CDboTSCQAgency = object  # forward declaration (python: "what is a forward declaration")
CDboTSCTAgency = object  # forward declaration (python: "what is a forward declaration")
CNtlClock = object  # forward declaration (python: "what is a forward declaration")
CNtlDTContainer = object  # forward declaration (python: "what is a forward declaration")

#------------------------------------------------------------------
# dev master define
#------------------------------------------------------------------

DEVMASTER_KEY = "Dbo_20190413"

DEVMASTER_SUCCESS = 0
DEVMASTER_INVALID_SERIAL = 1
DEVMASTER_NOT_FOUND_FILE = 2
DEVMASTER_READ_ERROR = 3

DEF_MOUSE_CLICK_INTERVAL = (200.)
MIN_MOUSE_CLICK_INTERVAL = (150.)
MAX_MOUSE_CLICK_INTERVAL = (500.)

@dataclass  # was a struct
class _SDevMasterInfo:
    self.bDevUser: "RwBool" = None  # 占쏙옙占싶곤옙 占쏙옙占쏙옙占쏙옙 占싸곤옙?
    self.fCoolingTimeFactor: "RwReal" = None  # cooling update time factor
    self.bLoadDataXml: "RwBool" = None  # loading data type xml
    self.bPackFileUse: "RwBool" = None  # pack file use
    self.bThreadLoading: "RwBool" = None  # thread loading占쏙옙 占쏙옙 占쏙옙占싸곤옙?
    self.fCameraFov: "RwReal" = None  # camera fov
    self.fCameraNear: "RwReal" = None  # camera near
    self.fCameraFar: "RwReal" = None  # camera far
    self.fCameraZoomMin: "RwReal" = None  # camera zoom min
    self.fCameraZoomMax: "RwReal" = None  # camera zoom max
    self.bScreenChangeMode: "RwBool" = None  # screen chagne mode

def API_GetGlobalMemoryStatus() -> "MEMORYSTATUSEX": ...
def API_LoadSLDevMasterInformation() -> "RwUInt8": ...
def API_GetSLDevMasterInformation() -> "SDevMasterInfo": ...

def API_SLInit(bVirtualNet, pCamera, byLoadMethod, bDTDataLoad=False) -> "RwBool": ...
def API_SLReset() -> None: ...
def API_SLTerminate() -> None: ...

def API_SLResourceInit() -> "RwBool": ...
def API_SLResourceTerminate() -> None: ...

def API_GetTableContainer() -> "CTableContainer": ...
def API_SetTableContainer(pTblContainer) -> None: ...

def API_GetSLPacketGenerator() -> "CNtlSLPacketGenerator": ...
def API_GetSLPacketLockManager() -> "CNtlPacketLockManager": ...

def API_GetQuestAgency() -> "CDboTSCQAgency": ...
def API_GetTriggerAgency() -> "CDboTSCTAgency": ...

def API_GetGameClock() -> "CNtlClock": ...

def API_GetDTContainter() -> "CNtlDTContainer": ...

def API_InitDoubleClickInterval() -> None: ...
def API_DestroyDoubleClickInterval() -> None: ...
def API_GetDoubleClickInterval() -> "RwReal": ...
def API_SetDoubleClickInterval(fIntervalRatio=0.) -> None: ...

# #endif
