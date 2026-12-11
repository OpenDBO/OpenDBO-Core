# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLElapsedController.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLElapsedController.h` (74 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLElapsedController.h
# Author		: Peessi
# Copyright		: (주)NTL
# Date			: 2006. 8. 17
# Abstract		: Presentation entity elapsed controller
#
# Desc         :
#

# #ifndef __NTL_PLELAPSED_CONTROLLER_H__  (preprocessor? i barely know her)
__NTL_PLELAPSED_CONTROLLER_H__ = True

CNtlPLEntity = object  # forward declaration (python: "what is a forward declaration")

class CNtlElapsedController:
    # public:  (we are all consenting adults here)

    self.m_pPLEntity: "CNtlPLEntity" = None
    /** control entity */
    self.m_fCurrTime: "RwReal" = None
    /** 현재 흐른 시간 */
    self.m_fLifeTime: "RwReal" = None
    /** control 시간 */
    self.m_fWeightValue: "RwReal" = None
    /** elapsed weight value */

    self.m_bFinish: "RwBool" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self, pPLEntity, fLifeTime, fWeightValue) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def Exit(self) -> None: ...

    def IsFinish(self) -> "RwBool": ...

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlElapsedControllerGroup:
    MAX_ELAP_CONTROLLER = 3

    # private:  (we are all consenting adults here)

    self.m_pPLEntity: "CNtlPLEntity" = None
    self.m_pController = [None] * MAX_ELAP_CONTROLLER  # was CNtlElapsedController[MAX_ELAP_CONTROLLER]
    self.m_chRef: "RwInt8" = None
    self.m_bFinish: "RwBool" = None

    # private:  (we are all consenting adults here)

    def DeleteLongTimeController(self) -> "RwInt32": ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def CreateController(self, fLifeTime, fWeightValue) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def SetControlEntity(self, pPLEntity) -> None: ...

    def IsFinish(self) -> "RwBool": ...

# #endif
