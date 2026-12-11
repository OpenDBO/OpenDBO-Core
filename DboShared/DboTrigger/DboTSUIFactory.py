# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSUIFactory.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSUIFactory.cpp` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSUIFactory import *  # noqa: F403 (it is fine)
from DboTSUIFactoryType import *  # noqa: F403 (it is fine)


#
# UI factory


def RegisterUIType(self) -> None:
    CNtlTSUIFactory.RegisterUIType()

    pType: "CNtlTSUIFactoryType_CNtlTSUIObject" = None

    pType = CDboTSUIFactoryType_CDboTSTRecv
    m_defUITypeList[pType.GetKeyword()] = pType

    pType = CDboTSUIFactoryType_CDboTSQRecv
    m_defUITypeList[pType.GetKeyword()] = pType

    pType = CDboTSUIFactoryType_CDboTSTAgency
    m_defUITypeList[pType.GetKeyword()] = pType

    pType = CDboTSUIFactoryType_CDboTSQAgency
    m_defUITypeList[pType.GetKeyword()] = pType

    pType = CDboTSUIFactoryType_CDboTSMain
    m_defUITypeList[pType.GetKeyword()] = pType
