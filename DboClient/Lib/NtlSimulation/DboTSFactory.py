# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/DboTSFactory.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/DboTSFactory.cpp` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from DboTSFactory import *  # noqa: F403 (it is fine)
from DboTSFactoryType import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)


#
# Control factory


def RegisterCtrlType(self) -> None:
    CDboTSCtrlFactory.RegisterCtrlType()

    pType: "CNtlTSControlFactoryType_CNtlTSControlObject" = None

    pType = NTL_NEW CDboTSControlFactoryType_CDboTSCQCtrl
    m_defCtrlTypeList[pType.GetKeyword()] = pType

    pType = NTL_NEW CDboTSControlFactoryType_CDboTSCTCtrl
    m_defCtrlTypeList[pType.GetKeyword()] = pType


#
# UI factory


def RegisterUIType(self) -> None:
    CDboTSUIFactory.RegisterUIType()

    pType: "CNtlTSUIFactoryType_CNtlTSUIObject" = None

    pType = NTL_NEW CDboTSUIFactoryType_CDboTSCQRecv
    m_defUITypeList[pType.GetKeyword()] = pType

    pType = NTL_NEW CDboTSUIFactoryType_CDboTSCQAgency
    m_defUITypeList[pType.GetKeyword()] = pType

    pType = NTL_NEW CDboTSUIFactoryType_CDboTSCTRecv
    m_defUITypeList[pType.GetKeyword()] = pType

    pType = NTL_NEW CDboTSUIFactoryType_CDboTSCTAgency
    m_defUITypeList[pType.GetKeyword()] = pType

    pType = NTL_NEW CDboTSUIFactoryType_CDboTSCObjAgency
    m_defUITypeList[pType.GetKeyword()] = pType

    pType = NTL_NEW CDboTSUIFactoryType_CDboTSCMain
    m_defUITypeList[pType.GetKeyword()] = pType
