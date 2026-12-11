# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlBuffContainer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlBuffContainer.h` (142 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlBuffContainer.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 5. 11
# Abstract		: Simulation buff container
#
# Desc         :
#

# #ifndef __NTL_BUFF_CONTAINER_H__  (preprocessor? i barely know her)
__NTL_BUFF_CONTAINER_H__ = True

# shared
from NtlSkill import *  # noqa: F403 (it is fine)
from NtlObject import *  # noqa: F403 (it is fine)

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)

CNtlSob = object  # forward declaration (python: "what is a forward declaration")
CNtlSobBuff = object  # forward declaration (python: "what is a forward declaration")

sSKILL_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
sITEM_TBLDAT = object  # forward declaration (python: "what is a forward declaration")

class CNtlBuffContainer(RWS.CEventHandler):
    # public:  (we are all consenting adults here)

    ListBuff = list

    # private:  (we are all consenting adults here)

    self.m_pSobObj: "CNtlSob" = None
    self.m_listBuff: "ListBuff" = None

    def CreateEventHandler(self, pMsg) -> None: ...
    def AddEventHandler(self, pMsg) -> None: ...
    def DropEventHandler(self, pMsg) -> None: ...
    def RefreshAllEventHandler(self, pMsg) -> None: ...
    def ActivateEventHandler(self, pMsg) -> None: ...
    def AutoRecoverEventHandler(self, pMsg) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def HandleEvents(self, pMsg) -> None: ...

    def SetObj(self, pSobObj) -> None: ...

    def GetBuffCount(self) -> "RwInt32": ...
    def GetBeginBuff(self) -> "ListBuff.iterator": ...
    def GetEndBuff(self) -> "ListBuff.iterator": ...


@dataclass  # was a struct
class sNtlFakeBuff:
    def __init__(self):
        eType = DBO_OBJECT_SOURCE_UNKNOWN
        fTime = 0.0
        fMaxTime = 0.0
        bBlessType = False
        pImage = None
        bActive = False

    def __del__(self):
        DeleteImage()

    def CreateImage(self, pFileName) -> None: ...


    def DeleteImage(self) -> None: ...

    self.byBuffIndex: "BYTE" = None
    self.eType: "eDBO_OBJECT_SOURCE" = None
    self.fTime: "RwReal" = None
    self.fMaxTime: "RwReal" = None
    self.bBlessType: "RwBool" = None
    self.pImage: "void" = None
    self.bActive: "bool" = None

    union
        struct
            pSkillTbl: "sSKILL_TBLDAT" = None
            aBuffParameter = [None] * NTL_MAX_EFFECT_IN_SKILL  # was sDBO_BUFF_PARAMETER[NTL_MAX_EFFECT_IN_SKILL]

        struct
            pItemTbl: "sITEM_TBLDAT" = None

LIST_FAKE_BUFF = list
LIST_FAKE_BUFF_ITER = list.iterator

class CNtlFakeBuffContainer(RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, hOwner) -> "RwBool": ...
    def Update(self, fElapsed) -> None: ...
    def Destroy(self) -> None: ...

    def AddBuff(self, eType, byBuffIndex, uiTableIndex, fRemainTime, bActive, aBuffParameter=None) -> None: ...
    def DropBuff(self, eType, byBuffIndex) -> None: ...

    def GetBuffCount(self) -> "RwInt32": ...

    def GetBeginBuff(self) -> "LIST_FAKE_BUFF_ITER": ...
    def GetEndBuff(self) -> "LIST_FAKE_BUFF_ITER": ...

    def HandleEvents(self, pMsg) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_listBuff: "LIST_FAKE_BUFF" = None
    self.m_hOwner: "SERIAL_HANDLE" = None

# #endif
