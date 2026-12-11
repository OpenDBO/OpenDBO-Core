# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/OptionFilter.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/OptionFilter.cpp` (702 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
# core
from NtlDebug import *  # noqa: F403 (it is fine)
from CEventHandler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# framework
from NtlApplication import *  # noqa: F403 (it is fine)

# Simulation
from InputActionMap import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlStorageManager import *  # noqa: F403 (it is fine)
from NtlStorageMTContainer import *  # noqa: F403 (it is fine)

# dbo
from DialogManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)

# Option
from OptionWindowGui import *  # noqa: F403 (it is fine)
from OptionBase import *  # noqa: F403 (it is fine)
from OptionFilter import *  # noqa: F403 (it is fine)


#///////////////////////////////////////////////////////////////////////////
# class : COptionFilterCategoryNode

def __init__(self, pMgr, strTitle, nID):
    super().__init__()  # was a C++ initializer list: CGuiLineTreeNode(pMgr, nID)
    def m_pBtnExpand(arg0) -> ",":
        def m_pBtnReduce(arg0) -> ",":
            # + Button
            rect: "CRectangle" = None
            rect.SetRectWH(0, 0, 140, 20)
            m_pBtnExpand = NTL_NEW gui.CButton(rect, str(), pMgr.GetParentGui(), GetNtlGuiManager().GetSurfaceManager())
            m_pBtnExpand.AddSurfaceUp(GetNtlGuiManager().GetSurfaceManager().GetSurface("QuestList.srf", "srfExpandBtnUp"))
            m_pBtnExpand.AddSurfaceFocus(GetNtlGuiManager().GetSurfaceManager().GetSurface("QuestList.srf", "srfExpandBtnFoc"))
            m_pBtnExpand.AddSurfaceDown(GetNtlGuiManager().GetSurfaceManager().GetSurface("QuestList.srf", "srfExpandBtnDown"))
            m_pBtnExpand.SetTextStyle(COMP_TEXT_LEFT)
            m_pBtnExpand.SetTextCoord(25, -2)
            m_pBtnExpand.SetText(strTitle.c_str())

            # - Button
            m_pBtnReduce = NTL_NEW gui.CButton(rect, str(), pMgr.GetParentGui(), GetNtlGuiManager().GetSurfaceManager())
            m_pBtnReduce.AddSurfaceUp(GetNtlGuiManager().GetSurfaceManager().GetSurface("QuestList.srf", "srfReduceBtnUp"))
            m_pBtnReduce.AddSurfaceFocus(GetNtlGuiManager().GetSurfaceManager().GetSurface("QuestList.srf", "srfReduceBtnFoc"))
            m_pBtnReduce.AddSurfaceDown(GetNtlGuiManager().GetSurfaceManager().GetSurface("QuestList.srf", "srfReduceBtnDown"))
            m_pBtnReduce.SetTextStyle(COMP_TEXT_LEFT)
            m_pBtnReduce.SetTextCoord(25, -2)
            m_pBtnReduce.SetText(strTitle.c_str())

            # Button signals
            m_slotClickedBtnExpand = m_pBtnExpand.SigClicked().Connect(self, COptionFilterCategoryNode.OnClickBtnExpand)
            m_slotClickedBtnReduce = m_pBtnReduce.SigClicked().Connect(self, COptionFilterCategoryNode.OnClickBtnReduce)

def __del__(self):
    NTL_DELETE(m_pBtnReduce)
    NTL_DELETE(m_pBtnExpand)

def ShowProc(self) -> None:
    CGuiLineTreeNode.ShowProc()

    if IsExpand():
        m_pBtnReduce.Show(True)
        m_pBtnExpand.Show(False)
    else:
        m_pBtnExpand.Show(True)
        m_pBtnReduce.Show(False)

    m_pBtnExpand.SetPosition(m_nPosX, m_nPosY)
    m_pBtnReduce.SetPosition(m_nPosX, m_nPosY)

def HideProc(self) -> None:
    CGuiLineTreeNode.HideProc()

    m_pBtnExpand.Show(False)
    m_pBtnReduce.Show(False)

