# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobEventObject.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobEventObject.cpp` (88 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobEventObject import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobAttr import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSobEventObjectProxy import *  # noqa: F403 (it is fine)

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self, arg1):
        SetFlags(SLFLAG_ADD_UPDATE | SLFLAG_NOT_TARGETED)

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this

def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION(__FUNCTION__)

    # proxy 설정
    m_pSobProxy = NTL_NEW CNtlSobEventObjectProxy()
    m_pSobProxy.Create(0)
    m_pSobProxy.SetSobObj(self)

    if not CNtlSobActor.Create():
        NTL_RETURN(False)

    # class name 설정.
    SetClassName(SLCLASS_NAME_EVENT_OBJECT)

    NTL_RETURN(True)

def Destroy(self, arg1) -> None:
    NTL_FUNCTION(__FUNCTION__)

    CNtlSobActor.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> None:
    CNtlSobActor.Update(fElapsed)

def HandleEvents(self, pMsg) -> None:
    NTL_FUNCTION(__FUNCTION__)

    if pMsg.Id == g_EventSobCreate:
        # Event object attribute events.
        #GetSobAttr()->HandleEvents(pMsg);

        # proxy setting
        GetSobProxy().HandleEvents(pMsg)

        # 좌표와 방향 세팅.
        #RwV3dAssignMacro(&m_vPos, &pSobCreate->vLoc);

    elif pMsg.Id == g_EventSobDelete:
        pass  # TODO(snake): port the rest of this


    CNtlSobActor.HandleEvents(pMsg)

    NTL_RETURNVOID()
