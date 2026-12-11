# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobFactory.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobFactory.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobFactory.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 8. 23
# Abstract		: Simulation entity factory class
#
# Desc         :
#


# #ifndef __NTL_SOB_FACTORY_H__  (preprocessor? i barely know her)
__NTL_SOB_FACTORY_H__ = True

from NtlSLDef import *  # noqa: F403 (it is fine)

MARK_CLIENT_SERIAL = 0x80000000

CNtlSob = object  # forward declaration (python: "what is a forward declaration")

class CNtlSobFactory:
    # private:  (we are all consenting adults here)

    self.m_uiSerialId: "SERIAL_HANDLE" = None

    # public:  (we are all consenting adults here)

    def CreateSobFactroy(self, uiClassId) -> "CNtlSob": ...
    def DeleteSobFactory(self, pSobObj) -> None: ...

    def AcquireSerailId(self) -> "SERIAL_HANDLE": ...
    def AcquireTriggerSerialId(self) -> "SERIAL_HANDLE": ...
    def IsClientCreateSerialId(self, hSerialId) -> "RwBool": ...

# #endif