def OnClickBtnExpand(self, pComponent) -> None:
    Expand(True)

def OnClickBtnReduce(self, pComponent) -> None:
    Expand(False)



#///////////////////////////////////////////////////////////////////////////
# class : CCheckFilterNode

# CheckBoxFilter dimensions
dOPTIONCHATTING_CHECKNODE_CHECKBOX_X = 5
dOPTIONCHATTING_CHECKNODE_CHECKBOX_Y = 5
dOPTIONCHATTING_CHECKNODE_CHECKBOX_WIDTH = 16
dOPTIONCHATTING_CHECKNODE_CHECKBOX_HEIGHT = 16

# CheckBoxFilter table dimensions
dOPTIONCHATTING_CHECKNODE_TITLE_X = 30
dOPTIONCHATTING_CHECKNODE_TITLE_Y = 0
dOPTIONCHATTING_CHECKNODE_TITLE_WIDTH = 200
dOPTIONCHATTING_CHECKNODE_TITLE_HEGIHT = 20
dOPTIONCHATTING_CHECKNODE_TITLE_COLOR = RGB(255, 255, 255)

def __init__(self, pMgr, nID, strTitle, strToolTip):
    super().__init__()  # was a C++ initializer list: CGuiLineTreeNode(pMgr, nID)
    def m_pBtnCheck(arg0) -> ",":
        def m_pStbTitle(arg0) -> ",":
            # Check Box
            rect: "CRectangle" = None
            rect.SetRectWH(dOPTIONCHATTING_CHECKNODE_CHECKBOX_X, dOPTIONCHATTING_CHECKNODE_CHECKBOX_Y, dOPTIONCHATTING_CHECKNODE_CHECKBOX_WIDTH, dOPTIONCHATTING_CHECKNODE_CHECKBOX_HEIGHT)
            m_pBtnCheck = NTL_NEW gui.CButton(rect, str(), pMgr.GetParentGui(), GetNtlGuiManager().GetSurfaceManager())
            m_pBtnCheck.AddSurfaceUp(GetNtlGuiManager().GetSurfaceManager().GetSurface("OptionWnd.srf", "srfSmallCheckBoxOff"))
            m_pBtnCheck.AddSurfaceFocus(GetNtlGuiManager().GetSurfaceManager().GetSurface("OptionWnd.srf", "srfSmallCheckBoxFocus"))
            m_pBtnCheck.AddSurfaceDown(GetNtlGuiManager().GetSurfaceManager().GetSurface("OptionWnd.srf", "srfSmallCheckBoxOn"))
            m_pBtnCheck.AddSurfaceDisabled(GetNtlGuiManager().GetSurfaceManager().GetSurface("OptionWnd.srF", "srfSmallCheckBoxOn"))
            m_pBtnCheck.SetToggleMode(True)

            # Signals.
            m_slotToggledBtnCheck = m_pBtnCheck.SigToggled().Connect(self, CCheckFilterNode.OnToggledCheckFilter)


            # Title
            rect.SetRectWH(dOPTIONCHATTING_CHECKNODE_TITLE_X, dOPTIONCHATTING_CHECKNODE_TITLE_Y, dOPTIONCHATTING_CHECKNODE_TITLE_WIDTH, dOPTIONCHATTING_CHECKNODE_TITLE_HEGIHT)
            m_pStbTitle = NTL_NEW gui.CStaticBox(rect, pMgr.GetParentGui(), GetNtlGuiManager().GetSurfaceManager())
            m_pStbTitle.CreateFontStd(DETAIL_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
            m_pStbTitle.SetTextStyle(COMP_TEXT_LEFT)
            m_pStbTitle.SetText(strTitle.c_str())
            m_pStbTitle.SetToolTip(strToolTip.c_str())

def __del__(self):
    NTL_DELETE(m_pStbTitle)
    NTL_DELETE(m_pBtnCheck)

def ShowProc(self) -> None:
    CGuiLineTreeNode.ShowProc()

    m_pBtnCheck.Show(True)
    m_pStbTitle.Show(True)

    m_pBtnCheck.SetPosition(m_nPosX + dOPTIONCHATTING_CHECKNODE_CHECKBOX_X, m_nPosY + dOPTIONCHATTING_CHECKNODE_CHECKBOX_Y)
    m_pStbTitle.SetPosition(m_nPosX + dOPTIONCHATTING_CHECKNODE_TITLE_X, m_nPosY + dOPTIONCHATTING_CHECKNODE_TITLE_Y)

def HideProc(self) -> None:
    CGuiLineTreeNode.HideProc()

    m_pBtnCheck.Show(False)
    m_pStbTitle.Show(False)

def OnToggledCheckFilter(self, pComponent, bDown) -> None:
    pass  # TODO(snake): port the rest of this


#///////////////////////////////////////////////////////////////////////////
# class : COptionFilterList

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, rect, pParent, nLineHeight, nLineMargin, nChildXMargin, nScrollBarWidth, pOptionFilter) -> "RwBool":
    if not CGuiLineTree.Create(rect, pParent, nLineHeight, nLineMargin, nChildXMargin, nScrollBarWidth):
        return False

    m_pScroll.AddSurfaceLayout(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfScrollLayout"))
    m_pScroll.AddSurfaceSlider(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfScrollMedium"))
    m_pScroll.GetDecreaseButton().AddSurfaceUp(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfScrollPrevBtnUp"))
    m_pScroll.GetDecreaseButton().AddSurfaceDown(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfScrollPrevBtnDown"))
    m_pScroll.GetDecreaseButton().AddSurfaceFocus(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfScrollPrevBtnFoc"))
    m_pScroll.GetIncreaseButton().AddSurfaceUp(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfScrollNextBtnUp"))
    m_pScroll.GetIncreaseButton().AddSurfaceDown(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfScrollNextBtnDown"))
    m_pScroll.GetIncreaseButton().AddSurfaceFocus(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfScrollNextBtnUp"))
    m_pScroll.SetButtonSize(dOPTIONFILTER_LIST_SCROLL_WIDTH, dOPTIONFILTER_LIST_SCROLL_HEIGHT)
    m_pScroll.SetSliderSize(dOPTIONFILTER_LIST_SLIDER_WIDTH, dOPTIONFILTER_LIST_SLIDER_HEIGHT)

    m_slotCaptureWheelMove = GetNtlGuiManager().GetGuiManager().SigCaptureWheelMove().Connect(self, COptionFilterList.OnCaptureWheelMove)
    m_pOptionFilter = pOptionFilter

    return True

def CreateTree(self) -> None:
    OCLGDS = lambda stringid: GetDisplayStringManager().GetString(stringid)

    # --------------Rarity category----------------------
    pNode = NTL_NEW COptionFilterCategoryNode(self, OCLGDS("DST_OPTION_FILTER_RARITY"), dOPTIONFILTER_CATEGORY_RARITY)
    CGuiLineTree.AddNode(pNode, GUILINETREE_ROOTNODE_ID)
    pNode.Expand(True)

    # 1. Normal
    pNode = NTL_NEW CCheckFilterNode( self, eFILTER_RARITY_NORMAL, OCLGDS("DST_OPTION_FILTER_RARITY_NORMAL"), OCLGDS("DST_OPTION_TOOLTIP_FILTER_NORMAL") )
    CGuiLineTree.AddNode(pNode, dOPTIONFILTER_CATEGORY_RARITY)

    # 2. Superior
    pNode = NTL_NEW CCheckFilterNode( self, eFILTER_RARITY_SUPERIOR, OCLGDS("DST_OPTION_FILTER_RARITY_SUPERIOR"), OCLGDS("DST_OPTION_TOOLTIP_FILTER_SUPERIOR") )
    CGuiLineTree.AddNode(pNode, dOPTIONFILTER_CATEGORY_RARITY)

    # 3. Excellent
    pNode = NTL_NEW CCheckFilterNode( self, eFILTER_RARITY_EXCELLENT, OCLGDS("DST_OPTION_FILTER_RARITY_EXCELLENT"), OCLGDS("DST_OPTION_TOOLTIP_FILTER_EXCELLENT") )
    CGuiLineTree.AddNode(pNode, dOPTIONFILTER_CATEGORY_RARITY)

    # 4. Rare
    pNode = NTL_NEW CCheckFilterNode( self, eFILTER_RARITY_RARE, OCLGDS("DST_OPTION_FILTER_RARITY_RARE"), OCLGDS("DST_OPTION_TOOLTIP_FILTER_RARE") )
    CGuiLineTree.AddNode(pNode, dOPTIONFILTER_CATEGORY_RARITY)

    # 5. Legendary
    pNode = NTL_NEW CCheckFilterNode( self, eFILTER_RARITY_LEGENDARY, OCLGDS("DST_OPTION_FILTER_RARITY_LEGENDARY"), OCLGDS("DST_OPTION_TOOLTIP_FILTER_LEGENDARY") )
    CGuiLineTree.AddNode(pNode, dOPTIONFILTER_CATEGORY_RARITY)

    # ------------Stones category-------------------
    pNode = NTL_NEW COptionFilterCategoryNode(self, GetDisplayStringManager().GetString("DST_OPTION_FILTER_STONES"), dOPTIONFILTER_CATEGORY_STONES)
    CGuiLineTree.AddNode(pNode, GUILINETREE_ROOTNODE_ID)
    pNode.Expand(False)

    # 1. Blue Stones
    pNode = NTL_NEW CCheckFilterNode( self, eFILTER_STONE_BLUE, OCLGDS("DST_OPTION_FILTER_STONE_BLUE"), OCLGDS("DST_OPTION_TOOLTIP_FILTER_STONE_BLUE") )
    CGuiLineTree.AddNode(pNode, dOPTIONFILTER_CATEGORY_STONES)

    # 2. Red Stones
    pNode = NTL_NEW CCheckFilterNode( self, eFILTER_STONE_RED, OCLGDS("DST_OPTION_FILTER_STONE_RED"), OCLGDS("DST_OPTION_TOOLTIP_FILTER_STONE_RED") )
    CGuiLineTree.AddNode(pNode, dOPTIONFILTER_CATEGORY_STONES)

    # 3. Green Stones
    pNode = NTL_NEW CCheckFilterNode( self, eFILTER_STONE_GREEN, OCLGDS("DST_OPTION_FILTER_STONE_GREEN"), OCLGDS("DST_OPTION_TOOLTIP_FILTER_STONE_GREEN") )
    CGuiLineTree.AddNode(pNode, dOPTIONFILTER_CATEGORY_STONES)

    # 4. Purple Stones
    pNode = NTL_NEW CCheckFilterNode( self, eFILTER_STONE_PURPLE, OCLGDS("DST_OPTION_FILTER_STONE_PURPLE"), OCLGDS("DST_OPTION_TOOLTIP_FILTER_STONE_PURPLE") )
    CGuiLineTree.AddNode(pNode, dOPTIONFILTER_CATEGORY_STONES)

    # 5. White Stones
    pNode = NTL_NEW CCheckFilterNode( self, eFILTER_STONE_WHITE, OCLGDS("DST_OPTION_FILTER_STONE_WHITE"), OCLGDS("DST_OPTION_TOOLTIP_FILTER_STONE_WHITE") )
    CGuiLineTree.AddNode(pNode, dOPTIONFILTER_CATEGORY_STONES)

    # 6. Armor Downgrade Stones
    pNode = NTL_NEW CCheckFilterNode( self, eFILTER_STONE_ADOWN, OCLGDS("DST_OPTION_FILTER_STONE_ADOWN"), OCLGDS("DST_OPTION_TOOLTIP_FILTER_STONE_ADOWN") )
    CGuiLineTree.AddNode(pNode, dOPTIONFILTER_CATEGORY_STONES)

    # 7. Weapon Downgrade Stones
    pNode = NTL_NEW CCheckFilterNode( self, eFILTER_STONE_WDOWN, OCLGDS("DST_OPTION_FILTER_STONE_WDOWN"), OCLGDS("DST_OPTION_TOOLTIP_FILTER_STONE_WDOWN") )
    CGuiLineTree.AddNode(pNode, dOPTIONFILTER_CATEGORY_STONES)

    # ------------Misc category-------------------
    pNode = NTL_NEW COptionFilterCategoryNode(self, GetDisplayStringManager().GetString("DST_OPTION_FILTER_MISC"), dOPTIONFILTER_CATEGORY_MISC)
    CGuiLineTree.AddNode(pNode, GUILINETREE_ROOTNODE_ID)
    pNode.Expand(False)

    # 1. Mystery Item
    pNode = NTL_NEW CCheckFilterNode( self, eFILTER_MYSTERYITEM, OCLGDS("DST_OPTION_FILTER_MYSTERYITEM"), OCLGDS("DST_OPTION_TOOLTIP_FILTER_MYSTERYITEM") )
    CGuiLineTree.AddNode(pNode, dOPTIONFILTER_CATEGORY_MISC)

    # 2. Consumables
    pNode = NTL_NEW CCheckFilterNode( self, eFILTER_CONSUMABLE, OCLGDS("DST_OPTION_FILTER_CONSUMABLE"), OCLGDS("DST_OPTION_TOOLTIP_FILTER_CONSUMABLE") )
    CGuiLineTree.AddNode(pNode, dOPTIONFILTER_CATEGORY_MISC)



def OnCaptureWheelMove(self, nFlag, sDelta, pos) -> None:
    if not GetParentGui().IsVisible():
        return

    if GetParentGui().PosInRect(pos.x, pos.y) != gui.CComponent.INRECT:
        return

    nValue = gui.CScrollBar(CGuiLineTree.GetScrollBar()).GetValue()
    nMaxValue = gui.CScrollBar(CGuiLineTree.GetScrollBar()).GetMaxValue()
    nDelta = nValue - sDelta / GUI_MOUSE_WHEEL_DELTA

    if nDelta < 0:
        nDelta = 0
    elif nDelta > nMaxValue:
        nDelta = nMaxValue

    gui.CScrollBar(CGuiLineTree.GetScrollBar()).SetValue(nDelta)

#///////////////////////////////////////////////////////////////////////////
# class : COptionFilter

def __init__(self):
    m_pOptionFilterList = None
    m_pDlgFilterList = None

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, pOptionWindow) -> "RwBool":
    NTL_FUNCTION("COptionFilter::Create")

    COptionBase.Create(pOptionWindow)

    # Creation of m_pDlgFilterList for the dialog of the drop filter
    m_pDlgFilterList = (gui.CDialog*)GetComponent("dlgFilterList")

    rect: "CRectangle" = None
    rect.SetRectWH(dOPTIONFILTER_LIST_X, dOPTIONFILTER_LIST_Y, dOPTIONFILTER_LIST_WIDTH, dOPTIONFILTER_LIST_HEIGHT)

    m_pOptionFilterList = NTL_NEW COptionFilterList
    if not m_pOptionFilterList.Create(rect, m_pDlgFilterList, dOPTIONFILTER_LINE_HEIGHT, dOPTIONFILTER_LINE_MARGIN, dOPTIONFILTER_CHILD_MARGIN_WIDTH, dOPTIONFILTER_LIST_SLIDER_WIDTH, self):
        return False

    m_pOptionFilterList.CreateTree()

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("COptionFilter::Destroy")

    if m_pOptionFilterList:
        m_pOptionFilterList.Destroy()
        NTL_DELETE(m_pOptionFilterList)

    NTL_RETURNVOID()

def Show(self) -> None:
    COptionBase.Show()

    m_pScrollBar.Show(False)

    m_pDlgFilterList.Show(True)

def Hide(self) -> None:
    COptionBase.Hide()

    m_pScrollBar.Show(True)

    m_pDlgFilterList.Show(False)

def OnInit(self) -> None:
    LoadSerializer()

def OnReset(self) -> None:
    DefaultOption()

def OnOk(self) -> None:
    SaveSerializer()
    GetNtlStorageManager().ApplyStorageType(eNTL_STORAGE_EXTRAFILTER, eNTL_STORAGE_APPLY_ALL)
    #DBO_WARNING_MESSAGE("DBO Warning message here: EXTRA TAB -> The apply button was pressed")

def OnCancel(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnHandleEvents(self, pMsg) -> None:
    pass  # TODO(snake): port the rest of this

def LoadSerializer(self) -> "VOID":
    value: "bool" = None

    # Category Rarity
    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_RARITY_NORMAL))
    value = GetNtlStorageManager().GetBoolData(dSTORAGE_FILTER_RARITY_NORMAL)
    #DBO_WARNING_MESSAGE(("Loading dSTORAGE_FILTER_RARITY_NORMAL: " + std::to_string(value)).c_str());
    pNode.SetDown(value)

    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_RARITY_SUPERIOR))
    value = GetNtlStorageManager().GetBoolData(dSTORAGE_FILTER_RARITY_SUPERIOR)
    #DBO_WARNING_MESSAGE(("Loading dSTORAGE_FILTER_RARITY_SUPERIOR: " + std::to_string(value)).c_str());
    pNode.SetDown(value)

    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_RARITY_EXCELLENT))
    value = GetNtlStorageManager().GetBoolData(dSTORAGE_FILTER_RARITY_EXCELLENT)
    #DBO_WARNING_MESSAGE(("Loading dSTORAGE_FILTER_RARITY_EXCELLENT: " + std::to_string(value)).c_str());
    pNode.SetDown(value)

    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_RARITY_RARE))
    value = GetNtlStorageManager().GetBoolData(dSTORAGE_FILTER_RARITY_RARE)
    #DBO_WARNING_MESSAGE(("Loading dSTORAGE_FILTER_RARITY_RARE: " + std::to_string(value)).c_str());
    pNode.SetDown(value)

    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_RARITY_LEGENDARY))
    value = GetNtlStorageManager().GetBoolData(dSTORAGE_FILTER_RARITY_LEGENDARY)
    #DBO_WARNING_MESSAGE(("Loading dSTORAGE_FILTER_RARITY_LEGENDARY: " + std::to_string(value)).c_str());
    pNode.SetDown(value)


    # Category Stones
    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_STONE_BLUE))
    value = GetNtlStorageManager().GetBoolData(dSTORAGE_FILTER_STONE_BLUE)
    #DBO_WARNING_MESSAGE(("Loading dSTORAGE_FILTER_STONE_BLUE: " + std::to_string(value)).c_str());
    pNode.SetDown(value)

    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_STONE_RED))
    value = GetNtlStorageManager().GetBoolData(dSTORAGE_FILTER_STONE_RED)
    #DBO_WARNING_MESSAGE(("Loading dSTORAGE_FILTER_STONE_BLUE: " + std::to_string(value)).c_str());
    pNode.SetDown(value)

    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_STONE_GREEN))
    value = GetNtlStorageManager().GetBoolData(dSTORAGE_FILTER_STONE_GREEN)
    #DBO_WARNING_MESSAGE(("Loading dSTORAGE_FILTER_STONE_GREEN: " + std::to_string(value)).c_str());
    pNode.SetDown(value)

    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_STONE_PURPLE))
    value = GetNtlStorageManager().GetBoolData(dSTORAGE_FILTER_STONE_PURPLE)
    #DBO_WARNING_MESSAGE(("Loading dSTORAGE_FILTER_STONE_PURPLE: " + std::to_string(value)).c_str());
    pNode.SetDown(value)

    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_STONE_WHITE))
    value = GetNtlStorageManager().GetBoolData(dSTORAGE_FILTER_STONE_WHITE)
    #DBO_WARNING_MESSAGE(("Loading dSTORAGE_FILTER_STONE_WHITE: " + std::to_string(value)).c_str());
    pNode.SetDown(value)

    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_STONE_ADOWN))
    value = GetNtlStorageManager().GetBoolData(dSTORAGE_FILTER_STONE_ADOWN)
    #DBO_WARNING_MESSAGE(("Loading dSTORAGE_FILTER_STONE_ADOWN: " + std::to_string(value)).c_str());
    pNode.SetDown(value)

    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_STONE_WDOWN))
    value = GetNtlStorageManager().GetBoolData(dSTORAGE_FILTER_STONE_WDOWN)
    #DBO_WARNING_MESSAGE(("Loading dSTORAGE_FILTER_STONE_WDOWN: " + std::to_string(value)).c_str());
    pNode.SetDown(value)


    # Category Misc (mystery items, LP and EP recovery items)
    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_MYSTERYITEM))
    value = GetNtlStorageManager().GetBoolData(dSTORAGE_FILTER_MYSTERYITEM)
    #DBO_WARNING_MESSAGE(("Loading dSTORAGE_FILTER_STONE_WDOWN: " + std::to_string(value)).c_str());
    pNode.SetDown(value)

    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_CONSUMABLE))
    value = GetNtlStorageManager().GetBoolData(dSTORAGE_FILTER_CONSUMABLE)
    #DBO_WARNING_MESSAGE(("Loading dSTORAGE_FILTER_CONSUMABLE: " + std::to_string(value)).c_str());
    pNode.SetDown(value)


