# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SideIconGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/SideIconGui.h` (247 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: SideIconGui.h
# Author		: Kim JinSung -> Cho HaeSung
# Copyright		: (주)NTL
# Date			: 2007. 6. 11
# Abstract		:
#
# Desc			: DBO 사이드 아이콘 GUI

# pragma once: Python only imports a module once, so this is now a feature

from SideIconDefine import *  # noqa: F403 (it is fine)

# SideIcon들의 간격
dSIDEICON_MARGIN_WIDTH = 5
dSIDEICON_MARGIN_HEIGHT = 5
dSIDEICON_LIMIT_NUM = 5

# Class 전방 선언
CSideIconGui = object  # forward declaration (python: "what is a forward declaration")
CSideIconBase = object  # forward declaration (python: "what is a forward declaration")
CSideViewBase = object  # forward declaration (python: "what is a forward declaration")

CHintSideIconGui = object  # forward declaration (python: "what is a forward declaration")
CHelpHintSideViewGui = object  # forward declaration (python: "what is a forward declaration")
CGuideHintSideViewGui = object  # forward declaration (python: "what is a forward declaration")
CStringHintSideViewGui = object  # forward declaration (python: "what is a forward declaration")

CDBCSideViewGui = object  # forward declaration (python: "what is a forward declaration")
CDBCSideIconGui = object  # forward declaration (python: "what is a forward declaration")

CRBSideViewGui = object  # forward declaration (python: "what is a forward declaration")
CRBSideIconGui = object  # forward declaration (python: "what is a forward declaration")

CDoRepairSideViewGui = object  # forward declaration (python: "what is a forward declaration")
CDoRepairSideIconGui = object  # forward declaration (python: "what is a forward declaration")

CTutorialSideIconGui = object  # forward declaration (python: "what is a forward declaration")
CTutorialSideViewGui = object  # forward declaration (python: "what is a forward declaration")

CCautionSideIconGui = object  # forward declaration (python: "what is a forward declaration")
CCautionSideViewGui = object  # forward declaration (python: "what is a forward declaration")

CBudokaiSideIconGui = object  # forward declaration (python: "what is a forward declaration")
CBudokaiSideViewGui = object  # forward declaration (python: "what is a forward declaration")

CPetitionSideIconGui = object  # forward declaration (python: "what is a forward declaration")
CPetitionSideViewGui = object  # forward declaration (python: "what is a forward declaration")

CGMSideIconGui = object  # forward declaration (python: "what is a forward declaration")
CGMSideViewGui = object  # forward declaration (python: "what is a forward declaration")

CDojoSideIconGui = object  # forward declaration (python: "what is a forward declaration")
CDojoSideViewGui = object  # forward declaration (python: "what is a forward declaration")

CSCSSideIconGui = object  # forward declaration (python: "what is a forward declaration")
CSCSSideViewGui = object  # forward declaration (python: "what is a forward declaration")

CHLSSideIconGui = object  # forward declaration (python: "what is a forward declaration")
CHLSSideViewGui = object  # forward declaration (python: "what is a forward declaration")

CWaguMachineSideIconGui = object  # forward declaration (python: "what is a forward declaration")
CWaguMachineSideViewGui = object  # forward declaration (python: "what is a forward declaration")

CEventMachineSideIconGui = object  # forward declaration (python: "what is a forward declaration")
CEventMachineSideViewGui = object  # forward declaration (python: "what is a forward declaration")

CNetPySideIconGui = object  # forward declaration (python: "what is a forward declaration")
CNetPySideViewGui = object  # forward declaration (python: "what is a forward declaration")

CGiftSideIconGui = object  # forward declaration (python: "what is a forward declaration")
CGiftSideViewGui = object  # forward declaration (python: "what is a forward declaration")

CDynamicFieldSideIconGui = object  # forward declaration (python: "what is a forward declaration")
CDynamicFieldSideViewGui = object  # forward declaration (python: "what is a forward declaration")

CDBScrambleSideIconGui = object  # forward declaration (python: "what is a forward declaration")
CDwcSideIconGui = object  # forward declaration (python: "what is a forward declaration")
CDwcSideViewGui = object  # forward declaration (python: "what is a forward declaration")

