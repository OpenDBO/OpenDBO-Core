# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DwcPrologGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/DwcPrologGui.cpp` (152 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from DwcPrologGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from DwcTable import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# dbo
from DboLogic import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)

# the prologue is shown at once, the pages are turned by the buttons
dDWC_PROLOG_TEXT_INTERVAL = 0.01
dDWC_PROLOG_LINE_SPACE = 5


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this

def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION("CDwcPrologGui::Create")

    if not CNtlPLGui.Create("gui\\DWC.rsr", "gui\\DWC.srf", "gui\\DWC_Prolog.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority(dDIALOGPRIORITY_DEFAULT)

    m_pstbTitle = (gui.CStaticBox*)GetComponent("stbTitle")
    m_pstbPrologTitle = (gui.CStaticBox*)GetComponent("stbPrologTitle")
    m_pstbPageInfo = (gui.CStaticBox*)GetComponent("stbPageInfo")
    m_phbxMessage = (gui.CHtmlBox*)GetComponent("hbxMessage")
    m_pbtnClose = (gui.CButton*)GetComponent("btnClose")
    m_pbtnPrev = (gui.CButton*)GetComponent("btnPrev")
    m_pbtnNext = (gui.CButton*)GetComponent("btnNext")

    m_pstbTitle.SetText(GetDisplayStringManager().GetString("DST_DWC_MAIN_TITLE"))
    m_pstbPrologTitle.SetText(GetDisplayStringManager().GetString("DST_DWC_PROLOG_TITLE"))

    # tw: the html is split in pages
    m_phbxMessage.SetIntervalTextEnable(dDWC_PROLOG_TEXT_INTERVAL)
    m_phbxMessage.SetLineSpace(dDWC_PROLOG_LINE_SPACE)

    m_slotClickClose = m_pbtnClose.SigClicked().Connect(self, CDwcPrologGui.OnClickClose)
    m_slotClickPrev = m_pbtnPrev.SigClicked().Connect(self, CDwcPrologGui.OnClickPrev)
    m_slotClickNext = m_pbtnNext.SigClicked().Connect(self, CDwcPrologGui.OnClickNext)

    Show(False)

    NTL_RETURN(True)

def Destroy(self, arg1) -> "VOID":
    NTL_FUNCTION("CDwcPrologGui::Destroy")

    GetNtlGuiManager().RemoveUpdateFuncWithoutRefCheck(self)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    if IsShow():
        m_phbxMessage.Update(fElapsed)

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        # tw: the prologue of the dwc the avatar is in
        pDwcTbldat = Logic_GetAvatarDwc()
        if pDwcTbldat == None:
            return -1

        wstrHtml = Logic_GetDwcText(pDwcTbldat.prologueTblidx)

        m_phbxMessage.Clear()
        if not wstrHtml.empty():
            m_phbxMessage.SetHtmlFromMemory(wstrHtml.c_str(), wstrHtml.size())

        m_phbxMessage.SetImmediate(True)
        SetPageInfo()

        GetNtlGuiManager().AddUpdateFunc(self)
    else:
        GetNtlGuiManager().RemoveUpdateFunc(self)

    Show(bOpen)
    return True

def HandleEvents(self, msg) -> "VOID":
    pass  # TODO(snake): port the rest of this

def SetPageInfo(self, arg1) -> "VOID":
    iPage = m_phbxMessage.GetCurrentPage()
    iPageCount = m_phbxMessage.GetIntervalPageNums()
    if iPageCount < 1:
        iPageCount = 1

    m_pstbPageInfo.Format(L"%d / %d", iPage + 1, iPageCount)

    m_pbtnPrev.ClickEnable(iPage > 0)
    m_pbtnNext.ClickEnable(iPage + 1 < iPageCount)

def OnClickClose(self, pComponent) -> "VOID":
    GetDialogManager().CloseDialog(DIALOG_DWC_PROLOG)

def OnClickPrev(self, pComponent) -> "VOID":
    m_phbxMessage.SetImmediate(True)

    if m_phbxMessage.SetPrevPage():
        SetPageInfo()

def OnClickNext(self, pComponent) -> "VOID":
    m_phbxMessage.SetImmediate(True)

    if m_phbxMessage.SetNextPage():
        SetPageInfo()
