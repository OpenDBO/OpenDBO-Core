# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlFramework/NtlGammaController.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlFramework/NtlGammaController.h` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NTLGammaController
# Author		: Haesung Cho
# Copyright	: (주)NTL
# Date			: 2009. 4. 10
# Abstract		: NTL Gamma Controller
#
# Desc         :
#

# #ifndef NTL_GAMMA_CONTROLLER_H_  (preprocessor? i barely know her)
NTL_GAMMA_CONTROLLER_H_ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from NtlDeviceRestoreHandler import *  # noqa: F403 (it is fine)

class CNtlGammaController(RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Create(self, fGamma) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def BackupBackGroundGamma(self) -> None: ...
    def RestoreBackGroundGamma(self) -> None: ...

    def SetGamma(self, fGamma) -> None: ...
    def SetCurrentGamma(self) -> None: ...
    def GetGammaRamp(self, pGammapRamp, fGamma, fOverBright=1.0, fContrast=1.0) -> None: ...

    def HandleEvents(self, pMsg) -> None: ...

    def RestoreHandler(self) -> "int": ...

    # protected:  (we are all consenting adults here)
    self.m_rampBackGroundBackup: "D3DGAMMARAMP" = None
    self.m_rampCurrent: "D3DGAMMARAMP" = None

    self.m_fGamma: "RwReal" = None
    self.m_bGammaOffset: "RwBool" = None

    self.m_bCreate: "RwBool" = None

    # device restore
    self.m_hRestore: "DEVICE_RESTORE_HANDLE" = None

# #endif
