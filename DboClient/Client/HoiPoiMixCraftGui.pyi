# -*- coding: utf-8 -*-
"""
DboClient/Client/HoiPoiMixCraftGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/HoiPoiMixCraftGui.h` (141 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from ceventhandler import *  # noqa: F403 (it is fine)
from NtlPLGui import *  # noqa: F403 (it is fine)
from NtlSharedType import *  # noqa: F403 (it is fine)
from SlotGui import *  # noqa: F403 (it is fine)

dHOIPOIMIX_ARROW_MAX_NUM = 3
dHOIPOIMIX_PROGRESS_BAR_WIDTH = 253
dHOIPOIMIX_PROGRESS_BAR_WIDTH_F = 253.


class CHoiPoiMixCraftGui(CNtlPLGui, RWS.CEventHandler):

    # public:  (we are all consenting adults here)

    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "int": ...

    def InitFlash(self) -> "VOID": ...
    def InitGui(self) -> "VOID": ...

    def Update(self, fElapsed) -> "VOID": ...
    def MaterialCheck(self) -> None: ...
    def UpdateMaterial(self, tblidx, hItem, byPlace, byPos, byStackCount) -> "bool": ...

    def SetRecipe(self, idxRecipeTbl) -> "VOID": ...

    def HandleEvents(self, msg) -> "VOID": ...

    # protected:  (we are all consenting adults here)

    def OnPaint(self) -> "VOID": ...
    def OnMove(self, nOldX, nOldY) -> "VOID": ...

    def StartCreate(self, nAmount) -> "VOID": ...
    def Step(self, bStep) -> "VOID": ...
    def StopCreate(self) -> "VOID": ...

    def PlayResultMovie(self, byResultType) -> "VOID": ...

    def SetCreating(self, bCreate) -> "VOID": ...

    def SetOutputLog(self, pLog, color) -> "VOID": ...

    def OnClickedBtnMax(self, pComponent) -> "VOID": ...
    def OnClickedBtnCalc(self, pComponent) -> "VOID": ...
    def OnClickedBtnCreate(self, pComponent) -> "VOID": ...
    def OnClickedBtnStop(self, pComponent) -> "VOID": ...

    def OnMouseMove(self, nKey, nXPos, nYPos) -> "VOID": ...
    def OnMouseUp(self, key) -> None: ...
    def OnMovieEnd(self, pComponent) -> "VOID": ...

    def InitItems(self) -> None: ...

    def Logic_AmountEnableCreateRecipe(self) -> "int": ...

    # protected:  (we are all consenting adults here)

    self.m_ptabHoipoiMix: "gui.CTabButton" = None
    self.m_pstbTitle: "gui.CStaticBox" = None
    self.m_pdlgCreate: "gui.CDialog" = None
    self.m_pstbTitleCreate: "gui.CStaticBox" = None
    self.m_pStbSettingCategory: "gui.CStaticBox" = None
    self.m_pStbZenny: "gui.CStaticBox" = None
    self.m_pBtnMax: "gui.CButton" = None
    self.m_pBtnCalc: "gui.CButton" = None
    self.m_pStbPreViewCategory: "gui.CStaticBox" = None
    self.m_pBtnCreate: "gui.CButton" = None
    self.m_pBtnStop: "gui.CButton" = None
    self.m_pStbControlCategory: "gui.CStaticBox" = None
    self.m_pPgbConcent: "gui.CProgressBar" = None
    self.m_pStbConcentText: "gui.CStaticBox" = None
    self.m_pPnlNotify: "gui.CPanel" = None
    self.m_pOpbLog: "gui.COutputBox" = None
    self.m_pPbBox: "gui.CParticleBox" = None
    self.m_pFlaResult = [None] * HOIPOI_MIX_RESULT_COUNT  # was gui.CFlash[HOIPOI_MIX_RESULT_COUNT]

    self.m_slotClickedBtnMax: "gui.CSlot" = None
    self.m_slotClickedBtnCalc: "gui.CSlot" = None
    self.m_slotClickedBtnCreate: "gui.CSlot" = None
    self.m_slotClickedBtnStop: "gui.CSlot" = None
    self.m_slotMovieEnd = [None] * HOIPOI_MIX_RESULT_COUNT  # was gui.CSlot[HOIPOI_MIX_RESULT_COUNT]

    self.m_idxEnableRecipe: "TBLIDX" = None

    self.m_pPnlMaterialSlot = [None] * DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM  # was gui.CPanel[DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM]
    self.m_pPnlPreViewSlot = [None] * DBO_MAX_COUNT_RECIPE_CREATE_ITEM  # was gui.CPanel[DBO_MAX_COUNT_RECIPE_CREATE_ITEM]

    self.m_SlotRecipe: "CRegularSlotGui" = None

    self.m_SlotMaterial = [None] * DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM  # was CRegularSlotGui[DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM]
    self.m_SlotPreview = [None] * DBO_MAX_COUNT_RECIPE_CREATE_ITEM  # was CRegularSlotGui[DBO_MAX_COUNT_RECIPE_CREATE_ITEM]
    self.m_apStbStackMaterial = [None] * DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM  # was gui.CStaticBox[DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM]
    self.m_apStbStackPreview = [None] * DBO_MAX_COUNT_RECIPE_CREATE_ITEM  # was gui.CStaticBox[DBO_MAX_COUNT_RECIPE_CREATE_ITEM]

    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseUp: "gui.CSlot" = None

    self.m_bCreating: "RwBool" = None
    self.m_nLeftCreate: "int" = None
    self.m_bStep: "RwBool" = None

    self.m_fElapsedTime: "float" = None
    self.m_fNotifyTime: "float" = None

    self.m_pPnlEpArrow = [None] * dHOIPOIMIX_ARROW_MAX_NUM  # was gui.CPanel[dHOIPOIMIX_ARROW_MAX_NUM]
    self.m_pPnlHitLine = [None] * dHOIPOIMIX_ARROW_MAX_NUM  # was gui.CPanel[dHOIPOIMIX_ARROW_MAX_NUM]

    self.m_uiOpbLogCount: "UINT32" = None

    self.m_hObject: "HOBJECT" = None

    @dataclass  # was a struct
    class sITEM:
        def __init__(self):
            byPlace = INVALID_BYTE
            byPos = INVALID_BYTE
            byStack = 0
            hItem = INVALID_HOBJECT

        self.byPlace: "BYTE" = None
        self.byPos: "BYTE" = None
        self.byStack: "BYTE" = None
        self.hItem: "HOBJECT" = None
    m_recipeMat[DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM]
