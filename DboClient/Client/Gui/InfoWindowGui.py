# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/InfoWindowGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/InfoWindowGui.cpp` (4505 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿#include "precomp_dboclient.h"
from InfoWindowGui import *  # noqa: F403 (it is fine)

# Presentation
from NtlPLDef import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# Simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSobSkill import *  # noqa: F403 (it is fine)
from NtlSobSkillAttr import *  # noqa: F403 (it is fine)
from NtlSobBuff import *  # noqa: F403 (it is fine)
from NtlSobBuffAttr import *  # noqa: F403 (it is fine)
from NtlSobHTBSkill import *  # noqa: F403 (it is fine)
from NtlSobHTBSkillAttr import *  # noqa: F403 (it is fine)
from NtlSobActionSkill import *  # noqa: F403 (it is fine)
from NtlSobActionSkillAttr import *  # noqa: F403 (it is fine)
from NtlSobActionSkillIcon import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobAvatarAttr import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlBuffContainer import *  # noqa: F403 (it is fine)
from InputActionMap import *  # noqa: F403 (it is fine)

# Shared and Table
from NtlObject import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)
from ItemOptionTable import *  # noqa: F403 (it is fine)
from SkillTable import *  # noqa: F403 (it is fine)
from UseItemTable import *  # noqa: F403 (it is fine)
from HTBSetTable import *  # noqa: F403 (it is fine)
from SystemEffectTable import *  # noqa: F403 (it is fine)
from ActionTable import *  # noqa: F403 (it is fine)
from ChatCommandTable import *  # noqa: F403 (it is fine)
from QuestItemTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from CharmTable import *  # noqa: F403 (it is fine)
from PortalTable import *  # noqa: F403 (it is fine)
from SetItemTable import *  # noqa: F403 (it is fine)
from WorldMapTable import *  # noqa: F403 (it is fine)
from QuestTextDataTable import *  # noqa: F403 (it is fine)
from NtlBattle import *  # noqa: F403 (it is fine)
from VehicleTable import *  # noqa: F403 (it is fine)
from NtlMovement import *  # noqa: F403 (it is fine)
from ItemRecipeTable import *  # noqa: F403 (it is fine)
from ItemEnchantTable import *  # noqa: F403 (it is fine)
from MascotStatusTable import *  # noqa: F403 (it is fine)
from NtlMascot import *  # noqa: F403 (it is fine)
from CommonConfigTable import *  # noqa: F403 (it is fine)

# Dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DialogDefine import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from PopupManager import *  # noqa: F403 (it is fine)
from PartyMenuGui import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from PortalGui import *  # noqa: F403 (it is fine)
from GuiFunctor import *  # noqa: F403 (it is fine)
from SkillCustomizeItem import *  # noqa: F403 (it is fine)
from SkillCommon import *  # noqa: F403 (it is fine)

# Define
INFOWND_NULLCHECK = lambda  p, s : if( not p ) { m_pmdBox.Clear(); if( Logic_IsUIDevInfoVisible() ){ m_pmdBox.SetItem( s, "Error", FONT_TITLE, COMP_TEXT_LEFT, INFOCOLOR_0 ); } return; }

INFOWND_POINT_MARGIN_X = 5
INFOWND_POINT_MARGIN_Y = 5
INFOWND_BLANKLINE_HEIGHT = 5

FONT_TITLE = 1
FONT_TEXT = 0

flagHuman = (PC_CLASS_FLAG_HUMAN_FIGHTER|PC_CLASS_FLAG_HUMAN_MYSTIC|PC_CLASS_FLAG_HUMAN_ENGINEER| PC_CLASS_FLAG_STREET_FIGHTER|PC_CLASS_FLAG_SWORD_MASTER|PC_CLASS_FLAG_CRANE_ROSHI| PC_CLASS_FLAG_TURTLE_ROSHI|PC_CLASS_FLAG_GUN_MANIA|PC_CLASS_FLAG_MECH_MANIA)
flagNamek = (PC_CLASS_FLAG_NAMEK_FIGHTER|PC_CLASS_FLAG_NAMEK_MYSTIC|PC_CLASS_FLAG_DARK_WARRIOR| PC_CLASS_FLAG_SHADOW_KNIGHT|PC_CLASS_FLAG_POCO_SUMMONER|PC_CLASS_FLAG_DENDEN_HEALER)
flagMajin = (PC_CLASS_FLAG_MIGHTY_MAJIN|PC_CLASS_FLAG_WONDER_MAJIN|PC_CLASS_FLAG_GRAND_MA| PC_CLASS_FLAG_ULTI_MA|PC_CLASS_FLAG_PLAS_MA|PC_CLASS_FLAG_KAR_MA)
flagGloveUse = flagMajin | flagHuman | PC_CLASS_FLAG_NAMEK_FIGHTER | PC_CLASS_FLAG_DARK_WARRIOR | PC_CLASS_FLAG_SHADOW_KNIGHT

COLOR_NORMAL = RGB( 254, 254, 254 )
COLOR_DISABLE = RGB( 180, 180, 180 )
COLOR_NUMERIC = RGB( 255, 255, 255 )

COLOR_SKILL_NAME = RGB( 255, 255, 255 )
COLOR_SKILL_GRADE = RGB( 255, 255, 255 )
COLOR_SKILL_ACTIVE = RGB( 255, 255, 255 )
COLOR_SKILL_PASSIVE = RGB( 255, 255, 255 )
COLOR_SKILL_REQUIRELP = RGB( 255, 255, 255 )
COLOR_SKILL_REQUIREEP = RGB( 255, 255, 255 )
COLOR_SKILL_REQUIRERP = RGB( 255, 255, 255 )
COLOR_SKILL_EXP = RGB( 255, 255, 255 )
COLOR_SKILL_NEXTNAME = RGB( 255, 255, 255 )
COLOR_SKILL_NEXTGRADE = RGB( 255, 255, 255 )
COLOR_SKILL_RQLEVEL = RGB( 255, 255, 255 )
COLOR_SKILL_RQSKILL = RGB( 255, 255, 255 )

COLOR_ITEM_NAME_NORMAL = RGB( 255, 255, 255 )
COLOR_ITEM_NAME_RARE = RGB( 255, 255, 255 )
COLOR_ITEM_NAME_SPECIAL = RGB( 255, 255, 255 )
COLOR_ITEM_NAME_UNIQUE = RGB( 255, 255, 255 )
COLOR_ITEM_EQUIP_ENABLE = RGB( 255, 255, 255 )
COLOR_ITEM_EQUIP_UNABLE = RGB( 255, 255, 255 )
COLOR_ITEM_ATTR_NONE = RGB( 255, 255, 255 )
COLOR_ITEM_ATTR_HONEST = RGB( 255, 255, 255 )
COLOR_ITEM_ATTR_STRANGE = RGB( 255, 255, 255 )
COLOR_ITEM_ATTR_WILD = RGB( 255, 255, 255 )
COLOR_ITEM_ATTR_ELEGANCE = RGB( 255, 255, 255 )
COLOR_ITEM_ATTR_FUNNY = RGB( 255, 255, 255 )
COLOR_ITEM_ENDURANCE_HIGH = RGB( 255, 255, 255 )
COLOR_ITEM_ENDURANCE_NORMAL = RGB( 255, 255, 255 )
COLOR_ITEM_ENDURANCE_LOW = RGB( 255, 255, 255 )
COLOR_ITEM_EQUIPCONDITION = RGB( 255, 255, 255 )
COLOR_ITEM_COST = RGB( 255, 255, 255 )
COLOR_ITEM_SET_ARI = RGB( 255, 255, 255 )
COLOR_ITEM_SET_NASI = RGB( 255, 255, 255 )
COLOR_ITEM_SET_BONUSEFFECT = RGB( 255, 255, 255 )

COLOR_QUEST = RGB( 255, 255, 0 )

#//////////////////////////////////////////////////////////////////////////////
#

def __init__(self, arg1):
    Init()

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )
    Init()

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


#//////////////////////////////////////////////////////////////////////////////
#

def Init(self, arg1) -> "VOID":
    m_pmdBox = None

def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CInfowindowGui::Create" )

    if not CNtlPLGui.Create( "gui\\InfoWnd.rsr", "gui\\InfoWnd.srf", "gui\\InfoWnd.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )
    m_pmdBox = (gui.CMDStaticBox*)GetComponent( "mdbInfo" )

    m_pEpuipDlg[0] = gui.CDialog( GetComponent( "dlgMain2" ) )
    m_pEpuipDlg[1] = gui.CDialog(GetComponent("dlgMain3"))

    m_pmdEquipInfo[0] = gui.CMDStaticBox( GetComponent( "mdbInfo2" ) )
    m_pmdEquipInfo[1] = gui.CMDStaticBox( GetComponent( "mdbInfo3" ) )

    m_ppnlBeadSlot[0] = gui.CPanel(GetComponent("pnlBeadSlot_01"))
    m_ppnlBeadSlot[1] = gui.CPanel(GetComponent("pnlBeadSlot_02"))
    m_ppnlBeadSlot[2] = gui.CPanel(GetComponent("pnlBeadSlot_03"))

    m_ppnlBeadItem[0] = gui.CPanel(GetComponent("pnlBeadItem_01"))
    m_ppnlBeadItem[1] = gui.CPanel(GetComponent("pnlBeadItem_02"))
    m_ppnlBeadItem[2] = gui.CPanel(GetComponent("pnlBeadItem_03"))


    m_pThis.Show( False )
    m_pThis.SetRenderTop( True )
    m_pmdBox.SetRenderTop( True )
    m_pEpuipDlg[0].SetRenderTop( True )
    m_pEpuipDlg[1].SetRenderTop( True )
    m_pmdEquipInfo[0].SetRenderTop( True )
    m_pmdEquipInfo[1].SetRenderTop( True )
    m_pEpuipDlg[0].Show( False )
    m_pEpuipDlg[1].Show( False )

    for i in range(0, 3):
        m_ppnlBeadSlot[i].SetRenderTop(True)
        m_ppnlBeadSlot[i].Show(False)

        m_ppnlBeadItem[i].SetRenderTop(True)
        m_ppnlBeadItem[i].Show(False)

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def Show(self, bShow) -> "VOID":
    CNtlPLGui.Show( bShow )

    if not bShow:
        m_pEpuipDlg[0].Show( bShow )
        m_pEpuipDlg[1].Show( bShow )

#//////////////////////////////////////////////////////////////////////////////
#

def CalcPos(self, nXPos, nYPos) -> "VOID":
    INFOWND_EQUIP_INFO_OFFSET = 2

    nScreenWidth = m_pThis.GetGuiManager().GetWidth()
    nScreenHeight = m_pThis.GetGuiManager().GetHeight()
    rtBox = m_pmdBox.GetClientRect()

    # 기본위치는 Right Bottom
    nX = nXPos + NTL_ITEM_ICON_SIZE + INFOWND_POINT_MARGIN_X
    nY = nYPos + NTL_ITEM_ICON_SIZE + INFOWND_POINT_MARGIN_Y
    nWidth = rtBox.GetWidth()
    nHeight = rtBox.GetHeight()
    nEquipWidth = 0
    nEquipHeight = 0
    bLeft = False

    if m_pEpuipDlg[0].IsVisible():
        nEquipWidth = m_pmdEquipInfo[0].GetWidth() + INFOWND_EQUIP_INFO_OFFSET
        nEquipHeight = m_pmdEquipInfo[0].GetHeight() + INFOWND_EQUIP_INFO_OFFSET

        if m_pEpuipDlg[1].IsVisible():
            nEquipWidth += m_pmdEquipInfo[1].GetWidth() + INFOWND_EQUIP_INFO_OFFSET

            if m_pmdEquipInfo[0].GetHeight() < m_pmdEquipInfo[1].GetHeight():
                nEquipHeight = m_pmdEquipInfo[1].GetHeight()

    if nX + nWidth + nEquipWidth > nScreenWidth:
        nX = nXPos - nWidth - nEquipWidth - INFOWND_POINT_MARGIN_X

        if nX < 0:
            nX = INFOWND_POINT_MARGIN_X

        bLeft = True

    if nY + nHeight > nScreenHeight:
        nY = nYPos - nHeight - INFOWND_POINT_MARGIN_Y

        if nY + nEquipHeight > nScreenHeight:
            nY -= nEquipHeight - nHeight + INFOWND_POINT_MARGIN_Y

        if nY < 0:
            nY = INFOWND_POINT_MARGIN_Y
    elif nY + nEquipHeight > nScreenHeight:
        nY -= nEquipHeight - nHeight + INFOWND_POINT_MARGIN_Y

    if bLeft:
        rect: "CRectangle" = None

        rect.SetRectWH( nX + nEquipWidth, nY, nWidth, nHeight )
        SetPosition( rect )

        if m_pEpuipDlg[0].IsVisible():
            rect.SetRectWH( nX + nEquipWidth - m_pmdEquipInfo[0].GetWidth() - INFOWND_EQUIP_INFO_OFFSET, nY, m_pmdEquipInfo[0].GetWidth(), m_pmdEquipInfo[0].GetHeight() )
            m_pEpuipDlg[0].SetPosition( rect )

            if m_pEpuipDlg[1].IsVisible():
                rect.SetRectWH( nX + nEquipWidth - m_pmdEquipInfo[0].GetWidth() - INFOWND_EQUIP_INFO_OFFSET - m_pmdEquipInfo[1].GetWidth() - INFOWND_EQUIP_INFO_OFFSET, nY, m_pmdEquipInfo[1].GetWidth(), m_pmdEquipInfo[1].GetHeight() )
                m_pEpuipDlg[1].SetPosition( rect )
    else:
        rect: "CRectangle" = None

        rect.SetRectWH( nX, nY, nWidth, nHeight )
        SetPosition( CRectangle( nX, nY, nX + nWidth, nY + nHeight ) )

        if m_pEpuipDlg[0].IsVisible():
            rect.SetRectWH( nX + nWidth + INFOWND_EQUIP_INFO_OFFSET, nY, m_pmdEquipInfo[0].GetWidth(), m_pmdEquipInfo[0].GetHeight() )
            m_pEpuipDlg[0].SetPosition( rect )

            if m_pEpuipDlg[1].IsVisible():
                rect.SetRectWH( nX + nWidth + INFOWND_EQUIP_INFO_OFFSET + m_pmdEquipInfo[0].GetWidth() + INFOWND_EQUIP_INFO_OFFSET, nY, m_pmdEquipInfo[1].GetWidth(), m_pmdEquipInfo[1].GetHeight() )
                m_pEpuipDlg[1].SetPosition( rect )

#//////////////////////////////////////////////////////////////////////////////
#

def SetItemInfo(self, pItem) -> "VOID":
    INFOWND_NULLCHECK( pItem, "SetItemInfo CNtlSobItem* pItem is NULL" )

    pItemAttr = CNtlSobItemAttr( pItem.GetSobAttr() )
    if pItemAttr.IsNeedToIdentify():
        SetUnIdentifiedInfo()
        return

    SetItemInfo( m_pmdBox, pItem, pItemAttr )
    EquipInfoProc( pItemAttr.GetItemTbl() )

def SetTableItemInfo(self, pData) -> "VOID":
    INFOWND_NULLCHECK( pData, "SetTableItemInfo sITEM_TBLDAT* pData is NULL" )

    SetTableItemInfo( m_pmdBox, pData )
    EquipInfoProc( pData )

def SetProfileItemInfo(self, pItemProfile) -> "VOID":
    INFOWND_NULLCHECK( pItemProfile, "SetProfileItemInfo sITEM_PROFILE* pItemProfile is NULL" )

    if pItemProfile.bNeedToIdentify:
        SetUnIdentifiedInfo()
        return

    pData = Logic_GetItemDataFromTable( pItemProfile.tblidx )
    if not pData:
        NTL_ASSERTFAIL( "CInfoWindowGui::SetProfileItemInfo : Invalid Item table Index" << pItemProfile.tblidx )
        return

    SetProfileItemInfo( m_pmdBox, pData, pItemProfile )
    EquipInfoProc( pData )

def SetItemInfo(self, pmdBox, pItem, pItemAttr, bDoClear=True */) -> "VOID":
    pData = pItemAttr.GetItemTbl()
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    pAvatarAttr = CNtlSobAvatarAttr( pAvatar.GetSobAttr() )

    bSpecialEffect = False
    bBlankLine = False

    if bDoClear:
        pmdBox.Clear()
    #//////////////////////////////////////////////////////////////////////////
    # Item

    SetItemInfo_Name( pmdBox, pData, pItemAttr.GetGrade(), pItemAttr.GetRank() )

    SetItemInfo_CommonPointType(pmdBox, pData)

    SetItemInfo_Attr_Info( pmdBox, pData, pItemAttr.GetBattleAttribute() )

    match pData.byItem_Type:
        case ITEM_TYPE_SCOUTER:  # how many capsules can be held..
            case ITEM_TYPE_BAG:
                case ITEM_TYPE_WAREHOUSE:
                    pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)
                    pmdBox.Format("SlotCount", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_7, 0, False, GetDisplayStringManager().GetString("DST_SLOT_COUNT"), pData.byBag_Size == INVALID_BYTE ? 4 : pData.byBag_Size)
        break

        case ITEM_TYPE_CAPSULE:
            # 일단 캡슐중 탈 것만 추가한다
            fSystemEffectValue = Logic_GetItemSystemEffectValue(pData, ACTIVE_VEHICLE)
            if 0. == fSystemEffectValue:
                break

            tblidx = fSystemEffectValue
            pVEHICLE_TBLDAT = API_GetTableContainer().GetVehicleTable().FindData(tblidx)
            if not pVEHICLE_TBLDAT:
                NTL_ASSERT(False, "CInfoWindowGui::SetItemInfo, Not exist VEHICLE_TABLE of index : " << tblidx)
                break

            pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )
            pmdBox.Format( "VehicleSpeed", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_7, 0, False, GetDisplayStringManager().GetString("DST_ITEM_MOVE_SPEED"), pVEHICLE_TBLDAT.bySpeed)
        break
        case ITEM_TYPE_RECIPE:
            SetItemInfo_RecipeInfo( pmdBox, pData )
        break
        case ITEM_TYPE_MASCOT_SEAL:
            SetItemInfo_SealedMascot( pmdBox, pItemAttr.GetOptionSet() )
        break

        case _:
            break

    SetItemInfo_EquipLimit( pmdBox, pData, pAvatarAttr )

    if pData.wFunction_Bit_Flag & ITEM_FUNC_BIT_FLAG_SOCKET_ON:
        SetItemInfo_DogiBallEffect(pmdBox, pData, pAvatarAttr, pItemAttr)

    bSpecialEffect = SetItemInfo_SpecialClass( pmdBox, pData, pAvatarAttr )

    SetItemInfo_Parameter( pmdBox, pData, pItemAttr.GetGrade() )

    if bSpecialEffect:
        SetItemInfo_SpecialEffect( pmdBox )
        bBlankLine = False
    else:
        bBlankLine = True

    bBlankLine = SetItemInfo_Option( pmdBox, pData, pItemAttr.GetOptionSet().aOptionTblidx[0], bBlankLine, bBlankLine, 1 )
    bBlankLine = SetItemInfo_Option( pmdBox, pData, pItemAttr.GetOptionSet().aOptionTblidx[1], bBlankLine, bBlankLine, 2 )

    bBlankLine = SetItemInfo_RandomOption(pmdBox, pData, pItemAttr.GetOptionSet(), bBlankLine, bBlankLine)

    SetItemInfo_Durablity( pmdBox, pItemAttr.GetDur(), pItemAttr.GetMaxDur() )
    SetItemInfo_Weight( pmdBox, pData )

    SetItemInfo_SetItem( pmdBox, pData, pAvatar )

    if pData.byItem_Type == ITEM_TYPE_BEAD:
        pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)
        pmdBox.SetItem(GetDisplayStringManager().GetString("DST_ITEM_BEAD_TOOLTIP_02"), "BeadItemTooltip_02", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0)
        pmdBox.SetItem(GetDisplayStringManager().GetString("DST_ITEM_BEAD_TOOLTIP_03"), "BeadItemTooltip_03", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_13)

    bHasLimit = SetItemInfo_LimitState( pmdBox, pData, pItemAttr )

    if GetDialogManager().IsOpenDialog(DIALOG_NPCSHOP) or GetDialogManager().IsOpenDialog(DIALOG_ITEM_EXCHANGE_SHOP):
        if Logic_IsCanSellItem(pItemAttr):
            SetItemInfo_SellPrice(pmdBox, pData, pItemAttr.GetStackNum())

            bHasLimit = True

        SetItemInfo_RepairCost( pmdBox, pData, pItemAttr.GetDur(), pItemAttr.GetMaxDur() )
    elif GetDialogManager().IsMode(DIALOGMODE_ITEM_REPAIR):
        SetItemInfo_RepairCost( pmdBox, pData, pItemAttr.GetDur(), pItemAttr.GetMaxDur() )

    SetItemInfo_StackCount(pmdBox, pItemAttr.GetStackNum(), pData.byMax_Stack, bHasLimit)

    if bDoClear and (pData.byEquip_Type == EQUIP_TYPE_MAIN_WEAPON or pData.byEquip_Type == EQUIP_TYPE_SUB_WEAPON or pData.byEquip_Type == EQUIP_TYPE_ARMOR or pData.byEquip_Type == EQUIP_TYPE_COSTUME):
        pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)

        pmdBox.SetItem(GetDisplayStringManager().GetString("DST_INFOWINDOW_PREVIEW_MANUAL"), "previewmanual", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0)

    #//////////////////////////////////////////////////////////////////////////
    pmdBox.DrawItem()

#//////////////////////////////////////////////////////////////////////////////
#

def SetProfileItemInfo(self, pmdBox, pData, pItemProfile, bDoClear=True */) -> "VOID":
    bSpecialEffect = False
    bBlankLine = False
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    pAvatarAttr = CNtlSobAvatarAttr( pAvatar.GetSobAttr() )

    if bDoClear:
        pmdBox.Clear()

    #//////////////////////////////////////////////////////////////////////////
    # Item

    SetItemInfo_Name( pmdBox, pData, pItemProfile.byGrade, pItemProfile.byRank )

    SetItemInfo_CommonPointType(pmdBox, pData)

    SetItemInfo_Attr_Info( pmdBox, pData, pItemProfile.byBattleAttribute )

    SetItemInfo_EquipLimit( pmdBox, pData, pAvatarAttr )

    bSpecialEffect = SetItemInfo_SpecialClass( pmdBox, pData, pAvatarAttr )

    SetItemInfo_Parameter( pmdBox, pData, pItemProfile.byGrade )

    if bSpecialEffect:
        SetItemInfo_SpecialEffect( pmdBox )
        bBlankLine = False
    else:
        bBlankLine = True

    bBlankLine = SetItemInfo_Option(pmdBox, pData, pItemProfile.sOptionSet.aOptionTblidx[0], bBlankLine, bBlankLine, 1)
    bBlankLine = SetItemInfo_Option(pmdBox, pData, pItemProfile.sOptionSet.aOptionTblidx[1], bBlankLine, bBlankLine, 2)

    bBlankLine = SetItemInfo_RandomOption(pmdBox, pData, pItemProfile.sOptionSet, bBlankLine, bBlankLine)

    SetItemInfo_Durablity( pmdBox, pItemProfile.byCurDur, pData.byDurability )
    SetItemInfo_Weight( pmdBox, pData )

    SetItemInfo_SetItem( pmdBox, pData, pAvatar )

    bHasLimit = SetItemInfo_LimitState( pmdBox, pData, None, pItemProfile )

    if GetDialogManager().IsOpenDialog( DIALOG_NPCSHOP ) or GetDialogManager().IsOpenDialog(DIALOG_ITEM_EXCHANGE_SHOP):
        if Logic_IsCanSellItem(pItemProfile):
            SetItemInfo_SellPrice(pmdBox, pData, pItemProfile.byStackcount)

            bHasLimit = True

        SetItemInfo_RepairCost( pmdBox, pData, pItemProfile.byCurDur, pData.byDurability )
    elif GetDialogManager().IsMode(DIALOGMODE_ITEM_REPAIR):
        SetItemInfo_RepairCost( pmdBox, pData, pItemProfile.byCurDur, pData.byDurability )

    SetItemInfo_StackCount(pmdBox, pItemProfile.byStackcount, pData.byMax_Stack, bHasLimit)


    if bDoClear and (pData.byEquip_Type == EQUIP_TYPE_MAIN_WEAPON or pData.byEquip_Type == EQUIP_TYPE_SUB_WEAPON or pData.byEquip_Type == EQUIP_TYPE_ARMOR or pData.byEquip_Type == EQUIP_TYPE_COSTUME):
        pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)

        pmdBox.SetItem(GetDisplayStringManager().GetString("DST_INFOWINDOW_PREVIEW_MANUAL"), "previewmanual", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0)

    #//////////////////////////////////////////////////////////////////////////
    pmdBox.DrawItem()

#//////////////////////////////////////////////////////////////////////////////
#

