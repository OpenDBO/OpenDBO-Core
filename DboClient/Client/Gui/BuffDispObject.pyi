# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/BuffDispObject.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/BuffDispObject.h` (202 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: BuffDispObject
# Desc: Buff Gui Object.
#		 - 중복 생성이 가능하도록 구현.
#
#		 - 1. Show(), Update(), Move()등은 포함하는 객체에서 연결해 주어야 함.
#
# 2007.05.07 Peessi@hitel.net
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __BUFF_DISP_OBJECT_H__  (preprocessor? i barely know her)
__BUFF_DISP_OBJECT_H__ = True

from gui_precomp import *  # noqa: F403 (it is fine)
from guicore_precomp import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)
from DialogDefine import *  # noqa: F403 (it is fine)

CNtlBuffContainer = object  # forward declaration (python: "what is a forward declaration")
CNtlFakeBuffContainer = object  # forward declaration (python: "what is a forward declaration")
CNtlSobBuff = object  # forward declaration (python: "what is a forward declaration")
CNtlSobBuffAttr = object  # forward declaration (python: "what is a forward declaration")
sNtlFakeBuff = object  # forward declaration (python: "what is a forward declaration")
class eBUFF_TYPE(IntEnum):

    class CBuff:
        # public:  (we are all consenting adults here)
        #! Enumeration
        class TYPE(IntEnum):
            TYPE_NONE = auto()
            TYPE_SKILL = auto()
            TYPE_ITEM = auto()

        #! Constructor & Destructor
        def __init__(self, arg1):
            m_eType = TYPE_NONE
        def __del__(self, arg1):
            pass

        def SetBuff(self, pBuff, eType) -> "VOID":
            pass
        def ShowInfoWnd(self, nParentX, nParentY, nDlgType) -> "VOID":
            pass
        def DropBuff(self, arg1) -> "VOID":
            pass

        def SetMove(self, nScreenX, nScreenY) -> "VOID": ...
        def SetRect(self, nX, nY, nSize, KeepTimeSurface, DisableSurface) -> "VOID": ...

        def Update(self, fElapsedTime) -> "VOID":
            pass
        def Render(self, arg1) -> "VOID": ...

        #! Variable
        self.m_Rect: "CRectangle" = None
        self.m_Surface: "CSurfaceGui" = None
        self.m_eType: "TYPE" = None

        self.m_surDisableSlot: "CSurfaceGui" = None

        self.m_KeepTimeEffect: "gui.CRadarEffect" = None

class CSobBuff(CBuff):
    # public:  (we are all consenting adults here)
    def __init__(self, arg1):
        m_pBuff = None
    def __del__(self, arg1):
        m_pBuff = None

    def SetBuff(self, pBuff, eType) -> "VOID": ...
    def ShowInfoWnd(self, nParentX, nParentY, nDlgType) -> "VOID": ...
    def DropBuff(self, arg1) -> "VOID": ...

    def Update(self, fElapsedTime) -> "VOID": ...

    self.m_pBuff: "CNtlSobBuff" = None

class CFakeBuff(CBuff):
    # public:  (we are all consenting adults here)
    def __init__(self, arg1):
        m_pBuff = None
    def __del__(self, arg1):
        pass

    def SetBuff(self, pBuff, eType) -> "VOID": ...
    def ShowInfoWnd(self, nParentX, nParentY, nDlgType) -> "VOID": ...

    def Update(self, fElapsedTime) -> "VOID": ...

    self.m_pBuff: "sNtlFakeBuff" = None

