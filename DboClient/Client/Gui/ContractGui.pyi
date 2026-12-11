# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ContractGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/ContractGui.h` (80 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
* File : ContractGui.h
* Author : Hong Sungbock
* Copyright : (주)NTL
* Date : 2009. 2. 26
* Abstract : DBO contract gui.
*****************************************************************************
* Desc : Definition of when to see the terms GUI
*
* 1. When you see it automatically
* - The first time you access the account from the local PC
* - Renewal of Terms and Conditions
* - When DBO's expansion pack comes up, it is the first time you access the account on your local PC
*
* 2. When the "Terms" button is pressed on the DBO Title screen
*
* 3. If you see the terms automatically, do not "agree" to end the game
*****************************************************************************/

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# cleint
from SurfaceGui import *  # noqa: F403 (it is fine)

class CContractGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)

    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)

    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def LocateComponent(self, iWidth, iHeight) -> "VOID": ...

    def OnClicked_AgreementButton(self, pComponent) -> "VOID": ...
    def OnClicked_OKButton(self, pComponent) -> "VOID": ...
    def OnClicked_CancelButton(self, pComponent) -> "VOID": ...

    def OnScrollChanged(self, iOffset) -> "VOID": ...
    def OnCaptureWheelMove(self, iFlag, sDelta, pos) -> "VOID": ...
    def OnPaint(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotAgreementButton: "gui.CSlot" = None
    self.m_slotOKButton: "gui.CSlot" = None
    self.m_slotCancelButton: "gui.CSlot" = None
    self.m_slotServerScrollChanged: "gui.CSlot" = None
    self.m_slotServerScrollSliderMoved: "gui.CSlot" = None
    self.m_slotCaptureWheelMove: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None

    self.m_pContractHtml: "gui.CHtmlBox" = None

    self.m_pTitleText: "gui.CStaticBox" = None

    self.m_pPleaseRead: "gui.CStaticBox" = None

    self.m_pAgreementButton: "gui.CButton" = None
    self.m_pOKButton: "gui.CButton" = None
    self.m_pCancelButton: "gui.CButton" = None

    self.m_srfBackground: "CSurfaceGui" = None  #/< 검은 배경

    # private:  (we are all consenting adults here)

    self.m_bContinueLogin: "bool" = None