def SetTableItemInfo(self, pmdBox, pData, bDoClear=True */) -> "VOID":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    pAvatarAttr = CNtlSobAvatarAttr( pAvatar.GetSobAttr() )

    bSpecialEffect = False
    bBlankLine = False

    if bDoClear:
        pmdBox.Clear()
    #//////////////////////////////////////////////////////////////////////////
    # Item

    SetItemInfo_Name(pmdBox, pData, 0, pData.byRank)

    SetItemInfo_CommonPointType(pmdBox, pData)

    SetItemInfo_Attr_Info( pmdBox, pData, pData.byBattle_Attribute )

    match pData.byItem_Type:
        case ITEM_TYPE_RECIPE:
            SetItemInfo_RecipeInfo(pmdBox, pData)
        break

        case _:
            break

    SetItemInfo_EquipLimit( pmdBox, pData, pAvatarAttr )

    bSpecialEffect = SetItemInfo_SpecialClass( pmdBox, pData, pAvatarAttr )

    SetItemInfo_Parameter( pmdBox, pData, 0 )

    if bSpecialEffect:
        SetItemInfo_SpecialEffect( pmdBox )
        bBlankLine = False
    else:
        bBlankLine = True

    SetItemInfo_Option( pmdBox, pData, pData.Item_Option_Tblidx, True, bBlankLine )

    SetItemInfo_Durablity( pmdBox, pData.byDurability, pData.byDurability, True )
    SetItemInfo_Weight( pmdBox, pData )

    SetItemInfo_SetItem( pmdBox, pData, pAvatar )

    #BOOL bHasLimit = SetItemInfo_LimitState( pmdBox, pData );
    #SetItemInfo_StackCount(pmdBox, 1, pData->byMax_Stack, bHasLimit); dont think need to show this when we only show item table data

    if bDoClear and (pData.byEquip_Type == EQUIP_TYPE_MAIN_WEAPON or pData.byEquip_Type == EQUIP_TYPE_SUB_WEAPON or pData.byEquip_Type == EQUIP_TYPE_ARMOR or pData.byEquip_Type == EQUIP_TYPE_COSTUME):
        pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)

        pmdBox.SetItem(GetDisplayStringManager().GetString("DST_INFOWINDOW_PREVIEW_MANUAL"), "previewmanual", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0)

    #//////////////////////////////////////////////////////////////////////////
    pmdBox.DrawItem()

def SetJustItemNameInfo(self, pData) -> "VOID":
    INFOWND_NULLCHECK( pData, "SetJustItemNameInfo sITEM_TBLDAT* pData is NULL" )

    m_pmdBox.Clear()

    SetItemInfo_Name( m_pmdBox, pData, 0, pData.byRank )

    m_pmdBox.DrawItem()

def SetQuestItemInfo(self, pData) -> "VOID":
    INFOWND_NULLCHECK( pData, "SetQuestItemInfo sQUESTITEM_TBLDAT* pData is NULL" )

    pQuestItemText = API_GetTableContainer().GetTextAllTable().GetQuestItemTbl()

    m_pmdBox.Clear()

    m_pmdBox.SetItem( pQuestItemText.GetText( pData.ItemName ).c_str(), "Title", FONT_TITLE, COMP_TEXT_LEFT, INFOCOLOR_0 )

    m_pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )

    m_pmdBox.SetItem( pQuestItemText.GetText( pData.Note ).c_str(), "Note", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0 )

    m_pmdBox.DrawItem()

def SetUnIdentifiedInfo(self, arg1) -> "VOID":
    m_pmdBox.Clear()

    m_pmdBox.SetItem( WCHAR( GetDisplayStringManager().GetString( "DST_ITEM_UNIDENTIFIED" ) ), "Name", FONT_TITLE, COMP_TEXT_LEFT, INFOCOLOR_0 )

    m_pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )

    m_pmdBox.SetItem( GetDisplayStringManager().GetString("DST_ITEM_IDENTIFY_MUST_IDENTIFY"), "Text", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0 )

    m_pmdBox.Format( "identifycost", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0, 0, False, GetDisplayStringManager().GetString( "DST_ITEM_IDENTIFY_COST" ), NTL_SHOP_ITEM_IDENTIFY_ZENNY )

    m_pmdBox.DrawItem()

def SetSkillInfo(self, pSkill) -> "VOID":
    INFOWND_NULLCHECK( pSkill, "SetSkillInfo CNtlSobSkill* pSkill is NULL" )

    pAttr = CNtlSobSkillAttr( pSkill.GetSobAttr() )
    pData = pAttr.GetSkillTbl()

    pString = None

    m_pmdBox.Clear()
    #//////////////////////////////////////////////////////////////////////////
    # Current Skill

    SetSkillInfo_NameGradeClass( pData, True )

    SetSkillInfo_UseCondition( pData, pAttr.GetBaseSkillTbl(), False, pSkill )

    SetSkillInfo_EffectData( pData, INFOCOLOR_7, 0, pSkill )

    SetSkillInfo_AppointApply( pData, pAttr.GetBaseSkillTbl() )

    SetSkillInfo_Parameter( pSkill, pData, pAttr.GetBaseSkillTbl(), False )

    SetSkillInfo_Usable(pData)

    #//////////////////////////////////////////////////////////////////////////
    #	Next Skill

    if GetInfoWndManager().GetRequestGui() != DIALOG_QUICKSLOT:
        if pData.dwNextSkillTblidx != INVALID_TBLIDX:
            #// 숙련도
            #m_pmdBox->SetBlankLine( INFOWND_BLANKLINE_HEIGHT );
            #pString = const_cast<WCHAR*>( GetDisplayStringManager()->GetString( DST_SKILL_EXP ) );
            #m_pmdBox->Format( "SkillExp", FONT_TEXT, COMP_TEXT_RIGHT, INFOCOLOR_4, 0, FALSE, pString, (FLOAT)pAttr->m_uiExp / pAttr->m_uiMaxExp * 100.0f );

            pSkillTable = API_GetTableContainer().GetSkillTable()
            pNextData = sSKILL_TBLDAT( pSkillTable.FindData( pData.dwNextSkillTblidx ) )

            # 등급
            m_pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )
            pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_GRADE" ) )
            m_pmdBox.Format( "NextSkillGrade", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_9, 0, False, pString, pNextData.bySkill_Grade )

            SetSkillInfo_LearnCondition( pNextData, True )

            SetSkillInfo_UseCondition( pNextData, pNextData, True )

            SetSkillInfo_EffectData( pNextData, INFOCOLOR_9, 1 )

            m_pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )

            SetSkillInfo_Parameter( None, pNextData, pNextData, True )

            SetSkillInfo_Usable(pNextData)

    #//////////////////////////////////////////////////////////////////////////
    m_pmdBox.DrawItem()

def SetRecipeInfo(self, pRecipeTblData) -> "VOID":
    if pRecipeTblData:
        m_pmdBox.Clear()

        # Recipe name
        pTblData = API_GetTableContainer().GetTextAllTable().GetItemTbl().FindData( pRecipeTblData.dwName )
        if pTblData:
            m_pmdBox.SetItem( pTblData.wstrText.c_str(), "RecipeName", FONT_TITLE, COMP_TEXT_LEFT, INFOCOLOR_0 )
        else:
            awcBuffer = [None] * 128  # was WCHAR[128]
            swprintf_s(awcBuffer, 128, L"Not exist ITEM_TEXT_TABLE of index : %d", pRecipeTblData.dwName )
            m_pmdBox.SetItem( awcBuffer, "RecipeName", FONT_TITLE, COMP_TEXT_LEFT, INFOCOLOR_0 )

        m_pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )

        #  Recipe type
        m_pmdBox.SetItem( Logic_GetHoipoiMixSkillName( pRecipeTblData.byRecipeType ), "RecipeType", FONT_TEXT, COMP_TEXT_RIGHT, INFOCOLOR_7 )

        # Terms of Use
        m_pmdBox.SetItem( GetDisplayStringManager().GetString( "DST_INFOWINDOW_USE_STATE" ), "UseRequirements", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0 )
        m_pmdBox.SetItem( GetDisplayStringManager().GetString( "DST_SCOUTER_SCOUTER_NAME" ), "UseRequirementsData", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_5 )

        awcBufferLevel = [None] * 32  # was WCHAR[32]
        swprintf_s( awcBufferLevel, 32, GetDisplayStringManager().GetString( "DST_INFOWINDOW_MAKE_LEVEL" ), pRecipeTblData.byNeedMixLevel )
        m_pmdBox.SetItem( awcBufferLevel, "MakeLevel", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_5 )

        m_pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)

        # Material
        m_pmdBox.SetItem( GetDisplayStringManager().GetString( "DST_INFOWINDOW_RECIPE_MAT" ), "Materials", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0)
        for i in range(0, DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM):
            if pRecipeTblData.asMaterial[i].materialTblidx != INVALID_TBLIDX:
                # 아이템 텍스트를 꺼내온다.
                pItemData = API_GetTableContainer().GetItemTable().FindData( pRecipeTblData.asMaterial[i].materialTblidx )
                if pItemData:
                    strItem = API_GetTableContainer().GetTextAllTable().GetItemTbl().GetText( pItemData.Name )

                    acBuffer = [None] * 16  # was CHAR[16]
                    sprintf_s( acBuffer, 16, "Material%d", i )

                    m_pmdBox.SetItem( strItem.c_str(), acBuffer, FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_7)

        m_pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)

        # Item to be made
        m_pmdBox.SetItem( GetDisplayStringManager().GetString( "DST_INFOWINDOW_CREATE_ITEM" ), "CreateItems", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0)
        for i in range(0, DBO_MAX_COUNT_RECIPE_CREATE_ITEM):
            if pRecipeTblData.asCreateItemTblidx[i].itemTblidx != INVALID_TBLIDX:
                # The item text comes out.
                pItemData = API_GetTableContainer().GetItemTable().FindData( pRecipeTblData.asCreateItemTblidx[i].itemTblidx )

                strItem = API_GetTableContainer().GetTextAllTable().GetItemTbl().GetText( pItemData.Name )

                acBuffer = [None] * 16  # was CHAR[16]
                sprintf_s( acBuffer, 16, "Create%d", i )

                awcBuffer = [None] * 128  # was WCHAR[128]
                swprintf_s(awcBuffer, 128, L"%s(%s, %d%%)", strItem.c_str(), Logic_GetItemRankName(pItemData.byRank), pRecipeTblData.asCreateItemTblidx[i].itemRate)

                m_pmdBox.SetItem( awcBuffer, acBuffer, FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_7)

        m_pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)

        # Manufacturing cost
        m_pmdBox.SetItem( GetDisplayStringManager().GetString( "DST_INFOWINDOW_MAKE_ZENNY" ), "NeedMakeZenny", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0)

        awcBuffer = [None] * 128  # was WCHAR[128]
        swprintf_s( awcBuffer, 128, GetDisplayStringManager().GetString( "DST_INFOWINDOW_ZENNY" ), Logic_FormatZeni(pRecipeTblData.dwNeedMixZenny) )
        m_pmdBox.SetItem( awcBuffer, "NeedMakeZennyData", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_7 )

        m_pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)

        m_pmdBox.DrawItem()

def SetHlsItemInfo(self, pData) -> None:
    pItemTbldat = API_GetTableContainer().GetItemTable().FindData(pData.itemTblidx)

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    pAvatarAttr = CNtlSobAvatarAttr(pAvatar.GetSobAttr())

    bSpecialEffect = False
    bBlankLine = False

    m_pmdBox.Clear()
    #//////////////////////////////////////////////////////////////////////////
    # Item

    SetItemInfo_Name(m_pmdBox, pItemTbldat, 0, pItemTbldat.byRank)

    SetItemInfo_CommonPointType(m_pmdBox, pItemTbldat)

    SetItemInfo_Attr_Info(m_pmdBox, pItemTbldat, pItemTbldat.byBattle_Attribute)

    SetItemInfo_EquipLimit(m_pmdBox, pItemTbldat, pAvatarAttr)

    bSpecialEffect = SetItemInfo_SpecialClass(m_pmdBox, pItemTbldat, pAvatarAttr)

    SetItemInfo_Parameter(m_pmdBox, pItemTbldat, 0)

    if bSpecialEffect:
        SetItemInfo_SpecialEffect(m_pmdBox)
        bBlankLine = False
    else:
        bBlankLine = True

    SetItemInfo_Option(m_pmdBox, pItemTbldat, pItemTbldat.Item_Option_Tblidx, True, bBlankLine)

    SetItemInfo_Durablity(m_pmdBox, pItemTbldat.byDurability, pItemTbldat.byDurability, True)
    SetItemInfo_Weight(m_pmdBox, pItemTbldat)

    SetItemInfo_SetItem(m_pmdBox, pItemTbldat, pAvatar)

    bHasLimit = SetItemInfo_LimitState(m_pmdBox, pItemTbldat)

    SetItemInfo_StackCount(m_pmdBox, pData.byStackCount, pItemTbldat.byMax_Stack, bHasLimit)

    if pItemTbldat.byEquip_Type == EQUIP_TYPE_MAIN_WEAPON or pItemTbldat.byEquip_Type == EQUIP_TYPE_SUB_WEAPON or pItemTbldat.byEquip_Type == EQUIP_TYPE_ARMOR or pItemTbldat.byEquip_Type == EQUIP_TYPE_COSTUME:
        m_pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)

        m_pmdBox.SetItem(GetDisplayStringManager().GetString("DST_INFOWINDOW_PREVIEW_MANUAL"), "previewmanual", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0)

    #//////////////////////////////////////////////////////////////////////////
    EquipInfoProc(pItemTbldat)

    #//////////////////////////////////////////////////////////////////////////
    m_pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)

    awcBuffer = [None] * 128  # was WCHAR[128]
    swprintf_s(awcBuffer, 128, GetDisplayStringManager().GetString("DST_PRESENT_SENDER"), pData.wchSenderName)
    m_pmdBox.SetItem(awcBuffer, "SenderNote", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0)

    ZeroMemory(awcBuffer, len(awcBuffer))

    uiHour: "RwUInt32" = None

    if pData.tRegTime.hour > 12:
        uiHour = pData.tRegTime.hour - 12

        swprintf_s(awcBuffer, 128, GetDisplayStringManager().GetString("DST_MAILSYSTEM_MAIL_SENDDATE"), pData.tRegTime.year, pData.tRegTime.month, pData.tRegTime.day, GetDisplayStringManager().GetString("DST_BUDOKAI_NEWS_NOTICE_GUIDE_TIME_PM"), uiHour, pData.tRegTime.minute)
    else:
        uiHour = pData.tRegTime.hour

        swprintf_s(awcBuffer, 128, GetDisplayStringManager().GetString("DST_MAILSYSTEM_MAIL_SENDDATE"), pData.tRegTime.year, pData.tRegTime.month, pData.tRegTime.day, GetDisplayStringManager().GetString("DST_BUDOKAI_NEWS_NOTICE_GUIDE_TIME_AM"), uiHour, pData.tRegTime.minute)

    m_pmdBox.SetItem(awcBuffer, "DateNote", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0)

    #//////////////////////////////////////////////////////////////////////////
    m_pmdBox.DrawItem()

def SetNotLearnSkillInfo(self, pData) -> "VOID":
    INFOWND_NULLCHECK( pData, "SetNotLearnSkillInfo sSKILL_TBLDAT* pData is NULL" )

    m_pmdBox.Clear()
    #//////////////////////////////////////////////////////////////////////////
    # Skill

    SetSkillInfo_NameGradeClass( pData, False )

    SetSkillInfo_LearnCondition( pData, False )

    SetSkillInfo_UseCondition( pData, pData )

    SetSkillInfo_EffectData( pData, INFOCOLOR_7 )

    SetSkillInfo_AppointApply( pData )

    SetSkillInfo_Parameter( None, pData, pData, False )

    SetSkillInfo_Usable(pData)

    #//////////////////////////////////////////////////////////////////////////
    m_pmdBox.DrawItem()

def SetSkillRQInfo(self, eRQState) -> "VOID":
    m_pmdBox.Clear()
    #//////////////////////////////////////////////////////////////////////////
    # Skill RQ

    pString = None

    if eRQState & SRQ_FLAG_NOT_LEARN_LEVEL:
        pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_RQ_LEARN_LEVEL" ) )
        m_pmdBox.SetItem( pString, "NotLearnLevel", FONT_TEXT, COMP_TEXT_LEFT, COLOR_NORMAL )

    if eRQState & SRQ_FLAG_NOT_LEARN_SKILL:
        pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_RQ_LEARN_SKILL" ) )
        m_pmdBox.SetItem( pString, "NotLearnSkill", FONT_TEXT, COMP_TEXT_LEFT, COLOR_NORMAL )

    if eRQState & SRQ_FLAG_CAN_LEARN_BY_SKILLMASTER:
        pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_RQ_READY_LEARN_BY_SKILLMASTER" ) )
        m_pmdBox.SetItem( pString, "ReadyLearn", FONT_TEXT, COMP_TEXT_LEFT, COLOR_NORMAL )

    if eRQState & SRQ_FLAG_CAN_LEARN_BY_SELF:
        pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_RQ_READY_LEARN_BY_SELF" ) )
        m_pmdBox.SetItem( pString, "ReadyLearn", FONT_TEXT, COMP_TEXT_LEFT, COLOR_NORMAL )

    if eRQState & SRQ_FLAG_NOT_UPGRADE_LEVEL:
        pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_RQ_UPGRADE_LEVEL" ) )
        m_pmdBox.SetItem( pString, "NotUpgradeLevel", FONT_TEXT, COMP_TEXT_LEFT, COLOR_NORMAL )

    if eRQState & SRQ_FLAG_NOT_UPGRADE_SKILLEXP:
        pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_RQ_UPGRADE_SKILLEXP" ) )
        m_pmdBox.SetItem( pString, "NotUpgradeSkillExp", FONT_TEXT, COMP_TEXT_LEFT, COLOR_NORMAL )

    if eRQState & SRQ_FLAG_CAN_UPGRADE:
        pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_RQ_READY_UPGRADE" ) )
        m_pmdBox.SetItem( pString, "ReadyUpgrade", FONT_TEXT, COMP_TEXT_LEFT, COLOR_NORMAL )

    if eRQState & SRQ_FLAG_MASTER:
        pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_RQ_MASTERED" ) )
        m_pmdBox.SetItem( pString, "Mastered", FONT_TEXT, COMP_TEXT_LEFT, COLOR_NORMAL )

    if eRQState & SRQ_FLAG_LEARNED:
        pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_RQ_LEARNED" ) )
        m_pmdBox.SetItem( pString, "Learned", FONT_TEXT, COMP_TEXT_LEFT, COLOR_NORMAL )

    if eRQState & SRQ_FLAG_NOT_LEARN_CLASS:
        pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_RQ_LEARN_CLASS" ) )
        m_pmdBox.SetItem( pString, "NotLearnClass", FONT_TEXT, COMP_TEXT_LEFT, COLOR_NORMAL )

    if eRQState & SRQ_FLAG_NOT_LEARN_CHANGECLASSRIGHT:
        pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_RQ_NOT_LEARN_CHANGECLASSRIGHT" ) )
        m_pmdBox.SetItem( pString, "NotLearnHTB", FONT_TEXT, COMP_TEXT_LEFT, COLOR_NORMAL )

    #//////////////////////////////////////////////////////////////////////////
    m_pmdBox.DrawItem()

def SetBuffInfo(self, pBuff) -> "VOID":
    INFOWND_NULLCHECK( pBuff, "SetBuffInfo CNtlSobBuff* pBuff is NULL" )

    m_pmdBox.Clear()

    pAttr = CNtlSobBuffAttr( pBuff.GetSobAttr() )
    if pAttr.GetBuffType() == DBO_OBJECT_SOURCE_SKILL:
        pData = pAttr.GetSkillTbl()
        SetBuffInfo_Common( pData, pBuff.GetIcon().GetMaxCoolingTime() )
    elif pAttr.GetBuffType() == DBO_OBJECT_SOURCE_ITEM:
        pData = pAttr.GetItemTbl()
        SetBuffInfo_Common( pData )
    pBuffParam_0 = pAttr.GetBuffParameter(0)
    if pBuffParam_0.byBuffParameterType == DBO_BUFF_PARAMETER_TYPE_ACTIVE_LP_EP_AUTO_RECOVER:
        SetBuffInfo_AutoRecover(pAttr)

        if pBuff.GetIcon().GetCoolingTime() > 0.0:
            SetBuffInfo_RemainTime(pBuff.GetIcon().GetMaxCoolingTime(), pBuff.GetIcon().GetCoolingTime())
    else:
        # remaining time
        SetBuffInfo_RemainTime(pBuff.GetIcon().GetMaxCoolingTime(), pBuff.GetIcon().GetCoolingTime())

    #
    SetBuffInfo_Restriction(pAttr)
    SetBuffInfo_DropInfo(pAttr)

    m_pmdBox.DrawItem()

def SetBuffInfo(self, pData) -> "VOID":
    INFOWND_NULLCHECK( pData, "SetBuffInfo sSKILL_TBLDAT* pData is NULL" )

    m_pmdBox.Clear()

    SetBuffInfo_Common( pData, pData.wKeep_Time )

    m_pmdBox.DrawItem()

def SetBuffInfo(self, pData) -> "VOID":
    INFOWND_NULLCHECK( pData, "SetBuffInfo sITEM_TBLDAT* pData is NULL" )

    m_pmdBox.Clear()

    SetBuffInfo_Common( pData )

    m_pmdBox.DrawItem()

def SetFakeBuffInfo(self, pBuff) -> "VOID":
    INFOWND_NULLCHECK( pBuff, "SetFakeBuffInfo sNtlFakeBuff* pBuff is NULL" )

    m_pmdBox.Clear()

    if pBuff.eType == DBO_OBJECT_SOURCE_SKILL:
        SetBuffInfo_Common( pBuff.pSkillTbl, pBuff.fMaxTime, pBuff.aBuffParameter)
    else:
        SetBuffInfo_Common( pBuff.pItemTbl )

    # remain time info
    SetBuffInfo_RemainTime( pBuff.fMaxTime, pBuff.fTime )

    m_pmdBox.DrawItem()

def SetHTBSkillInfo(self, pHTBSkill) -> "VOID":
    INFOWND_NULLCHECK( pHTBSkill, "SetHTBSkillInfo CNtlSobHTBSkill* pHTBSkill is NULL" )

    pAttr = CNtlSobHTBSkillAttr( pHTBSkill.GetSobAttr() )
    pData = pAttr.GetHTBSkillTbl()

    m_pmdBox.Clear()

    SetHTBInfo_NameGradeClass( pData, True )

    SetHTBInfo_UseCondition( pData )

    SetHTBInfo_EffectData( pData )

    SetHTBInfo_ApplyParameter( pHTBSkill, pData )

    m_pmdBox.DrawItem()

def SetNotLearnHTBSkillInfo(self, pData) -> "VOID":
    INFOWND_NULLCHECK( pData, "SetNotLearnHTBSkillInfo sHTB_SET_TBLDAT* pData is NULL" )

    m_pmdBox.Clear()

    SetHTBInfo_NameGradeClass( pData, False )

    SetHTBInfo_LearnCondition( pData )

    SetHTBInfo_UseCondition( pData )

    SetHTBInfo_EffectData( pData )

    SetHTBInfo_ApplyParameter( None, pData )

    m_pmdBox.DrawItem()

def SetActionSkillInfo(self, pActionSkill) -> "VOID":
    INFOWND_NULLCHECK( pActionSkill, "SetActionSkillInfo CNtlSobActionSkill* pActionSkill is NULL" )

    pString = None

    pActionSkillAttr = CNtlSobActionSkillAttr( pActionSkill.GetSobAttr() )
    pActionData = sACTION_TBLDAT( pActionSkillAttr.GetActionSkillTbl() )
    pActionText = API_GetTableContainer().GetTextAllTable().GetActionTbl()

    m_pmdBox.Clear()

    # 이름
    m_pmdBox.SetItem( pActionText.GetText( pActionData.Action_Name ).c_str(), "Name", FONT_TITLE, COMP_TEXT_LEFT, INFOCOLOR_2 )

    # 스킬타입
    match pActionData.byAction_Type:
        case ACTION_TYPE_NORMAL_ACTION:
            pString = WCHAR( GetDisplayStringManager().GetString( "DST_ACTION_TYPE_NORMAL" ) )
            break
        case ACTION_TYPE_SOCIAL_ACTION:
            pString = WCHAR( GetDisplayStringManager().GetString( "DST_ACTION_TYPE_SOCIAL" ) )
            break
        break
    m_pmdBox.SetItem( pString, "Type", FONT_TEXT, COMP_TEXT_CENTER, INFOCOLOR_3 )

    # 설명
    m_pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )
    m_pmdBox.SetItem( pActionText.GetText( pActionData.Note ).c_str(), "Note", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0 )

    # 채팅명령
    if pActionData.byAction_Type == ACTION_TYPE_SOCIAL_ACTION:
        m_pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )

        pChatCommandTable = API_GetTableContainer().GetChatCommandTable()
        pChatCommandData = sCHAT_COMMAND_TBLDAT( pChatCommandTable.FindData( pActionData.chat_Command_Index ) )
        pChatCommandText = API_GetTableContainer().GetTextAllTable().GetChatCommandTbl()

        strBuf: "str" = None
        i: "RwInt32" = None
        for i in range(0, NTL_MAX_CHAT_COMMAND):
            if pChatCommandData.aChat_Command[i] == INVALID_TBLIDX:
                break

            wstrChatCommand = pChatCommandText.GetText( pChatCommandData.aChat_Command[i] )

            if i > 0:
                strBuf += L", "

            strBuf += L"/"
            strBuf += wstrChatCommand

        m_pmdBox.SetItem( strBuf.c_str(), "Commands", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0 )

    m_pmdBox.DrawItem()

def SetRewardInfo(self, pReward) -> "VOID":
    INFOWND_NULLCHECK( pReward, "SetRewardInfo stINFOWND_REWARD* pReward is NULL" )

    match pReward.eType:
        case eREWARD_TYPE_ZENY:
            SetRewardInfo_Zenny( pReward.nValue )
        break
        case eREWARD_TYPE_EXP:
            SetRewardInfo_Exp( pReward.nValue )
        break
        case eREWARD_TYPE_CHANGE_CLASS:
            SetRewardInfo_Class(Logic_GetClassName(pReward.nValue))
        break
        case eREWARD_TYPE_REPUTATION:
            SetRewardInfo_Reputation( pReward.nValue )
        break
        case eREWARD_TYPE_PROBABILITY:
            SetJustWTextInfo( WCHAR( GetDisplayStringManager().GetString( "DST_QUESTREWARD_PROB_REWARD" ) ) )
        break
        case eREWARD_TYPE_CHANGE_ADULT:
            SetJustWTextInfo( WCHAR( GetDisplayStringManager().GetString( "DST_QUESTREWARD_CHANGE_ADULT" ) ) )
        break
        case eREWARD_TYPE_GET_CONVERT_CLASS_RIGHT:
            SetJustWTextInfo( WCHAR( GetDisplayStringManager().GetString( "DST_QUESTREWARD_CONVERT_CLASS_RIGHT" ) ) )
        break

