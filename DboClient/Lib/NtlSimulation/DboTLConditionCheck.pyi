# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/DboTLConditionCheck.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/DboTLConditionCheck.h` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DboTLConditionCheck.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 4. 28
# Abstract		:
#
# Desc          : 튜토리얼중 유저의 연습 상태를 관리한다
#

# #ifndef __NTL_TL_CONDITION__CHECK_H__  (preprocessor? i barely know her)
__NTL_TL_CONDITION__CHECK_H__ = True

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# simulation
from DboTLDefine import *  # noqa: F403 (it is fine)

dMAX_SIZE_MOUSE_INPUT_TYPE = (ETL_MOUSE_INPUT_TYPE_ALL/8 + 1)
dMAX_SIZE_KEYBOARD_INPUT_TYPE = (ETL_KEYBOARD_INPUT_TYPE_ALL/8 + 1)
dMAX_SIZE_ATTACK_INPUT_TYPE = (ETL_ATTACK_TYPE_ALL/8 + 1)

CDboConditionCheckBase = object  # forward declaration (python: "what is a forward declaration")

class CDboTLConditionCheck:
    # public:  (we are all consenting adults here)
    LIST_CONDITIONCHECK = list
    LIST_CONDITIONCHECK_ITER = list.iterator


    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Update(self, fElapsed) -> "VOID": ...
    def Destroy(self) -> "VOID": ...
    def HandleEvents(self, pMsg) -> "VOID": ...

    def CanMouseInput(self, byType) -> "RwBool": ...
    def CanKeybaordInput(self, byType) -> "RwBool": ...
    def CanAttack(self, byType) -> "RwBool": ...

    # protected:  (we are all consenting adults here)
    def SetFlags(self, pcFlags, uiIndex, uiMaxIndex) -> "VOID": ...
    def UnsetFlags(self, pcFlags, uiIndex, uiMaxIndex, bySize) -> "VOID": ...
    def IsExistFlag(self, pcFlags, uiIndex, uiMaxIndex) -> "RwBool": ...

    # protected:  (we are all consenting adults here)
    self.m_acMouseInput = [None] * dMAX_SIZE_MOUSE_INPUT_TYPE  # was RwChar[dMAX_SIZE_MOUSE_INPUT_TYPE]
    self.m_acKeyboardInput = [None] * dMAX_SIZE_KEYBOARD_INPUT_TYPE  # was RwChar[dMAX_SIZE_KEYBOARD_INPUT_TYPE]
    self.m_acAttack = [None] * dMAX_SIZE_ATTACK_INPUT_TYPE  # was RwChar[dMAX_SIZE_ATTACK_INPUT_TYPE]

    self.m_listConditoinCheck: "LIST_CONDITIONCHECK" = None

# #endif