class CBuffDispBar:
    # public:  (we are all consenting adults here)
    #! Constructur & Destructor
    def __init__(self, eBuffType): ...
    def __del__(self, arg1): ...

    #! Operation
    def Create(self, nBuffCount, eDlgType, nIconSize, eBuffOrigin) -> "VOID": ...
    def Destroy(self, arg1) -> "VOID": ...

    def Update(self, fElapsedTime) -> "VOID": ...

    def SetBuff(self, pBuff, eType, nSlot) -> "VOID": ...
    def SetMove(self, nScreenX, nScreenY) -> "VOID": ...
    def SetSize(self, nWidth, nHeight) -> "VOID": ...
    def Show(self, bShow) -> "VOID": ...

    def RefreshInfoWnd(self, arg1) -> "VOID": ...

    def SetBuffRect(self, nIconSize, nBuffPerRowCnt) -> "VOID": ...

    def GetColumn(self) -> "int": ...
    def GetBuffPerRowCnt(self) -> "int":
        return m_nBuffPerRowCnt

    def GetDialog(self) -> "gui.CDialog":
        return m_pDialog

    # protected:  (we are all consenting adults here)
    #! Implementation

    #! CallBack
    def OnMouseDown(self, key) -> "VOID": ...
    def OnMouseMove(self, nKey, nXPos, nYPos) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...
    def OnMove(self, nX, nY) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...

    self.m_slotMouseDown: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None

    #! Variable
    self.m_pDialog: "gui.CDialog" = None
    self.m_eDlgType: "eDialogType" = None

    self.m_ppArrBuff: "CBuff" = None
    self.m_nBuffCnt: "int" = None
    self.m_nBuffPerRowCnt: "int" = None

    self.m_nMouseOnIndex: "RwInt32" = None

    self.m_eBuffType: "eBUFF_TYPE" = None

class CBuffDispGui:
    # public:  (we are all consenting adults here)
    #! Enumuration
    class ICONSIZE(IntEnum):
        SMALL_ICONSIZE = 16
        NORMAL_ICONSIZE = 20
    class ORIGIN(IntEnum):
        SOBBUFF = auto()
        FAKEBUFF = auto()

    #! Contructor & Destructor
    def __init__(self, arg1): ...
    def __del__(self, arg1): ...

    #! Operation
    def Create(self, byShowBuffFlag, eIconSize, nOffsetX, nOffsetY, eDlgType, eOrigin=SOBBUFF) -> "VOID": ...
    def Destroy(self, arg1) -> "VOID": ...

    def Update(self, fElapsedTime) -> "VOID": ...

    def SetBuffAll(self, hSerial) -> "VOID": ...
    def SetBuffAll(self, pFakeBuffContainer) -> "VOID": ...
    def ClearBuff(self, arg1) -> "VOID": ...

    def SetMove(self, rtScreen) -> "VOID": ...  # 속해 있는 GUI의 스크린 좌표를 넘겨주는 것으로 OK.
    def Show(self, bShow) -> "VOID": ...  # 속해 있는 GUI의 Show시 같이 지정을 해 주도록.

    def IsShow(self) -> "RwBool":
        return m_bShow

    def UpdateBarLocation(self) -> None: ...

    # protected:  (we are all consenting adults here)
    #! Implementation
    def BuffRegisterProc(self, pBuffContainer) -> "VOID": ...
    def BuffRegisterProc(self, pFakeBuffContainer) -> "VOID": ...
    def BuffUnregisterProc(self, arg1) -> "VOID": ...
    def RegisterBuffToSlot(self, pBuff, eBuffAttrType, eBuffOriginType, nIndex) -> "VOID": ...
    def FitBuffBarRect(self, nBlessBuffCnt, nCurseBuffCnt, nSubBuffCnt) -> "VOID": ...

    def GetBuffDispBar(self, byBuffBar) -> "CBuffDispBar": ...

    #! Variable

    self.m_pBuffDisplayBless: "CBuffDispBar" = None
    self.m_pBuffDisplayCurse: "CBuffDispBar" = None
    self.m_pBuffDisplaySub: "CBuffDispBar" = None

    self.m_byShowBuffFlag: "BYTE" = None

    self.m_eIconSize: "ICONSIZE" = None
    self.m_nOffsetX: "RwInt32" = None  # The coordinate difference with Gui containing this object.
    self.m_nOffsetY: "RwInt32" = None
    self.m_eDlgType: "eDialogType" = None
    self.m_eOrigin: "ORIGIN" = None
    self.m_hOwnerSerial: "int" = None
    self.m_pBuffContainer: "CNtlBuffContainer" = None

    self.m_fUpdateInfoTime: "RwReal" = None

    self.m_bShow: "RwBool" = None
    self.m_bEnable: "RwBool" = None  # is this required?

# #endif//__BUFF_DISP_OBJECT_H__