def SetMiniMapInfo(self, pList) -> "VOID":
    INFOWND_NULLCHECK( pList, "SetMiniMapInfo MINIMAPINFO_LIST* pList is NULL" )

    m_pmdBox.Clear()

    byIndex = 0
    acBuffer = ""
    it = pList.begin()
    while True:  # was: for(; it != pList->end() ; ++it, ++byIndex)  TODO(snake): figure out what this loop does
        _itoa_s(byIndex, acBuffer, 10)

        MinimapInfo = *it

        match MinimapInfo.iType:
            case MMIT_NPC:
                m_pmdBox.SetItem( MinimapInfo.wcsString.c_str(), acBuffer, FONT_TEXT, COMP_TEXT_CENTER, INFOCOLOR_0 )
                break
            case MMIT_MOB:
                m_pmdBox.SetItem( MinimapInfo.wcsString.c_str(), acBuffer, FONT_TEXT, COMP_TEXT_CENTER, INFOCOLOR_0 )
                break
            case MMIT_QUEST:
                m_pmdBox.SetItem( MinimapInfo.wcsString.c_str(), acBuffer, FONT_TEXT, COMP_TEXT_CENTER, COLOR_QUEST )
                break
            case MMIT_PARTY:
                m_pmdBox.SetItem( MinimapInfo.wcsString.c_str(), acBuffer, FONT_TEXT, COMP_TEXT_CENTER, NTL_PARTY_NAME_COLOR )
                break
            case MMIT_LANDMARK:
                m_pmdBox.SetItem( MinimapInfo.wcsString.c_str(), acBuffer, FONT_TEXT, COMP_TEXT_CENTER, INFOCOLOR_0 )
                break
            case MMIT_BIND_POS:
                m_pmdBox.SetItem( MinimapInfo.wcsString.c_str(), acBuffer, FONT_TEXT, COMP_TEXT_CENTER, INFOCOLOR_0 )
                break
            case MMIT_NEXTQUEST_POSITION:
                m_pmdBox.SetItem( MinimapInfo.wcsString.c_str(), acBuffer, FONT_TEXT, COMP_TEXT_CENTER, COLOR_QUEST )
                break
            case _:
                NTL_ASSERT(False, "CInfoWindowGui::SetMiniMapInfo, Invalid minimap info type : " << MinimapInfo.iType)
                break

    m_pmdBox.DrawItem()

def SetJustWTextInfo(self, szText) -> "VOID":
    m_pmdBox.Clear()

    m_pmdBox.SetItem( szText, "justwtext", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0 )

    m_pmdBox.DrawItem()

def SetCharTitleEffectInfo(self, pEffectText) -> "VOID":
    m_pmdBox.Clear()

    m_pmdBox.SetItem( GetDisplayStringManager().GetString( "DST_CHARTITLE_PROVIDE" ), "charTitleEffectHeader", FONT_TITLE, COMP_TEXT_CENTER, INFOCOLOR_7 )

    if pEffectText:
        szName = [None] * 32  # was char[32]
        nLine = 0

        nStart = 0
        while nStart <= pEffectText.size():
            nEnd = pEffectText.find( L'\n', nStart )
            if nEnd == str.npos:
                nEnd = pEffectText.size()

            wstrLine = pEffectText.substr( nStart, nEnd - nStart )

            sprintf_s( szName, "charTitleEffect%d", nLine += 1 )
            m_pmdBox.SetItem( wstrLine.c_str(), szName, FONT_TEXT, COMP_TEXT_CENTER, RANKBATTLE_COLOR_GREEN )

            nStart = nEnd + 1

    m_pmdBox.DrawItem()

def SetWeightInfo(self, arg1) -> "VOID":
    # same colors as the srfLimitBuff10..70 icons
    s_auiLevelColor = [ INFOCOLOR_14, INFOCOLOR_7, INFOCOLOR_6, INFOCOLOR_5, INFOCOLOR_5, INFOCOLOR_5, INFOCOLOR_8 ]
    s_byLevelColorCount = _countof( s_auiLevelColor )

    m_pmdBox.Clear()

    uiWeight = Logic_GetAvatarTotalWeight()
    uiWeightLimit = Logic_GetAvatarWeightLimit()
    byLevel = Logic_GetAvatarOverweightLevel()
    byColorIdx = byLevel < s_byLevelColorCount ? byLevel : ( s_byLevelColorCount - 1 )

    m_pmdBox.SetItem( GetDisplayStringManager().GetString( "DST_LIMIT_WEIGHTINFO" ), "weightTitle", FONT_TITLE, COMP_TEXT_CENTER, INFOCOLOR_7 )
    m_pmdBox.SetItem( Logic_GetOverweightLevelName( byLevel ), "weightLevel", FONT_TEXT, COMP_TEXT_CENTER, s_auiLevelColor[byColorIdx] )

    m_pmdBox.Format( "weightCurrent", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0, 0, False, GetDisplayStringManager().GetString( "DST_LIMIT_CURRENTWEIGHT" ), uiWeight )
    m_pmdBox.Format( "weightMax", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0, 0, False, GetDisplayStringManager().GetString( "DST_LIMIT_MAXWEIGHT" ), uiWeightLimit )
    m_pmdBox.Format( "weightRate", FONT_TEXT, COMP_TEXT_LEFT, s_auiLevelColor[byColorIdx], 0, False, L"%.1f%%", Dbo_GetWeightRateInPercent( uiWeight, uiWeightLimit ) )

    # effects of the current overweight level
    pEffectData = API_GetTableContainer().GetCommonConfigTable().GetOverweightEffect( byLevel )
    if pEffectData:
        pSkillTable = API_GetTableContainer().GetSkillTable()
        pSystemEffectTable = API_GetTableContainer().GetSystemEffectTable()
        szName = [None] * 32  # was char[32]
        nLine = 0

        for i in range(1, COMMONCONFIG_MAX_TBLDAT_VALUE_COUNT):
            if pEffectData.adwValue[i] == INVALID_DWORD:
                continue

            pSkillData = sSKILL_TBLDAT( pSkillTable.FindData( pEffectData.adwValue[i] ) )
            if not pSkillData:
                continue

            for j in range(0, NTL_MAX_EFFECT_IN_SKILL):
                wstrText: "str" = None
                if not Logic_GetSystemEffectText( pSkillData.skill_Effect[j], pSkillData.aSkill_Effect_Value[j], wstrText, pSkillData.bySkill_Effect_Type[j] ):
                    continue

                # penalties are the curse / *_DOWN effects
                pEffect = sSYSTEM_EFFECT_TBLDAT( pSystemEffectTable.FindData( pSkillData.skill_Effect[j] ) )
                bPenalty = pEffect and ( Dbo_IsCurseType( pEffect.byActive_Effect_Type ) or wcsstr( pEffect.wszName, L"_DOWN" ) != None )

                sprintf_s( szName, "weightEffect%d", nLine += 1 )
                m_pmdBox.SetItem( wstrText.c_str(), szName, FONT_TEXT, COMP_TEXT_LEFT, bPenalty ? INFOCOLOR_5 : RANKBATTLE_COLOR_GREEN )

    m_pmdBox.DrawItem()

def SetQuestIndicateInfo(self, uiQuestTitle, uiQuestGoal) -> "VOID":
    m_pmdBox.Clear()

    pQuestTextTable = API_GetTableContainer().GetQuestTextDataTable()

    if uiQuestTitle != INVALID_TBLIDX:
        pQuestTitle = sQUEST_TEXT_DATA_TBLDAT( pQuestTextTable.FindData( uiQuestTitle ) )
        if pQuestTitle:
            m_pmdBox.SetItem( gui.GetHtmlFromMemoryString( pQuestTitle.wstrText.c_str(), pQuestTitle.wstrText.size() ).c_str(), "QuestInfoTitle", FONT_TITLE, COMP_TEXT_CENTER, INFOCOLOR_0 )
        else:
            m_pmdBox.Format( "QuestInfoTitle", FONT_TITLE, COMP_TEXT_CENTER, INFOCOLOR_0, 0, False, L"CInfoWndowGui::SetQuestIndicateInfo : QuestTextData (%u) index is invalid", uiQuestTitle )

    m_pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )

    if uiQuestGoal != INVALID_TBLIDX:
        pQuestGoal = sQUEST_TEXT_DATA_TBLDAT( pQuestTextTable.FindData( uiQuestGoal ) )
        if pQuestGoal:
            m_pmdBox.SetItem( gui.GetHtmlFromMemoryString( pQuestGoal.wstrText.c_str(), pQuestGoal.wstrText.size(), True ).c_str(), "QuestInfoGoal", FONT_TEXT, COMP_TEXT_CENTER, INFOCOLOR_0 )
        else:
            m_pmdBox.Format( "QuestInfoTitle", FONT_TITLE, COMP_TEXT_CENTER, INFOCOLOR_0, 0, False, L"CInfoWndowGui::SetQuestIndicateInfo : QuestTextData (%u) index is invalid", uiQuestGoal )

    m_pmdBox.DrawItem()

def SetSkillUpgradeInfo(self, pUpgradeInfo) -> "VOID":
    m_pmdBox.Clear()

    pSkillTable = API_GetTableContainer().GetSkillTable()
    pSkillTextTable = API_GetTableContainer().GetTextAllTable().GetSkillTbl()

    if pUpgradeInfo.bMaster:
        m_pmdBox.Format( "SpInfoMaster", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0, 0, False, GetDisplayStringManager().GetString( "DST_SKILL_SP_INFO_MASTER" ), pUpgradeInfo.byCurrentLevel )
    else:
        if pUpgradeInfo.bLearn:
            m_pmdBox.Format( "SpInfoLearned", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0, 0, False, GetDisplayStringManager().GetString( "DST_SKILL_SP_INFO_CURRENT_GRADE" ), pUpgradeInfo.byCurrentLevel )
        else:
            if pUpgradeInfo.bSelfLearnEnable:
                if pUpgradeInfo.IsEnableLearn():
                    m_pmdBox.SetItem( GetDisplayStringManager().GetString( "DST_SKILL_SP_INFO_SELFTRAIN" ), "SpInfoSelfLearn", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0 )
                else:
                    if pUpgradeInfo.bClassOK:
                        m_pmdBox.SetItem( GetDisplayStringManager().GetString( "DST_SKILL_SP_INFO_CANT_SELFTRAIN" ), "SpInfoSelfLearn", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0 )
                    else:
                        m_pmdBox.SetItem( GetDisplayStringManager().GetString( "DST_SKILL_SP_INFO_CANT_LEARN_BY_CLASS" ), "SpInfoLearn", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0 )
            else:
                if pUpgradeInfo.IsEnableLearn():
                    m_pmdBox.SetItem( GetDisplayStringManager().GetString( "DST_SKILL_SP_INFO_NEED_LEARN" ), "SpInfoLearn", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0 )
                else:
                    if pUpgradeInfo.bClassOK:
                        m_pmdBox.SetItem( GetDisplayStringManager().GetString( "DST_SKILL_SP_INFO_CANT_LEARN" ), "SpInfoLearn", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0 )
                    else:
                        m_pmdBox.SetItem( GetDisplayStringManager().GetString( "DST_SKILL_SP_INFO_CANT_LEARN_BY_CLASS" ), "SpInfoLearn", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0 )

        if pUpgradeInfo.bClassOK:
            uiColor: "RwUInt32" = None

            if pUpgradeInfo.bSPOK:
                uiColor = INFOCOLOR_2
            else:
                uiColor = INFOCOLOR_5

            if pUpgradeInfo.bLearn:
                m_pmdBox.SetItem( GetDisplayStringManager().GetString( "DST_SKILL_SP_INFO_NEED_SP" ), "NeedSp", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0 )
            else:
                m_pmdBox.SetItem( GetDisplayStringManager().GetString( "DST_SKILL_SP_INFO_NEED_SP_LEARN" ), "NeedSp", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0 )

            m_pmdBox.SetItem( pUpgradeInfo.uiNeedSP, "NeedSpValue", FONT_TEXT, COMP_TEXT_LEFT, uiColor, 0, True )

            if not pUpgradeInfo.bAvatarLevelOK:
                m_pmdBox.SetItem( GetDisplayStringManager().GetString( "DST_SKILL_SP_INFO_AVATAR_LEVEL" ), "AvatarLevelWarning", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0 )
                m_pmdBox.SetItem( pUpgradeInfo.byRequreAvatarLevel, "AvatarLevelValue", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_5, 0, True )

            if pUpgradeInfo.RequireSkillIdx1 != INVALID_TBLIDX:
                if pUpgradeInfo.bSkill1OK:
                    uiColor = INFOCOLOR_2
                else:
                    uiColor = INFOCOLOR_5

                pSkillData = sSKILL_TBLDAT( pSkillTable.FindData( pUpgradeInfo.RequireSkillIdx1 ) )

                if pSkillData:
                    m_pmdBox.SetItem( GetDisplayStringManager().GetString( "DST_SKILL_SP_INFO_NEED_SKILL" ), "NeedSkill1", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0 )

                    if pSkillData.dwNextSkillTblidx != INVALID_TBLIDX:
                        m_pmdBox.Format( "NeedSkillName1", FONT_TEXT, COMP_TEXT_LEFT, uiColor, 0, True, GetDisplayStringManager().GetString( "DST_SKILL_SP_INFO_NEED_SKILLGRADE" ), pSkillTextTable.GetText( pSkillData.Skill_Name ).c_str(), pSkillData.bySkill_Grade )
                    else:
                        m_pmdBox.SetItem( pSkillTextTable.GetText( pSkillData.Skill_Name ).c_str() , "NeedSkillName1", FONT_TEXT, COMP_TEXT_LEFT, uiColor, 0, True )

            if pUpgradeInfo.RequireSkillIdx2 != INVALID_TBLIDX:
                if pUpgradeInfo.bSkill2OK:
                    uiColor = INFOCOLOR_2
                else:
                    uiColor = INFOCOLOR_5

                pSkillData = sSKILL_TBLDAT( pSkillTable.FindData( pUpgradeInfo.RequireSkillIdx2 ) )

                if pSkillData:
                    m_pmdBox.SetItem( GetDisplayStringManager().GetString( "DST_SKILL_SP_INFO_NEED_SKILL" ), "NeedSkill2", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0 )

                    if pSkillData.dwNextSkillTblidx != INVALID_TBLIDX:
                        m_pmdBox.Format( "NeedSkillName2", FONT_TEXT, COMP_TEXT_LEFT, uiColor, 0, True, GetDisplayStringManager().GetString( "DST_SKILL_SP_INFO_NEED_SKILLGRADE" ), pSkillTextTable.GetText( pSkillData.Skill_Name ).c_str(), pSkillData.bySkill_Grade )
                    else:
                        m_pmdBox.SetItem( pSkillTextTable.GetText( pSkillData.Skill_Name ).c_str() , "NeedSkillName2", FONT_TEXT, COMP_TEXT_LEFT, uiColor, 0, True )

            if pUpgradeInfo.IsEnableLearn() and pUpgradeInfo.bLearn:
                m_pmdBox.SetItem( GetDisplayStringManager().GetString( "DST_SKILL_SP_INFO_UPGRADE" ), "EnableUpgrade", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0 )

    m_pmdBox.DrawItem()

# ITEM SUB //////////////////////////////////////////////////////////////////////////////////////////////////////////////

# Sets the item name and rank information in the provided static box
def SetItemInfo_Name(self, pmdBox, pData, ucGrade, ucRank, isMascot) -> "VOID":
    #////////////////////////////////////////////////////////////////////////////
    # Item Name

    # Get the color associated with the item's rank
    uiColor = Logic_GetItemRankColor(ucRank)

    # Retrieve the item name from the item table using its ID and store it in a string
    strBuf = API_GetTableContainer().GetTextAllTable().GetItemTbl().GetText(pData.Name)

    # If the item is not a Dragon Ball type and has a grade (upgrade level), append the grade level to the name
    if pData.byItem_Type != ITEM_TYPE_DRAGONBALL and ucGrade > 0:
        buf = [None] * 16  # was WCHAR[16]
        swprintf_s(buf, 16, L" + %u", ucGrade)  # Format the grade and append it to the item name
        strBuf += buf

    # Display the item name in the static box with appropriate formatting and color
    pmdBox.SetItem(strBuf.c_str(), "ItemName", isMascot ? FONT_TEXT : FONT_TITLE, COMP_TEXT_LEFT, uiColor)

    #////////////////////////////////////////////////////////////////////////////
    # Item Rank

    # If the item is a mascot, display its rank in the right-aligned column
    if isMascot:
        pmdBox.SetItem(Logic_GetMascotRankName(ucRank), "ItemRank", FONT_TEXT, COMP_TEXT_RIGHT, uiColor, 10, True)
    else:
        # If the item rank is above "Normal", display the rank (for non-mascot items)
        if ucRank > ITEM_RANK_NORMAL:
            pmdBox.SetItem(Logic_GetItemRankName(ucRank), "ItemRank", FONT_TITLE, COMP_TEXT_RIGHT, uiColor, 10, True)

    #////////////////////////////////////////////////////////////////////////////
    # Developer Mode Check (GM Testing Mode)

    # If the user is a developer or GM (Game Master), display additional information (item ID)
    if Logic_IsDevUser():
        # Insert a blank line for visual separation
        pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)

        # Format the item ID and display it for testing/debugging purposes
        buff = [None] * 256  # was WCHAR[256]
        swprintf_s(buff, 256, GetDisplayStringManager().GetString("DST_GAME_MASTER_TBLIDX"), pData.tblidx)
        pmdBox.SetItem(buff, "ItemTblidx", FONT_TEXT, COMP_TEXT_RIGHT, uiColor)

def SetItemInfo_CommonPointType(self, pmdBox, pData) -> "VOID":
    if not pData:
        return

    uiColor = 0
    pString = None

    if pData.byUseDisassemble == 2:
        uiColor = INFOCOLOR_1
        pString = WCHAR(GetDisplayStringManager().GetString("DST_EVENT_ITEM"))
    else:
        match pData.byCommonPointType:
            case eCOMMON_POINT_TYPE_NETPY:
                uiColor = RANKBATTLE_COLOR_GREEN
                pString = WCHAR(GetDisplayStringManager().GetString("DST_NETPY_ITEM"))
            break
            case eCOMMON_POINT_TYPE_CASHSHOP:
                uiColor = INFOCOLOR_7
                pString = WCHAR(GetDisplayStringManager().GetString("DST_CASH_ITEM"))
            break

            case _:
                break

    if pString:
        pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)
        pmdBox.SetItem(pString, "CommonPointType", FONT_TITLE, COMP_TEXT_RIGHT, uiColor)

def SetItemInfo_Attr_Info(self, pmdBox, pData, byBattleAttribute) -> "VOID":
    uiColor = 0
    pString = None
    wBuf = [None] * 512  # was WCHAR[512]

    # 아이템 속성
    if byBattleAttribute != BATTLE_ATTRIBUTE_NONE:
        match byBattleAttribute:
            case 1:
                uiColor = INFOCOLOR_4
                pString = WCHAR( GetDisplayStringManager().GetString( "DST_ITEM_ATTR_HONEST" ) )
                break
            case 2:
                uiColor = INFOCOLOR_8
                pString = WCHAR( GetDisplayStringManager().GetString( "DST_ITEM_ATTR_STRANGE" ) )
                break
            case 3:
                uiColor = INFOCOLOR_5
                pString = WCHAR( GetDisplayStringManager().GetString( "DST_ITEM_ATTR_WILD" ) )
                break
            case 4:
                uiColor = INFOCOLOR_1
                pString = WCHAR( GetDisplayStringManager().GetString( "DST_ITEM_ATTR_ELEGANCE" ) )
                break
            case 5:
                uiColor = INFOCOLOR_7
                pString = WCHAR( GetDisplayStringManager().GetString( "DST_ITEM_ATTR_FUNNY" ) )
                break

        swprintf_s( wBuf, 512, GetDisplayStringManager().GetString( "DST_ITEM_ATTR_INFO" ), pString )
        pmdBox.SetItem( wBuf, "ItemAttribute", FONT_TEXT, COMP_TEXT_RIGHT, uiColor )

    # 설명
    if pData.Name != INVALID_TBLIDX:
        pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )
        pmdBox.SetItem( API_GetTableContainer().GetTextAllTable().GetItemTbl().GetText( pData.Note ).c_str(), "ItemNote", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0 )

