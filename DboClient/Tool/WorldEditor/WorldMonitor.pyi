# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/WorldMonitor.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/WorldMonitor.h` (99 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : WorldMonitor.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef _WORLD_MONITOR_H_  (preprocessor? i barely know her)
_WORLD_MONITOR_H_ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

# the monitor is built from LegacyToolShim.cpp into the executable, no dll import
WORLDMONITOR_API = True


#-----------------------------------------------------------------------------
# Type Forward Definition Table
#-----------------------------------------------------------------------------

RpWorld = object  # forward declaration (python: "what is a forward declaration")
CLogMessageManager = object  # forward declaration (python: "what is a forward declaration")


#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

g_pWorldMonitor = (CWorldMonitor.GetInstance())


#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

#=============================================================================
# Name       : CWorldMonitor
# Desc       :
# Author     :
#=============================================================================

class WORLDMONITOR_API CWorldMonitor
    # protected:  (we are all consenting adults here)

    def CWorldMonitor(self):
        pass
    def CWorldMonitor(self, rcMonitor): ...

    def __del__(self):
        pass

    self.operator = ( const CWorldMonitor & rcMonitor )

    # public:  (we are all consenting adults here)

    @abstractmethod
    def AnalysisInstance(self, pInstance) -> "bool": ...
    @abstractmethod
    def AnalysisObject(self, pObject) -> "bool": ...
    @abstractmethod
    def AnalysisSector(self, pSector) -> "bool": ...

    # public:  (we are all consenting adults here)

    def CreateInstance(self, ptMonitorName) -> "bool": ...
    def CreateInstance(self, pcMonitor) -> "bool": ...
    def DestroyInstance(self) -> None: ...
    def GetInstance(self) -> "CWorldMonitor": ...


#=============================================================================
# End of Class : CWorldMonitor
#=============================================================================

def GetLinkCountFromLinkedList(pLinkedList) -> "WORLDMONITOR_API RwInt32": ...
def GetLinkFromLinkedList(pLinkedList, iIndex) -> "WORLDMONITOR_API RwLLLink": ...

def GetClumpFromLink(pLink) -> "WORLDMONITOR_API RpClump": ...

def GetAtomicFromLinkByTie(pLink) -> "WORLDMONITOR_API RpAtomic": ...

def GetLightFromLink(pLink) -> "WORLDMONITOR_API RpLight": ...
def GetLightFromLinkByTie(pLink) -> "WORLDMONITOR_API RpLight": ...
def GetLightFromLinkByExt(pLink) -> "WORLDMONITOR_API RpLight": ...

def GetCameraFromLinkByExt(pLink) -> "WORLDMONITOR_API RwCamera": ...

# #endif //_WORLD_MONITOR_H_

#*****************************************************************************
#
# End of File : WorldMonitor.h
#
#*****************************************************************************
