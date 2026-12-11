# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DBCDragonDialogGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DBCDragonDialogGui.h` (91 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)

CTextTable = object  # forward declaration (python: "what is a forward declaration")

# 말풍선을 이루는 구조체
@dataclass  # was a struct
class SDragonDialog:
    self.m_pPanel: "gui.CPanel" = None
    self.m_pStatic: "gui.CStaticBox" = None
    self.m_fLifeTime: "RwReal" = None

    def __init__(self):
        m_pPanel = None
        m_pStatic = None
        m_fLifeTime = 0.0

    def Show(self, bShow) -> None:
        m_pPanel.Show(B2b(bShow))
        m_pStatic.Show(B2b(bShow))

    def SetAlpha(self, fAlpha) -> None:
        byAlpha = (fAlpha * 255.0)
        m_pPanel.SetAlpha(byAlpha)
        m_pStatic.SetAlpha(byAlpha)

    def SetPosition(self, x, y) -> None:
        m_pPanel.SetPosition(x, y)
        m_pStatic.SetPosition(x, y)

#
# \ingroup Client
# \brief 용신의 대화(말풍선)을 표시하는 GUI 클래스
# \date 2007-07-6
# \author agebreak
class CDBCDragonDialogGUI(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    class EDialogType(IntEnum):  #/< 다이얼로그의 타입
        E_DIALOG_NORMAL = auto()
        E_DIALOG_WARN = auto()

        DIALOG_COUNT = auto()

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __init__(self, pName): ...
    def __del__(self): ...

    def Init(self) -> "VOID": ...
    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...
    def Update(self, fElapsed) -> "VOID": ...

    # Event
    def HandleEvents(self, pMsg) -> "VOID": ...

    def SetText(self, nTblIdx, eDialogType=E_DIALOG_NORMAL) -> "VOID": ...  #/< 용신 대화 테이블 인덱스의 대화를 표시한다.
    def SetText(self, strWString, eDialogType=E_DIALOG_NORMAL) -> "VOID": ...  #/< 텍스트를 표시한다.
    def ShowNormalDialog(self, bShow) -> "VOID": ...  #/< 일반 대사창 표시 유무를 설정한다.

    def GetInstance(self) -> "CDBCDragonDialogGUI": ...  #/< 싱글톤 Instance를 반환한다.
    def DeleteInstance(self) -> None: ...  #/< 싱글톤 Instance를 삭제한다.

    # protected:  (we are all consenting adults here)
    def AdjustDialog(self) -> None: ...  #/< UI의 위치를 결정한다.

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CDBCDragonDialogGUI" = None  #/< 싱글톤 인스턴스

    self.m_SDragonDialog = [None] * DIALOG_COUNT  # was SDragonDialog[DIALOG_COUNT]  #/< 용신의 대화를 표시할 말풍선 구조체
    self.m_pDragonTextTable: "CTextTable" = None  #/< 용신의 대화 테이블
    self.m_bDelete: "RwBool" = None