def SetItemInfo_EquipLimit(self, pmdBox, pData, pAvatarAttr) -> "VOID":
    uiColor = 0
    pString = None

    if pData.dwNeed_Class_Bit_Flag != NTL_ITEM_ALL_USE_FLAG or (pData.byNeed_Min_Level > 0 and pData.byItem_Type != ITEM_TYPE_STONE) or pData.dwEquip_Slot_Type_Bit_Flag != NTL_ITEM_ALL_USE_FLAG or pData.dwNeed_Gender_Bit_Flag != NTL_ITEM_ALL_USE_FLAG:
        pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)

    # Show required level (if it is not a stone)
    if pData.byNeed_Min_Level > 0 and pData.byItem_Type != ITEM_TYPE_STONE:
        if pAvatarAttr.GetLevel() < pData.byNeed_Min_Level:
            uiColor = INFOCOLOR_5
        else:
            uiColor = INFOCOLOR_0

        pString = WCHAR(GetDisplayStringManager().GetString("DST_ITEM_EQUIP_LEVEL_TEXT"))
        pmdBox.Format("NeedLevel", FONT_TEXT, COMP_TEXT_LEFT, uiColor, 0, False, pString, pData.byNeed_Min_Level)

    if EQUIP_TYPE_FIRST > pData.byEquip_Type or EQUIP_TYPE_LAST < pData.byEquip_Type:
        return

    if pData.dwNeed_Gender_Bit_Flag != NTL_ITEM_ALL_USE_FLAG:
        if pData.dwNeed_Gender_Bit_Flag & MAKE_BIT_FLAG(pAvatarAttr.GetGender()):
            uiColor = INFOCOLOR_0
        else:
            uiColor = INFOCOLOR_5

        strBuf: "str" = None
        flagGenderType = pData.dwNeed_Gender_Bit_Flag

        if flagGenderType == GENDER_ALL_FLAG:
            strBuf = GetDisplayStringManager().GetString("DST_ITEM_ALL_GENDER")
        else:
            if flagGenderType & GENDER_MALE_FLAG:
                strBuf += GetDisplayStringManager().GetString("DST_AVATAR_SEX_MALE")
                strBuf += L", "
            if flagGenderType & GENDER_FEMALE_FLAG:
                strBuf += GetDisplayStringManager().GetString("DST_AVATAR_SEX_FEMALE")
                strBuf += L", "
            if flagGenderType & GENDER_ONE_SEX_FLAG:
                strBuf += GetDisplayStringManager().GetString("DST_AVATAR_SEX_NOT_EXIST")

            sizeT = strBuf.find_last_of(',')
            strBuf.erase(sizeT)

        pString = WCHAR(GetDisplayStringManager().GetString("DST_ITEM_CAN_SEX"))
        pmdBox.Format("NeedSex", FONT_TEXT, COMP_TEXT_LEFT, uiColor, 0, False, pString, strBuf.c_str())

    # Class wear restriction
    if pData.dwNeed_Class_Bit_Flag != NTL_ITEM_ALL_USE_FLAG:
        strBuf: "str" = None

        if pData.dwNeed_Class_Bit_Flag == 0x7F:
            strBuf = GetDisplayStringManager().GetString("DST_ITEM_ALL_RACE")
        elif pData.dwNeed_Class_Bit_Flag == 0x18:
            strBuf = GetDisplayStringManager().GetString( "DST_NAMEK" )
        elif pData.dwNeed_Class_Bit_Flag == 0x7:
            strBuf = GetDisplayStringManager().GetString( "DST_HUMAN" )
        elif pData.dwNeed_Class_Bit_Flag == 0x60:
            strBuf = GetDisplayStringManager().GetString( "DST_MAJIN" )
        elif pData.dwNeed_Class_Bit_Flag == 0x01:
            strBuf = GetDisplayStringManager().GetString( "DST_HUMAN_FIGHTER" )
        elif pData.dwNeed_Class_Bit_Flag == 0x02:
            strBuf = GetDisplayStringManager().GetString( "DST_HUMAN_MYSTIC" )
        elif pData.dwNeed_Class_Bit_Flag == 0x08:
            strBuf = GetDisplayStringManager().GetString( "DST_NAMEK_FIGHTER" )
        elif pData.dwNeed_Class_Bit_Flag == 0x10:
            strBuf = GetDisplayStringManager().GetString( "DST_NAMEK_MYSTIC" )
        elif pData.dwNeed_Class_Bit_Flag == 0x20:
            strBuf = GetDisplayStringManager().GetString( "DST_MIGHTY_MAJIN" )
        elif pData.dwNeed_Class_Bit_Flag == 0x40:
            strBuf = GetDisplayStringManager().GetString( "DST_WONDER_MAJIN" )
        elif pData.dwNeed_Class_Bit_Flag == 0x04:
            strBuf = GetDisplayStringManager().GetString( "DST_ENGINEER" )
        elif pData.dwNeed_Class_Bit_Flag == 0x2000:
            strBuf = GetDisplayStringManager().GetString( "DST_DARK_WARRIOR" )
        elif pData.dwNeed_Class_Bit_Flag == 0x4000:
            strBuf = GetDisplayStringManager().GetString( "DST_SHADOW_KNIGHT" )
        elif pData.dwNeed_Class_Bit_Flag == 0x6008:
            strBuf = GetDisplayStringManager().GetString("DST_N_FIGHTER_DARK_SHADOW")
        elif pData.dwNeed_Class_Bit_Flag == 0x8000:
            strBuf = GetDisplayStringManager().GetString( "DST_DENDEN_HEALER" )
        elif pData.dwNeed_Class_Bit_Flag == 0x10000:
            strBuf = GetDisplayStringManager().GetString( "DST_POCO_SUMMONER" )
        elif pData.dwNeed_Class_Bit_Flag == 0x18010:
            strBuf = GetDisplayStringManager().GetString("DST_N_MYSTIC_DENDEN_POCO")
        elif pData.dwNeed_Class_Bit_Flag == 0x80:
            strBuf = GetDisplayStringManager().GetString( "DST_STREET_FIGHTER" )
        elif pData.dwNeed_Class_Bit_Flag == 0x100:
            strBuf = GetDisplayStringManager().GetString( "DST_SWORD_MASTER" )
        elif pData.dwNeed_Class_Bit_Flag == 0x181:
            strBuf = GetDisplayStringManager().GetString("DST_H_FIGHTER_STREET_SWORD")
        elif pData.dwNeed_Class_Bit_Flag == 0x200:
            strBuf = GetDisplayStringManager().GetString( "DST_CRANE_ROSHI" )
        elif pData.dwNeed_Class_Bit_Flag == 0x400:
            strBuf = GetDisplayStringManager().GetString( "DST_TURTLE_ROSHI" )
        elif pData.dwNeed_Class_Bit_Flag == 0x602:
            strBuf = GetDisplayStringManager().GetString("DST_H_MYSTIC_CRANE_TURTLE")
        elif pData.dwNeed_Class_Bit_Flag == 0x800:
            strBuf = GetDisplayStringManager().GetString( "DST_GUN_MANIA" )
        elif pData.dwNeed_Class_Bit_Flag == 0x1000:
            strBuf = GetDisplayStringManager().GetString( "DST_MECH_MANIA" )
        elif pData.dwNeed_Class_Bit_Flag == 0x40000:
            strBuf = GetDisplayStringManager().GetString( "DST_GRAND_MA" )
        elif pData.dwNeed_Class_Bit_Flag == 0x20000:
            strBuf = GetDisplayStringManager().GetString( "DST_ULTI_MA" )
        elif pData.dwNeed_Class_Bit_Flag == 0x60020:
            strBuf = GetDisplayStringManager().GetString("DST_M_MIGHTY_ULTI_GRAND")
        elif pData.dwNeed_Class_Bit_Flag == 0x80000:
            strBuf = GetDisplayStringManager().GetString( "DST_PLAS_MA" )
        elif pData.dwNeed_Class_Bit_Flag == 0x100000:
            strBuf = GetDisplayStringManager().GetString( "DST_KAR_MA" )
        elif pData.dwNeed_Class_Bit_Flag == 0x180040:
            strBuf = GetDisplayStringManager().GetString("DST_M_WONDER_PLAS_KAR")
        elif pData.dwNeed_Class_Bit_Flag == 0x6B:
            strBuf = GetDisplayStringManager().GetString("DST_ITEM_ALL_RACE_ENABLE_EQUIP_BUT_NMY")
        elif pData.dwNeed_Class_Bit_Flag == 0x29:
            strBuf = GetDisplayStringManager().GetString( "DST_ITEM_PHYSICAL_CLASS" )
        elif pData.dwNeed_Class_Bit_Flag == 0x42:
            strBuf = GetDisplayStringManager().GetString( "DST_ITEM_ENERGY_CLASS" )

        # Color specification according to wearing.
        if Dbo_CheckClass(pAvatarAttr.GetClass(), pData.dwNeed_Class_Bit_Flag):
            uiColor = INFOCOLOR_0
        else:
            uiColor = INFOCOLOR_5

        pString = WCHAR(GetDisplayStringManager().GetString("DST_ITEM_CAN_EQUIP"))
        pmdBox.Format("NeedClass", FONT_TEXT, COMP_TEXT_LEFT, uiColor, 0, False, pString, strBuf.c_str())

    if pData.dwEquip_Slot_Type_Bit_Flag != INVALID_WORD:
        strBuf: "str" = None
        flagSlotType = pData.dwEquip_Slot_Type_Bit_Flag

        if flagSlotType & EQUIP_SLOT_FLAG_HAND:
            strBuf += GetDisplayStringManager().GetString( "DST_EQUIP_SLOT_TYPE_HAND" )
            strBuf += L", "
        if flagSlotType & EQUIP_SLOT_FLAG_SUB_WEAPON:
            strBuf += GetDisplayStringManager().GetString( "DST_EQUIP_SLOT_TYPE_SUB_WEAPON" )
            strBuf += L", "
        if flagSlotType & EQUIP_SLOT_FLAG_JACKET:
            strBuf += GetDisplayStringManager().GetString( "DST_EQUIP_SLOT_TYPE_JACKET" )
            strBuf += L", "
        if flagSlotType & EQUIP_SLOT_FLAG_PANTS:
            strBuf += GetDisplayStringManager().GetString( "DST_EQUIP_SLOT_TYPE_PANTS" )
            strBuf += L", "
        if flagSlotType & EQUIP_SLOT_FLAG_BOOTS:
            strBuf += GetDisplayStringManager().GetString( "DST_EQUIP_SLOT_TYPE_BOOTS" )
            strBuf += L", "
        if flagSlotType & EQUIP_SLOT_FLAG_SCOUTER:
            strBuf += GetDisplayStringManager().GetString( "DST_EQUIP_SLOT_TYPE_SCOUTER" )
            strBuf += L", "
        if flagSlotType & EQUIP_SLOT_FLAG_QUEST:
            strBuf += GetDisplayStringManager().GetString("DST_EQUIP_SLOT_TYPE_QUEST")
            strBuf += L", "
        if flagSlotType & EQUIP_SLOT_FLAG_NECKLACE:
            strBuf += GetDisplayStringManager().GetString( "DST_EQUIP_SLOT_TYPE_NECKLACE" )
            strBuf += L", "
        if flagSlotType & EQUIP_SLOT_FLAG_EARRING_1 or flagSlotType & EQUIP_SLOT_FLAG_EARRING_2:
            strBuf += GetDisplayStringManager().GetString( "DST_EQUIP_SLOT_TYPE_EARRING" )
            strBuf += L", "
        if flagSlotType & EQUIP_SLOT_FLAG_RING_1 or flagSlotType & EQUIP_SLOT_FLAG_RING_2:
            strBuf += GetDisplayStringManager().GetString( "DST_EQUIP_SLOT_TYPE_RING" )
            strBuf += L", "
        if flagSlotType & EQUIP_SLOT_FLAG_COSTUME_SET:
            strBuf += GetDisplayStringManager().GetString("DST_EQUIP_SLOT_TYPE_DOGI")
            strBuf += L", "
        if flagSlotType & EQUIP_SLOT_FLAG_COSTUME_HAIR_STYLE:
            strBuf += GetDisplayStringManager().GetString("DST_EQUIP_SLOT_TYPE_HAIR")
            strBuf += L", "
        if flagSlotType & EQUIP_SLOT_FLAG_COSTUME_MASK:
            strBuf += GetDisplayStringManager().GetString("DST_EQUIP_SLOT_TYPE_ACCESSORY1")
            strBuf += L", "
        if flagSlotType & EQUIP_SLOT_FLAG_COSTUME_HAIR_ACCESSORY:
            strBuf += GetDisplayStringManager().GetString("DST_EQUIP_SLOT_TYPE_ACCESSORY2")
            strBuf += L", "
        if flagSlotType & EQUIP_SLOT_FLAG_COSTUME_BACK_ACCESSORY:
            strBuf += GetDisplayStringManager().GetString("DST_EQUIP_SLOT_TYPE_ACCESSORY3")
            strBuf += L", "

        sizeT = strBuf.find_last_of( ',' )
        strBuf.erase( sizeT )

        pString = GetDisplayStringManager().GetString( "DST_ITEM_EQUIP_SLOT_TEXT" )
        pmdBox.Format( "EquipSlot", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0, 0, False, pString, strBuf.c_str() )
        strBuf.clear()

def SetItemInfo_DogiBallEffect(self, pmdBox, pData, pAvatarAttr, pItemAttr) -> None:
    pString = None

    pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)

    if pItemAttr.GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_INSERT_BEAD:
        pString = WCHAR(GetDisplayStringManager().GetString("DST_ITEM_OPTION_SOCKET_EFFECT"))
        pmdBox.SetItem(pString, "RandomOptionSocketEffectTitle", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_14)

        pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)

        # TODO: SHOW ICON
        # CRectangle clientRec(pmdBox->GetPosition());
        #
        # CRectangle rec;
        # rec.SetRect(clientRec.left + INFOWND_POINT_MARGIN_X, pmdBox->GetHeight(), clientRec.right, 0);
        #
        # m_ppnlBeadSlot[0]->SetPosition(rec);
        # m_ppnlBeadSlot[0]->Show(true);

        pItemEnchantTable = API_GetTableContainer().GetItemEnchantTable()

        buf = [None] * 32  # was RwChar[32]
        for i in range(0, NTL_MAX_EFFECT_IN_ITEM):
            wstrText: "str" = None

            pItemEnchantData = sITEM_ENCHANT_TBLDAT(pItemEnchantTable.FindData(pItemAttr.GetOptionSet().GetRandomOptionIndex(6+i)))
            if pItemEnchantData:
                if GetSystemEffectData(pItemEnchantData.seTblidx, pItemAttr.GetOptionSet().aRandomOption[6 + i].optionValue, wstrText, pItemEnchantData.bSeType):
                    sprintf_s(buf, 32, "ItemRandomSocketOptionInfo%d", i)
                    pmdBox.SetItem(wstrText.c_str(), buf, FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_14, 26)


        pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)

        pString = WCHAR(GetDisplayStringManager().GetString("DST_ITEM_BEAD_DESTROY_TOOLTIP"))
        pmdBox.SetItem(pString, "BeadDestroyTooltip", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_9)
    else:
        pString = WCHAR(GetDisplayStringManager().GetString("DST_ITEM_OPTION_SOCKET_EFFECT"))
        pmdBox.SetItem(pString, "RandomOptionSocketEffectTitle", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_13)

        pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)

        # TODO: SHOW ICON
        # CRectangle clientRec(pmdBox->GetPosition());
        #
        # CRectangle rec;
        # rec.SetRect(clientRec.left + INFOWND_POINT_MARGIN_X, pmdBox->GetHeight(), clientRec.right, 0);
        #
        # m_ppnlBeadSlot[0]->SetPosition(rec);
        # m_ppnlBeadSlot[0]->Show(true);


        pString = WCHAR(GetDisplayStringManager().GetString("DST_ITEM_BEAD_NOT_REGISTED"))
        pmdBox.SetItem(pString, "BeadItemNotRegisted", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_13, 26)

    pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)

def SetItemInfo_SpecialClass(self, pmdBox, pData, pAvatarAttr) -> "RwBool":
    uiColor = 0
    pString = None
    wstrBuf: "str" = None
    bSpecialEffect = False

    if pData.byClass_Special != INVALID_BYTE or pData.byRace_Special != INVALID_BYTE:
        pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )

    # 특화클래스.
    if pData.byClass_Special != INVALID_BYTE:
        FlagClassSpecial = Logic_ConvertClassToClassFlag( pData.byClass_Special )

        if pAvatarAttr.GetRaceFlag() & FlagClassSpecial:
            bSpecialEffect = True
            uiColor = INFOCOLOR_7
        else:
            uiColor = INFOCOLOR_0

        pString = WCHAR( GetDisplayStringManager().GetString( "DST_ITEM_SPECIAL_CLASS" ) )
        pmdBox.SetItem( pString, "SpcialClass", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_3 )

        if FlagClassSpecial & PC_CLASS_FLAG_HUMAN_FIGHTER:
            wstrBuf += GetDisplayStringManager().GetString( "DST_HUMAN_FIGHTER" )
            wstrBuf += L", "
        if FlagClassSpecial & PC_CLASS_FLAG_HUMAN_MYSTIC:
            wstrBuf += GetDisplayStringManager().GetString( "DST_HUMAN_MYSTIC" )
            wstrBuf += L", "
        if FlagClassSpecial & PC_CLASS_FLAG_HUMAN_ENGINEER:
            wstrBuf += GetDisplayStringManager().GetString( "DST_ENGINEER" )
            wstrBuf += L", "
        if FlagClassSpecial & PC_CLASS_FLAG_STREET_FIGHTER:
            wstrBuf += GetDisplayStringManager().GetString( "DST_STREET_FIGHTER" )
            wstrBuf += L", "
        if FlagClassSpecial & PC_CLASS_FLAG_SWORD_MASTER:
            wstrBuf += GetDisplayStringManager().GetString( "DST_SWORD_MASTER" )
            wstrBuf += L", "
        if FlagClassSpecial & PC_CLASS_FLAG_CRANE_ROSHI:
            wstrBuf += GetDisplayStringManager().GetString( "DST_CRANE_ROSHI" )
            wstrBuf += L", "
        if FlagClassSpecial & PC_CLASS_FLAG_TURTLE_ROSHI:
            wstrBuf += GetDisplayStringManager().GetString( "DST_TURTLE_ROSHI" )
            wstrBuf += L", "
        if FlagClassSpecial & PC_CLASS_FLAG_GUN_MANIA:
            wstrBuf += GetDisplayStringManager().GetString( "DST_GUN_MANIA" )
            wstrBuf += L", "
        if FlagClassSpecial & PC_CLASS_FLAG_MECH_MANIA:
            wstrBuf += GetDisplayStringManager().GetString( "DST_MECH_MANIA" )
            wstrBuf += L", "
        if FlagClassSpecial & PC_CLASS_FLAG_NAMEK_FIGHTER:
            wstrBuf += GetDisplayStringManager().GetString( "DST_NAMEK_FIGHTER" )
            wstrBuf += L", "
        if FlagClassSpecial & PC_CLASS_FLAG_NAMEK_MYSTIC:
            wstrBuf += GetDisplayStringManager().GetString( "DST_NAMEK_MYSTIC" )
            wstrBuf += L", "
        if FlagClassSpecial & PC_CLASS_FLAG_DARK_WARRIOR:
            wstrBuf += GetDisplayStringManager().GetString( "DST_DARK_WARRIOR" )
            wstrBuf += L", "
        if FlagClassSpecial & PC_CLASS_FLAG_SHADOW_KNIGHT:
            wstrBuf += GetDisplayStringManager().GetString( "DST_SHADOW_KNIGHT" )
            wstrBuf += L", "
        if FlagClassSpecial & PC_CLASS_FLAG_POCO_SUMMONER:
            wstrBuf += GetDisplayStringManager().GetString( "DST_POCO_SUMMONER" )
            wstrBuf += L", "
        if FlagClassSpecial & PC_CLASS_FLAG_DENDEN_HEALER:
            wstrBuf += GetDisplayStringManager().GetString( "DST_DENDEN_HEALER" )
            wstrBuf += L", "
        if FlagClassSpecial & PC_CLASS_FLAG_MIGHTY_MAJIN:
            wstrBuf += GetDisplayStringManager().GetString( "DST_MIGHTY_MAJIN" )
            wstrBuf += L", "
        if FlagClassSpecial & PC_CLASS_FLAG_WONDER_MAJIN:
            wstrBuf += GetDisplayStringManager().GetString( "DST_WONDER_MAJIN" )
            wstrBuf += L", "
        if FlagClassSpecial & PC_CLASS_FLAG_GRAND_MA:
            wstrBuf += GetDisplayStringManager().GetString( "DST_GRAND_MA" )
            wstrBuf += L", "
        if FlagClassSpecial & PC_CLASS_FLAG_ULTI_MA:
            wstrBuf += GetDisplayStringManager().GetString( "DST_ULTI_MA" )
            wstrBuf += L", "
        if FlagClassSpecial & PC_CLASS_FLAG_PLAS_MA:
            wstrBuf += GetDisplayStringManager().GetString( "DST_PLAS_MA" )
            wstrBuf += L", "
        if FlagClassSpecial & PC_CLASS_FLAG_KAR_MA:
            wstrBuf += GetDisplayStringManager().GetString( "DST_KAR_MA" )
            wstrBuf += L", "

        sizeT = wstrBuf.find_last_of( ',' )
        wstrBuf.erase( sizeT )
        pString = WCHAR( wstrBuf.c_str() )
        pmdBox.SetItem( pString, "SpacialClassValue", FONT_TEXT, COMP_TEXT_LEFT, uiColor )
        wstrBuf.clear()

    if pData.byRace_Special != INVALID_BYTE:
        #RwUInt32 FlagRaceSpecial = Logic_ConvertRaceToClassFlag( pData->byRace_Special );

        #pString = const_cast<WCHAR*>( GetDisplayStringManager()->GetString( DST_ITEM_SPECIAL_CLASS ) );
        #pmdBox->SetItem( pString, "SpcialClass", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_3 );

        #if( FlagRaceSpecial & flagHuman )
        #{
        #	wstrBuf += GetDisplayStringManager()->GetString( DST_HUMAN );
        #	wstrBuf += L", ";
        #}
        #if( FlagRaceSpecial & flagNamek )
        #{
        #	wstrBuf += GetDisplayStringManager()->GetString( DST_NAMEK );
        #	wstrBuf += L", ";
        #}
        #if( FlagRaceSpecial & flagMajin )
        #{
        #	wstrBuf += GetDisplayStringManager()->GetString( DST_MAJIN );
        #	wstrBuf += L", ";
        #}

        #std::wstring::size_type sizeT = wstrBuf.find_last_of( ',' );
        #wstrBuf.erase( sizeT );
        #pString = const_cast<WCHAR*>( wstrBuf.c_str() );

        if pAvatarAttr.GetRace() == pData.byRace_Special:
            uiColor = INFOCOLOR_7
            bSpecialEffect = True
        else:
            uiColor = INFOCOLOR_0

        pString = WCHAR( GetDisplayStringManager().GetString( "DST_ITEM_SPECIAL_RACE" ) )
        pmdBox.SetItem( pString, "SpcialClass", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_3 )

        if pData.byRace_Special == RACE_HUMAN:
            pString = WCHAR( GetDisplayStringManager().GetString( "DST_HUMAN" ) )
        elif pData.byRace_Special == RACE_NAMEK:
            pString = WCHAR( GetDisplayStringManager().GetString( "DST_NAMEK" ) )
        elif pData.byRace_Special == RACE_MAJIN:
            pString = WCHAR( GetDisplayStringManager().GetString( "DST_MAJIN" ) )

        pmdBox.SetItem( pString, "SpacialClassValue", FONT_TEXT, COMP_TEXT_LEFT, uiColor )

    return bSpecialEffect

def SetItemInfo_Parameter(self, pmdBox, pData, byGrade) -> "VOID":
    if pData.wPhysical_Offence != INVALID_WORD or pData.wEnergy_Offence != INVALID_WORD or pData.wPhysical_Defence != INVALID_WORD or pData.wEnergy_Defence != INVALID_WORD or pData.wAttack_Speed_Rate != INVALID_WORD or pData.Use_Item_Tblidx != INVALID_TBLIDX:
        pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )
    else:
        return

    # Item Parameter
    pString = None
    pDiffString = GetDisplayStringManager().GetString( "DST_ITEM_DIFF_STATUS" )
    pTotalString = L"(%u)"

    if pData.wPhysical_Offence != INVALID_WORD:
        pString = WCHAR( GetDisplayStringManager().GetString( "DST_ITEM_PHYSICAL_OFFENCE" ) )

        if byGrade == 0:
            pmdBox.Format( "PhysicalOffence", FONT_TEXT, COMP_TEXT_LEFT, COLOR_NORMAL, 0, False, pString, pData.wPhysical_Offence )
        else:
            wBonusValue = Dbo_GetFinalOffence(pData.wPhysical_Offence, byGrade)
            pmdBox.Format( "PhysicalOffence", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_8, 0, False, pString, pData.wPhysical_Offence )
            pmdBox.Format( "PhysicalOffenceDiff", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_8, 5, True, pDiffString, wBonusValue - pData.wPhysical_Offence)
            pmdBox.Format("PhysicalOffenceTotal", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_8, 5, True, pTotalString, wBonusValue)
    if pData.wEnergy_Offence != INVALID_WORD:
        pString = WCHAR( GetDisplayStringManager().GetString( "DST_ITEM_ENERGY_OFFENCE" ) )

        if byGrade == 0:
            pmdBox.Format( "EnergyOffence", FONT_TEXT, COMP_TEXT_LEFT, COLOR_NORMAL, 0, False, pString, pData.wEnergy_Offence )
        else:
            wBonusValue = Dbo_GetFinalOffence(pData.wEnergy_Offence, byGrade)
            pmdBox.Format( "EnergyOffence", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_8, 0, False, pString, pData.wEnergy_Offence )
            pmdBox.Format( "EnergyOffenceDiff", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_8, 5, True, pDiffString, wBonusValue - pData.wEnergy_Offence)
            pmdBox.Format("EnergyOffenceTotal", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_8, 5, True, pTotalString, wBonusValue)
    if pData.wPhysical_Defence != INVALID_WORD:
        pString = WCHAR( GetDisplayStringManager().GetString( "DST_ITEM_PHYSICAL_DEFENCE" ) )

        if byGrade == 0:
            pmdBox.Format( "PhysicalDefence", FONT_TEXT, COMP_TEXT_LEFT, COLOR_NORMAL, 0, False, pString, pData.wPhysical_Defence )
        else:
            wBonusValue = Dbo_GetFinalDefence(pData.wPhysical_Defence, byGrade)
            pmdBox.Format( "PhysicalDefence", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_8, 0, False, pString, pData.wPhysical_Defence )
            pmdBox.Format( "PhysicalDefenceDiff", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_8, 5, True, pDiffString, wBonusValue - pData.wPhysical_Defence)
            pmdBox.Format("PhysicalDefenceTotal", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_8, 5, True, pTotalString, wBonusValue)
    if pData.wEnergy_Defence != INVALID_WORD:
        pString = WCHAR( GetDisplayStringManager().GetString( "DST_ITEM_ENERGY_DEFENCE" ) )

        if byGrade == 0:
            pmdBox.Format( "EnergyDefence", FONT_TEXT, COMP_TEXT_LEFT, COLOR_NORMAL, 0, False, pString, pData.wEnergy_Defence )
        else:
            wBonusValue = Dbo_GetFinalDefence(pData.wEnergy_Defence, byGrade)
            pmdBox.Format( "EnergyDefence", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_8, 0, False, pString, pData.wEnergy_Defence )
            pmdBox.Format( "EnergyDefenceDiff", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_8, 5, True, pDiffString, wBonusValue - pData.wEnergy_Defence)
            pmdBox.Format("EnergyDefenceTotal", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_8, 5, True, pTotalString, wBonusValue)
    # if( pData->fAttack_Range_Bonus != INVALID_FLOAT && pData->fAttack_Range_Bonus >= 0.0f )
    # {
    # if( pData->fAttack_Range_Bonus == 0.0f )
    # {
    # pmdBox->SetItem( GetDisplayStringManager()->GetString( "DST_ITEM_CLOSE_ATTACK_RANGE" ), "AttackRange", FONT_TEXT, COMP_TEXT_LEFT, COLOR_NORMAL );
    # }
    # else if( pData->fAttack_Range_Bonus > 0.0f )
    # {
    # pString = const_cast<WCHAR*>( GetDisplayStringManager()->GetString( "DST_ITEM_ATTACK_RANGE" ) );
    # pmdBox->Format( "AttackRange", FONT_TEXT, COMP_TEXT_LEFT, COLOR_NORMAL, 0, FALSE, pString, (RwInt32)pData->fAttack_Range_Bonus );
    # }
    # }
    if pData.wAttack_Speed_Rate != INVALID_WORD:
        pString = WCHAR( GetDisplayStringManager().GetString( "DST_ITEM_ATTACK_SPEED" ) )
        pmdBox.Format( "AttackSpeed", FONT_TEXT, COMP_TEXT_LEFT, COLOR_NORMAL, 0, False, pString, pData.wAttack_Speed_Rate )
    if pData.Use_Item_Tblidx != INVALID_TBLIDX:
        pUseItemTable = API_GetTableContainer().GetUseItemTable()
        pUseItemData = sUSE_ITEM_TBLDAT( pUseItemTable.FindData( pData.Use_Item_Tblidx ) )
        buf = [None] * 32  # was RwChar[32]

        if not pUseItemData:
            if Logic_IsUIDevInfoVisible():
                sprintf_s( buf, 32, "UserItemTableId %u Error", pData.Use_Item_Tblidx )
                pmdBox.Format( buf, FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_5, 0, False, L"There's no UsetItemTblID %u", pData.Use_Item_Tblidx )
            return

        for i in range(0, NTL_MAX_EFFECT_IN_ITEM):
            wstrText: "str" = None

            if GetSystemEffectData( pUseItemData.aSystem_Effect[i], pUseItemData.aSystem_Effect_Value[i], wstrText, pUseItemData.abySystem_Effect_Type[i] ):
                sprintf_s( buf, 32, "UseItem%d", i )
                pmdBox.SetItem( wstrText.c_str(), buf, FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0 )

                if pUseItemData.dwKeepTimeInMilliSecs:
                    pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_DURATIONTIME" ) )

                    sprintf_s( buf, 32, "UseItemKeepTime%d", i )
                    m_pmdBox.Format( buf, FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0, 0, False, pString, Logic_GetTimeString( pUseItemData.dwKeepTimeInMilliSecs / 1000.0 ) )

def SetItemInfo_SpecialEffect(self, pmdBox) -> "VOID":
    pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )

    pString = WCHAR( GetDisplayStringManager().GetString( "DST_ITEM_SPECIAL_EFFECT" ) )
    pmdBox.SetItem( pString, "SPecialEffectTitle", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_7 )

