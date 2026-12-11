# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/PetitionSatisfactionGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/PetitionSatisfactionGui.h` (58 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: PetitionSatisFactionGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 10. 23
# Abstract		:
#
# Desc			: GM과의 상담 내용 만족도 설문조사 GUI

# pragma once: Python only imports a module once, so this is now a feature

# presetation
from NtlPLGui import *  # noqa: F403 (it is fine)

# share
from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlPetition import *  # noqa: F403 (it is fine)

dTEMP_GG = 5

class CPetitionSatisfaction(CNtlPLGui):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass

    def OnClicked_CloseButton(self, pComponent) -> "VOID": ...
    def OnClicked_RadioToggleButton(self, pComponent, bToggled) -> "VOID": ...
    def OnClicked_SendButton(self, pComponent) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotCloseButton: "gui.CSlot" = None
    self.m_slotRadioButton = [None] * dTEMP_GG  # was gui.CSlot[dTEMP_GG]
    self.m_slotSendButton: "gui.CSlot" = None

    self.m_pDialogName: "gui.CStaticBox" = None  #/< 다이얼로그 제목
    self.m_pMessage: "gui.CStaticBox" = None  #/< 안내 메세지
    self.m_pToggleText = [None] * dTEMP_GG  # was gui.CStaticBox[dTEMP_GG]  #/< 만족도 텍스트

    self.m_pCloseButton: "gui.CButton" = None  #/< 닫기 버튼
    self.m_pRadioButton = [None] * dTEMP_GG  # was gui.CButton[dTEMP_GG]  #/< 만족도 선택 라디오 버튼
    self.m_pSendButton: "gui.CButton" = None  #/< 만족도 보내기 버튼

    self.m_iSelectedIndex: "RwInt32" = None  #/< 선택한 만족도 인덱스

    self.m_petitionID: "PETITIONID" = None
    self.m_GMID: "ACCOUNTID" = None
