# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/DboTLController.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/DboTLController.h` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DboTLController.h
# Author		: JeongHo, Rho
# Copyright		: (주)NTL
# Date			: 2008. 4. 22
# Abstract		:
#
# Desc         :
#

# #ifndef __NTL_DBO_TL_CONTROLLER_H__  (preprocessor? i barely know her)
__NTL_DBO_TL_CONTROLLER_H__ = True


from ceventhandler import *  # noqa: F403 (it is fine)


CDboTLSyncGroup = object  # forward declaration (python: "what is a forward declaration")


class CDboTLController:
    # Declarations
    # public:  (we are all consenting adults here)
    listdef_GroupList = list
    listdef_GroupListIT = listdef_GroupList.iterator

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_defGroupList: "listdef_GroupList" = None
    self.m_itCurGroup: "listdef_GroupListIT" = None
    self.m_bEnableSkip: "RwBool" = None
    self.m_bSkipping: "RwBool" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Operations
    # public:  (we are all consenting adults here)
    def PushTLSyncGroup(self, pTLSyncGroup) -> None: ...

    def IsFinish(self) -> "RwBool": ...

    def Update(self, fElapsedTime) -> None: ...

    def Skip(self) -> None: ...

    def IsSkipping(self) -> "RwBool": ...

    def HandleEvents(self, pMsg) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    def ChangeCurGroup(self) -> None: ...


# #endif