def SetItemInfo_Option(self, pmdBox, pData, uiOptionTblIdx, bShowTitle, bBlankLine, nOrder=0 */, uiColor=INFOCOLOR_7 */) -> "RwBool":
    if uiOptionTblIdx == INVALID_TBLIDX:
        return True

    # Item Option
    #RwUInt32 uiColor = 0;
    pString = None
    buf = [None] * 32  # was RwChar[32]

    pItemOptionTable = API_GetTableContainer().GetItemOptionTable()
    pItemOptionData = sITEM_OPTION_TBLDAT( pItemOptionTable.FindData( uiOptionTblIdx ) )
    if not pItemOptionData:
        if Logic_IsUIDevInfoVisible():
            sprintf_s( buf, 32, "OptionIdError%d", nOrder )
            pmdBox.Format( buf, FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_5, 0, False, L"Invalid OptionTbl Index ( %u )", uiOptionTblIdx )
        return True

    if bBlankLine:
        pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )

    if bShowTitle:
        sprintf_s( buf, 32, "OptionEffectTitle%d", nOrder )
        pString = WCHAR( GetDisplayStringManager().GetString( "DST_ITEM_OPTION_EFFECT" ) )
        pmdBox.SetItem( pString, buf, FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_7 )

    #uiColor = Logic_GetItemRankColor( pItemOptionData->byOption_Rank );
    #uiColor = INFOCOLOR_7;

    for i in range(0, NTL_MAX_SYSTEM_EFFECT_COUNT):
        wstrText: "str" = None

        if GetSystemEffectData( pItemOptionData.system_Effect[i], pItemOptionData.nValue[i], wstrText, pItemOptionData.bAppliedInPercent[i] ):
            sprintf_s( buf, 32, "%doptionvalue%d", nOrder, i )
            pmdBox.SetItem( wstrText.c_str(), buf, FONT_TEXT, COMP_TEXT_LEFT, uiColor )

    return False

def SetItemInfo_RandomOption(self, pmdBox, pData, pItemOptionSet, bShowTitle, bBlankLine, nOrder=0 */, uiColor=INFOCOLOR_7 */) -> "RwBool":
    if pItemOptionSet == None:
        return False

    if pItemOptionSet.GetRandomOptionIndex(0) == INVALID_WORD:
        return False

    # Item Option
    #RwUInt32 uiColor = 0;
    pString = None
    buf = [None] * 32  # was RwChar[32]

    pItemOptionTable = API_GetTableContainer().GetItemOptionTable()
    pItemEnchantTable = API_GetTableContainer().GetItemEnchantTable()

    # if (!sub_DA6C00(v9[384]) && !sub_DA6C10(v9[384]) && !sub_DA6C20(v9[384]))
    # {
    # if (*(_BYTE *)(v47 + 188) & 0x20)
    # {
    # pmdBox->SetBlankLine(INFOWND_BLANKLINE_HEIGHT);
    # v10 = sub_463A10(0, (int)v9, a4);
    # v11 = (const __m128i *)GetString((int)v10, (int)v9, "DST_ITEM_OPTION_SOCKET_EFFECT", 0);
    # sub_72B730(a2, v11, (const __m128i *)"RandomOptionSocketEffectTitle", 0, 4, (int)&off_C1B8A7, 0, 0);
    # pmdBox->SetBlankLine(INFOWND_BLANKLINE_HEIGHT);
    # v44 = sub_72BA80(a2);
    # }
    # return 1;
    # }

    if bBlankLine:
        pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)

    # if (bShowTitle && ())
    # {
    # sprintf_s(buf, 32, "RandomOptionEffectTitle", nOrder);
    # pString = const_cast<WCHAR*>(GetDisplayStringManager()->GetString("DST_ITEM_OPTION_EFFECT"));
    # pmdBox->SetItem(pString, buf, FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_7);
    # }

    #uiColor = Logic_GetItemRankColor( pItemOptionData->byOption_Rank );
    #uiColor = INFOCOLOR_7;


    #random option
    for i in range(0, NTL_MAX_SYSTEM_EFFECT_COUNT):
        if pItemOptionSet.GetRandomOptionIndex(i) != INVALID_WORD:
            pItemEnchantData = sITEM_ENCHANT_TBLDAT(pItemEnchantTable.FindData(pItemOptionSet.GetRandomOptionIndex(i)))
            if pItemEnchantData:
                wstrText: "str" = None

                if GetSystemEffectData(pItemEnchantData.seTblidx, pItemOptionSet.GetRandomOptionValue(i), wstrText, pItemEnchantData.bSeType):
                    sprintf_s(buf, 32, "%doptionvalue%d", nOrder, i)
                    pmdBox.SetItem(wstrText.c_str(), buf, FONT_TEXT, COMP_TEXT_LEFT, uiColor)
        else:
            break

    return True


def SetItemInfo_Durablity(self, pmdBox, ucCurDur, ucMaxDur, bJustMaxDurablity=False */) -> "VOID":
    if ucMaxDur == INVALID_BYTE:
        return

    uiColor = 0
    pString = None

    pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )

    # Durability
    fDurability = ucCurDur / ucMaxDur

    if fDurability > ITEM_DURATION_WARNING:
        uiColor = INFOCOLOR_0
    elif fDurability > 0.0:
        uiColor = INFOCOLOR_7
    else:
        uiColor = INFOCOLOR_5

    if bJustMaxDurablity:
        pString = WCHAR( GetDisplayStringManager().GetString( "DST_ITEM_JUST_DURABILITY" ) )
        pmdBox.Format( "Durability", FONT_TEXT, COMP_TEXT_LEFT, uiColor, 0, False, pString, ucMaxDur )
    else:
        pString = WCHAR( GetDisplayStringManager().GetString( "DST_ITEM_DURABILITY" ) )
        pmdBox.Format( "Durability", FONT_TEXT, COMP_TEXT_LEFT, uiColor, 0, False, pString, ucCurDur, ucMaxDur )

def SetItemInfo_Weight(self, pmdBox, pData) -> "VOID":
    # only equipment has a weight
    if not pData or pData.dwWeight == 0:
        return

    pmdBox.Format( "Weight", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0, 0, False, GetDisplayStringManager().GetString( "DST_LIMIT_WEIGHTCURRENTDATA" ), pData.dwWeight )

def SetItemInfo_SetItem(self, pmdBox, pData, pAvatar) -> "VOID":
    @dataclass  # was a struct
    class stSETITEMDATA:
        enum STATE { eFLAG_STATE_GET = 0x01,
        eFLAG_STATE_EQUIP = 0x02 }

        def __init__(self, arg1):
            tblidx = INVALID_TBLIDX
            flagState = 0x00

        self.tblidx: "RwUInt32" = None
        self.flagState: "RwUInt32" = None

    if pData.set_Item_Tblidx == INVALID_TBLIDX:
        return

    # Set Item Option
    buf = [None] * 32  # was RwChar[32]
    uiColor = 0
    stSetItemList = [None] * NTL_MAX_SET_ITEM_COUNT  # was stSETITEMDATA[NTL_MAX_SET_ITEM_COUNT]

    pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )

    pSetItemTable = API_GetTableContainer().GetSetItemTable()
    pSetItemData = sSET_ITEM_TBLDAT( pSetItemTable.FindData( pData.set_Item_Tblidx ) )

    if not pSetItemData:
        if Logic_IsUIDevInfoVisible():
            pmdBox.Format( "SetItemInfoError", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_5, 0, False, L"There is no SetItemTblID %u", pData.set_Item_Tblidx )

        return

    for i in range(0, NTL_MAX_SET_ITEM_COUNT):
        stSetItemList[i].tblidx = pSetItemData.aItemTblidx[i]

    # 소지품 체크
    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()

    for i in range(0, NTL_MAX_BAGSLOT_COUNT):
        if pInventory.GetBagItem( i ) != INVALID_SERIAL_ID:
            pBagItem = CNtlSobItem( GetNtlSobManager().GetSobObject( pInventory.GetBagItem( i ) ) )

            if pBagItem:
                for j in range(0, pBagItem.GetChildNum()):
                    pItem = CNtlSobItem( GetNtlSobManager().GetSobObject( pBagItem.GetChildSerial( j ) ) )

                    if pItem:
                        pItemAttr = CNtlSobItemAttr( pItem.GetSobAttr() )

                        if pItemAttr.IsNeedToIdentify():
                            continue

                        pItemData = pItemAttr.GetItemTbl()

                        for k in range(0, NTL_MAX_SET_ITEM_COUNT):
                            if stSetItemList[k].tblidx == pItemData.tblidx:
                                stSetItemList[k].flagState |= stSETITEMDATA.eFLAG_STATE_GET

    # 장비품 체크
    for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
        for j in range(EQUIP_SLOT_TYPE_JACKET, EQUIP_SLOT_TYPE_BOOTS + 1):
            pItem = CNtlSobItem( GetNtlSobManager().GetSobObject( pInventory.GetEquipItem( i ) ) )

            if pItem:
                pItemAttr = CNtlSobItemAttr( pItem.GetSobAttr() )
                pItemData = pItemAttr.GetItemTbl()

                for k in range(0, NTL_MAX_SET_ITEM_COUNT):
                    if stSetItemList[k].tblidx == pItemData.tblidx:
                        stSetItemList[k].flagState |= stSETITEMDATA.eFLAG_STATE_EQUIP | stSETITEMDATA.eFLAG_STATE_GET

    # 출력
    nEquipCount = 0

    for i in range(0, NTL_MAX_SET_ITEM_COUNT):
        if stSetItemList[i].tblidx != INVALID_TBLIDX:
            sprintf_s( buf, "%dsetitem", i )

            if stSetItemList[i].flagState & stSETITEMDATA.eFLAG_STATE_EQUIP:
                uiColor = INFOCOLOR_7
            else:
                uiColor = INFOCOLOR_9

            if stSetItemList[i].flagState & stSETITEMDATA.eFLAG_STATE_EQUIP:
                nEquipCount += 1

            pItemTable = API_GetTableContainer().GetItemTable()
            pItemData = sITEM_TBLDAT( pItemTable.FindData( stSetItemList[i].tblidx ) )

            pmdBox.SetItem( API_GetTableContainer().GetTextAllTable().GetItemTbl().GetText( pItemData.Name ).c_str(), buf, FONT_TEXT, COMP_TEXT_LEFT, uiColor )

    match nEquipCount:
        case 2:
            SetItemInfo_Option( pmdBox, pData, pSetItemData.semiSetOption, False, True, 3, INFOCOLOR_7 )
        SetItemInfo_Option( pmdBox, pData, pSetItemData.fullSetOption, False, False, 4, INFOCOLOR_9 ); break
        case 3:
            SetItemInfo_Option( pmdBox, pData, pSetItemData.semiSetOption, False, True, 3, INFOCOLOR_7 )
        SetItemInfo_Option( pmdBox, pData, pSetItemData.fullSetOption, False, False, 4, INFOCOLOR_7 ); break
        case _:
            SetItemInfo_Option( pmdBox, pData, pSetItemData.semiSetOption, False, True, 3, INFOCOLOR_9 )
        SetItemInfo_Option( pmdBox, pData, pSetItemData.fullSetOption, False, False, 4, INFOCOLOR_9 ); break

def SetItemInfo_LimitState(self, pmdBox, pData, pSobItemAttr=None */, pItemProfile=None */) -> "BOOL":
    # Limits
    bSell = False
    bUserTrade = False
    bSaveWareHouse = False
    bSaveCommonWareHouse = False
    bTimeLimitItem = False
    bCanDiscard = False

    byRestrictType = pData.byRestrictType
    byRestrictState = ITEM_RESTRICT_STATE_TYPE_NONE

    if pSobItemAttr:
        bSell = Logic_IsCanSellItem( pSobItemAttr )
        bUserTrade = Logic_IsCanUserTradeItem( pSobItemAttr )
        bSaveWareHouse = Logic_IsCanSaveWarehouse( pSobItemAttr )
        bSaveCommonWareHouse = Logic_IsCanSaveCommonWarehouse( pSobItemAttr )
        bTimeLimitItem = Logic_IsTimeLimitItem( pSobItemAttr )
        bCanDiscard = Logic_IsCanDiscardItem(pSobItemAttr)

        byRestrictState = pSobItemAttr.GetRestrictState()
    elif pItemProfile:
        bSell = Logic_IsCanSellItem( pItemProfile )
        bUserTrade = Logic_IsCanUserTradeItem( pItemProfile )
        bSaveWareHouse = Logic_IsCanSaveWarehouse( pItemProfile )
        bSaveCommonWareHouse = Logic_IsCanSaveCommonWarehouse( pItemProfile )
        bTimeLimitItem = Logic_IsTimeLimitItem( pItemProfile )
        bCanDiscard = Logic_IsCanDiscardItem(pItemProfile)

        byRestrictState = pItemProfile.byRestrictState
    else:
        bSell = Logic_IsCanSellItem( pData )
        bUserTrade = Logic_IsCanUserTradeItem( pData )
        bSaveWareHouse = Logic_IsCanSaveWarehouse( pData )
        bSaveCommonWareHouse = Logic_IsCanSaveCommonWarehouse( pData )
        bCanDiscard = Logic_IsCanDiscardItem(pData)

    if not bSell or not bUserTrade or not bSaveWareHouse or not bSaveCommonWareHouse or bTimeLimitItem or not bCanDiscard or byRestrictType != ITEM_RESTRICT_TYPE_NONE or byRestrictState != ITEM_RESTRICT_STATE_TYPE_NONE:
        pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )
    else:
        return False

    pText = None

    if bTimeLimitItem:
        # date of use
        if pSobItemAttr:
            if pSobItemAttr.GetDurationType():
                pmdBox.SetItem(GetDisplayStringManager().GetString("DST_COMMERCIAL_USE_TERM_LIMITED_ITEM_DURATION"), "TimeLimit", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_5)
                pmdBox.SetItem(Logic_GetTimeTotalString(pData.dwUseDurationMax), "TimeOriginalLimit", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_5)


                timeRemain = pSobItemAttr.GetRemainTime()

                if timeRemain > 0:
                    pmdBox.Format( "TimeLimit_remain", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_5, 0, False, GetDisplayStringManager().GetString( "DST_COMMERCIAL_USE_TERM_LIMETED_ITEM_INFO" ), Logic_GetTimeRemainString(timeRemain))
                else:
                    pmdBox.SetItem( GetDisplayStringManager().GetString( "DST_COMMERCIAL_USE_TERM_LIMITED_ITEM_EXPIRED_INFO" ), "TimeLimit_expired", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_5 )

    if byRestrictType or byRestrictState:
        wchRestriction = [None] * 124  # was WCHAR[124]

        if byRestrictState == ITEM_RESTRICT_STATE_TYPE_SEAL:  # check if item is sealed
            swprintf_s(wchRestriction, L"%s%s%s", Logic_GetItemRestrictionString(byRestrictState), GetDisplayStringManager().GetString("DST_REVERTED_ACTIVATE"), GetDisplayStringManager().GetString("DST_SEALING_MODE"))

            pmdBox.SetItem(wchRestriction, "Reverted", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_5)
        elif byRestrictState != ITEM_RESTRICT_STATE_TYPE_NONE:  # check if restriction active
            swprintf_s(wchRestriction, L"%s%s", Logic_GetItemRestrictionString(byRestrictState), GetDisplayStringManager().GetString("DST_REVERTED_ACTIVATE"))

            pmdBox.SetItem(wchRestriction, "Reverted", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_5)
        else:  # no restriction active.. show default restriction
            pmdBox.SetItem(Logic_GetItemRestrictionTypeString(byRestrictType), "Reverted", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_5)

    pUseItemData = sUSE_ITEM_TBLDAT(API_GetTableContainer().GetUseItemTable().FindData(pData.Use_Item_Tblidx))
    if pUseItemData and pUseItemData.dwUse_Restriction_Rule_Bit_Flag:
        pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)

        bHasRank = False
        wchRestrictionRule = [None] * 10  # was CHAR[10]

        for i in range(0, GAMERULE_TYPE_COUNT):
            if i != GAMERULE_MUDOSA and (i <= GAMERULE_TUTORIAL or i > GAMERULE_TEINKAICHIBUDOKAI) or not bHasRank:
                if BIT_FLAG_TEST(MAKE_BIT_FLAG(i), pUseItemData.dwUse_Restriction_Rule_Bit_Flag):
                    sprintf_s(wchRestrictionRule, "bufrest%i", i)
                    pmdBox.SetItem(Logic_GetItemWorldRuleRestrictionString(i), wchRestrictionRule, FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_2)
                if i == GAMERULE_MUDOSA or i >= GAMERULE_MINORMATCH and i <= GAMERULE_TEINKAICHIBUDOKAI:
                    bHasRank = True

        pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)

    if not bSell:
        pText = GetDisplayStringManager().GetString( "DST_ITEM_LIMITED_SELL" )
        pmdBox.SetItem( pText, "SellLimit", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_5 )

    if not bCanDiscard:
        pText = GetDisplayStringManager().GetString("DST_ITEM_LIMITED_DELETE")
        pmdBox.SetItem(pText, "CanDelete", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_5)

    if not bUserTrade:
        pText = GetDisplayStringManager().GetString( "DST_ITEM_LIMITED_USER_TRADE" )
        pmdBox.SetItem( pText, "UserTradeLimit", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_5 )

    if not bSaveWareHouse:
        pText = GetDisplayStringManager().GetString( "DST_ITEM_LIMITED_STORE_WAREHOUSE" )
        pmdBox.SetItem( pText, "SaveWareHouseLimit", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_5 )

    if not bSaveCommonWareHouse:
        pText = GetDisplayStringManager().GetString( "DST_ITEM_LIMITED_STORE_COMMON_WAREHOUSE" )
        pmdBox.SetItem( pText, "SaveCommonWareHouseLimit", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_5 )

    return True

def SetItemInfo_SellPrice(self, pmdBox, pData, byStackCount) -> "VOID":
    m_pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )

    awcBuffer = [None] * 64  # was WCHAR[64]
    swprintf_s(awcBuffer, 64, GetDisplayStringManager().GetString("DST_ITEM_SELL_COST"), Logic_FormatZeni(byStackCount * pData.dwSell_Price))
    pmdBox.SetItem(awcBuffer, "SellCost", FONT_TEXT, COMP_TEXT_LEFT, COLOR_ITEM_COST)

def SetItemInfo_RepairCost(self, pmdBox, pData, byCurDur, byMaxDur) -> "VOID":
    pString: "WCHAR" = None

    fDurRatio = byCurDur / byMaxDur

    if fDurRatio < 1.0:
        pString = WCHAR( GetDisplayStringManager().GetString( "DST_ITEM_REPAIR_COST" ) )
        uiRepairPay = Dbo_GetRepairPay(pData.dwCost, byMaxDur, byCurDur)

        pmdBox.Format( "RepairCost", FONT_TEXT, COMP_TEXT_LEFT, COLOR_ITEM_COST, 0, False, pString, uiRepairPay )

def SetItemInfo_StackCount(self, pmdBox, byStackCount, byMaxStackCount, bNewLine) -> "VOID":
    if byMaxStackCount > 1:
        if bNewLine == False:
            m_pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)

        pmdBox.Format("StackCountInfo", FONT_TEXT, COMP_TEXT_RIGHT, INFOCOLOR_1, 10, bNewLine, "%d / %d", byStackCount, byMaxStackCount)

# SKILL SUB /////////////////////////////////////////////////////////////////////////////////////////////////////////////
def SetSkillInfo_NameGradeClass(self, pData, bLearned) -> "VOID":
    pSkillText = API_GetTableContainer().GetTextAllTable().GetSkillTbl()

    uiColor = bLearned ? INFOCOLOR_2 : INFOCOLOR_1
    pString = None

    # 이름
    m_pmdBox.SetItem( pSkillText.GetText( pData.Skill_Name ).c_str(), "SkillName", FONT_TITLE, COMP_TEXT_LEFT, uiColor )

    # 등급
    pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_GRADE" ) )
    m_pmdBox.Format( "SkillGrade", FONT_TEXT, COMP_TEXT_RIGHT, uiColor, 10, True, pString, pData.bySkill_Grade )

    m_pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)
    m_pmdBox.Format("Tblidx", FONT_TEXT, COMP_TEXT_LEFT, RGB(255, 218, 75), 0, False, L"tblidx:%u", pData.tblidx)

    # 종류
    m_pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )
    if pData.bySkill_Class == NTL_SKILL_CLASS_PASSIVE:
        pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_TYPE_PASSIVE" ) )
        uiColor = INFOCOLOR_4
    elif pData.bySkill_Class == NTL_SKILL_CLASS_ACTIVE:
        pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_TYPE_ACTIVE" ) )
        uiColor = INFOCOLOR_3
    elif pData.bySkill_Class == NTL_SKILL_CLASS_HTB:
        pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_TYPE_HTB" ) )
        uiColor = INFOCOLOR_6

    m_pmdBox.SetItem( pString, "SkillClass", FONT_TEXT, COMP_TEXT_CENTER, uiColor, 0 )

    # Note
    if pData.Note != INVALID_TBLIDX:
        m_pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )
        m_pmdBox.SetItem( pSkillText.GetText( pData.Note ).c_str(), "SkillNote", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0 )

    # 필요장착
    if pData.byRequire_Item_Type != INVALID_BYTE:
        pFormatString = GetDisplayStringManager().GetString( "DST_SKILL_MUST_EQUIP_ITEM" )
        pFormatData = GetDisplayStringManager().GetString(Logic_GetItemTypeName(pData.byRequire_Item_Type))

        m_pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )
        m_pmdBox.Format( "SkillItemLimit", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_5, 0, False, pFormatString, pFormatData )

def SetSkillInfo_LearnCondition(self, pData, bGray) -> "VOID":
    pString = None
    pSkillText = API_GetTableContainer().GetTextAllTable().GetSkillTbl()
    pSkillTable = API_GetTableContainer().GetSkillTable()

    if pData.byRequire_Train_Level == INVALID_BYTE and pData.uiRequire_Skill_Tblidx_Min_1 == INVALID_TBLIDX:
        return

    uiColor = bGray ? INFOCOLOR_9 : INFOCOLOR_2

    m_pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )

    pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_NEED_TEXT" ) )
    m_pmdBox.SetItem( pString, "NeedText", FONT_TEXT, COMP_TEXT_LEFT, uiColor )

    if pData.byRequire_Train_Level != INVALID_BYTE:
        pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_NEED_LEVEL" ) )
        m_pmdBox.Format( "RequreLevel", FONT_TEXT, COMP_TEXT_RIGHT, uiColor, 0, False, pString, pData.byRequire_Train_Level )

    if pData.uiRequire_Skill_Tblidx_Min_1 != INVALID_TBLIDX:
        pRequreSkillData = sSKILL_TBLDAT( pSkillTable.FindData( pData.uiRequire_Skill_Tblidx_Min_1 ) )
        NTL_ASSERT( pRequreSkillData, "CInfoWindowGui::SetSkillInfo_LearnCondition : SkillIdx( " << pData.byRequire_Train_Level << " ) Does not exist." )

        if pRequreSkillData:
            if pRequreSkillData.dwNextSkillTblidx != INVALID_TBLIDX:
                pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_NEED_SKILL" ) )
                m_pmdBox.Format( "RequreSkill1", FONT_TEXT, COMP_TEXT_RIGHT, uiColor, 0, False, pString, pSkillText.GetText( pRequreSkillData.Skill_Name ).c_str(), pRequreSkillData.bySkill_Grade )
            else:
                pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_NEED_MASTERSKILL" ) )
                m_pmdBox.Format( "RequreSkill1", FONT_TEXT, COMP_TEXT_RIGHT, uiColor, 0, False, pString, pSkillText.GetText( pRequreSkillData.Skill_Name ).c_str() )

    if pData.uiRequire_Skill_Tblidx_Min_2 != INVALID_TBLIDX:
        pRequreSkillData = sSKILL_TBLDAT( pSkillTable.FindData( pData.uiRequire_Skill_Tblidx_Min_2 ) )
        NTL_ASSERT( pRequreSkillData, "CInfoWindowGui::SetSkillInfo_LearnCondition : SkillIdx( " << pData.byRequire_Train_Level << " ) Does not exist" )

        if pRequreSkillData:
            if pRequreSkillData.dwNextSkillTblidx != INVALID_TBLIDX:
                pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_NEED_SKILL" ) )
                m_pmdBox.Format( "RequreSkill2", FONT_TEXT, COMP_TEXT_RIGHT, uiColor, 0, False, pString, pSkillText.GetText( pRequreSkillData.Skill_Name ).c_str(), pRequreSkillData.bySkill_Grade )
            else:
                pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_NEED_MASTERSKILL" ) )
                m_pmdBox.Format( "RequreSkill2", FONT_TEXT, COMP_TEXT_RIGHT, uiColor, 0, False, pString, pSkillText.GetText( pRequreSkillData.Skill_Name ).c_str() )