#
# \ingroup client
# \brief DBO상의 사이드 아이콘들을 생성 및 관리한다. (싱글톤)
class CSideIconGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    SIDEICONVEC = list
    SIDEICONMAP = dict
    SIDEVIEWMAP = dict

    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def HandleEvents(self, msg) -> None: ...
    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    def OnMove(self, iOldX, iOldY) -> None: ...

    def GetSideIcon(self, eSideIcon) -> "CSideIconBase": ...
    def GetSideView(self, eSideView) -> "CSideViewBase": ...

    def GetPresentView(self) -> "eSideViewType":
        return m_nPresentViewType

    def SortSideIcon(self) -> None: ...
    def SortSideIconCompare(self, pLeft, pRight) -> "bool": ...

    def RocateSideIcon(self) -> None: ...

    def OnPressESC(self) -> None: ...
    def OnSideIconShow(self, pSideIcon, bShow) -> None: ...
    def OnSideViewShow(self, pSideView, bShow) -> None: ...

    def OpenSideView(self, pSideIcon, eSideView, pData) -> None: ...
    def CloseSideView(self, eSideView) -> None: ...

    def OnSideIconSend(self, eSideIcon, pData) -> None: ...
    def OnSideViewSend(self, eSideView, pData) -> None: ...

    # protected:  (we are all consenting adults here)
    def RegSideIcon(self, eSideIcon, pSideIcon) -> None: ...
    def UnRegSideIcon(self, eSideIcon) -> None: ...

    def RegSideView(self, eSideView, pSideView) -> None: ...
    def UnRegSideView(self, eSideView) -> None: ...

    # protected:  (we are all consenting adults here)
    self.s_pSideIconGui: "CSideIconGui" = None

    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CSideIconGui":
        return s_pSideIconGui

    # protected:  (we are all consenting adults here)
    self.m_vecSideIcon: "SIDEICONVEC" = None  # Number를 통해 정렬 한다.
    self.m_mapSideIcon: "SIDEICONMAP" = None
    self.m_mapSideView: "SIDEVIEWMAP" = None

    self.m_pPresentIcon: "CSideIconBase" = None
    self.m_pPresentView: "CSideViewBase" = None

    self.m_nPresentViewType: "eSideViewType" = None  # 현재 보여지고 있는 뷰의 Enum

    self.m_slotMove: "gui.CSlot" = None

    # DBO Side Icon & Side View
    self.m_pHintSideIconGui: "CHintSideIconGui" = None
    self.m_pHelpHintSideViewGui: "CHelpHintSideViewGui" = None
    self.m_pGuideHintSideViewGui: "CGuideHintSideViewGui" = None
    self.m_pStringHintSideViewGui: "CStringHintSideViewGui" = None

    self.m_pDBCSideIconGui: "CDBCSideIconGui" = None
    self.m_pDBCSideViewGui: "CDBCSideViewGui" = None

    self.m_pRBSideIconGui: "CRBSideIconGui" = None
    self.m_pRBSideViewGui: "CRBSideViewGui" = None

    self.m_pDoRepairSideIconGui: "CDoRepairSideIconGui" = None
    self.m_pDoRepairSideViewGui: "CDoRepairSideViewGui" = None

    self.m_pTutorialSideIconGui: "CTutorialSideIconGui" = None
    self.m_pTutorialSideViewGui: "CTutorialSideViewGui" = None

    self.m_pCautionSideIconGui: "CCautionSideIconGui" = None
    self.m_pCautionSideViewGui: "CCautionSideViewGui" = None

    self.m_pBudokaiSideIconGui: "CBudokaiSideIconGui" = None
    self.m_pBudokaiSideViewGui: "CBudokaiSideViewGui" = None

    self.m_pPetitionSideIconGui: "CPetitionSideIconGui" = None
    self.m_pPetitionSideViewGui: "CPetitionSideViewGui" = None

    self.m_pGMSideIconGui: "CGMSideIconGui" = None
    self.m_pGMSideViewGui: "CGMSideViewGui" = None

    self.m_pDojoSideIconGui: "CDojoSideIconGui" = None
    self.m_pDojoSideViewGui: "CDojoSideViewGui" = None

    self.m_pHLSSideIconGui: "CHLSSideIconGui" = None
    self.m_pHLSSideViewGui: "CHLSSideViewGui" = None

    self.m_pWaguMachineSideIconGui: "CWaguMachineSideIconGui" = None
    self.m_pWaguMachineSideViewGui: "CWaguMachineSideViewGui" = None

    self.m_pEventMachineSideIconGui: "CEventMachineSideIconGui" = None
    self.m_pEventMachineSideViewGui: "CEventMachineSideViewGui" = None

    self.m_pNetPySideIconGui: "CNetPySideIconGui" = None
    self.m_pNetPySideViewGui: "CNetPySideViewGui" = None

    self.m_pGiftSideIconGui: "CGiftSideIconGui" = None
    self.m_pGiftSideViewGui: "CGiftSideViewGui" = None

    self.m_pDynamicFieldSideIconGui: "CDynamicFieldSideIconGui" = None
    self.m_pDynamicFieldSideViewGui: "CDynamicFieldSideViewGui" = None

    self.m_pDBScrambleSideIconGui: "CDBScrambleSideIconGui" = None

    self.m_pDwcSideIconGui: "CDwcSideIconGui" = None
    self.m_pDwcSideViewGui: "CDwcSideViewGui" = None

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# Class : CSideIconBase
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
class CSideIconBase(CNtlPLGui):
    # private:  (we are all consenting adults here)
    self.m_bDisplay: "bool" = None
    self.m_uiNumber: "RwUInt32" = None

    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Show(self, bShow) -> None: ...
    def SetNumber(self, uiNumber) -> None: ...  # uiNumber가 작을 수록 사이드 오른쪽에 출력
    def GetNumber(self) -> "RwUInt32": ...

    def IsDisplay(self) -> "bool":
        return m_bDisplay

    def OnSideIconReceive(self, pData) -> None: ...
    @abstractmethod
    def OnSideViewClosed(self) -> None: ...

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# Class : CSideViewBase
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
class CSideViewBase(CNtlPLGui):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Show(self, bShow) -> None: ...

    @abstractmethod
    def OnPressESC(self) -> None: ...
    @abstractmethod
    def OnSideViewOpen(self, pData) -> None: ...
    def OnSideViewReceive(self, pData) -> None: ...
    @abstractmethod
    def OnSideViewClose(self) -> None: ...
    @abstractmethod
    def OnSideViewLocate(self, rectSideIcon) -> None: ...
