# -*- coding: utf-8 -*-
"""
DboClient/Client/HoiPoiMixRecipeGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/HoiPoiMixRecipeGui.h` (165 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from ceventhandler import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)
from NtlSharedType import *  # noqa: F403 (it is fine)
from SlotGui import *  # noqa: F403 (it is fine)

sITEM_RECIPE_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
CRecipeDlgItem = object  # forward declaration (python: "what is a forward declaration")

class CHoiPoiMixRecipeGui(CNtlPLGui, RWS.CEventHandler):

    # public:  (we are all consenting adults here)

    def __init__(self, pName): ...
    def __del__(self): ...

    class eTAB(IntEnum):
        INVALID_TAB = -1
        RECIPE_TAB = auto()

        NUM_TAB = auto()

    class eFILTER(IntEnum):
        FILTER_NONE = -1
        FILTER_NORMAL = 0
        FILTER_WEAPON = auto()
        FILTER_ARMOR = auto()
        FILTER_ACCESSORY = auto()
        NUM_FILTER = auto()

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def HandleEvents(self, msg) -> None: ...
    def SwitchDialog(self, bOpen) -> "int": ...

    def SelectRecipe(self, pSelectItem) -> None: ...

    # protected:  (we are all consenting adults here)

    def SelectTab(self, eTabIndex) -> None: ...

    def OnMove(self, iOldX, iOldY) -> None: ...

    def OnClickedClose(self, pComponent) -> None: ...
    def OnSelectTab(self, nSelectIdx, nPreviousIndex) -> None: ...

    def OnAbsoluteMouseWheel(self, nFlag, sDelta, pos) -> "VOID": ...
    def OnScrollChanged(self, nNewOffset) -> "VOID": ...

    def SelectFirstItem(self) -> "VOID": ...

    def CreateAvatarRecipeList(self) -> "RwBool": ...
    def DestroyAvatarRecipeList(self) -> "VOID": ...

    def OnToggledFilter(self, pComponent, bToggled) -> "VOID": ...
    def CreateRecipeFilterList(self) -> "VOID": ...
    def RecipeDispoisition(self) -> "VOID": ...

    def SelectRecipeItem(self, pSelectItem) -> "VOID": ...
    def DeSelectRecipeItem(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)

    self.m_pstbTitle: "gui.CStaticBox" = None
    self.m_pbtnClose: "gui.CButton" = None
    self.m_ptabHoipoiMix: "gui.CTabButton" = None
    self.m_pdlgRecipe: "gui.CDialog" = None
    self.m_pdlgRecipeClip: "gui.CDialog" = None
    self.m_pdlgRecipeList: "gui.CDialog" = None
    self.m_pScbBar: "gui.CScrollBar" = None
    self.m_pdlgEmptyRecipe: "gui.CDialog" = None
    self.m_pstbEmptyRecipe: "gui.CStaticBox" = None

    self.m_slotSelectTab: "gui.CSlot" = None
    self.m_slotClickedClose: "gui.CSlot" = None

    self.m_pBtnFilter = [None] * NUM_FILTER  # was gui.CButton[NUM_FILTER]

    self.m_slotMove: "gui.CSlot" = None

    self.m_slotScrollChanged: "gui.CSlot" = None
    self.m_slotScrollSliderMoved: "gui.CSlot" = None

    self.m_slotToggledFilter1: "gui.CSlot" = None
    self.m_slotToggledFilter2: "gui.CSlot" = None
    self.m_slotToggledFilter3: "gui.CSlot" = None
    self.m_slotToggledFilter4: "gui.CSlot" = None

    RECIPE_VEC = list
    self.m_vecAvatarRecipe: "RECIPE_VEC" = None  #/< 아바타가 가지고 있는 레시피 리스트

    self.m_vecShowListRecipe: "RECIPE_VEC" = None

    self.m_slotAbsoluteMouseWheel: "gui.CSlot" = None

    self.m_byDiscountRate: "RwUInt8" = None  #/< 호이포이 믹스 머신의 가격 할인률 ( 0 ~ 100% )

    self.m_pSelectDlgItem: "CRecipeDlgItem" = None

    # private:  (we are all consenting adults here)

    self.m_hObject: "HOBJECT" = None
    self.m_eCurTab: "eTAB" = None


class CRecipeDlgItem:

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self, nIndex, pParentGui, idxRecipeTbl, byDiscountRate) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def GetRecipeType(self) -> "RwUInt8": ...
    def GetRecipeTableIndex(self) -> "TBLIDX": ...

    def RecipeItemDisposition(self, uiIndex) -> "VOID": ...
    def Show(self, bShow) -> "VOID": ...
    def SelectItem(self, bSelect) -> "VOID": ...

    def OnEnterItem(self, pComponent) -> "VOID": ...
    def OnLeaveItem(self, pComponent) -> "VOID": ...

    def OnMouseDown(self, key) -> "VOID": ...
    def OnMouseUp(self, key) -> "VOID": ...
    def OnMouseMove(self, nKeys, nX, nY) -> "VOID": ...

    # protected:  (we are all consenting adults here)

    def OnPaint(self) -> "VOID": ...
    def OnMove(self, nOldX, nOldY) -> "VOID": ...

    # protected:  (we are all consenting adults here)

    self.m_pThis: "gui.CDialog" = None
    self.m_Slot: "CRegularSlotGui" = None
    self.m_surIcon: "CSurfaceGui" = None

    self.m_nIndex: "RwInt32" = None
    self.m_idxTbl: "TBLIDX" = None
    self.m_bSelect: "RwBool" = None
    self.m_bMouseDown: "RwBool" = None

    self.m_pStbRecipeName: "gui.CStaticBox" = None
    self.m_pStbRequiredLevel: "gui.CStaticBox" = None
    self.m_pPnlSlot: "gui.CPanel" = None
    self.m_pStbZenny: "gui.CStaticBox" = None

    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None

    self.m_slotEnterItem: "gui.CSlot" = None
    self.m_slotLeaveItem: "gui.CSlot" = None

    self.m_slotMouseDown: "gui.CSlot" = None
    self.m_slotMouseUp: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None

    self.m_pItemRecipeTblDat: "sITEM_RECIPE_TBLDAT" = None
    self.m_pHoipoiMix: "CHoiPoiMixRecipeGui" = None