def SetSkillInfo_UseCondition(self, pData, pBaseData, bGrayed=False */, pSkill=None */) -> "VOID":
    uiColor = INFOCOLOR_9
    pString = None
    strItemName: "str" = None
    pAttr = None

    if pSkill:
        pAttr = CNtlSobSkillAttr( pSkill.GetSobAttr() )

    if pBaseData.dwRequire_LP or pBaseData.wRequire_EP or pBaseData.dwRequire_VP:
        m_pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )

    if pBaseData.dwRequire_LP:
        strItemName = "RequireLP"

        if not bGrayed:
            uiColor = INFOCOLOR_5
        else:
            uiColor = INFOCOLOR_9
            strItemName += "Grayed"

        pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_LP_CONSUMPTION" ) )
        m_pmdBox.Format( strItemName.c_str(), FONT_TEXT, COMP_TEXT_LEFT, uiColor, 0, False, pString, pData.dwRequire_LP )

    if pBaseData.wRequire_EP:
        strItemName = "RequireEP"

        if not bGrayed:
            uiColor = INFOCOLOR_3
        else:
            uiColor = INFOCOLOR_9
            strItemName += "Grayed"

        pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_EP_CONSUMPTION" ) )
        fRequredEP = pData.wRequire_EP

        if pSkill:
            pActor = CNtlSobActor( GetNtlSobManager().GetSobObject( pSkill.GetOwnerID() ) )
            fRequredEP *= Logic_GetRequiredEPFactor( pActor )
            uiColor = GetGuiFuntor().ColorDecisionF( pAttr.GetBaseSkillTbl().wRequire_EP, fRequredEP, CGuiFunctor.SMALL_IS_GOOD, uiColor )

        m_pmdBox.Format( strItemName.c_str(), FONT_TEXT, COMP_TEXT_LEFT, uiColor, 0, False, pString, fRequredEP )

    if pBaseData.dwRequire_VP:
        strItemName = "RequireVP"

        if not bGrayed:
            uiColor = INFOCOLOR_2
        else:
            uiColor = INFOCOLOR_9
            strItemName += "Grayed"

        pString = WCHAR(GetDisplayStringManager().GetString("DST_MASCOTEX_SKILL_VP_CONSUMPTION"))
        m_pmdBox.Format(strItemName.c_str(), FONT_TEXT, COMP_TEXT_LEFT, uiColor, 0, False, pString, pBaseData.dwRequire_VP)

    if pAttr:
        pString = None

        if pAttr.m_bRPBonusAutoMode:
            match pAttr.m_byRPBonusType:
                case DBO_RP_BONUS_TYPE_KNOCKDOWN:
                    pString = WCHAR( GetDisplayStringManager().GetString( "DST_INFOWND_RPBONUS_KNOCKDOWN" ) )
                break
                case DBO_RP_BONUS_TYPE_RESULT_PLUS:
                    # case DBO_RP_BONUS_TYPE_RESULT_PERCENT:
                    pString = WCHAR( GetDisplayStringManager().GetString( "DST_INFOWND_RPBONUS_POWER" ) )
                break
                case DBO_RP_BONUS_TYPE_KEEP_TIME_PLUS:
                    pString = WCHAR( GetDisplayStringManager().GetString( "DST_INFOWND_RPBONUS_KEEPTIME" ) )
                break
                case DBO_RP_BONUS_TYPE_CASTING_TIME_MINUS:
                    pString = WCHAR( GetDisplayStringManager().GetString( "DST_INFOWND_RPBONUS_CASTTIME" ) )
                break
                case DBO_RP_BONUS_TYPE_COOL_TIME_MINUS:
                    pString = WCHAR( GetDisplayStringManager().GetString( "DST_INFOWND_RPBONUS_COOLTIME" ) )
                break
                case DBO_RP_BONUS_TYPE_EP_MINUS:
                    pString = WCHAR( GetDisplayStringManager().GetString( "DST_INFOWND_RPBONUS_EP" ) )
                break
                case DBO_RP_BONUS_TYPE_INVALID:
                    pString = WCHAR( GetDisplayStringManager().GetString( "DST_INFOWND_RPBONUS_USE" ) )
                break

        if pString:
            m_pmdBox.SetItem( pString, "RpBonusType", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_6, 0, False )

def SetSkillInfo_EffectData(self, pData, uiColor, nOrder=0 */, pSkill=None */) -> "VOID":
    pSystemEffectTable = API_GetTableContainer().GetSystemEffectTable()
    buf = [None] * 32  # was RwChar[32]
    uiFinalColor = uiColor
    pFinalColor = None

    if pData.skill_Effect[0] != INVALID_TBLIDX:
        m_pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )

    for i in range(0, NTL_MAX_EFFECT_IN_SKILL):
        wstrText: "str" = None
        fSkillEffectValue = pData.aSkill_Effect_Value[i]

        if pSkill:
            if pData.skill_Effect[i] == INVALID_TBLIDX:
                continue
            pSystemEffectData = sSYSTEM_EFFECT_TBLDAT( pSystemEffectTable.FindData( pData.skill_Effect[i] ) )

            if pSystemEffectData:
                pAttr = CNtlSobSkillAttr( pSkill.GetSobAttr() )

                if pSystemEffectData.byActive_Effect_Type == SKILL_ACTIVE_TYPE_DOT:
                    pActor = CNtlSobActor( GetNtlSobManager().GetSobObject( pSkill.GetOwnerID() ) )
                    fSkillEffectValue *= Logic_GetDOTValueFactor( pActor )

                uiFinalColor = GetGuiFuntor().ColorDecisionF( pAttr.GetBaseSkillTbl().aSkill_Effect_Value[i], fSkillEffectValue, CGuiFunctor.BIG_IS_GOOD, uiColor )

                if uiColor != INFOCOLOR_9 and uiFinalColor == uiColor:
                    pFinalColor = uiFinalColor

        else:
            if uiColor != INFOCOLOR_9:
                pFinalColor = uiFinalColor

        if GetSystemEffectData( pData.skill_Effect[i], fSkillEffectValue, wstrText, pData.bySkill_Effect_Type[i], pData, pFinalColor ):
            sprintf_s( buf, 32, "%dSkillEffect%d", nOrder, i )
            m_pmdBox.SetItem( wstrText.c_str(), buf, FONT_TEXT, COMP_TEXT_LEFT, uiFinalColor )

DBO_SKILL_APPLY_TARGET_APPOINT_ERROR = -1
DBO_SKILL_APPLY_TARGET_APPLY_ERROR = -2
DBO_SKILL_APPLY_TARGET_RANGE_ERROR = -3

def SetSkillInfo_AppointApply(self, pData, pBaseData=None */) -> "VOID":
    m_pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )

    match pData.byAppoint_Target:
        case DBO_SKILL_APPOINT_TARGET_SELF:
            match pData.byApply_Target:
                case DBO_SKILL_APPLY_TARGET_SELF:
                    match pData.byApply_Range:
                        case DBO_SKILL_APPLY_RANGE_SINGLE:
                            SetSkillInfo_AppointApplySetString( "DST_SKILL_TARGET_AND_RANGE_INFO1" )
                            return
                        case _:
                            SetSkillInfo_AppointApplySetString( "" )
                            DBO_WARNING_MESSAGE("Unknown: " << pData.byApply_Range)
                            break
                break
                case DBO_SKILL_APPLY_TARGET_ENEMY:
                    match pData.byApply_Range:
                        case DBO_SKILL_APPLY_RANGE_CIRCLE:
                            SetSkillInfo_AppointApplySetString( "DST_SKILL_TARGET_AND_RANGE_INFO2", pData.byApply_Area_Size_1, 0, pData.byApply_Target_Max, pBaseData )
                            break
                        case DBO_SKILL_APPLY_RANGE_RECTANGLE:
                            SetSkillInfo_AppointApplySetString( "DST_SKILL_TARGET_AND_RANGE_INFO3", pData.byApply_Area_Size_1, pData.byApply_Area_Size_2, pData.byApply_Target_Max, pBaseData )
                            break
                        case _:
                            SetSkillInfo_AppointApplySetString( "" )
                            DBO_WARNING_MESSAGE("Unknown: " << pData.byApply_Range)
                            break
                break
                case DBO_SKILL_APPLY_TARGET_ALLIANCE:
                    match pData.byApply_Range:
                        case DBO_SKILL_APPLY_RANGE_CIRCLE:
                            SetSkillInfo_AppointApplySetString( "DST_SKILL_TARGET_AND_RANGE_INFO4", pData.byApply_Area_Size_1, 0, pData.byApply_Target_Max, pBaseData )
                            break
                        case DBO_SKILL_APPLY_RANGE_RECTANGLE:
                            SetSkillInfo_AppointApplySetString( "DST_SKILL_TARGET_AND_RANGE_INFO5", pData.byApply_Area_Size_1, pData.byApply_Area_Size_2, pData.byApply_Target_Max, pBaseData )
                            break
                        case _:
                            SetSkillInfo_AppointApplySetString( "" )
                            DBO_WARNING_MESSAGE("Unknown: " << pData.byApply_Range)
                            break
                break
                case DBO_SKILL_APPLY_TARGET_PARTY:
                    match pData.byApply_Range:
                        case DBO_SKILL_APPLY_RANGE_CIRCLE:
                            SetSkillInfo_AppointApplySetString( "DST_SKILL_TARGET_AND_RANGE_INFO7", pData.byApply_Area_Size_1, 0, pData.byApply_Target_Max, pBaseData )
                            break
                        case DBO_SKILL_APPLY_RANGE_RECTANGLE:
                            SetSkillInfo_AppointApplySetString( "DST_SKILL_TARGET_AND_RANGE_INFO8", pData.byApply_Area_Size_1, pData.byApply_Area_Size_2, pData.byApply_Target_Max, pBaseData )
                            break
                        case _:
                            SetSkillInfo_AppointApplySetString( "" )
                            DBO_WARNING_MESSAGE("Unknown: " << pData.byApply_Range)
                            break
                break
                case DBO_SKILL_APPLY_TARGET_ANY:
                    match pData.byApply_Range:
                        case DBO_SKILL_APPLY_RANGE_CIRCLE:
                            SetSkillInfo_AppointApplySetString( "DST_SKILL_TARGET_AND_RANGE_INFO26", pData.byApply_Area_Size_1, 0, pData.byApply_Target_Max, pBaseData )
                            break
                        case DBO_SKILL_APPLY_RANGE_RECTANGLE:
                            SetSkillInfo_AppointApplySetString( "DST_SKILL_TARGET_AND_RANGE_INFO27", pData.byApply_Area_Size_1, pData.byApply_Area_Size_2, pData.byApply_Target_Max, pBaseData )
                            break
                        case _:
                            SetSkillInfo_AppointApplySetString( "" )
                            DBO_WARNING_MESSAGE("Unknown: " << pData.byApply_Range)
                            break
                break
                case _:
                    SetSkillInfo_AppointApplySetString( "" )
                    DBO_WARNING_MESSAGE("Unknown: " << pData.byApply_Target)
                    break
        break
        case DBO_SKILL_APPOINT_TARGET_TARGET:
            match pData.byApply_Target:
                case DBO_SKILL_APPLY_TARGET_ENEMY:
                    match pData.byApply_Range:
                        case DBO_SKILL_APPLY_RANGE_SINGLE:
                            SetSkillInfo_AppointApplySetString( "DST_SKILL_TARGET_AND_RANGE_INFO9" )
                            break
                        case DBO_SKILL_APPLY_RANGE_CIRCLE:
                            SetSkillInfo_AppointApplySetString( "DST_SKILL_TARGET_AND_RANGE_INFO11", pData.byApply_Area_Size_1, 0, pData.byApply_Target_Max, pBaseData )
                            break
                        case DBO_SKILL_APPLY_RANGE_RECTANGLE:
                            SetSkillInfo_AppointApplySetString( "DST_SKILL_TARGET_AND_RANGE_INFO12", pData.byApply_Area_Size_1, pData.byApply_Area_Size_2, pData.byApply_Target_Max, pBaseData )
                            break
                        case DBO_SKILL_APPLY_RANGE_FORWARD:
                            SetSkillInfo_AppointApplySetString( "DST_SKILL_TARGET_AND_RANGE_INFO13", pData.byApply_Area_Size_1, 0, pData.byApply_Target_Max, pBaseData )
                            break
                        case DBO_SKILL_APPLY_RANGE_FLEXIBLE_FORWARD:
                            SetSkillInfo_AppointApplySetString("DST_SKILL_TARGET_AND_RANGE_INFO35", pData.byApply_Area_Size_1, 0, pData.byApply_Target_Max, pBaseData)
                            break
                        case _:
                            SetSkillInfo_AppointApplySetString( "" )
                            DBO_WARNING_MESSAGE("Unknown: " << pData.byApply_Range)
                            break
                break
                case DBO_SKILL_APPLY_TARGET_ALLIANCE:
                    match pData.byApply_Range:
                        case DBO_SKILL_APPLY_RANGE_SINGLE:
                            SetSkillInfo_AppointApplySetString( "DST_SKILL_TARGET_AND_RANGE_INFO14" )
                            break
                        case DBO_SKILL_APPLY_RANGE_CIRCLE:
                            SetSkillInfo_AppointApplySetString( "DST_SKILL_TARGET_AND_RANGE_INFO15", pData.byApply_Area_Size_1, 0, pData.byApply_Target_Max, pBaseData )
                            break
                        case DBO_SKILL_APPLY_RANGE_RECTANGLE:
                            SetSkillInfo_AppointApplySetString( "DST_SKILL_TARGET_AND_RANGE_INFO35", pData.byApply_Area_Size_1, pData.byApply_Area_Size_2, pData.byApply_Target_Max, pBaseData )
                            break
                        case _:
                            SetSkillInfo_AppointApplySetString( "" )
                            DBO_WARNING_MESSAGE("Unknown: " << pData.byApply_Range)
                            break
                break
                case DBO_SKILL_APPLY_TARGET_PARTY:
                    match pData.byApply_Range:
                        case DBO_SKILL_APPLY_RANGE_SINGLE:
                            SetSkillInfo_AppointApplySetString( "DST_SKILL_TARGET_AND_RANGE_INFO17" )
                            break
                        case DBO_SKILL_APPLY_RANGE_CIRCLE:
                            SetSkillInfo_AppointApplySetString( "DST_SKILL_TARGET_AND_RANGE_INFO18",pData.byApply_Area_Size_1, 0, pData.byApply_Target_Max, pBaseData )
                            break
                        case DBO_SKILL_APPLY_RANGE_RECTANGLE:
                            SetSkillInfo_AppointApplySetString( "DST_SKILL_TARGET_AND_RANGE_INFO19",pData.byApply_Area_Size_1, pData.byApply_Area_Size_2, pData.byApply_Target_Max, pBaseData )
                            break
                        case _:
                            SetSkillInfo_AppointApplySetString( "" )
                            DBO_WARNING_MESSAGE("Unknown: " << pData.byApply_Range)
                            break
                break
                case DBO_SKILL_APPLY_TARGET_ANY:
                    match pData.byApply_Range:
                        case DBO_SKILL_APPLY_RANGE_SINGLE:
                            SetSkillInfo_AppointApplySetString( "DST_SKILL_TARGET_AND_RANGE_INFO28" )
                            break
                        case DBO_SKILL_APPLY_RANGE_CIRCLE:
                            SetSkillInfo_AppointApplySetString( "DST_SKILL_TARGET_AND_RANGE_INFO29", pData.byApply_Area_Size_1, 0, pData.byApply_Target_Max, pBaseData )
                            break
                        case DBO_SKILL_APPLY_RANGE_RECTANGLE:
                            SetSkillInfo_AppointApplySetString( "DST_SKILL_TARGET_AND_RANGE_INFO30", pData.byApply_Area_Size_1, pData.byApply_Area_Size_2, pData.byApply_Target_Max, pBaseData )
                            break
                        case _:
                            SetSkillInfo_AppointApplySetString( "" )
                            DBO_WARNING_MESSAGE("Unknown: " << pData.byApply_Range)
                            break
                break
                case DBO_SKILL_APPLY_TARGET_SELF:
                    pSystemEffectTable = API_GetTableContainer().GetSystemEffectTable()

                    for i in range(0, NTL_MAX_EFFECT_IN_SKILL):
                        # peessi : Warp 인 경우 예외처리.
                        pSystemEffectData = sSYSTEM_EFFECT_TBLDAT( pSystemEffectTable.FindData( pData.skill_Effect[i] ) )

                        if pSystemEffectData:
                            if pSystemEffectData.effectCode == ACTIVE_WARP:
                                SetSkillInfo_AppointApplySetString( "DST_SKILL_TARGET_AND_RANGE_INFO6" )
                                break
                            elif pSystemEffectData.effectCode == ACTIVE_VISIT:
                                SetSkillInfo_AppointApplySetString( "DST_SKILL_TARGET_AND_RANGE_INFO33" )
                                break
                break
                case _:
                    SetSkillInfo_AppointApplySetString( "" )
                    DBO_WARNING_MESSAGE("Unknown: " << pData.byApply_Target)
                    break
        break
        case DBO_SKILL_APPOINT_TARGET_POINT:
            match pData.byApply_Target:
                case DBO_SKILL_APPLY_TARGET_ENEMY:
                    match pData.byApply_Range:
                        case DBO_SKILL_APPLY_RANGE_CIRCLE:
                            SetSkillInfo_AppointApplySetString( "DST_SKILL_TARGET_AND_RANGE_INFO20", pData.byApply_Area_Size_1, 0, pData.byApply_Target_Max, pBaseData )
                            break
                        case DBO_SKILL_APPLY_RANGE_RECTANGLE:
                            SetSkillInfo_AppointApplySetString( "DST_SKILL_TARGET_AND_RANGE_INFO21", pData.byApply_Area_Size_1, pData.byApply_Area_Size_2, pData.byApply_Target_Max, pBaseData )
                            break
                        case _:
                            SetSkillInfo_AppointApplySetString( "" )
                            DBO_WARNING_MESSAGE("Unknown: " << pData.byApply_Range)
                            break
                break
                case DBO_SKILL_APPLY_TARGET_ALLIANCE:
                    match pData.byApply_Range:
                        case DBO_SKILL_APPLY_RANGE_CIRCLE:
                            SetSkillInfo_AppointApplySetString( "DST_SKILL_TARGET_AND_RANGE_INFO22", pData.byApply_Area_Size_1, 0, pData.byApply_Target_Max, pBaseData)
                            break
                        case DBO_SKILL_APPLY_RANGE_RECTANGLE:
                            SetSkillInfo_AppointApplySetString( "DST_SKILL_TARGET_AND_RANGE_INFO23", pData.byApply_Area_Size_1, pData.byApply_Area_Size_2, pData.byApply_Target_Max, pBaseData )
                            break
                        case _:
                            SetSkillInfo_AppointApplySetString( "" )
                            DBO_WARNING_MESSAGE("Unknown: " << pData.byApply_Range)
                            break
                break
                case DBO_SKILL_APPLY_TARGET_PARTY:
                    match pData.byApply_Range:
                        case DBO_SKILL_APPLY_RANGE_CIRCLE:
                            SetSkillInfo_AppointApplySetString( "DST_SKILL_TARGET_AND_RANGE_INFO24", pData.byApply_Area_Size_1, 0, pData.byApply_Target_Max, pBaseData )
                            break
                        case DBO_SKILL_APPLY_RANGE_RECTANGLE:
                            SetSkillInfo_AppointApplySetString( "DST_SKILL_TARGET_AND_RANGE_INFO25", pData.byApply_Area_Size_1, pData.byApply_Area_Size_2, pData.byApply_Target_Max, pBaseData )
                            break
                        case _:
                            SetSkillInfo_AppointApplySetString( "" )
                            DBO_WARNING_MESSAGE("Unknown: " << pData.byApply_Range)
                            break
                break
                case DBO_SKILL_APPLY_TARGET_ANY:
                    match pData.byApply_Range:
                        case DBO_SKILL_APPLY_RANGE_CIRCLE:
                            SetSkillInfo_AppointApplySetString( "DST_SKILL_TARGET_AND_RANGE_INFO31", pData.byApply_Area_Size_1, 0, pData.byApply_Target_Max, pBaseData )
                            break
                        case DBO_SKILL_APPLY_RANGE_RECTANGLE:
                            SetSkillInfo_AppointApplySetString( "DST_SKILL_TARGET_AND_RANGE_INFO32", pData.byApply_Area_Size_1, pData.byApply_Area_Size_2, pData.byApply_Target_Max, pBaseData )
                            break
                        case _:
                            SetSkillInfo_AppointApplySetString( "" )
                            DBO_WARNING_MESSAGE("Unknown: " << pData.byApply_Range)
                            break
                break

                case _:
                    SetSkillInfo_AppointApplySetString("")
                    DBO_WARNING_MESSAGE("Unknown: " << pData.byApply_Target)
                    break
        break
        case _:
            SetSkillInfo_AppointApplySetString( "" )
            DBO_WARNING_MESSAGE("Unknown: " << pData.byAppoint_Target)
            break

    if pData.dwFunction_Bit_Flag & SKILL_FUNCTION_FLAG_APPLY_NOT_ME:
        SetSkillInfo_AppointApplySetString( "DST_SKILL_TARGET_AND_RANGE_INFO34", 0, 0, 0, None, 1 )

def SetSkillInfo_AppointApplySetString(self, stringKey, byRange1=0 */, byRange2=0 */, byMaxTarget=0 */, pBaseData=None */, i=0 */) -> "VOID":
    pString = None

    if stringKey.length() > 1:
        pString = WCHAR( GetDisplayStringManager().GetString(stringKey) )

    if pString:
        uiColor = INFOCOLOR_0
        buf = [None] * 256  # was RwChar[256]
        sprintf_s( buf, 256, "Apply%d", i )

        if byRange1 > 0:
            if byRange2 > 0:
                if pBaseData:
                    uiColor = GetGuiFuntor().ColorDecisionF( pBaseData.byApply_Area_Size_1, byRange1, CGuiFunctor.BIG_IS_GOOD, uiColor )
                    uiColor = GetGuiFuntor().ColorDecisionF( pBaseData.byApply_Area_Size_2, byRange2, CGuiFunctor.BIG_IS_GOOD, uiColor )

                if byMaxTarget:
                    m_pmdBox.Format(buf, FONT_TEXT, COMP_TEXT_LEFT, uiColor, 0, False, pString, byRange1, byRange2, byMaxTarget)
                else:
                    m_pmdBox.Format(buf, FONT_TEXT, COMP_TEXT_LEFT, uiColor, 0, False, pString, byRange1, byRange2)
            else:
                if pBaseData:
                    uiColor = GetGuiFuntor().ColorDecisionF( pBaseData.byApply_Area_Size_1, byRange1, CGuiFunctor.BIG_IS_GOOD, uiColor )

                if byMaxTarget:
                    m_pmdBox.Format(buf, FONT_TEXT, COMP_TEXT_LEFT, uiColor, 0, False, pString, byRange1, byMaxTarget)
                else:
                    m_pmdBox.Format(buf, FONT_TEXT, COMP_TEXT_LEFT, uiColor, 0, False, pString, byRange1)
        else:
            m_pmdBox.SetItem( pString, buf, FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0 )
    else:

        if Logic_IsUIDevInfoVisible():
            buf = [None] * 256  # was RwChar[256]
            sprintf_s( buf, 256, "ApplyError %d", i )
            m_pmdBox.SetItem( L"Invalid UI String Table ID", buf, FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_5 )

def SetSkillInfo_Parameter(self, pSkill, pData, pBaseData, bGrayed) -> "VOID":
    uiColor: "RwUInt32" = None
    pString = None
    strItemName: "str" = None

    if pBaseData.fCasting_Time:
        pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_CASTTIME" ) )
        fCastingTime = pData.fCasting_Time

        strItemName = "CastTime"

        if pSkill:
            pActor = CNtlSobActor( GetNtlSobManager().GetSobObject( pSkill.GetOwnerID() ) )
            fCastingTime *= Logic_GetCastingTimeFactor( pActor )
            uiColor = GetGuiFuntor().ColorDecisionF( pBaseData.fCasting_Time, fCastingTime, CGuiFunctor.SMALL_IS_GOOD, INFOCOLOR_0 )
        else:
            uiColor = INFOCOLOR_0

        if bGrayed:
            strItemName += "Grayed"
            uiColor = INFOCOLOR_9

        m_pmdBox.Format( strItemName.c_str(), FONT_TEXT, COMP_TEXT_LEFT, uiColor, 0, False, pString, Logic_GetTimeStringWithMillisecond( fCastingTime ) )

    if pBaseData.wKeep_Time:
        pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_DURATIONTIME" ) )
        fKeepingTime = pData.wKeep_Time

        strItemName = "DurationTime"

        if pSkill:
            pActor = CNtlSobActor( GetNtlSobManager().GetSobObject( pSkill.GetOwnerID() ) )
            fKeepingTime *= Logic_GetKeepingTimeFactor( pActor )

            for i in range(0, NTL_MAX_EFFECT_IN_SKILL):
                wstrText: "str" = None
                bySkillEffectType = pData.bySkill_Effect_Type[i]

                if pData.bySkill_Effect_Type[i] == SKILL_ACTIVE_TYPE_DOT:
                    fKeepingTime += Logic_GetDOTTimeFactor( pActor )
                    break

            uiColor = GetGuiFuntor().ColorDecisionF( pBaseData.wKeep_Time, fKeepingTime, CGuiFunctor.BIG_IS_GOOD, INFOCOLOR_0 )
        else:
            uiColor = INFOCOLOR_0

        if bGrayed:
            strItemName += "Grayed"
            uiColor = INFOCOLOR_9

        m_pmdBox.Format( strItemName.c_str(), FONT_TEXT, COMP_TEXT_LEFT, uiColor, 0, False, pString, Logic_GetTimeStringWithMillisecond( fKeepingTime ) )

    uiColor = bGrayed ? INFOCOLOR_9 : INFOCOLOR_0

    if pBaseData.wCool_Time:
        pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_COOLTIME" ) )
        fCoolingTime = pData.wCool_Time

        strItemName = "CoolTime"

        if pSkill:
            pActor = CNtlSobActor( GetNtlSobManager().GetSobObject( pSkill.GetOwnerID() ) )
            fCoolingTime *= Logic_GetCoolingTimeFactor( pActor )
            uiColor = GetGuiFuntor().ColorDecisionF( pBaseData.wCool_Time, fCoolingTime, CGuiFunctor.SMALL_IS_GOOD, INFOCOLOR_0 )
        else:
            uiColor = INFOCOLOR_0

        if bGrayed:
            strItemName += "Grayed"
            uiColor = INFOCOLOR_9

        m_pmdBox.Format( strItemName.c_str(), FONT_TEXT, COMP_TEXT_LEFT, uiColor, 0, False, pString, Logic_GetTimeStringWithMillisecond( fCoolingTime ) )

    if pBaseData.fUse_Range_Max:
        pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_USERANGE" ) )

        fUseRange = pData.byUse_Range_Max

        if pData.bDash_Able:
            fUseRange += NTL_MAX_DASH_DISTANCE_FOR_SKILL

        strItemName = "UseRange"

        if pSkill:
            uiColor = GetGuiFuntor().ColorDecisionF( pBaseData.byUse_Range_Max, fUseRange, CGuiFunctor.BIG_IS_GOOD, INFOCOLOR_0 )
        else:
            uiColor = INFOCOLOR_0

        if bGrayed:
            strItemName += "Grayed"
            uiColor = INFOCOLOR_9

        m_pmdBox.Format( strItemName.c_str(), FONT_TEXT, COMP_TEXT_LEFT, uiColor, 0, False, pString, fUseRange )