def SaveSerializer(self) -> "VOID":
    # Category Rarity
    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_RARITY_NORMAL))
    value = pNode.GetDown()
    #DBO_WARNING_MESSAGE(("Saving dSTORAGE_FILTER_RARITY_NORMAL: " + std::to_string(value)).c_str());
    GetNtlStorageManager().SetData(dSTORAGE_FILTER_RARITY_NORMAL, value)

    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_RARITY_SUPERIOR))
    value = pNode.GetDown()
    #DBO_WARNING_MESSAGE(("Saving dSTORAGE_FILTER_RARITY_SUPERIOR: " + std::to_string(value)).c_str());
    GetNtlStorageManager().SetData(dSTORAGE_FILTER_RARITY_SUPERIOR, value)

    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_RARITY_EXCELLENT))
    value = pNode.GetDown()
    #DBO_WARNING_MESSAGE(("Saving dSTORAGE_FILTER_RARITY_EXCELLENT: " + std::to_string(value)).c_str());
    GetNtlStorageManager().SetData(dSTORAGE_FILTER_RARITY_EXCELLENT, value)

    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_RARITY_RARE))
    value = pNode.GetDown()
    #DBO_WARNING_MESSAGE(("Saving dSTORAGE_FILTER_RARITY_RARE: " + std::to_string(value)).c_str());
    GetNtlStorageManager().SetData(dSTORAGE_FILTER_RARITY_RARE, value)

    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_RARITY_LEGENDARY))
    value = pNode.GetDown()
    #DBO_WARNING_MESSAGE(("Saving dSTORAGE_FILTER_RARITY_LEGENDARY: " + std::to_string(value)).c_str());
    GetNtlStorageManager().SetData(dSTORAGE_FILTER_RARITY_LEGENDARY, value)


    # Category Stones
    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_STONE_BLUE))
    value = pNode.GetDown()
    #DBO_WARNING_MESSAGE(("Saving dSTORAGE_FILTER_STONE_BLUE: " + std::to_string(value)).c_str());
    GetNtlStorageManager().SetData(dSTORAGE_FILTER_STONE_BLUE, value)

    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_STONE_RED))
    value = pNode.GetDown()
    #DBO_WARNING_MESSAGE(("Saving dSTORAGE_FILTER_STONE_RED: " + std::to_string(value)).c_str());
    GetNtlStorageManager().SetData(dSTORAGE_FILTER_STONE_RED, value)

    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_STONE_GREEN))
    value = pNode.GetDown()
    #DBO_WARNING_MESSAGE(("Saving dSTORAGE_FILTER_STONE_GREEN: " + std::to_string(value)).c_str());
    GetNtlStorageManager().SetData(dSTORAGE_FILTER_STONE_GREEN, value)

    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_STONE_PURPLE))
    value = pNode.GetDown()
    #DBO_WARNING_MESSAGE(("Saving dSTORAGE_FILTER_STONE_PURPLE: " + std::to_string(value)).c_str());
    GetNtlStorageManager().SetData(dSTORAGE_FILTER_STONE_PURPLE, value)

    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_STONE_WHITE))
    value = pNode.GetDown()
    #DBO_WARNING_MESSAGE(("Saving dSTORAGE_FILTER_STONE_WHITE: " + std::to_string(value)).c_str());
    GetNtlStorageManager().SetData(dSTORAGE_FILTER_STONE_WHITE, value)

    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_STONE_ADOWN))
    value = pNode.GetDown()
    #DBO_WARNING_MESSAGE(("Saving dSTORAGE_FILTER_STONE_ADOWN: " + std::to_string(value)).c_str());
    GetNtlStorageManager().SetData(dSTORAGE_FILTER_STONE_ADOWN, value)

    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_STONE_WDOWN))
    value = pNode.GetDown()
    #DBO_WARNING_MESSAGE(("Saving dSTORAGE_FILTER_STONE_WDOWN: " + std::to_string(value)).c_str());
    GetNtlStorageManager().SetData(dSTORAGE_FILTER_STONE_WDOWN, value)


    # Category Misc (mystery items, LP and EP recovery items)
    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_MYSTERYITEM))
    value = pNode.GetDown()
    #DBO_WARNING_MESSAGE(("Saving dSTORAGE_FILTER_MYSTERYITEM: " + std::to_string(value)).c_str());
    GetNtlStorageManager().SetData(dSTORAGE_FILTER_MYSTERYITEM, value)

    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_CONSUMABLE))
    value = pNode.GetDown()
    #DBO_WARNING_MESSAGE(("Saving dSTORAGE_FILTER_CONSUMABLE: " + std::to_string(value)).c_str());
    GetNtlStorageManager().SetData(dSTORAGE_FILTER_CONSUMABLE, value)



