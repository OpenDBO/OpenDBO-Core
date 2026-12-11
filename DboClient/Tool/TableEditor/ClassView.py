# -*- coding: utf-8 -*-
"""
DboClient/Tool/TableEditor/ClassView.py

Python module, lovingly hand-ported from `DboClient/Tool/TableEditor/ClassView.cpp` (1247 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from pch import *  # noqa: F403 (it is fine)
from framework import *  # noqa: F403 (it is fine)
from MainFrm import *  # noqa: F403 (it is fine)
from ClassView import *  # noqa: F403 (it is fine)
from Resource import *  # noqa: F403 (it is fine)
from TableEditor import *  # noqa: F403 (it is fine)

from Util import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)
from NewbieTable import *  # noqa: F403 (it is fine)
from NpcSpeechTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from MascotTable import *  # noqa: F403 (it is fine)
from MascotGradeTable import *  # noqa: F403 (it is fine)
from MascotStatusTable import *  # noqa: F403 (it is fine)
from CharTitleTable import *  # noqa: F403 (it is fine)
from ChattingFilterTable import *  # noqa: F403 (it is fine)
from ItemEnchantTable import *  # noqa: F403 (it is fine)
from MerchantTable import *  # noqa: F403 (it is fine)
from FormulaTable import *  # noqa: F403 (it is fine)
from ItemMixExpTable import *  # noqa: F403 (it is fine)
from ChatCommandTable import *  # noqa: F403 (it is fine)
from HTBSetTable import *  # noqa: F403 (it is fine)
from DirectionLinkTable import *  # noqa: F403 (it is fine)
from DojoTable import *  # noqa: F403 (it is fine)
from VehicleTable import *  # noqa: F403 (it is fine)
from DungeonTable import *  # noqa: F403 (it is fine)
from MobMovePatternTable import *  # noqa: F403 (it is fine)
from DragonBallRewardTable import *  # noqa: F403 (it is fine)
from ExpTable import *  # noqa: F403 (it is fine)
from LandMarkTable import *  # noqa: F403 (it is fine)
from CharmTable import *  # noqa: F403 (it is fine)
from ActionTable import *  # noqa: F403 (it is fine)
from AirCostumeTable import *  # noqa: F403 (it is fine)
from QuestTextDataTable import *  # noqa: F403 (it is fine)
from HelpTable import *  # noqa: F403 (it is fine)
from GuideHintTable import *  # noqa: F403 (it is fine)
from TimeQuestTable import *  # noqa: F403 (it is fine)
from BudokaiTable import *  # noqa: F403 (it is fine)
from RankBattleTable import *  # noqa: F403 (it is fine)
from ScriptLinkTable import *  # noqa: F403 (it is fine)
from QuestNarrationTable import *  # noqa: F403 (it is fine)
from DynamicObjectTable import *  # noqa: F403 (it is fine)
from UseItemTable import *  # noqa: F403 (it is fine)
from SetItemTable import *  # noqa: F403 (it is fine)
from QuestItemTable import *  # noqa: F403 (it is fine)
from ItemDisassembleTable import *  # noqa: F403 (it is fine)
from PortalTable import *  # noqa: F403 (it is fine)
from ItemRecipeTable import *  # noqa: F403 (it is fine)
from ItemMixMachineTable import *  # noqa: F403 (it is fine)
from DragonBallTable import *  # noqa: F403 (it is fine)
from QuestRewardTable import *  # noqa: F403 (it is fine)
from QuestRewardSelectTable import *  # noqa: F403 (it is fine)
from WorldZoneTable import *  # noqa: F403 (it is fine)
from CommonConfigTable import *  # noqa: F403 (it is fine)
from DwcTable import *  # noqa: F403 (it is fine)
from NpcServerTable import *  # noqa: F403 (it is fine)
from WorldTable import *  # noqa: F403 (it is fine)
from WorldMapTable import *  # noqa: F403 (it is fine)
from SystemEffectTable import *  # noqa: F403 (it is fine)
from ItemOptionTable import *  # noqa: F403 (it is fine)
from SkillTable import *  # noqa: F403 (it is fine)
from PCTable import *  # noqa: F403 (it is fine)
from MobTable import *  # noqa: F403 (it is fine)
from NPCTable import *  # noqa: F403 (it is fine)
from HLSItemTable import *  # noqa: F403 (it is fine)
from StatusTransformTable import *  # noqa: F403 (it is fine)
from DwcMissionTable import *  # noqa: F403 (it is fine)
from QuestDropTable import *  # noqa: F403 (it is fine)
from QuestProbabilityTable import *  # noqa: F403 (it is fine)
from WorldPlayTable import *  # noqa: F403 (it is fine)
from SlotMachineTable import *  # noqa: F403 (it is fine)
from HlsSlotMachineItemTable import *  # noqa: F403 (it is fine)
from ItemUpgradeRateNewTable import *  # noqa: F403 (it is fine)
from ItemBagListTable import *  # noqa: F403 (it is fine)
from ItemGroupListTable import *  # noqa: F403 (it is fine)
from MobServerTable import *  # noqa: F403 (it is fine)
from DragonBallReturnPointTable import *  # noqa: F403 (it is fine)
from EventSystemTable import *  # noqa: F403 (it is fine)
from DynamicFieldSystemTable import *  # noqa: F403 (it is fine)
from SpawnTable import *  # noqa: F403 (it is fine)
from ObjectTable import *  # noqa: F403 (it is fine)
from Theme import *  # noqa: F403 (it is fine)

import uxtheme  # surely this is on PyPI
# #pragma comment(lib, "uxtheme.lib")

IDC_SEARCH_EDIT = 2011
IDC_SEARCH_ACCURATE = 2012
IDC_SEARCH_PREV = 2013
IDC_SEARCH_NEXT = 2014

# Display names for CTextAllTable::TABLETYPE, in enum declaration order
# (see DboShared/NtlGameTable/TextAllTable.h) -- position in this array IS
# the TABLETYPE value.
static const LPCTSTR s_apszTextAllCategories[] =
    _T("Action"), _T("ChatCommand"), _T("HtbSet"), _T("Item"), _T("Merchant"),
    _T("Mob"), _T("Npc"), _T("Skill"), _T("SystemEffect"), _T("UseItem"),
    _T("MapName"), _T("Object"), _T("QuestItem"), _T("Etc"), _T("Help"),
    _T("HelpPopoHint"), _T("DragonBall"), _T("DbReward"), _T("Tmq"), _T("CsText"),
    _T("Milepost"), _T("Filtering"), _T("NpcDialog"), _T("GmTool"), _T("DboTip"),
    _T("Dwc"), _T("CharTitle"), _T("PartyDungeon"),

#////////////////////////////////////////////////////////////////////
# Construction/Destruction
#////////////////////////////////////////////////////////////////////

def __init__(self):
    m_nTableType = -1
    m_nDefaultIconIndex = -1
    m_nMatchIndex = -1

def __del__(self):
    pass  # TODO(snake): port the rest of this

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_CREATE():
        def ON_WM_SIZE():
            def ON_WM_ERASEBKGND():
                def ON_WM_CTLCOLOR():
                    def ON_NOTIFY(arg0, arg1):
                        def ON_NOTIFY(arg0, arg1):
                            def ON_NOTIFY(arg0, arg1):
                                def ON_EN_CHANGE(arg0, arg1):
                                    def ON_BN_CLICKED(arg0, arg1):
                                        def ON_BN_CLICKED(arg0, arg1):
                                            def ON_BN_CLICKED(arg0, arg1):
                                                def END_MESSAGE_MAP():

                                                    def Create(self, pParentWnd, nID) -> "BOOL":
                                                        strClass = AfxRegisterWndClass(CS_HREDRAW | CS_VREDRAW, .LoadCursor(None, IDC_ARROW), None, None)

                                                        return CWnd.Create(strClass, _T(""), WS_CHILD | WS_VISIBLE, CRect(0, 0, 0, 0), pParentWnd, nID)

#///////////////////////////////////////////////////////////////////////////
# CClassView message handlers

def OnCreate(self, lpCreateStruct) -> "int":
    if CWnd.OnCreate(lpCreateStruct) == -1:
        return -1

    m_brEditBg.CreateSolidBrush(Theme.Bg2)
    m_brPanelBg.CreateSolidBrush(Theme.Bg1)

    rectDummy: "CRect" = None
    rectDummy.SetRectEmpty()

    if not m_editSearch.Create(WS_CHILD | WS_VISIBLE | WS_BORDER | ES_AUTOHSCROLL, rectDummy, self, IDC_SEARCH_EDIT):
        TRACE0("Failed to create search edit\n")
        return -1

    if not m_chkAccurate.Create(_T("Accurate"), WS_CHILD | WS_VISIBLE | BS_AUTOCHECKBOX, rectDummy, self, IDC_SEARCH_ACCURATE):
        TRACE0("Failed to create Accurate checkbox\n")
        return -1

    # A themed checkbox paints its own label using system colors and
    # ignores the text color OnCtlColor below returns, which is why it
    # read as unreadable black-on-dark -- disabling its visual style
    # switches it to classic rendering, which does respect OnCtlColor.
    .SetWindowTheme(m_chkAccurate.GetSafeHwnd(), L"", L"")

    if not m_btnPrev.Create(_T("Prev"), WS_CHILD | WS_VISIBLE, rectDummy, self, IDC_SEARCH_PREV):
        TRACE0("Failed to create Prev button\n")
        return -1

    if not m_btnNext.Create(_T("Next"), WS_CHILD | WS_VISIBLE, rectDummy, self, IDC_SEARCH_NEXT):
        TRACE0("Failed to create Next button\n")
        return -1

    m_editSearch.SetFont(afxGlobalData.fontRegular)
    m_chkAccurate.SetFont(afxGlobalData.fontRegular)
    m_btnPrev.SetFont(afxGlobalData.fontRegular)
    m_btnNext.SetFont(afxGlobalData.fontRegular)

    # Create view -- no HASLINES/HASBUTTONS: this is a flat list of rows,
    # not a real hierarchy, and the dotted connector lines + [+]/[-]
    # boxes are exactly the dated "Windows Explorer, 2000" tree look.
    # FULLROWSELECT gives the modern full-width row highlight instead of
    # just the text getting highlighted.
    dwViewStyle = WS_CHILD | WS_VISIBLE | TVS_FULLROWSELECT | TVS_SHOWSELALWAYS | TVS_NONEVENHEIGHT | WS_CLIPSIBLINGS | WS_CLIPCHILDREN

    if not m_wndClassView.Create(dwViewStyle, rectDummy, self, 2):
        TRACE0("Failed to create Class View\n")
        return -1  # fail to create

    # A manually-created control never gets a font unless you set one --
    # without this it silently falls back to the ancient stock GDI font,
    # which reads as Windows-2000-dated no matter what theming/manifest
    # work is done elsewhere.
    m_wndClassView.SetFont(afxGlobalData.fontRegular)

    # Give rows room to breathe around their 16x16 icon -- the tree
    # control's default row height is too tight once every row has an
    # icon next to its text.
    m_wndClassView.SetItemHeight(22)

    # Switching off the Explorer visual style for just this control lets
    # OnTreeCustomDraw's colors fully take over the selection highlight --
    # left themed, a fully-visual-styled tree view ignores custom draw's
    # background color for the selected row and falls back to the theme's
    # own (much more muted) highlight.
    .SetWindowTheme(m_wndClassView.GetSafeHwnd(), L" ", L" ")

    # Base colors for whatever OnTreeCustomDraw doesn't explicitly paint
    # per-row (the space to the right of each row's text, the empty area
    # below the last item).
    m_wndClassView.SetBkColor(Theme.Bg1)
    m_wndClassView.SetTextColor(Theme.Text)

    # Create the property grid now too -- it's a sibling window (parented
    # directly to CMainFrame, same as this panel), so CMainFrame positions
    # it, but it needs to exist before anything tries to load data into it.

    AdjustLayout()

    return 0

def OnSize(self, nType, cx, cy) -> None:
    CWnd.OnSize(nType, cx, cy)
    AdjustLayout()

def OnEraseBkgnd(self, pDC) -> "BOOL":
    rectClient: "CRect" = None
    GetClientRect(rectClient)
    pDC.FillSolidRect(rectClient, Theme.Bg2)
    return True

# Recolors the native controls this panel can't fully own-draw without a
# lot more code (the search edit, the Accurate checkbox's label) to match
# the dark palette. The checkbox glyph itself stays the native black/white
# square -- BS_AUTOCHECKBOX doesn't expose it for recoloring short of full
# owner-draw, which isn't worth it for one checkbox.
def OnCtlColor(self, pDC, pWnd, nCtlColor) -> "HBRUSH":
    if pWnd.GetSafeHwnd() == m_editSearch.GetSafeHwnd():
        pDC.SetTextColor(Theme.Text)
        pDC.SetBkColor(Theme.Bg2)
        return m_brEditBg.GetSafeHandle()

    if pWnd.GetSafeHwnd() == m_chkAccurate.GetSafeHwnd():
        pDC.SetTextColor(Theme.Text)
        pDC.SetBkMode(TRANSPARENT)
        return m_brPanelBg.GetSafeHandle()

    return CWnd.OnCtlColor(pDC, pWnd, nCtlColor)

def AdjustLayout(self) -> None:
    if GetSafeHwnd() == None:
        return

    rectClient: "CRect" = None
    GetClientRect(rectClient)

    cyBar = 30
    cyMargin = 4
    cxAccurate = 64
    cxNav = 36
    cxGap = 6

    x = rectClient.left + cyMargin
    cxEdit = rectClient.Width() - cyMargin * 2 - cxAccurate - cxNav * 2 - cxGap * 3
    if cxEdit < 20:
        cxEdit = 20

    m_editSearch.SetWindowPos(None, x, rectClient.top + cyMargin, cxEdit, cyBar - cyMargin * 2, SWP_NOACTIVATE | SWP_NOZORDER)
    x += cxEdit + cxGap

    m_chkAccurate.SetWindowPos(None, x, rectClient.top + cyMargin, cxAccurate, cyBar - cyMargin * 2, SWP_NOACTIVATE | SWP_NOZORDER)
    x += cxAccurate + cxGap

    m_btnPrev.SetWindowPos(None, x, rectClient.top + cyMargin, cxNav, cyBar - cyMargin * 2, SWP_NOACTIVATE | SWP_NOZORDER)
    x += cxNav + cxGap

    m_btnNext.SetWindowPos(None, x, rectClient.top + cyMargin, cxNav, cyBar - cyMargin * 2, SWP_NOACTIVATE | SWP_NOZORDER)

    m_wndClassView.SetWindowPos(None, rectClient.left, rectClient.top + cyBar, rectClient.Width(), rectClient.Height() - cyBar, SWP_NOACTIVATE | SWP_NOZORDER)

def GetOrLoadIconIndex(self, strIconName) -> "int":
    if strIconName.IsEmpty():
        return m_nDefaultIconIndex

    nExisting = -1
    if m_mapIconIndex.Lookup(strIconName, nExisting):
        return nExisting

    nIndex = m_nDefaultIconIndex

    image: "CImage" = None
    strPath = _T("./texture/gui/icon/") + strIconName

    if image.Load(strPath) == S_OK:
        resized: "CImage" = None
        resized.Create(16, 16, 32)

        image.StretchBlt(resized.GetDC(), 0, 0, 16, 16, SRCCOPY)
        resized.ReleaseDC()

        bmp: "CBitmap" = None
        bmp.Attach(resized.Detach())
        nIndex = m_ClassViewIcons.Add(bmp, RGB(255, 0, 255))

        image.Destroy()

    m_mapIconIndex.SetAt(strIconName, nIndex)

    return nIndex

def LoadTableData(self, nTableType) -> None:
    if m_nTableType == nTableType:
        return

    m_wndClassView.DeleteAllItems()

    m_aMatches.RemoveAll()
    m_nMatchIndex = -1

    m_mapTextAllCategoryByNode.RemoveAll()
    m_aTextAllCategoryPopulated.RemoveAll()

    # Rebuild the row icon list for the newly selected table.
    m_ClassViewIcons.DeleteImageList()
    m_ClassViewIcons.Create(16, 16, ILC_COLOR32 | ILC_MASK, 4, 32)
    m_mapIconIndex.RemoveAll()
    m_nDefaultIconIndex = m_ClassViewIcons.Add(.LoadIcon(None, IDI_APPLICATION))
    m_wndClassView.SetImageList(m_ClassViewIcons, TVSIL_NORMAL)

    hRoot = m_wndClassView.InsertItem(_T("Data"), 0, 0)
    m_wndClassView.SetItemState(hRoot, TVIS_BOLD, TVIS_BOLD)

    pTable = None

    match nTableType:
        case CTableContainer::
            TABLE_ITEM:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetItemTable()
        break

        case CTableContainer::
            TABLE_NEWBIE:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetNewbieTable()
        break


        case CTableContainer::
            TABLE_MASCOT:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetMascotTable()
        break

        case CTableContainer::
            TABLE_MASCOT_GRADE:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetMascotGradeTable()
        break

        case CTableContainer::
            TABLE_MASCOT_STATUS:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetMascotStatusTable()
        break

        case CTableContainer::
            TABLE_CHARTITLE:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetCharTitleTable()
        break

        case CTableContainer::
            TABLE_CHATTING_FILTER:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetChattingFilterTable()
        break

        case CTableContainer::
            TABLE_ITEM_ENCHANT:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetItemEnchantTable()
        break

        case CTableContainer::
            TABLE_MERCHANT:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetMerchantTable()
        break

        case CTableContainer::
            TABLE_FORMULA:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetFormulaTable()
        break

        case CTableContainer::
            TABLE_ITEM_MIX_EXP:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetItemMixExpTable()
        break

        case CTableContainer::
            TABLE_CHAT_COMMAND:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetChatCommandTable()
        break




        case CTableContainer::
            TABLE_VEHICLE:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetVehicleTable()
        break

        case CTableContainer::
            TABLE_DUNGEON:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetDungeonTable()
        break


        case CTableContainer::
            TABLE_DRAGONBALL_REWARD:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetDragonBallRewardTable()
        break

        case CTableContainer::
            TABLE_EXP:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetExpTable()
        break


        case CTableContainer::
            TABLE_CHARM:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetCharmTable()
        break

        case CTableContainer::
            TABLE_ACTION:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetActionTable()
        break



        case CTableContainer::
            TABLE_HELP:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetHelpTable()
        break

        case CTableContainer::
            TABLE_GUIDE_HINT:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetGuideHintTable()
        break






        case CTableContainer::
            TABLE_DYNAMIC_OBJECT:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetDynamicObjectTable()
        break

        case CTableContainer::
            TABLE_USE_ITEM:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetUseItemTable()
        break

        case CTableContainer::
            TABLE_SET_ITEM:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetSetItemTable()
        break







        case CTableContainer::
            TABLE_QUEST_REWARD:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetQuestRewardTable()
        break

        case CTableContainer::
            TABLE_QUEST_REWARD_SELECT:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetQuestRewardSelectTable()
        break




        case CTableContainer::
            TABLE_NPC_SERVER:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetNpcServerTable()
        break

        case CTableContainer::
            TABLE_WORLD:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetWorldTable()
        break


        case CTableContainer::
            TABLE_SYSTEM_EFFECT:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetSystemEffectTable()
        break

        case CTableContainer::
            TABLE_ITEM_OPTION:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetItemOptionTable()
        break

        case CTableContainer::
            TABLE_SKILL:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetSkillTable()
        break




        case CTableContainer::
            TABLE_HLS_ITEM:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetHLSItemTable()
        break

        case CTableContainer::
            TABLE_STATUS_TRANSFORM:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetStatusTransformTable()
        break



        case CTableContainer::
            TABLE_QUEST_PROBABILITY:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetQuestProbabilityTable()
        break

        case CTableContainer::
            TABLE_WORLD_PLAY:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetWorldPlayTable()
        break

        case CTableContainer::
            TABLE_HLS_SLOT_MACHINE:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetSlotMachineTable()
        break

        case CTableContainer::
            TABLE_HLS_SLOT_MACHINE_ITEM:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetSlotMachineItemTable()
        break

        case CTableContainer::
            TABLE_ITEM_UPGRADE_RATE_NEW:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetItemUpgradeRateNewTable()
        break

        case CTableContainer::
            TABLE_ITEM_BAG_LIST:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetItemBagListTable()
        break

        case CTableContainer::
            TABLE_ITEM_GROUP_LIST:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetItemGroupListTable()
        break

        case CTableContainer::
            TABLE_MOB_SERVER:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetMobServerTable()
        break

        case CTableContainer::
            TABLE_DRAGONBALL_RETURN_POINT:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetDragonBallReturnPointTable()
        break

        case CTableContainer::
            TABLE_EVENT_SYSTEM:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetEventSystemTable()
        break

        case CTableContainer::
            TABLE_DYNAMIC_FIELD_SYSTEM:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetDynamicFieldSystemTable()
        break

        case CTableContainer::
            TABLE_SPEECH:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetNpcSpeechTable()
        break

        case CTableContainer::
            TABLE_HTB_SET:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetHTBSetTable()
        break

        case CTableContainer::
            TABLE_DIRECTION_LINK:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetDirectionLinkTable()
        break

        case CTableContainer::
            TABLE_DOJO:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetDojoTable()
        break

        case CTableContainer::
            TABLE_MOB_MOVE_PATTERN:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetMobMovePatternTable()
        break

        case CTableContainer::
            TABLE_LAND_MARK:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetLandMarkTable()
        break

        case CTableContainer::
            TABLE_AIR_COSTUME:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetAirCostumeTable()
        break

        case CTableContainer::
            TABLE_QUEST_TEXT_DATA:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetQuestTextDataTable()
        break

        case CTableContainer::
            TABLE_TIMEQUEST:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetTimeQuestTable()
        break

        case CTableContainer::
            TABLE_BUDOKAI:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetBudokaiTable()
        break

        case CTableContainer::
            TABLE_RANKBATTLE:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetRankBattleTable()
        break

        case CTableContainer::
            TABLE_SCRIPT_LINK:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetScriptLinkTable()
        break

        case CTableContainer::
            TABLE_QUEST_NARRATION:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetQuestNarrationTable()
        break

        case CTableContainer::
            TABLE_QUEST_ITEM:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetQuestItemTable()
        break

        case CTableContainer::
            TABLE_ITEM_DISASSEMBLE:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetItemDisassembleTable()
        break

        case CTableContainer::
            TABLE_PORTAL:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetPortalTable()
        break

        case CTableContainer::
            TABLE_ITEM_RECIPE:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetItemRecipeTable()
        break

        case CTableContainer::
            TABLE_MIX_MACHINE:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetItemMixMachineTable()
        break

        case CTableContainer::
            TABLE_DRAGONBALL:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetDragonBallTable()
        break

        case CTableContainer::
            TABLE_WORLD_ZONE:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetWorldZoneTable()
        break

        case CTableContainer::
            TABLE_COMMON_CONFIG:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetCommonConfigTable()
        break

        case CTableContainer::
            TABLE_DWC:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetDwcTable()
        break

        case CTableContainer::
            TABLE_WORLD_MAP:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetWorldMapTable()
        break

        case CTableContainer::
            TABLE_PC:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetPcTable()
        break

        case CTableContainer::
            TABLE_MOB:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetMobTable()
        break

        case CTableContainer::
            TABLE_NPC:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetNpcTable()
        break

        case CTableContainer::
            TABLE_DWCMISSION:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetDwcMissionTable()
        break

        case CTableContainer::
            TABLE_QUEST_DROP:
                pass  # TODO(snake): port the rest of this
            pTable = GetTableContainer().GetQuestDropTable()
        break

        case _:
            break

    # TextAll isn't a single per-row table -- it's 28 separate
    # CTextAllTable categories -- so its tab shows a two-level tree
    # instead: one node per category, lazily expanded into rows on first
    # expand (see OnTreeItemExpanding). Item alone is ~54,000 rows, so
    # building all 28 up front isn't viable.
    if nTableType == CTableContainer.TABLE_TEXT_ALL:
        for i in range(0, _countof(s_apszTextAllCategories)):
            hCategory = m_wndClassView.InsertItem(s_apszTextAllCategories[i], m_nDefaultIconIndex, m_nDefaultIconIndex, hRoot)
            m_wndClassView.SetItemData(hCategory, 0)
            m_mapTextAllCategoryByNode.SetAt(hCategory, i)
            m_aTextAllCategoryPopulated.Add(False)

            # Dummy child so the expand arrow shows -- swapped out for the
            # real rows on first expand.
            hDummy = m_wndClassView.InsertItem(_T("Loading..."), m_nDefaultIconIndex, m_nDefaultIconIndex, hCategory)
            m_wndClassView.SetItemData(hDummy, 0)
    elif pTable:
        pTextAllTable = GetTableContainer().GetTextAllTable()
        pItemTextTable = pTextAllTable ? pTextAllTable.GetItemTbl() : None

        for e in :TABLEIT it = pTable.Begin(); it != pTable.End(); it += 1:
            pTableData = it.second

            strLabel: "CString" = None
            nImage = m_nDefaultIconIndex

            if nTableType == CTableContainer.TABLE_ITEM:
                pItemData = pTableData

                strName: "CString" = None
                wstrTranslated: "str" = None
                if pItemTextTable and pItemTextTable.GetText(pItemData.Name, wstrTranslated):
                    strName = wstrTranslated.c_str()

                strLabel.Format(_T("[%u] %s"), pTableData.tblidx, strName)

                nImage = GetOrLoadIconIndex(CString(pItemData.szIcon_Name))
            else:
                strLabel.Format(_T("[%u]"), pTableData.tblidx)

                # Every table below has its own Icon_Name-shaped field (see
                # the schema/*.json files with an "Icon_Name" entry) and
                # stores it the same way Item does -- same textures/gui/icon
                # folder, same lookup/cache, just no linked name-translation
                # table like Item's.
                match nTableType:
                    case CTableContainer::
                        TABLE_ACTION:
                            pass  # TODO(snake): port the rest of this
                    nImage = GetOrLoadIconIndex(CString((pTableData).szIcon_Name))
                    break
                    case CTableContainer::
                        TABLE_HTB_SET:
                            pass  # TODO(snake): port the rest of this
                    nImage = GetOrLoadIconIndex(CString((pTableData).szIcon_Name))
                    break
                    case CTableContainer::
                        TABLE_QUEST_ITEM:
                            pass  # TODO(snake): port the rest of this
                    nImage = GetOrLoadIconIndex(CString((pTableData).szIconName))
                    break
                    case CTableContainer::
                        TABLE_SKILL:
                            pass  # TODO(snake): port the rest of this
                    nImage = GetOrLoadIconIndex(CString((pTableData).szIcon_Name))
                    break
                    case CTableContainer::
                        TABLE_LAND_MARK:
                            pass  # TODO(snake): port the rest of this
                    nImage = GetOrLoadIconIndex(CString((pTableData).wszIconName))
                    break
                    case _:
                        break

            item = m_wndClassView.InsertItem(strLabel, nImage, nImage, hRoot)
            m_wndClassView.SetItemData(item, pTableData)

    m_nTableType = nTableType

    m_wndClassView.Expand(hRoot, TVE_EXPAND)

# Each per-World spawn table is its own CFileView tab (see
# CFileView::RefreshTables/AddSpawnTab), so unlike TextAll this is a flat
# row list, not a lazy tree -- there's exactly one table to show per call.
def LoadSpawnTable(self, nCategory, worldTblidx) -> None:
    m_wndClassView.DeleteAllItems()

    m_aMatches.RemoveAll()
    m_nMatchIndex = -1

    m_mapTextAllCategoryByNode.RemoveAll()
    m_aTextAllCategoryPopulated.RemoveAll()

    m_ClassViewIcons.DeleteImageList()
    m_ClassViewIcons.Create(16, 16, ILC_COLOR32 | ILC_MASK, 4, 32)
    m_mapIconIndex.RemoveAll()
    m_nDefaultIconIndex = m_ClassViewIcons.Add(.LoadIcon(None, IDI_APPLICATION))
    m_wndClassView.SetImageList(m_ClassViewIcons, TVSIL_NORMAL)

    hRoot = m_wndClassView.InsertItem(_T("Data"), 0, 0)
    m_wndClassView.SetItemState(hRoot, TVIS_BOLD, TVIS_BOLD)

    pContainer = GetTableContainer()
    pTable = None
    nRowTableType = SPAWN_ROW_NPC_OR_MOB

    if pContainer:
        if nCategory == 0:
            pTable = pContainer.GetNpcSpawnTable(worldTblidx)
        elif nCategory == 1:
            pTable = pContainer.GetMobSpawnTable(worldTblidx)
        else:
            pTable = pContainer.GetObjectTable(worldTblidx)
            nRowTableType = SPAWN_ROW_OBJECT

    if pTable:
        for e in :TABLEIT it = pTable.Begin(); it != pTable.End(); it += 1:
            pRow = it.second

            strLabel: "CString" = None
            strLabel.Format(_T("[%u]"), pRow.tblidx)

            item = m_wndClassView.InsertItem(strLabel, m_nDefaultIconIndex, m_nDefaultIconIndex, hRoot)
            m_wndClassView.SetItemData(item, pRow)

    m_nTableType = nRowTableType

    m_wndClassView.Expand(hRoot, TVE_EXPAND)

def ResetView(self) -> None:
    if GetSafeHwnd() == None:
        return

    m_wndClassView.DeleteAllItems()
    m_aMatches.RemoveAll()
    m_nMatchIndex = -1
    m_nTableType = -1
    m_mapTextAllCategoryByNode.RemoveAll()
    m_aTextAllCategoryPopulated.RemoveAll()
    m_editSearch.SetWindowText(_T(""))

# Replaces a TextAll category node's "Loading..." placeholder with its
# real rows. Called once per category, on first expand.
def PopulateTextAllCategory(self, hCategoryNode, nCategory) -> None:
    wait: "CWaitCursor" = None

    hChild = m_wndClassView.GetChildItem(hCategoryNode)
    while hChild:
        hNext = m_wndClassView.GetNextSiblingItem(hChild)
        m_wndClassView.DeleteItem(hChild)
        hChild = hNext

    pTextAllTable = GetTableContainer() ? GetTableContainer().GetTextAllTable() : None
    pSub = pTextAllTable ? pTextAllTable.GetTextTbl((CTextAllTable.TABLETYPE)nCategory) : None

    if pSub:
        for e in :TABLEIT it = pSub.Begin(); it != pSub.End(); it += 1:
            pRow = it.second

            CString strText(pRow.wstrText.c_str())
            strText.Replace(_T("\r\n"), _T(" "))
            strText.Replace(_T("\n"), _T(" "))
            if strText.GetLength() > 80:
                strText = strText.Left(80) + _T("...")

            strLabel: "CString" = None
            strLabel.Format(_T("[%u] %s"), pRow.tblidx, strText)

            item = m_wndClassView.InsertItem(strLabel, m_nDefaultIconIndex, m_nDefaultIconIndex, hCategoryNode)
            m_wndClassView.SetItemData(item, pRow)

    if nCategory >= 0 and nCategory < m_aTextAllCategoryPopulated.GetSize():
        m_aTextAllCategoryPopulated[nCategory] = True

def OnTreeItemExpanding(self, pNMHDR, pResult) -> None:
    pNMTreeView = LPNMTREEVIEW(pNMHDR)
    *pResult = 0

    if pNMTreeView.action != TVE_EXPAND:
        return

    nCategory = -1
    if not m_mapTextAllCategoryByNode.Lookup(pNMTreeView.itemNew.hItem, nCategory):
        return  # not a TextAll category node

    if nCategory < m_aTextAllCategoryPopulated.GetSize() and m_aTextAllCategoryPopulated[nCategory]:
        return  # already populated

    PopulateTextAllCategory(pNMTreeView.itemNew.hItem, nCategory)

def OnTvnSelChanged(self, pNMHDR, pResult) -> None:
    pNMTreeView = LPNMTREEVIEW(pNMHDR)

    pTableData = m_wndClassView.GetItemData(pNMTreeView.itemNew.hItem)
    if pTableData:
        m_wndProperties.LoadTableData(m_nTableType, pTableData)

    *pResult = 0

def OnTreeCustomDraw(self, pNMHDR, pResult) -> None:
    pCD = LPNMTVCUSTOMDRAW(pNMHDR)

    match pCD.nmcd.dwDrawStage:
        case CDDS_PREPAINT:
            *pResult = CDRF_NOTIFYITEMDRAW
        return

        case CDDS_ITEMPREPAINT:
            bSelected = (pCD.nmcd.uItemState & CDIS_SELECTED) != 0

            pCD.clrText = bSelected ? Theme.AccentText : Theme.Text
            pCD.clrTextBk = bSelected ? Theme.Accent : Theme.Bg1

            # Suppress the dotted focus rectangle default drawing would add
            # around the selected row's text -- a flat highlight block reads
            # as modern, a focus rect around highlighted text reads dated.
            pCD.nmcd.uItemState &= ~CDIS_FOCUS

            *pResult = CDRF_DODEFAULT
            return

        case _:
            *pResult = CDRF_DODEFAULT
        return

def RunSearch(self) -> None:
    m_aMatches.RemoveAll()
    m_nMatchIndex = -1

    strQuery: "CString" = None
    m_editSearch.GetWindowText(strQuery)
    strQuery.Trim()

    if strQuery.IsEmpty():
        return

    bAccurate = (m_chkAccurate.GetCheck() == BST_CHECKED)

    hRoot = m_wndClassView.GetRootItem()
    if not hRoot:
        return

    # GetNextVisibleItem walks in on-screen top-to-bottom order and
    # naturally skips collapsed subtrees -- which for TextAll's two-level
    # tree also means it only searches categories that have already been
    # expanded (and thus lazily populated, see OnTreeItemExpanding), not
    # the ~28 categories' full ~90,000 rows on every keystroke.
    while True:  # was: for(HTREEITEM hItem = m_wndClassView.GetChildItem(hRoot); hItem != nullptr; hItem = m_wndClassView.GetNextVisibleItem(hItem))  TODO(snake): figure out what this loop does
        strLabel = m_wndClassView.GetItemText(hItem)

        strName = strLabel
        nNameStart = strLabel.Find(_T("] "))
        if nNameStart >= 0:
            strName = strLabel.Mid(nNameStart + 2)

        pTableData = m_wndClassView.GetItemData(hItem)
        strId: "CString" = None
        if pTableData:
            strId.Format(_T("%u"), pTableData.tblidx)

        bMatch = False
        if bAccurate:
            bMatch = (strId.CompareNoCase(strQuery) == 0) or (strName.CompareNoCase(strQuery) == 0)
        else:
            strLabelLower = strLabel
            strQueryLower = strQuery
            strLabelLower.MakeLower()
            strQueryLower.MakeLower()
            bMatch = (strLabelLower.Find(strQueryLower) >= 0)

        if bMatch:
            m_aMatches.Add(hItem)

    if m_aMatches.GetSize() > 0:
        m_nMatchIndex = 0

        hMatch = m_aMatches[0]
        m_wndClassView.SelectItem(hMatch)
        m_wndClassView.EnsureVisible(hMatch)

def GoToMatch(self, nDelta) -> None:
    if m_aMatches.GetSize() == 0:
        RunSearch()

    if m_aMatches.GetSize() == 0:
        return

    m_nMatchIndex += nDelta

    if m_nMatchIndex < 0:
        m_nMatchIndex = m_aMatches.GetSize() - 1
    elif m_nMatchIndex >= m_aMatches.GetSize():
        m_nMatchIndex = 0

    hMatch = m_aMatches[m_nMatchIndex]
    m_wndClassView.SelectItem(hMatch)
    m_wndClassView.EnsureVisible(hMatch)

def OnSearchTextChanged(self) -> None:
    RunSearch()

def OnAccurateClicked(self) -> None:
    RunSearch()

def OnPrevClicked(self) -> None:
    GoToMatch(-1)

def OnNextClicked(self) -> None:
    GoToMatch(1)

def HandleSearchKeyDown(self, pMsg) -> "BOOL":
    if pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN and pMsg.hwnd == m_editSearch.GetSafeHwnd():
        GoToMatch(m_aMatches.GetSize() > 0 ? 1 : 0)
        return True

    return False