def SetSkillInfo_Usable(self, pData) -> "VOID":
    if pData == None:
        return

    m_pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)

    if pData.dwTransform_Use_Info_Bit_Flag & SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_NORMAL:
        m_pmdBox.SetItem(GetDisplayStringManager().GetString("DST_SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_NORMAL"), "skilluseinfo_normal", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_9)

    if pData.dwTransform_Use_Info_Bit_Flag & SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_GREAT_NAMEK:
        m_pmdBox.SetItem(GetDisplayStringManager().GetString("DST_SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_GREAT_NAMEK"), "skilluseinfo_greate_namek", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_9)

    if pData.dwTransform_Use_Info_Bit_Flag & SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_SUPER_SAIYAN:
        m_pmdBox.SetItem(GetDisplayStringManager().GetString("DST_SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_SUPER_SAIYAN"), "skilluseinfo_super_saiyan", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_9)

    if pData.dwTransform_Use_Info_Bit_Flag & SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_PURE_MAJIN:
        m_pmdBox.SetItem(GetDisplayStringManager().GetString("DST_SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_PURE_MAJIN"), "skilluseinfo_pure_majini", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_9)

    if pData.dwTransform_Use_Info_Bit_Flag & SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_KAIOKEN:
        m_pmdBox.SetItem(GetDisplayStringManager().GetString("DST_SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_KAIOKEN"), "skilluseinfo_kaioken", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_9)

    if pData.dwTransform_Use_Info_Bit_Flag & SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_SPINNING_ATTACK:
        m_pmdBox.SetItem(GetDisplayStringManager().GetString("DST_SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_SPINNING_ATTACK"), "skilluseinfo_spinning_attack", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_9)

    if pData.dwTransform_Use_Info_Bit_Flag & SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_VEHICLE:
        m_pmdBox.SetItem(GetDisplayStringManager().GetString("DST_SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_VEHICLE"), "skilluseinfo_vehicle", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_9)

    if pData.dwTransform_Use_Info_Bit_Flag & SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_MIND_CURSE:
        m_pmdBox.SetItem(GetDisplayStringManager().GetString("DST_SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_MIND_CURSE"), "skilluseinfo_mind_curse", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_9)

    if pData.dwTransform_Use_Info_Bit_Flag & SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_BODY_CURSE:
        m_pmdBox.SetItem(GetDisplayStringManager().GetString("DST_SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_BODY_CURSE"), "skilluseinfo_body_curse", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_9)

    if pData.dwTransform_Use_Info_Bit_Flag & SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_CHANGE_CURSE:
        m_pmdBox.SetItem(GetDisplayStringManager().GetString("DST_SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_CHANGE_CURSE"), "skilluseinfo_change_curse", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_9)

    if pData.dwTransform_Use_Info_Bit_Flag & SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_ROLLING_ATTACK:
        m_pmdBox.SetItem(GetDisplayStringManager().GetString("DST_SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_ROLLING_ATTACK"), "skilluseinfo_rolling_attack", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_9)

    if pData.dwTransform_Use_Info_Bit_Flag & SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_RABIES:
        m_pmdBox.SetItem(GetDisplayStringManager().GetString("DST_SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_RABIES"), "skilluseinfo_rabies", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_9)

def SetHTBInfo_NameGradeClass(self, pData, bLearned) -> "VOID":
    pHTBTextTable = API_GetTableContainer().GetTextAllTable().GetHTBSetTbl()

    uiColor = bLearned ? INFOCOLOR_2 : INFOCOLOR_1
    pString = None

    # 이름
    m_pmdBox.SetItem( pHTBTextTable.GetText( pData.HTB_Skill_Name ).c_str(), "SkillName", FONT_TITLE, COMP_TEXT_LEFT, uiColor )

    # 등급
    m_pmdBox.SetItem( GetDisplayStringManager().GetString( "DST_SKILL_TYPE_HTB" ), "grade", FONT_TEXT, COMP_TEXT_RIGHT, uiColor, 10, True )

    # 종류
    m_pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )
    pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_TYPE_HTB" ) )
    m_pmdBox.SetItem( pString, "SkillClass", FONT_TEXT, COMP_TEXT_CENTER, INFOCOLOR_6, 0 )

    # 설명
    m_pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )
    m_pmdBox.SetItem( pHTBTextTable.GetText( pData.Note ).c_str(), "SkillNote", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0 )

def SetHTBInfo_LearnCondition(self, pData) -> "VOID":
    pString = None

    m_pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )

    pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_NEED_LEVEL" ) )
    m_pmdBox.Format( "RequireLevel", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_2, 0, False, pString, pData.byRequire_Train_Level )

def SetHTBInfo_UseCondition(self, pData) -> "VOID":
    pString = None

    # 사용 LP,EP,RP
    if pData.wNeed_EP > 0:
        m_pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )

        pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_RP_CONSUMPTION" ) )
        m_pmdBox.Format( "RequireRP", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_6, 0, False, pString, pData.wNeed_EP )

def SetHTBInfo_EffectData(self, pData) -> "VOID":
    pSkillTable = API_GetTableContainer().GetSkillTable()
    pSkillData = None
    fDamageTotal = 0
    pString = None
    buf = [None] * 32  # was RwChar[32]

    m_pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )

    for i in range(0, NTL_HTB_MAX_SKILL_COUNT_IN_SET):
        if pData.aHTBAction[i].bySkillType != 0 or pData.aHTBAction[i].skillTblidx == INVALID_TBLIDX:
            continue

        pSkillData = sSKILL_TBLDAT( pSkillTable.FindData( pData.aHTBAction[i].skillTblidx ) )

        if not pSkillData:
            if Logic_IsUIDevInfoVisible():
                sprintf_s( buf, 32, "SkillTblId%dError", i )
                m_pmdBox.Format( buf, FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_5, 0, False, L"There is no %d field SkillSetID %u", i, pData.aHTBAction[i].skillTblidx )
        else:
            if pSkillData.skill_Effect[0] != INVALID_TBLIDX:
                fDamageTotal += pSkillData.aSkill_Effect_Value[0]
            if pSkillData.skill_Effect[1] != INVALID_TBLIDX:
                fDamageTotal += pSkillData.aSkill_Effect_Value[1]

    pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_TOTAL_DAMAGE" ) )
    m_pmdBox.Format( "EffectTotal", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_7, 0, False, pString, fDamageTotal )

def SetHTBInfo_ApplyParameter(self, pHTB, pData) -> "VOID":
    pString = None
    uiColor = INFOCOLOR_0

    m_pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )

    pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_APPLY_INSTANCE_ENEMY" ) )
    m_pmdBox.SetItem( pString, "HTBApply", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0 )

    if pData.wCool_Time:
        pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_COOLTIME" ) )
        fCoolingTime = pData.wCool_Time

        if pHTB:
            pActor = CNtlSobActor( GetNtlSobManager().GetSobObject( pHTB.GetOwnerID() ) )
            fCoolingTime *= Logic_GetCoolingTimeFactor( pActor )
            uiColor = GetGuiFuntor().ColorDecisionF( pData.wCool_Time, fCoolingTime, CGuiFunctor.SMALL_IS_GOOD )

        m_pmdBox.Format( "CoolTime", FONT_TEXT, COMP_TEXT_LEFT, uiColor, 0, False, pString, Logic_GetTimeStringWithMillisecond(fCoolingTime) )

# BUFF SUB //////////////////////////////////////////////////////////////////////////////////////////////////////////////
def SetBuffInfo_Common(self, pData, fKeepTime, pParameter=None */) -> "VOID":
    pString = None
    uiColor = INFOCOLOR_7
    buf = [None] * 32  # was RwChar[32]

    pSkillText = API_GetTableContainer().GetTextAllTable().GetSkillTbl()

    # 이름
    m_pmdBox.SetItem( pSkillText.GetText( pData.Skill_Name ).c_str(), "SkillName", FONT_TITLE, COMP_TEXT_CENTER, INFOCOLOR_2 )

    # 정보
    m_pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )

    for i in range(0, NTL_MAX_EFFECT_IN_SKILL):
        wstrText: "str" = None
        fEffectValue: "RwReal" = None
        bBuffShow = True

        if pParameter:
            fEffectValue = pParameter[i].buffParameter.fParameter
        else:
            fEffectValue = pData.aSkill_Effect_Value[i]

        if GetSystemEffectData( pData.skill_Effect[i], fEffectValue, wstrText, pData.bySkill_Effect_Type[i], pData, uiColor, bBuffShow ):
            sprintf_s( buf, 32, "%dSkillEffect", i )
            m_pmdBox.SetItem( wstrText.c_str(), buf, FONT_TEXT, COMP_TEXT_LEFT, uiColor )

    pString = WCHAR( GetDisplayStringManager().GetString( "DST_SKILL_DURATIONTIME" ) )
    m_pmdBox.Format( "DurationTime", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0, 0, False, pString, Logic_GetTimeStringWithMillisecond(fKeepTime) )

def SetBuffInfo_Common(self, pData) -> "VOID":
    pUseItemData = sUSE_ITEM_TBLDAT( API_GetTableContainer().GetUseItemTable().FindData( pData.Use_Item_Tblidx ) )
    NTL_ASSERT( pUseItemData, "UseItemTbl Index" << pData.Use_Item_Tblidx << "is Invalid" )

    pString = None
    buf = [0,]

    pItemText = API_GetTableContainer().GetTextAllTable().GetItemTbl()

    # 이름
    m_pmdBox.SetItem( pItemText.GetText( pData.Name ).c_str(), "SkillName", FONT_TITLE, COMP_TEXT_CENTER, INFOCOLOR_2 )

    # 정보
    m_pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )

    for i in range(0, NTL_MAX_EFFECT_IN_ITEM):
        wstrText: "str" = None
        bBuffShow = True

        if GetSystemEffectData( pUseItemData.aSystem_Effect[i], pUseItemData.aSystem_Effect_Value[i], wstrText, pUseItemData.abySystem_Effect_Type[i], None, None, bBuffShow ):
            sprintf_s( buf, 32, "%dSkillEffect", i )
            m_pmdBox.SetItem( wstrText.c_str(), buf, FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_7 )

    if pUseItemData.dwKeep_Time > 0:
        pString = WCHAR(GetDisplayStringManager().GetString("DST_SKILL_DURATIONTIME"))
        m_pmdBox.Format("DurationTime", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0, 0, False, pString, Logic_GetTimeStringWithMillisecond(pUseItemData.dwKeep_Time))

def SetBuffInfo_RemainTime(self, fMaxTime, fTime) -> "VOID":
    pString: "WCHAR" = None

    pString = WCHAR( GetDisplayStringManager().GetString( "DST_BUFF_REMAIN_TIME" ) )
    fRemainTime = fMaxTime - fTime + 0.99  #Prevent side effects of descending operation
    if fRemainTime < 0.0:
        fRemainTime = 0.0
    m_pmdBox.Format( "RemainTime", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0, 0, False, pString, Logic_GetTimeStringWithMillisecond(fRemainTime) )

def SetBuffInfo_DropInfo(self, pAttr) -> "VOID":
    if GetInfoWndManager().GetRequestGui() == DIALOG_HP:
        pString: "WCHAR" = None

        if pAttr.IsBlessType():
            pString = GetDisplayStringManager().GetString("DST_BUFF_DROP_TEXT")
        else:
            pString = GetDisplayStringManager().GetString("DST_BUFF_CAN_NOT_DROP_TEXT")

        m_pmdBox.SetItem(pString, "DropInfo", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_5)

def SetBuffInfo_Restriction(self, pAttr) -> "VOID":
    if GetInfoWndManager().GetRequestGui() == DIALOG_HP:
        pass  # TODO(snake): port the rest of this
        # TO DO

        #m_pmdBox->SetItem(GetDisplayStringManager()->GetString("DST_BUFF_RESTRICTION"), "Restriction", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_5);

def SetBuffInfo_AutoRecover(self, pAttr) -> None:
    pBuffParam_0 = pAttr.GetBuffParameter(0)
    pBuffParam_1 = pAttr.GetBuffParameter(1)

    pCommonConfig = sCOMMONCONFIG_VALUE_DATA(API_GetTableContainer().GetCommonConfigTable().FindCommonConfig(pBuffParam_0.buffParameter.commonConfigTblidx))
    NTL_ASSERT(pCommonConfig, "Unable to find common config: " << pBuffParam_0.buffParameter.commonConfigTblidx)

    pData = pAttr.GetItemTbl()
    pUseItemData = sUSE_ITEM_TBLDAT(API_GetTableContainer().GetUseItemTable().FindData(pData.Use_Item_Tblidx))

    pSystemEffectTable = API_GetTableContainer().GetSystemEffectTable()
    pSystemEffectData = sSYSTEM_EFFECT_TBLDAT(pSystemEffectTable.FindData(pUseItemData.aSystem_Effect[0]))

    if pSystemEffectData.effectCode == ACTIVE_LP_AUTO_RECOVER:
        m_pmdBox.Format("ExtendBuffComment", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0, 0, False, GetDisplayStringManager().GetString("DST_AUTO_RECOVER_COMMENT"), L"LP", pCommonConfig.adwValue[0], pCommonConfig.adwValue[1])
    elif pSystemEffectData.effectCode == ACTIVE_EP_AUTO_RECOVER:
        m_pmdBox.Format("ExtendBuffComment", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0, 0, False, GetDisplayStringManager().GetString("DST_AUTO_RECOVER_COMMENT"), L"EP", pCommonConfig.adwValue[0], pCommonConfig.adwValue[1])
    elif pSystemEffectData.effectCode == ACTIVE_MASCOT_VP_AUTO_RECOVERY:
        m_pmdBox.Format("ExtendBuffComment", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0, 0, False, GetDisplayStringManager().GetString("DST_AUTO_RECOVER_COMMENT"), L"VP", pCommonConfig.adwValue[0], pCommonConfig.adwValue[1])
    elif pSystemEffectData.effectCode == ACTIVE_MASCOT_EXP_AUTO_PORTION:
        m_pmdBox.Format("ExtendBuffComment", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0, 0, False, GetDisplayStringManager().GetString("DST_EXP_AUTO_RECOVER_COMMENT"), pCommonConfig.adwValue[0] / 1000, pCommonConfig.adwValue[1])

    buf = [ 0, ]

    if pBuffParam_0.buffParameter.dwRemainValue < pBuffParam_1.buffParameter.dwRemainValue:
        swprintf_s(buf, L"%u / %u", pBuffParam_0.buffParameter.dwRemainValue, pBuffParam_1.buffParameter.dwRemainValue)
    else:
        swprintf_s(buf, L"%u", pBuffParam_1.buffParameter.dwRemainValue)

    m_pmdBox.Format("ExtendBuffRemainArray", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0, 0, False, GetDisplayStringManager().GetString("DST_AUTO_RECOVER_ARRAY"), buf)

    if pCommonConfig.adwValue[3] > 0:
        m_pmdBox.Format("ExtendBuffRemainTime", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0, 0, False, GetDisplayStringManager().GetString("DST_AUTO_RECOVER_COMMENT1"), Logic_GetTimeStringWithMillisecond(pCommonConfig.adwValue[3]))

# REWARD SUB ////////////////////////////////////////////////////////////////////////////////////////////////////////////

def SetRewardInfo_Exp(self, nValue) -> "VOID":
    m_pmdBox.Clear()

    m_pmdBox.Format( "Exp", FONT_TEXT, COMP_TEXT_CENTER, INFOCOLOR_0, 0, False, GetDisplayStringManager().GetString( "DST_QUESTREWARD_INFO_EXP" ), nValue )

    m_pmdBox.DrawItem()

def SetRewardInfo_Zenny(self, nValue) -> "VOID":
    m_pmdBox.Clear()

    m_pmdBox.Format( "Zenny", FONT_TEXT, COMP_TEXT_CENTER, INFOCOLOR_0, 0, False, GetDisplayStringManager().GetString( "DST_QUESTREWARD_INFO_ZENNY" ), Logic_FormatZeni(nValue) )

    m_pmdBox.DrawItem()

def SetRewardInfo_Class(self, wchText) -> "VOID":
    m_pmdBox.Clear()

    m_pmdBox.Format( "Class Change", FONT_TEXT, COMP_TEXT_CENTER, INFOCOLOR_0, 0, False, GetDisplayStringManager().GetString( "DST_QUESTREWARD_INFO_CLASS" ), wchText)

    m_pmdBox.DrawItem()

def SetRewardInfo_Reputation(self, nValue) -> "VOID":
    m_pmdBox.Clear()

    m_pmdBox.Format( "Reputation", FONT_TEXT, COMP_TEXT_CENTER, INFOCOLOR_0, 0, False, GetDisplayStringManager().GetString( "DST_QUESTREWARD_INFO_REPUTATION" ), nValue )

    m_pmdBox.DrawItem()

def SetPortalInfo(self, nPortalID, ePortalIconType, dwZenny) -> "VOID":
    pPortalData = API_GetTableContainer().GetPortalTable().FindData(nPortalID)
    if not pPortalData:
        return

    m_pmdBox.Clear()

    wstrMapName = API_GetTableContainer().GetTextAllTable().GetMapNameTbl().GetText(pPortalData.dwPointName)
    m_pmdBox.SetItem(wstrMapName.c_str(), "PortalName", FONT_TEXT, COMP_TEXT_CENTER, INFOCOLOR_0)


    # Portal Status
    match ePortalIconType:
        case E_PORTAL_ICON_START_POINT_FOCUS:
            m_pmdBox.SetItem(GetDisplayStringManager().GetString("DST_PORTAL_START_POINT"), "PortalStartPoint", FONT_TEXT, COMP_TEXT_CENTER, INFOCOLOR_7)
        break
        case E_PORTAL_ICON_CAMP_ENABLE_FOCUS:
            case E_PORTAL_ICON_TOWN_ENABLE_FOCUS:
                buf = [0,]
                swprintf_s(buf, L"%s:%u", GetDisplayStringManager().GetString("DST_PORTAL_ZENNY"), dwZenny)
                m_pmdBox.SetItem(buf, "PortalZenny", FONT_TEXT, COMP_TEXT_CENTER, INFOCOLOR_1)
        break
        case _:
            NTL_ASSERT(False, "Not Enum ID " << ePortalIconType)
        break

    m_pmdBox.DrawItem()

def SetFriendInfo(self, pMember) -> "VOID":
    if not pMember:
        return

    m_pmdBox.Clear()

    buf = [0,]

    # 이름
    swprintf_s(buf, L"%s : %s", GetDisplayStringManager().GetString("DST_STATUS_NAME"), pMember.wszMemberName)
    m_pmdBox.SetItem(buf, "FriendName", FONT_TITLE, COMP_TEXT_LEFT, INFOCOLOR_6)

    # 직업
    swprintf_s(buf, L"%s : %s", GetDisplayStringManager().GetString("DST_STATUS_JOB"), Logic_GetClassName(pMember.byClass))
    m_pmdBox.SetItem(buf, "FriendJob", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_6)

    # 레벨
    swprintf_s(buf, L"%s : %u", GetDisplayStringManager().GetString("DST_STATUS_LEVEL"), pMember.byLevel)
    m_pmdBox.SetItem(buf, "FriendLevel", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0)

    # 채널
    swprintf_s(buf, L"%s : %u", GetDisplayStringManager().GetString("DST_FRIEND_SUBJECT_CHANNEL"), pMember.byChannel)
    m_pmdBox.SetItem(buf, "FriendChannel", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0)

    # 위치
    strAreaName: "str" = None
    Logic_GetAreaNameFromTblIDX(pMember.mapTblIdx, strAreaName)
    swprintf_s(buf, L"%s : %s", GetDisplayStringManager().GetString("DST_FRIEND_SUBJECT_LOC"), strAreaName.c_str())
    m_pmdBox.SetItem(buf, "FriendLoc", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_6)

    m_pmdBox.DrawItem()

def SetUpgradeInfo(self, pUpgrade) -> "VOID":
    m_pmdBox.Clear()

    buf = [None] * 256  # was RwChar[256]

    for i in range(0, stINFOWND_UPGRADE.MAXLINECOUNT):
        if pUpgrade.wszText[i]:
            sprintf_s( buf, 256, "%dLine", i )
            m_pmdBox.SetItem( pUpgrade.wszText[i], buf, FONT_TEXT, COMP_TEXT_LEFT, pUpgrade.uiColor[i] )

    m_pmdBox.DrawItem()

#
# \brief 전투 속성에 관련된 Info Window를 띄운다.
# \param pBattleAttr	(stINFOWND_BATTLEATTR*) CInfoWindowGui에서 사용할 전투 속성 구조체
def SetBattleAttributeDisplay(self, pBattleAttr) -> "VOID":
    m_pmdBox.Clear()

    match pBattleAttr.eBattleAttrInfoType:
        case stINFOWND_BATTLEATTR::
            TYPE_ATTR_WEAPON_INFO:
                pass  # TODO(snake): port the rest of this
            if pBattleAttr.bySourceWeaponAttr == INVALID_BYTE:
                return

            m_pmdBox.SetItem(GetDisplayStringManager().GetString("DST_BATTLEATTR_WEAPON"), "Title", FONT_TITLE, COMP_TEXT_LEFT, INFOCOLOR_7)
            m_pmdBox.SetItem(Logic_GetBattleAttributeName(pBattleAttr.bySourceWeaponAttr), "Title2", FONT_TITLE, COMP_TEXT_LEFT, Logic_GetBattleAttributeColor(pBattleAttr.bySourceWeaponAttr), 0, True)

            m_pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)

            SetBattleAttrInfo_Weapon(pBattleAttr)

            break
        case stINFOWND_BATTLEATTR::
            TYPE_ATTR_ARMOR_INFO:
                pass  # TODO(snake): port the rest of this
            if pBattleAttr.bySourceArmorAttr == INVALID_BYTE:
                return

            m_pmdBox.SetItem(GetDisplayStringManager().GetString("DST_BATTLEATTR_ARMOR"), "Title", FONT_TITLE, COMP_TEXT_LEFT, INFOCOLOR_7)
            m_pmdBox.SetItem(Logic_GetBattleAttributeName(pBattleAttr.bySourceArmorAttr), "Title2", FONT_TITLE, COMP_TEXT_LEFT, Logic_GetBattleAttributeColor(pBattleAttr.bySourceArmorAttr), 0, True)

            m_pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)

            SetBattleAttrInfo_Armor(pBattleAttr)

            break
        case stINFOWND_BATTLEATTR::
            TYPE_ATTR_UPGRADE:
                pass  # TODO(snake): port the rest of this
            if pBattleAttr.bySourceWeaponAttr == INVALID_BYTE:
                return

            m_pmdBox.SetItem(Logic_GetBattleAttributeName(pBattleAttr.bySourceWeaponAttr), "Title", FONT_TITLE, COMP_TEXT_LEFT, Logic_GetBattleAttributeColor(pBattleAttr.bySourceWeaponAttr))
            m_pmdBox.SetItem(GetDisplayStringManager().GetString("DST_ITEMUPGRADE_INFO_HOIPOI_SLOT_EMPTY_TITLE"), "Title2", FONT_TITLE, COMP_TEXT_LEFT, INFOCOLOR_0, 0, True)
            m_pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)

            m_pmdBox.SetItem(GetDisplayStringManager().GetString("DST_ITEMUPGRADE_INFO_HOIPOI_SLOT_EMPTY_LINE1"), "Line1", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0)
            m_pmdBox.SetItem(Logic_GetBattleAttributeName(pBattleAttr.bySourceWeaponAttr), "Line2_Attr_1", FONT_TEXT, COMP_TEXT_LEFT, Logic_GetBattleAttributeColor(pBattleAttr.bySourceWeaponAttr))
            m_pmdBox.SetItem(GetDisplayStringManager().GetString("DST_ITEMUPGRADE_INFO_HOIPOI_SLOT_EMPTY_LINE2_1"), "Line2_1", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0, 0, True)
            m_pmdBox.SetItem(Logic_GetBattleAttributeName(pBattleAttr.bySourceWeaponAttr), "Line2_Attr_2", FONT_TEXT, COMP_TEXT_LEFT, Logic_GetBattleAttributeColor(pBattleAttr.bySourceWeaponAttr), 0, True)
            m_pmdBox.SetItem(GetDisplayStringManager().GetString("DST_ITEMUPGRADE_INFO_HOIPOI_SLOT_EMPTY_LINE2_2"), "Line2_2", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0, 0, True)
            m_pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)

            SetBattleAttrInfo_Upgrade(pBattleAttr)

            m_pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )
            m_pmdBox.SetItem( GetDisplayStringManager().GetString( "DST_ITEMUPGRADE_INFO_HOIPOI_SLOT_EMPTY_LINE3" ), "Line3", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0 )
        break
        case _:
            return

    m_pmdBox.DrawItem()

#
# \brief 퀘스트 서치된 정보를 표시한다
# \param pAttr	(QUEST_SEARCH_LIST*) 퀘스트 NPC이름, 퀘스트 이름 정보 포함
def SetQuestSearch(self, pQuestInfo) -> "VOID":
    m_pmdBox.Clear()

    acBuffer = ""
    byNPCCount = 0
    byQuestCount = 100

    it = pQuestInfo.begin()
    while True:  # was: for(; it != pQuestInfo->end() ; ++it)  TODO(snake): figure out what this loop does
        # NPC 이름
        _itoa_s(byNPCCount, acBuffer, 10)
        m_pmdBox.SetItem( it.pwstrNPCName.c_str(), acBuffer, FONT_TITLE, COMP_TEXT_LEFT, NTL_PARTY_NAME_COLOR )

        # 퀘스트 이름
        pListQuestTitle = it.pListQuestTitle
        it_QuestInfo = pListQuestTitle.begin()
        while True:  # was: for(; it_QuestInfo != pListQuestTitle->end() ; ++it_QuestInfo)  TODO(snake): figure out what this loop does
            _itoa_s(byQuestCount, acBuffer, 10)
            m_pmdBox.SetItem( (*it_QuestInfo).c_str(), acBuffer, FONT_TITLE, COMP_TEXT_LEFT, COLOR_QUEST )

            byQuestCount += 1

        byNPCCount += 1

        if byNPCCount < pQuestInfo.size():
            m_pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )

    m_pmdBox.DrawItem()

