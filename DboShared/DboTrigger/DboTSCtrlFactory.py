# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSCtrlFactory.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSCtrlFactory.cpp` (100 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSCtrlFactory import *  # noqa: F403 (it is fine)
from DboTSCtrlFactoryType import *  # noqa: F403 (it is fine)


#
# Shared controller factory


def RegisterCtrlType(self) -> None:
    CNtlTSControlFactory.RegisterCtrlType()

    pType: "CNtlTSControlFactoryType_CNtlTSControlObject" = None

    pType = CDboTSControlFactoryType_CDboTSEMObject
    m_defCtrlTypeList[pType.GetKeyword()] = pType

    pType = CDboTSControlFactoryType_CDboTSEMNPC
    m_defCtrlTypeList[pType.GetKeyword()] = pType

    pType = CDboTSControlFactoryType_CDboTSEMItem
    m_defCtrlTypeList[pType.GetKeyword()] = pType

    pType = CDboTSControlFactoryType_CDboTSEMSvrEvt
    m_defCtrlTypeList[pType.GetKeyword()] = pType

    pType = CDboTSControlFactoryType_CDboTSEMSkill
    m_defCtrlTypeList[pType.GetKeyword()] = pType

    pType = CDboTSControlFactoryType_CDboTSEMColRgn
    m_defCtrlTypeList[pType.GetKeyword()] = pType

    pType = CDboTSControlFactoryType_CDboTSEMRB
    m_defCtrlTypeList[pType.GetKeyword()] = pType

    pType = CDboTSControlFactoryType_CDboTSEMMob
    m_defCtrlTypeList[pType.GetKeyword()] = pType

    pType = CDboTSControlFactoryType_CDboTSEMBindStone
    m_defCtrlTypeList[pType.GetKeyword()] = pType

    pType = CDboTSControlFactoryType_CDboTSEMSearchQuest
    m_defCtrlTypeList[pType.GetKeyword()] = pType

    pType = CDboTSControlFactoryType_CDboTSEMItemUpgrade
    m_defCtrlTypeList[pType.GetKeyword()] = pType

    pType = CDboTSControlFactoryType_CDboTSEMTeleport
    m_defCtrlTypeList[pType.GetKeyword()] = pType

    pType = CDboTSControlFactoryType_CDboTSEMBudokai
    m_defCtrlTypeList[pType.GetKeyword()] = pType

    pType = CDboTSControlFactoryType_CDboTSEMSlotMachine
    m_defCtrlTypeList[pType.GetKeyword()] = pType

    pType = CDboTSControlFactoryType_CDboTSEMHoipoiMix
    m_defCtrlTypeList[pType.GetKeyword()] = pType

    pType = CDboTSControlFactoryType_CDboTSEMPrivateShop
    m_defCtrlTypeList[pType.GetKeyword()] = pType

    pType = CDboTSControlFactoryType_CDboTSEMFreeBattle
    m_defCtrlTypeList[pType.GetKeyword()] = pType

    pType = CDboTSControlFactoryType_CDboTSEMItemIdentity
    m_defCtrlTypeList[pType.GetKeyword()] = pType

    pType = CDboTSControlFactoryType_CDboTSEMUseMail
    m_defCtrlTypeList[pType.GetKeyword()] = pType

    pType = CDboTSControlFactoryType_CDboTSEMParty
    m_defCtrlTypeList[pType.GetKeyword()] = pType


    pType = CDboTSControlFactoryType_CDboTSEMFLink
    m_defCtrlTypeList[pType.GetKeyword()] = pType

    pType = CDboTSControlFactoryType_CDboTSEMSideIcon
    m_defCtrlTypeList[pType.GetKeyword()] = pType

    pType = CDboTSControlFactoryType_CDboTSEMLevelCheck
    m_defCtrlTypeList[pType.GetKeyword()] = pType

    pType = CDboTSControlFactoryType_CDboTSEMQuest
    m_defCtrlTypeList[pType.GetKeyword()] = pType

    pType = CDboTSControlFactoryType_CDboTSEMDialogOpen
    m_defCtrlTypeList[pType.GetKeyword()] = pType


    pType = CDboTSControlFactoryType_CDboTSTCtrl
    m_defCtrlTypeList[pType.GetKeyword()] = pType

    pType = CDboTSControlFactoryType_CDboTSQCtrl
    m_defCtrlTypeList[pType.GetKeyword()] = pType