def DefaultOption(self) -> "VOID":
    # Category Rarity
    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_RARITY_NORMAL))
    pNode.SetDown(GetNtlStorageMTContainer().GetDefaultBool(dSTORAGE_FILTER_RARITY_NORMAL))

    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_RARITY_SUPERIOR))
    pNode.SetDown(GetNtlStorageMTContainer().GetDefaultBool(dSTORAGE_FILTER_RARITY_SUPERIOR))

    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_RARITY_EXCELLENT))
    pNode.SetDown(GetNtlStorageMTContainer().GetDefaultBool(dSTORAGE_FILTER_RARITY_EXCELLENT))

    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_RARITY_RARE))
    pNode.SetDown(GetNtlStorageMTContainer().GetDefaultBool(dSTORAGE_FILTER_RARITY_RARE))

    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_RARITY_LEGENDARY))
    pNode.SetDown(GetNtlStorageMTContainer().GetDefaultBool(dSTORAGE_FILTER_RARITY_LEGENDARY))


    # Category Stones
    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_STONE_BLUE))
    pNode.SetDown(GetNtlStorageMTContainer().GetDefaultBool(dSTORAGE_FILTER_STONE_BLUE))

    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_STONE_RED))
    pNode.SetDown(GetNtlStorageMTContainer().GetDefaultBool(dSTORAGE_FILTER_STONE_RED))

    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_STONE_GREEN))
    pNode.SetDown(GetNtlStorageMTContainer().GetDefaultBool(dSTORAGE_FILTER_STONE_GREEN))

    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_STONE_PURPLE))
    pNode.SetDown(GetNtlStorageMTContainer().GetDefaultBool(dSTORAGE_FILTER_STONE_PURPLE))

    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_STONE_WHITE))
    pNode.SetDown(GetNtlStorageMTContainer().GetDefaultBool(dSTORAGE_FILTER_STONE_WHITE))

    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_STONE_ADOWN))
    pNode.SetDown(GetNtlStorageMTContainer().GetDefaultBool(dSTORAGE_FILTER_STONE_ADOWN))

    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_STONE_WDOWN))
    pNode.SetDown(GetNtlStorageMTContainer().GetDefaultBool(dSTORAGE_FILTER_STONE_WDOWN))

    # Category Misc (mystery items, LP and EP recovery items)
    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_MYSTERYITEM))
    pNode.SetDown(GetNtlStorageMTContainer().GetDefaultBool(dSTORAGE_FILTER_MYSTERYITEM))

    pNode = CCheckFilterNode(m_pOptionFilterList.FindNode(eFILTER_CONSUMABLE))
    pNode.SetDown(GetNtlStorageMTContainer().GetDefaultBool(dSTORAGE_FILTER_CONSUMABLE))