#
# \brief 현재 속성의 공격 효율 정보를 출력한다.
# \param pAttr	(stINFOWND_BATTLEATTR*) 전투 속성 정보
def SetBattleAttrInfo_Weapon(self, pAttr) -> "VOID":
    awcBuffer = [None] * 256  # was WCHAR[256]
    acLine = [None] * 32  # was CHAR[32]
    Bonus = 0.

    # Target Weapon Attribute 의 값이 INVALID 라면 대상이 없는 것임
    if pAttr.bySourceWeaponAttr == INVALID_BYTE:
        return

    if pAttr.bySourceWeaponAttr != BATTLE_ATTRIBUTE_NONE:
        Bonus = pAttr.afSourceOffenceBonus[pAttr.bySourceWeaponAttr] - 5.

    for i in range(BATTLE_ATTRIBUTE_NONE, BATTLE_ATTRIBUTE_COUNT):
        sprintf_s(acLine, 32, "Info%d", i)
        m_pmdBox.SetItem(Logic_GetBattleAttributeName(i), acLine, FONT_TEXT, COMP_TEXT_LEFT, Logic_GetBattleAttributeColor(i))

        # 현재 속성에게의 공격력 + 보너스 공격력을 표시한다.
        fRate = Bonus + GetBattleAttributeEffectApplyValue(i, pAttr.bySourceWeaponAttr)
        swprintf_s(awcBuffer, 256, GetDisplayStringManager().GetString("DST_BATTLEATTR_ATTACK_RATE_TARGET"), fRate)

        sprintf_s(acLine, 32, "Info%d", i + BATTLE_ATTRIBUTE_COUNT)
        m_pmdBox.SetItem(awcBuffer, acLine, FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0, 0, True)


#
# \brief 현재 속성의 방어 효율 정보를 출력한다.
# \param pAttr	(stINFOWND_BATTLEATTR*) 전투 속성 정보
def SetBattleAttrInfo_Armor(self, pAttr) -> "VOID":
    awcBuffer = [None] * 256  # was WCHAR[256]
    acLine = [None] * 32  # was CHAR[32]
    Bonus = 0.

    DBO_WARNING_MESSAGE("B")
    # If the value of Target Weapon Attribute is INVALID, it means there is no target
    if pAttr.bySourceArmorAttr == INVALID_BYTE:
        return

    if pAttr.bySourceArmorAttr != BATTLE_ATTRIBUTE_NONE:
        Bonus = pAttr.afSourceDefenceBonus[pAttr.bySourceArmorAttr] - 5.

    for i in range(BATTLE_ATTRIBUTE_NONE, BATTLE_ATTRIBUTE_COUNT):
        sprintf_s( acLine, 32, "Info%d", i )
        m_pmdBox.SetItem( Logic_GetBattleAttributeName( i ), acLine, FONT_TEXT, COMP_TEXT_LEFT, Logic_GetBattleAttributeColor( i ) )

        # Displays the defense (power) against the current attribute + bonus defense.
        fRate = Bonus + GetBattleAttributeEffectApplyValue(i, pAttr.bySourceArmorAttr)
        swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BATTLEATTR_DEFENCE_RATE_TARGET" ), fRate )

        sprintf_s( acLine, 32, "Info%d", i+BATTLE_ATTRIBUTE_COUNT )
        m_pmdBox.SetItem( awcBuffer, acLine, FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0, 0, True )

#VOID CInfoWindowGui::SetBattleAttrInfo_Attack_Rate( stINFOWND_BATTLEATTR* pAttr )
#{
#	DBO_WARNING_MESSAGE("C");
#	if( pAttr->bySourceWeaponAttr == INVALID_BYTE )
#		return;
#
#	WCHAR awcBuffer[256];
#
#	RwReal fBonusRate = GetBattleAttributeEffectApplyValue( pAttr->bySourceWeaponAttr );
#	//fBonusRate += ( pAttr->afSourceOffenceBonus[pAttr->bySourceWeaponAttr] - pAttr->afTargetDefenceBonus[pAttr->byTargetArmorAttr] );
#
#	RwUInt32 uiColor = INFOCOLOR_0;
#	if( fBonusRate < 0.0f )
#		uiColor = INFOCOLOR_5;
#	else if( fBonusRate > 0.0f )
#		uiColor = INFOCOLOR_3;
#
#	swprintf_s( awcBuffer, 256, GetDisplayStringManager()->GetString( "DST_BATTLEATTR_ATTACK_RATE" ), fBonusRate );
#	m_pmdBox->SetItem( awcBuffer, "AttackRate", FONT_TEXT, COMP_TEXT_LEFT, uiColor );
#
#
#}

#VOID CInfoWindowGui::SetBattleAttrInfo_Defence_Rate( stINFOWND_BATTLEATTR* pAttr )
#{
#	DBO_WARNING_MESSAGE("D");
#	if(pAttr->byTargetWeaponAttr == INVALID_BYTE )
#		return;
#
#	WCHAR awcBuffer[256];
#
#	RwReal fBonusRate = GetBattleAttributeEffectApplyValue( pAttr->bySourceArmorAttr );
#	//fBonusRate += ( pAttr->afSourceDefenceBonus[pAttr->bySourceArmorAttr] - pAttr->afTargetOffenceBonus[pAttr->byTargetWeaponAttr]);
#
#	RwUInt32 uiColor = INFOCOLOR_0;
#	if( fBonusRate < 0.0f )
#		uiColor = INFOCOLOR_5;
#	else if( fBonusRate > 0.0f )
#		uiColor = INFOCOLOR_3;
#	swprintf_s( awcBuffer, 256, GetDisplayStringManager()->GetString( "DST_BATTLEATTR_DEFENCE_RATE" ), fBonusRate );
#	m_pmdBox->SetItem( awcBuffer, "DefenceRate", FONT_TEXT, COMP_TEXT_LEFT, uiColor );
#}

def SetBattleAttrInfo_Upgrade(self, pAttr) -> "VOID":
    awcBuffer = [None] * 512  # was WCHAR[512]
    acLine = [None] * 32  # was CHAR[32]
    awcPropName = [None] * 32  # was WCHAR[32]

    #DBO_WARNING_MESSAGE("E");
    for i in range(BATTLE_ATTRIBUTE_NONE, BATTLE_ATTRIBUTE_COUNT):
        if i == pAttr.bySourceWeaponAttr:
            continue

        sprintf_s(acLine, 32, "Info%d", i)
        m_pmdBox.SetItem(Logic_GetBattleAttributeName(i), acLine, FONT_TEXT, COMP_TEXT_LEFT, Logic_GetBattleAttributeColor(i))
        sprintf_s(acLine, 32, "Info%d_1", i)
        m_pmdBox.SetItem(GetDisplayStringManager().GetString("DST_ITEMUPGRADE_INFO_HOIPOI_SLOT_ATTR"), acLine, FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0, 0, True)

        # Displays the ATK of the current attribute + Bonus ATK.
        fRate = GetBattleAttributeEffectApplyValue(i, pAttr.bySourceArmorAttr) + pAttr.afSourceOffenceBonus[pAttr.bySourceWeaponAttr]
        uiColor = INFOCOLOR_0

        if fRate >= 0.0:
            swprintf_s(awcBuffer, 256, GetDisplayStringManager().GetString("DST_ITEMUPGRADE_INFO_HOIPOI_SLOT_ATTR_BETTER"), fRate)
            uiColor = INFOCOLOR_2
        else:
            swprintf_s(awcBuffer, 256, GetDisplayStringManager().GetString("DST_ITEMUPGRADE_INFO_HOIPOI_SLOT_ATTR_WORSE"), abs(fRate))
            uiColor = INFOCOLOR_5

        sprintf_s(acLine, 32, "Info%d_2", i)
        m_pmdBox.SetItem(awcBuffer, acLine, FONT_TEXT, COMP_TEXT_LEFT, uiColor, 0, True)
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def GetSystemEffectData(self, uiSystemEffectIdx, fValue, wstrText, byPercentType, pSkillData=None */, pColor=None */, pBuffShow=None */) -> "RwBool":
    if uiSystemEffectIdx == INVALID_TBLIDX:
        return False

    if not Logic_GetSystemEffectText( uiSystemEffectIdx, fValue, wstrText, byPercentType, pSkillData, pColor, pBuffShow ):
        if Logic_IsUIDevInfoVisible():
            buf = [None] * 256  # was char[256]
            sprintf_s( buf, 256, "SystemEffectId(%u) Error", uiSystemEffectIdx )
            m_pmdBox.SetItem( wstrText.c_str(), buf, FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_5 )
        return False

    if pBuffShow and not (*pBuffShow):
        return False

    return True

def EquipInfoProc(self, pData) -> "VOID":
    if GetInfoWndManager().GetRequestGui() == DIALOG_STATUS:
        return

    if EQUIP_TYPE_FIRST > pData.byEquip_Type or EQUIP_TYPE_LAST < pData.byEquip_Type:
        return

    flagSlotType = pData.dwEquip_Slot_Type_Bit_Flag
    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()

    # BitFlag지만 한슬롯만 지정되어 있다.
    if flagSlotType & EQUIP_SLOT_FLAG_HAND:
        SetEquipInfo( m_pmdEquipInfo[0], pInventory.GetEquipItem( EQUIP_SLOT_TYPE_HAND ) )
    elif flagSlotType & EQUIP_SLOT_FLAG_SUB_WEAPON:
        SetEquipInfo( m_pmdEquipInfo[0], pInventory.GetEquipItem( EQUIP_SLOT_TYPE_SUB_WEAPON ) )
    elif flagSlotType & EQUIP_SLOT_FLAG_JACKET:
        SetEquipInfo( m_pmdEquipInfo[0], pInventory.GetEquipItem( EQUIP_SLOT_TYPE_JACKET ) )
    elif flagSlotType & EQUIP_SLOT_FLAG_PANTS:
        SetEquipInfo( m_pmdEquipInfo[0], pInventory.GetEquipItem( EQUIP_SLOT_TYPE_PANTS ) )
    elif flagSlotType & EQUIP_SLOT_FLAG_BOOTS:
        SetEquipInfo( m_pmdEquipInfo[0], pInventory.GetEquipItem( EQUIP_SLOT_TYPE_BOOTS ) )
    elif flagSlotType & EQUIP_SLOT_FLAG_SCOUTER:
        SetEquipInfo( m_pmdEquipInfo[0], pInventory.GetEquipItem( EQUIP_SLOT_TYPE_SCOUTER ) )
    elif flagSlotType & EQUIP_SLOT_FLAG_QUEST:
        SetEquipInfo( m_pmdEquipInfo[0], pInventory.GetEquipItem( EQUIP_SLOT_TYPE_QUEST ) )
    elif flagSlotType & EQUIP_SLOT_FLAG_NECKLACE:
        SetEquipInfo( m_pmdEquipInfo[0], pInventory.GetEquipItem( EQUIP_SLOT_TYPE_NECKLACE ) )
    elif flagSlotType & EQUIP_SLOT_FLAG_EARRING_1 or flagSlotType & EQUIP_SLOT_FLAG_EARRING_2:
        if SetEquipInfo( m_pmdEquipInfo[0], pInventory.GetEquipItem( EQUIP_SLOT_TYPE_EARRING_1 ) ):
            SetEquipInfo( m_pmdEquipInfo[1], pInventory.GetEquipItem( EQUIP_SLOT_TYPE_EARRING_2 ) )
        else:
            SetEquipInfo( m_pmdEquipInfo[0], pInventory.GetEquipItem( EQUIP_SLOT_TYPE_EARRING_2 ) )
    elif flagSlotType & EQUIP_SLOT_FLAG_RING_1 or flagSlotType & EQUIP_SLOT_FLAG_RING_2:
        if SetEquipInfo( m_pmdEquipInfo[0], pInventory.GetEquipItem( EQUIP_SLOT_TYPE_RING_1 ) ):
            SetEquipInfo( m_pmdEquipInfo[1], pInventory.GetEquipItem( EQUIP_SLOT_TYPE_RING_2 ) )
        else:
            SetEquipInfo( m_pmdEquipInfo[0], pInventory.GetEquipItem( EQUIP_SLOT_TYPE_RING_2 ) )
    elif flagSlotType & EQUIP_SLOT_FLAG_COSTUME_SET:
        SetEquipInfo(m_pmdEquipInfo[0], pInventory.GetEquipItem(EQUIP_SLOT_TYPE_COSTUME_SET))
    elif flagSlotType & EQUIP_SLOT_FLAG_COSTUME_HAIR_STYLE:
        SetEquipInfo(m_pmdEquipInfo[0], pInventory.GetEquipItem(EQUIP_SLOT_TYPE_COSTUME_HAIR_STYLE))
    elif flagSlotType & EQUIP_SLOT_FLAG_COSTUME_MASK:
        SetEquipInfo(m_pmdEquipInfo[0], pInventory.GetEquipItem(EQUIP_SLOT_TYPE_COSTUME_MASK))
    elif flagSlotType & EQUIP_SLOT_FLAG_COSTUME_HAIR_ACCESSORY:
        SetEquipInfo(m_pmdEquipInfo[0], pInventory.GetEquipItem(EQUIP_SLOT_TYPE_COSTUME_HAIR_ACCESSORY))
    elif flagSlotType & EQUIP_SLOT_FLAG_COSTUME_BACK_ACCESSORY:
        SetEquipInfo(m_pmdEquipInfo[0], pInventory.GetEquipItem(EQUIP_SLOT_TYPE_COSTUME_BACK_ACCESSORY))

def SetEquipInfo(self, pmdBox, hSerial) -> "RwBool":
    pItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hSerial ) )

    if pItem:
        pmdBox.Clear()
        pmdBox.SetItem( GetDisplayStringManager().GetString( "DST_ITEM_ALREADY_EQUIPPED" ), "EquippedItem", FONT_TEXT, 0, INFOCOLOR_7 )

        pItemAttr = CNtlSobItemAttr( pItem.GetSobAttr() )
        SetItemInfo( pmdBox, pItem, pItemAttr, False )
        pmdBox.GetParent().Show( True )
        return True

    return False

def SetItemInfo_RecipeInfo(self, pmdBox, pData) -> "VOID":
    pTblDat = API_GetTableContainer().GetUseItemTable().FindData( pData.Use_Item_Tblidx )
    if pTblDat == None:
        awcBuffer = [None] * 128  # was WCHAR[128]
        swprintf_s( awcBuffer, 128, L"Not exist USE_ITEM_TABLEDAT of index : %d", pData.Use_Item_Tblidx )
        m_pmdBox.SetItem( awcBuffer, "ErrorUseItem", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0 )
    else:
        m_pmdBox.SetBlankLine( INFOWND_BLANKLINE_HEIGHT )

        pRecipeDat = API_GetTableContainer().GetItemRecipeTable().FindData( pTblDat.aSystem_Effect_Value[0] )
        if pRecipeDat == None:
            awcBuffer = [None] * 128  # was WCHAR[128]
            swprintf_s( awcBuffer, 128, L"Not exist ITEM_RECIPE_TBLDAT of index : %d", pTblDat.aSystem_Effect_Value[0] )
            m_pmdBox.SetItem( awcBuffer, "ErrorUseItem", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0 )
            return

        #  recipe type
        m_pmdBox.SetItem( Logic_GetHoipoiMixSkillName( pRecipeDat.byRecipeType ), "RecipeType", FONT_TEXT, COMP_TEXT_RIGHT, INFOCOLOR_7 )

        # conditions
        m_pmdBox.SetItem( GetDisplayStringManager().GetString( "DST_INFOWINDOW_USE_STATE" ), "UseRequirements", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0)
        m_pmdBox.SetItem( GetDisplayStringManager().GetString( "DST_SCOUTER_SCOUTER_NAME" ), "UseRequirementsData", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_5 )

        awcBufferLevel = [None] * 32  # was WCHAR[32]
        swprintf_s( awcBufferLevel, 32, GetDisplayStringManager().GetString( "DST_INFOWINDOW_MAKE_LEVEL" ), pRecipeDat.byNeedMixLevel )
        m_pmdBox.SetItem( awcBufferLevel, "MakeLevel", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_5 )

        m_pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)

        # required items
        m_pmdBox.SetItem( GetDisplayStringManager().GetString( "DST_INFOWINDOW_RECIPE_MAT" ), "Materials", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0)
        for i in range(0, DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM):
            if pRecipeDat.asMaterial[i].materialTblidx != INVALID_TBLIDX:
                pItemData = API_GetTableContainer().GetItemTable().FindData( pRecipeDat.asMaterial[i].materialTblidx )
                if pItemData:
                    strItem = API_GetTableContainer().GetTextAllTable().GetItemTbl().GetText( pItemData.Name )

                    acBuffer = [None] * 16  # was CHAR[16]
                    sprintf_s( acBuffer, 16, "Material%d", i )

                    pmdBox.SetItem( strItem.c_str(), acBuffer, FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_7)

        m_pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)

        # receive items
        m_pmdBox.SetItem( GetDisplayStringManager().GetString( "DST_INFOWINDOW_CREATE_ITEM" ), "CreateItems", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0)
        for i in range(0, DBO_MAX_COUNT_RECIPE_CREATE_ITEM):
            if pRecipeDat.asCreateItemTblidx[i].itemTblidx != INVALID_TBLIDX:
                # 아이템 텍스트를 꺼내온다.
                pItemData = API_GetTableContainer().GetItemTable().FindData( pRecipeDat.asCreateItemTblidx[i].itemTblidx )

                strItem = API_GetTableContainer().GetTextAllTable().GetItemTbl().GetText( pItemData.Name )

                acBuffer = [None] * 16  # was CHAR[16]
                sprintf_s( acBuffer, 16, "Create%d", i )

                awcBuffer = [None] * 128  # was WCHAR[128]
                swprintf_s( awcBuffer, 128, L"%s(%s, %d%%)", strItem.c_str(), Logic_GetItemRankName(pItemData.byRank), pRecipeDat.asCreateItemTblidx[i].itemRate )

                pmdBox.SetItem( awcBuffer, acBuffer, FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_7)

        m_pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)

        # crafting fee
        m_pmdBox.SetItem( GetDisplayStringManager().GetString( "DST_INFOWINDOW_MAKE_ZENNY" ), "NeedMakeZenny", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0)

        awcBuffer = [None] * 128  # was WCHAR[128]
        swprintf_s( awcBuffer, 128, GetDisplayStringManager().GetString( "DST_INFOWINDOW_ZENNY" ), Logic_FormatZeni(pRecipeDat.dwNeedMixZenny) )
        m_pmdBox.SetItem( awcBuffer, "NeedMakeZennyData", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_7 )

        m_pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)

        # npc shop price
        m_pmdBox.SetItem( GetDisplayStringManager().GetString( "DST_INFOWINDOW_SELL_PRICE" ), "SellingZenny", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0 )

        swprintf_s( awcBuffer, 128, GetDisplayStringManager().GetString( "DST_INFOWINDOW_ZENNY" ), Logic_FormatZeni(pData.dwCost) )
        m_pmdBox.SetItem( awcBuffer, "SellingZennyData", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0 )

# tw: a sealed mascot item shows the mascot it holds (see eMASCOT_SEAL_OPTION)
def SetItemInfo_SealedMascot(self, pmdBox, pOptionSet) -> "VOID":
    if pOptionSet == None:
        return

    sMascot: "sMASCOT_DATA_EX" = None
    memset(sMascot, 0, len(sMascot))
    sMascot.tblidx = pOptionSet.GetRandomOptionValue(MASCOT_SEAL_OPTION_TBLIDX)
    sMascot.dwMaxVP = pOptionSet.GetRandomOptionValue(MASCOT_SEAL_OPTION_VP)
    sMascot.byItemRank = pOptionSet.GetRandomOptionValue(MASCOT_SEAL_OPTION_RANK)
    sMascot.dwCurExp = pOptionSet.GetRandomOptionValue(MASCOT_SEAL_OPTION_EXP)

    if API_GetTableContainer().GetMascotStatusTable().FindData(sMascot.tblidx) == None:
        return

    pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)
    pmdBox.Format("SealedMascotName", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0, 0, False, L"%s", Logic_GetMascotName(sMascot.tblidx))
    pmdBox.Format("SealedMascotRank", FONT_TEXT, COMP_TEXT_RIGHT, INFOCOLOR_0, 10, True, L"%s", Logic_GetMascotRankName(sMascot.byItemRank))

    # sealing keeps the max VP only, the mascot comes back full
    pmdBox.Format("SealedMascotVP", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_7, 0, False, L"VP  : %u", sMascot.dwMaxVP)

    dwNeedExp = Logic_GetMascotNeedExp(sMascot)
    nExpPercent = dwNeedExp > 0 ? min(100.0, sMascot.dwCurExp / dwNeedExp * 100.0) : 100
    pmdBox.Format("SealedMascotExp", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_7, 0, False, L"Exp : %d%%", nExpPercent)

    for i in range(0, DBO_MASCOT_MAX_SKILL_COUNT):
        skillTblidx = pOptionSet.GetRandomOptionValue(MASCOT_SEAL_OPTION_SKILL_FIRST + i)
        if skillTblidx == INVALID_TBLIDX or skillTblidx == 0:
            continue

        pwcSkillName = Logic_GetSkillName(skillTblidx)
        if pwcSkillName == None:
            continue

        acName = [None] * 32  # was RwChar[32]
        sprintf_s(acName, len(acName), "SealedMascotSkill%u", int(i))
        pmdBox.Format(acName, FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_7, 0, False, L"- %s", pwcSkillName)

# Mascot
# Updates the info window with the details of the specified mascot
def SetMascotInfo(self, pData) -> "VOID":
    # Clear any previous information in the info window
    m_pmdBox.Clear()

    # Retrieve item data based on the provided table index of the mascot
    itemData = Logic_GetItemDataFromTable(pData.tblidx)

    # some mascots have no item row, show their name only
    if itemData:
        SetItemInfo_Name(m_pmdBox, itemData, 0, pData.byItemRank, True)
        SetItemInfo_Attr_Info(m_pmdBox, itemData, itemData.byBattle_Attribute)
    else:
        m_pmdBox.Format("Name", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0, 0, False, L"%s", Logic_GetMascotName(pData.tblidx))

    # Add a blank line for visual separation in the info window
    m_pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)

    # Construct and set the current VP (Vital Points) information in the info window
    VP = "VP  : " + std.to_string(pData.dwCurVP) + " / " + std.to_string(pData.dwMaxVP)
    m_pmdBox.SetItem(VP.c_str(), "VP", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0)

    # Add another blank line for visual separation
    m_pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)

    # Calculate the experience percentage and construct the display string
    # a max rank mascot has no exp to gain
    ExpPercent = pData.dwMaxExp > 0 ? min(100.0, (pData.dwCurExp / pData.dwMaxExp) * 100.0) : 100
    EXP = "Exp : " + std.to_string(ExpPercent) + "%"

    # Set the experience information in the info window
    m_pmdBox.SetItem(EXP.c_str(), "EXP", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_0)

    # Finally, draw the updated items in the info window
    m_pmdBox.DrawItem()

# Updates the info window with the details of the specified mascot skill
def SetMascotSkillInfo(self, pData) -> "VOID":
    # Clear any previous information in the info window
    m_pmdBox.Clear()

    #////////////////////////////////////////////////////////////////////////////
    # Skill Information

    pString = None

    # Set the skill name, grade, and class details for the skill
    SetSkillInfo_NameGradeClass(pData, True)  # Skill Name

    # Set the conditions required to use the skill
    SetSkillInfo_UseCondition(pData, pData)  # Usage Conditions

    # Set the effect data of the skill (what the skill does)
    SetSkillInfo_EffectData(pData, INFOCOLOR_7)  # Effect Data

    # Set the type of application for the skill (who or what the skill applies to)
    SetSkillInfo_AppointApply(pData)  # Application Type

    # Set parameters like cooldown duration for the skill
    SetSkillInfo_Parameter(None, pData, pData, False)  # Skill Cooldown Time

    # If the request is not from a quick slot dialog, show information about the next skill in the chain, if applicable
    if GetInfoWndManager().GetRequestGui() != DIALOG_QUICKSLOT:
        # Check if there is a next skill in the chain (skill upgrade)
        if pData.dwNextSkillTblidx != INVALID_TBLIDX:
            # Retrieve the next skill's data from the skill table
            pSkillTable = API_GetTableContainer().GetSkillTable()
            pNextData = sSKILL_TBLDAT(pSkillTable.FindData(pData.dwNextSkillTblidx))

            # Add a blank line for visual separation
            m_pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)

            # Display information about the next skill's grade
            pString = WCHAR(GetDisplayStringManager().GetString("DST_SKILL_GRADE"))
            m_pmdBox.Format("NextSkillGrade", FONT_TEXT, COMP_TEXT_LEFT, INFOCOLOR_9, 0, False, pString, pNextData.bySkill_Grade)

            # Set the conditions required to use the next skill
            SetSkillInfo_UseCondition(pNextData, pNextData, True)

            # Set the effect data for the next skill
            SetSkillInfo_EffectData(pNextData, INFOCOLOR_9, 1)

            # Add another blank line for visual separation
            m_pmdBox.SetBlankLine(INFOWND_BLANKLINE_HEIGHT)

            # Set parameters like cooldown for the next skill
            SetSkillInfo_Parameter(None, pNextData, pNextData, True)

    #////////////////////////////////////////////////////////////////////////////
    # Draw the updated items in the info window
    m_pmdBox.DrawItem()
