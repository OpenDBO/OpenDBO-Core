# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/QuickSlotGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/QuickSlotGui.cpp` (3346 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from QuickSlotGui import *  # noqa: F403 (it is fine)

# Core
from NtlDebug import *  # noqa: F403 (it is fine)

# Presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLDef import *  # noqa: F403 (it is fine)

# sharde
from NtlSkill import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)

# Simulation
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSkillContainer import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSob import *  # noqa: F403 (it is fine)
from NtlSobIcon import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobSkill import *  # noqa: F403 (it is fine)
from NtlSobSkillIcon import *  # noqa: F403 (it is fine)
from NtlSobHTBSkill import *  # noqa: F403 (it is fine)
from NtlSobActionSkill import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSobSkillAttr import *  # noqa: F403 (it is fine)
from NtlSobHTBSkillAttr import *  # noqa: F403 (it is fine)
from NtlSobActionSkillAttr import *  # noqa: F403 (it is fine)
from InputActionMap import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)

# Table
from ItemTable import *  # noqa: F403 (it is fine)
from SkillTable import *  # noqa: F403 (it is fine)
from HTBSetTable import *  # noqa: F403 (it is fine)
from ActionTable import *  # noqa: F403 (it is fine)
from UseItemTable import *  # noqa: F403 (it is fine)

# Dbo
from DboDef import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)
from PopupManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from ChatGui import *  # noqa: F403 (it is fine)
from GUISoundDefine import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)


#//////////////////////////////////////////////
# Info:
#
# State: CHECK_FLAG_TARGETAPPLY disabled, so icons are shown as active. Since we added the "Select target" option when click on skills, it is no longer required to have this flag.
#

#//////////////////////////////////////////////////////////////////////////////
# ! CQuickslotItem

def __init__(self, arg1):
    m_eEnableState = ENABLE
    m_flagUseableCheck = 0
    m_uiSLClassID = INVALID_BYTE
    m_byQuickSlotID = INVALID_BYTE

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def GetFirstIcon(self, arg1) -> "CNtlSobIcon":
    pIcon = None
    iter: "LIST_QUICKSLOTOBJ_ITER" = None

    for iter in range(m_listObj.begin(), m_listObj.end()):
        pObj = &(*iter)

        if IsItem():
            pItemAttr = CNtlSobItemAttr( pObj.pIcon.GetSobObj().GetSobAttr() )

            if pItemAttr.IsNeedToIdentify():
                continue
            else:
                pIcon = pObj.pIcon
        else:
            pIcon = pObj.pIcon


    return pIcon

def GetFirstSerialID(self, arg1) -> "RwUInt32":
    hSerial = INVALID_SERIAL_ID
    iter: "LIST_QUICKSLOTOBJ_ITER" = None

    for iter in range(m_listObj.begin(), m_listObj.end()):
        pObj = &(*iter)

        if IsItem():
            pItemAttr = CNtlSobItemAttr( pObj.pIcon.GetSobObj().GetSobAttr() )

            if pItemAttr.IsNeedToIdentify():
                continue
            else:
                hSerial = pObj.hSerial
        else:
            hSerial = pObj.hSerial

    return hSerial

def GetStackCount(self, arg1) -> "RwInt32":
    if not IsItem():
        return 0

    iter: "LIST_QUICKSLOTOBJ_ITER" = None
    nStackCount = 0

    for iter in range(m_listObj.begin(), m_listObj.end()):
        pObj = &(*iter)
        pItemAttr = CNtlSobItemAttr( pObj.pIcon.GetSobObj().GetSobAttr() )

        if pItemAttr.IsNeedToIdentify():
            continue

        nStackCount += pItemAttr.GetStackNum()

    return nStackCount

def IsValid(self, arg1) -> "RwBool":
    if m_listObj.size():
        return True
    else:
        return False

def IsItem(self, arg1) -> "RwBool":
    if m_uiSLClassID == SLCLASS_ITEM_ICON:
        return True
    else:
        return False

def HasObj(self, hSerialID) -> "CQuickSlotItem.stQUICKSLOTOBJ":
    iter: "LIST_QUICKSLOTOBJ_ITER" = None

    for iter in range(m_listObj.begin(), m_listObj.end()):
        pObj = &(*iter)
        if pObj.hSerial == hSerialID:
            return pObj

    return None

def SetItem(self, hSerialID, pIcon, byQuickSlotID) -> "VOID":
    stOBJ: "stQUICKSLOTOBJ" = None
    stOBJ.hSerial = hSerialID
    stOBJ.pIcon = pIcon

    m_listObj.push_back( stOBJ )

    m_uiSLClassID = pIcon.GetClassID()
    m_byQuickSlotID = byQuickSlotID

    NTL_ASSERT( byQuickSlotID >= 0 and byQuickSlotID < 48, "CQuickSlotItem::SetItem : SlotID Error!(" << byQuickSlotID << ")" )

def UnSetItem(self, hSerialID) -> "RwBool":
    iter: "LIST_QUICKSLOTOBJ_ITER" = None

    for iter in range(m_listObj.begin(), m_listObj.end()):
        pObj = &(*iter)

        if pObj.hSerial == hSerialID:
            m_listObj.erase( iter )

            if IsValid():
                pNextObj = &(*m_listObj.begin())

                if IsItem():
                    pItem = CNtlSobItem( pNextObj.pIcon.GetSobObj() )
                    pItemAttr = CNtlSobItemAttr( pItem.GetSobAttr() )

                    GetDboGlobal().GetGamePacketGenerator().SendSetIconToQuickSlot( pItemAttr.GetTblIdx(), m_byQuickSlotID, QUICK_SLOT_TYPE_ITEM, pItem.GetParentItemSlotIdx() + CONTAINER_TYPE_BAG1, pItem.GetItemSlotIdx() )
                return False
            else:
                m_eEnableState = ENABLE
                m_flagUseableCheck = 0
                m_uiSLClassID = INVALID_BYTE
                m_byQuickSlotID = INVALID_BYTE
                return True


    if IsValid():
        return False
    else:
        return True

def UnSetItem(self, arg1) -> "VOID":
    iter: "LIST_QUICKSLOTOBJ_ITER" = None

    m_listObj.clear()
    m_eEnableState = ENABLE
    m_flagUseableCheck = 0
    m_uiSLClassID = INVALID_BYTE
    m_byQuickSlotID = INVALID_BYTE

VOID CQuickSlotItem.operator = ( CQuickSlotItem QuickSlotItem )
    m_listObj = QuickSlotItem.m_listObj
    m_eEnableState = QuickSlotItem.m_eEnableState
    m_flagUseableCheck = QuickSlotItem.m_flagUseableCheck
    m_uiSLClassID = QuickSlotItem.m_uiSLClassID
    m_byQuickSlotID = QuickSlotItem.m_byQuickSlotID

#//////////////////////////////////////////////////////////////////////////////
# ! Define

QUICK_STACK_WIDTH = 10
QUICK_STACK_HEIGHT = 10
QUICK_RPTYPE_OFFSET = 21

SLOTID_TO_ROW = lambda id: (id/QUICKSLOT_MAXCOL)
SLOTID_TO_COL = lambda id: (id%QUICKSLOT_MAXCOL)
ROWCOL_TO_SLOTID = lambda row,col: (row*QUICKSLOT_MAXCOL+col)

#//////////////////////////////////////////////////////////////////////////////
# ! Constructor & Destructor

def __init__(self, arg1):
    Init()

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )
    Init()

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


#//////////////////////////////////////////////////////////////////////////////
# ! Operation

def Init(self, arg1) -> "VOID":
    pEffectRange = None
    for j in range(0, QUICKSLOT_MAX_VISIBLE_ROW):
        for i in range(0, QUICKSLOT_MAXCOL):
            m_anFocusEffect[j][i] = SLOT_FOCUS_NONE
            m_apstbStackNum[j][i] = None
            m_apflaEffect[j][i] = None
            m_abPushDownKey[j][i] = False
            m_abIsProcDownKey[j][i] = False

            # 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占승듸옙
            m_afPushDownKeyElapsed[j][i] = 0.0
            m_abEnableIgnoreUp[j][i] = False

    m_nCurrentRow = 0
    m_nVisibleRowCount = 1

    m_nLSelectedSlotIdx = -1
    m_nRSelectedSlotIdx = -1
    m_nMouseOnIndex = -1
    m_nPushDownIndex = -1

    m_pUpRowBtn = None
    m_pDownRowBtn = None
    # m_ppnlAlt = NULL;
    # m_ppnlCtrl = NULL;

    m_bAttackMode = False
    m_uiEffectFrame = 0

    m_bLock = True
    m_bIconMoveLock = False

    m_nEnableIgnoreIndex = -1
    m_fPushDownMouseElapsed = 0.0
    m_bIsProcMouseSelected = None

def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION("CQuickSlotGui::Create")

    # 占쏙옙占쏙옙占쌌쇽옙 占쏙옙占시듸옙 Component 占쏙옙占쏙옙
    if not CNtlPLGui.Create( "", "gui\\QuickSlot.srf", "gui\\QuickSlot.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( CNtlPLGuiManager.GetInstance().GetGuiManager() )

    # 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙 占쌥뱄옙占쏙옙 占십울옙占쏙옙 占쏙옙占쏙옙占쏙옙트占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙
    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )
    m_pUpRowBtn = (gui.CButton*)GetComponent( "btnSlotPrev" )
    m_pDownRowBtn = (gui.CButton*)GetComponent( "btnSlotNext" )
    m_pRowNum = (gui.CStaticBox*)GetComponent( "stbNum" )

    # 占쏙옙占쏙옙占쏙옙占쌔댐옙.
    m_slotUpRowClick = m_pUpRowBtn.SigClicked().Connect( self, CQuickSlotGui.OnClickedUpRow )
    m_slotDownRowClick = m_pDownRowBtn.SigClicked().Connect( self, CQuickSlotGui.OnClickedDownRow )
    m_slotMouseUp = m_pThis.SigMouseUp().Connect( self, CQuickSlotGui.OnMouseUp )
    m_slotMouseDown = m_pThis.SigMouseDown().Connect( self, CQuickSlotGui.OnMouseDown )
    m_slotMouseMove = m_pThis.SigMouseMove().Connect( self, CQuickSlotGui.OnMouseMove )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CQuickSlotGui.OnPaint )
    m_slotMouseLeave = m_pThis.SigMouseLeave().Connect( self, CQuickSlotGui.OnMouseLeave )
    m_slotMove = m_pThis.SigMove().Connect( self, CQuickSlotGui.OnMove )

    # QuickSlot CoordSet
    SetSlotRectHardCode()
    m_pRowNum.SetText( m_nCurrentRow + 1 )

    # ������ ����Ű�� �̸��� �����ϰ� ����Ѵ�.
    # 占쏙옙占쏙옙占쏙옙 Index占쏙옙 占십깍옙화占싼댐옙.
    m_anQuickSlotRow[ROW_DEFAULT] = 2
    m_anQuickSlotRow[ROW_EX] = 1
    m_anQuickSlotRow[ROW_EX2] = 0

    CreateShortCutKeyName()
    RegisterShortCutkeyName()

    # InputMap Setting
    LinkActionMap()

    # Update 占쏙옙占쏙옙
    GetNtlGuiManager().AddUpdateFunc( self )

    # Event
    #	LinkMsg( g_EventIconPopupResult, 0 );
    LinkMsg( g_EventIconMoveClick, 0 )
    LinkMsg( g_EventSobInfoUpdate, 0 )
    LinkMsg( g_EventSobCooling, 0 )
    LinkMsg( g_EventSobItemAdd, 0, 0x7000 )  # 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占싱븝옙트占쏙옙 占쌨는댐옙.
    LinkMsg( g_EventSobItemDelete, 0 )
    LinkMsg( g_EventQuickSlotInfo, 0 )
    LinkMsg( g_EventSobDeleteQuickSlotIcon, 0 )
    LinkMsg( g_EventEnableItemIcon, 0 )
    LinkMsg( g_EventAvatarTargetStateChange, 0 )
    LinkMsg( g_EventSobTargetInfoUpdate, 0 )
    LinkMsg( g_EventChangeWorldConceptState )
    LinkMsg( g_EventGameServerChangeOut )
    LinkMsg( g_EventCapsuleLockItemWithoutBag, 0 )
    LinkMsg( g_EventQuickSlotGuiMode )
    LinkMsg( g_EventQuickSlotLockMode )
    LinkMsg( g_EventActionMapLoadInfo )
    LinkMsg( g_EventActionMapUpdateRes )
    LinkMsg( g_EventQuickSlotDelNfy )
    LinkMsg( g_EventSobAttackMode )
    LinkMsg( g_EventTransform )
    LinkMsg(g_EventSobServerUpdateState, 0, 0x7900)
    LinkMsg(g_EventSobServerUpdateCondition, 0, 0x7900)
    LinkMsg(g_EventSkillSelectMode)

    m_pThis.SetPriority( dDIALOGPRIORITY_QUICKSLOT )

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CQuickSlotGui::Destroy")

    ClearQuickSlot()

    DestroyShortCutKeyName()

    #	UnLinkMsg( g_EventIconPopupResult );
    UnLinkMsg( g_EventIconMoveClick )
    UnLinkMsg( g_EventSobInfoUpdate )
    UnLinkMsg( g_EventSobCooling )
    UnLinkMsg( g_EventSobItemAdd )
    UnLinkMsg( g_EventSobItemDelete )
    UnLinkMsg( g_EventQuickSlotInfo )
    UnLinkMsg( g_EventSobDeleteQuickSlotIcon )
    UnLinkMsg( g_EventEnableItemIcon )
    UnLinkMsg( g_EventAvatarTargetStateChange )
    UnLinkMsg( g_EventSobTargetInfoUpdate )
    UnLinkMsg( g_EventChangeWorldConceptState )
    UnLinkMsg( g_EventGameServerChangeOut )
    UnLinkMsg( g_EventCapsuleLockItemWithoutBag )
    UnLinkMsg( g_EventQuickSlotGuiMode )
    UnLinkMsg( g_EventQuickSlotLockMode )
    UnLinkMsg( g_EventActionMapLoadInfo )
    UnLinkMsg( g_EventActionMapUpdateRes )
    UnLinkMsg( g_EventQuickSlotDelNfy )
    UnLinkMsg( g_EventSobAttackMode )
    UnLinkMsg( g_EventTransform )
    UnLinkMsg(g_EventSobServerUpdateState)
    UnLinkMsg(g_EventSobServerUpdateCondition)
    UnLinkMsg(g_EventSkillSelectMode)

    UnLinkActionMap()

    GetNtlGuiManager().RemoveUpdateFunc( self )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show(bOpen)
    return 1

def Update(self, fElapsed) -> "VOID":
    if pEffectRange:
        pEffectRange.Update(fElapsed)

    for i in range(0, m_nVisibleRowCount):
        for j in range(0, QUICKSLOT_MAXCOL):
            nDataRow = GetDataRowIndex( i )

            if m_CoolTimeEffect[i][j].IsWork():
                fCurrentTime = 0.0
                fCurrentTime = m_aQuickSlotItem[nDataRow][j].GetFirstIcon().GetCoolingTime()
                m_CoolTimeEffect[i][j].Update( fCurrentTime )

            if m_abPushDownKey[i][j]:
                m_afPushDownKeyElapsed[i][j] += fElapsed
                if m_afPushDownKeyElapsed[i][j] > 0.5:
                    # 占시곤옙 占십깍옙화
                    m_afPushDownKeyElapsed[i][j] = 0.0

                    hSerial = m_aQuickSlotItem[nDataRow][j].GetFirstSerialID()
                    nEnableState = m_aQuickSlotItem[nDataRow][j].GetEnableState()

                    if hSerial == INVALID_SERIAL_ID or nEnableState != CQuickSlotItem.ENABLE:
                        continue

                    # 다운 되고 있을 때 한번 실행됐다면 해당 슬롯의 KeyDown, KeyUp이 일어나기 전까지는 Flag로 체크하여
                    # ��ų �ߺ� ����� ���´�.
                    if not m_abIsProcDownKey[i][j]:
                        m_abEnableIgnoreUp[i][j] = Logic_UseProcRpBonusSkill( hSerial )
                        m_abIsProcDownKey[i][j] = True

            if m_apflaEffect[i][j].IsVisible():
                m_apflaEffect[i][j].Update( fElapsed )
                m_uiEffectFrame = m_apflaEffect[i][j].GetCurrentFrame()

    # ���� ���콺�� �ٿ��� �ε����� 0���� ũ�ٸ� ( ��ȿ�ϴٸ� )
    # ���콺 �ð��� ������Ʈ�Ѵ�.
    if m_nRSelectedSlotIdx >= 0 and m_nMouseOnIndex == m_nRSelectedSlotIdx:
        m_fPushDownMouseElapsed += fElapsed
        if m_fPushDownMouseElapsed > 0.5:
            # 占시곤옙 占십깍옙화
            m_fPushDownMouseElapsed = 0.0

            nVisibleRow = SLOTID_TO_ROW( m_nRSelectedSlotIdx )
            nCol = SLOTID_TO_COL( m_nRSelectedSlotIdx )
            nDataRow = GetDataRowIndex( nVisibleRow )

            if not IsValidRowIndex( nDataRow ):
                return

            hSerial = m_aQuickSlotItem[nDataRow][nCol].GetFirstSerialID()
            nEnableState = m_aQuickSlotItem[nDataRow][nCol].GetEnableState()

            if hSerial == INVALID_SERIAL_ID or nEnableState != CQuickSlotItem.ENABLE:
                return

            # 다운 되고 있을 때 한번 실행됐다면 해당 슬롯에 다시 MosueSlot 이 일어나기 전까지는 Flag로 체크하여
            # ��ų �ߺ� ����� ���´�.
            if not m_bIsProcMouseSelected:
                m_bIsProcMouseSelected = True

                if Logic_UseProcRpBonusSkill( hSerial ):
                    m_nEnableIgnoreIndex = m_nRSelectedSlotIdx
                else:
                    m_nEnableIgnoreIndex = -1

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventIconMoveClick:
        bPickUpState = msg.pData

        ShowIconDestination()
        nEnableState = bPickUpState ? CQuickSlotItem.ICONPICK_DISABLE : CQuickSlotItem.ICONPICK_ENABLE
        EnableStateIcon( GetIconMoveManager().GetSrcSerial(), nEnableState )
    elif msg.Id == g_EventSobInfoUpdate:
        pData = SNtlEventSobInfoUpdate( msg.pData )

        if pData.hSerialId != GetNtlSLGlobal().GetSobAvatar().GetSerialID():
            return

        # 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙, 占쏙옙占쏙옙 占쏙옙占쏙옙.
        if pData.uiUpdateType & ( EVENT_AIUT_ITEM | EVENT_AIUT_SKILL_RPBONUS ):
            UpdateAllSlot( CHECK_FLAG_ITEMNEED )

        if pData.uiUpdateType & EVENT_AIUT_SKILL_LEVELUP:
            pLevelUpSkill = GetNtlSLGlobal().GetSobAvatar().GetSkillContainer().GetSkill( pData.uiParam1 )
            hSerial = pLevelUpSkill.GetSerialID()

            for i in range(0, QUICKSLOT_MAXROW):
                for j in range(0, QUICKSLOT_MAXCOL):
                    if not m_aQuickSlotItem[i][j].IsItem():
                        if m_aQuickSlotItem[i][j].GetFirstSerialID() == hSerial:
                            # 占쏙옙체占쏙옙 占쏙옙占쌓뤄옙占싱듸옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙 占십는댐옙.
                            if IsVisibleRow( i ):
                                if ROWCOL_TO_SLOTID( i, j ) == m_nMouseOnIndex and GetInfoWndManager().GetRequestGui() == DIALOG_QUICKSLOT:
                                    nVisibleRowIndex = GetVisibleRowIndex( i )

                                    rtScreen = m_pThis.GetScreenRect()
                                    GetInfoWndManager().ShowInfoWindow( True, GetInfoWndType( SLCLASS_SKILL_ICON ), m_artQuickSlot[i][j].left + rtScreen.left, m_artQuickSlot[nVisibleRowIndex][j].top + rtScreen.top, m_aQuickSlotItem[i][j].GetFirstIcon().GetSobObj(), DIALOG_QUICKSLOT )
                                    return

                            SendPacketToSetIcon( i, j, pLevelUpSkill.GetIcon() )

        if pData.uiUpdateType & EVENT_AIUT_ATTR:
            UpdateAllSlot( CHECK_FLAG_LPEPRP )

        if pData.uiUpdateType & EVENT_AIUT_SKILL_INIT:
            for i in range(0, QUICKSLOT_MAXROW):
                for j in range(0, QUICKSLOT_MAXCOL):
                    if m_aQuickSlotItem[i][j].GetSLClassID() == SLCLASS_SKILL_ICON or m_aQuickSlotItem[i][j].GetSLClassID() == SLCLASS_HTBSKILL_ICON:
                        pSobObj = GetNtlSobManager().GetSobObject( m_aQuickSlotItem[i][j].GetFirstSerialID() )

                        if not pSobObj:
                            if i < QUICKSLOT_MAX_VISIBLE_ROW:
                                m_CoolTimeEffect[i][j].EndProc()

                            UnsetIconFromQuickSlot(i, j)

            UpdateAllSlot()
    elif msg.Id == g_EventSobCooling:
        pData = SNtlEventSobCooling( msg.pData )

        CoolingEffectProc( pData.hSerialId, pData.bStartOrEnd )

    elif msg.Id == g_EventSobItemAdd:
        pData = SNtlEventSobItemAdd( msg.pData )

        AddItemIcon( pData.hItemSerialId )
    elif msg.Id == g_EventSobItemDelete:
        pData = SNtlEventSobItemDelete( msg.pData )

        EnableStateIcon( pData.hItemSerialId, CQuickSlotItem.ENABLE )
        DeleteItemIcon( pData.hItemSerialId )
    elif msg.Id == g_EventQuickSlotInfo:
        LoadQuickSlot()
    # peessi : 이 이벤트는 퀵슬롯을 지울때가 아니라, 아이템이 창고로 날라갈때 등에 호출, 이름을 바꿔야 한다.
    elif msg.Id == g_EventSobDeleteQuickSlotIcon:
        pData = SNtlEventSobDeleteQuickSlotIcon( msg.pData )

        DeleteItemIcon( pData.hSerialId )
    elif msg.Id == g_EventEnableItemIcon:
        pData = SDboEventEnableItemIcon( msg.pData )

        if pData.ePlace == PLACE_BAG:
            pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()

            pBagItem = CNtlSobItem( GetNtlSobManager().GetSobObject( pInventory.GetBagItem( pData.nPlaceIdx ) ) )
            if not pBagItem:
                return

            hSerial = pBagItem.GetChildSerial( pData.uiSlotIdx )
            if hSerial == INVALID_SERIAL_ID:
                return

            nEnableState = pData.bEnable ? CQuickSlotItem.ENABLE : CQuickSlotItem.DISABLE
            EnableStateIcon( hSerial, nEnableState )
    elif msg.Id == g_EventCapsuleLockItemWithoutBag:
        pass  # TODO(snake): port the rest of this
        # 占식울옙 Capsule Lock/Unlock 占쏙옙 占쏙옙占쏙옙占쌉울옙 占쏙옙占시듸옙 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占쌓띰옙 占쌜억옙占싼댐옙.
        # SDboEventCapsuleLockItemWithoutBag* pData = reinterpret_cast<SDboEventCapsuleLockItemWithoutBag*>( msg.pData );
        #
        # RwInt32 nEnableState = pData->bEnable ? CQuickSlotItem::CAPSULE_LOCK : CQuickSlotItem::ENABLE;
        # EnableStateIcon( pData->hItem, nEnableState );
    elif msg.Id == g_EventAvatarTargetStateChange:
        UpdateAllSlot( CHECK_FLAG_TARGETSTATE )
    elif msg.Id == g_EventSobTargetInfoUpdate:
        pTartgetUpdate = SNtlEventSobTargetInfoUpdate( msg.pData )

        if pTartgetUpdate.bShow:
            UpdateAllSlot( /*CHECK_FLAG_TARGETAPPLY |*/ CHECK_FLAG_TARGETSTATE )
        else:
            if Logic_GetAvatarTargetHandle() == INVALID_SERIAL_ID:
                UpdateAllSlot( /*CHECK_FLAG_TARGETAPPLY |*/ CHECK_FLAG_TARGETSTATE )
    elif msg.Id == g_EventChangeWorldConceptState:
        pWorldConceptState = SNtlEventWorldConceptState( msg.pData )

        if pWorldConceptState.eWorldConcept == WORLD_PLAY_FREEPVP:
            if pWorldConceptState.uiState == WORLD_STATE_IDLE or pWorldConceptState.uiState == WORLD_STATE_EXIT:
                UpdateAllSlot( /*CHECK_FLAG_TARGETAPPLY |*/ CHECK_FLAG_TARGETSTATE )
    elif msg.Id == g_EventGameServerChangeOut:
        ClearQuickSlot()
    elif msg.Id == g_EventQuickSlotGuiMode:
        pMode = SNtlEventQuickSlotGuiMode( msg.pData )

        if pMode.bExpand2:
            SetVisibleRowCount( 3 )
        else:
            if pMode.bExpand1:
                SetVisibleRowCount( 2 )
            else:
                SetVisibleRowCount( 1 )
    elif msg.Id == g_EventQuickSlotLockMode:
        pMode = SNtlEventQuickSlotLockMode( msg.pData )

        m_bIconMoveLock = pMode.bLock
    elif msg.Id == g_EventActionMapLoadInfo:
        pLoadInfo = SNtlEventActionMapLoadInfo( msg.pData )

        if pLoadInfo.byCount != 0:
            RegisterShortCutkeyName()
    elif msg.Id == g_EventActionMapUpdateRes:
        pResult = SNtlEventActionMapUpdateRes( msg.pData )

        if pResult.bSuccess:
            RegisterShortCutkeyName()
    elif msg.Id == g_EventQuickSlotDelNfy:
        pNotify = SDboEventQuickSlotDelNfy( msg.pData )

        if not m_bLock:
            if pNotify.bSendPacket:
                bUnreg = True
                if pNotify.bySlotIdx == ROWCOL_TO_SLOTID(GetVisibleRowIndex(0), 0):
                    bUnreg = Logic_CanMouseInput_in_Tutorial(ETL_MOUSE_INPUT_TYPE_QUICK_SLOT_1_UNREG)
                else:
                    bUnreg = Logic_CanMouseInput_in_Tutorial(ETL_MOUSE_INPUT_TYPE_QUICK_SLOT_2_LAST_UNREG)

                if bUnreg:
                    nVisibleRowIndex = SLOTID_TO_ROW(pNotify.bySlotIdx)
                    nColIndex = SLOTID_TO_COL(pNotify.bySlotIdx)
                    nDataRowIndex = GetDataRowIndex(nVisibleRowIndex)

                    if nDataRowIndex >= 0:
                        if not CheckIconMoveLock():
                            if nVisibleRowIndex < QUICKSLOT_MAX_VISIBLE_ROW and nColIndex < QUICKSLOT_MAXCOL:
                                m_CoolTimeEffect[nVisibleRowIndex][nColIndex].EndProc()

                            UnsetIconFromQuickSlot(nDataRowIndex, nColIndex, -1)  # dont use hHandle

        # do this outside the lock check.. So if we dont get issues when locking quick slot while waiting for sGU_QUICK_SLOT_DEL_NFY
        if pNotify.bSendPacket == False:
            UpdateAllSlot()
        else:
            GetIconMoveManager().IconMoveEnd()  # stop icon move
    elif msg.Id == g_EventSobAttackMode:
        pMode = SNtlEventSobAttackMode( msg.pData )

        if pMode.hSerialId == GetNtlSLGlobal().GetSobAvatar().GetSerialID():
            m_bAttackMode = pMode.bAttackMode
            UpdateAllSlot()
    elif msg.Id == g_EventTransform:
        pData = SNtlEventTransform( msg.pData )
        if pData.hSerialId == Logic_GetAvatarHandle():
            UpdateAllSlot( CHECK_FLAG_AVATARSTATE )
    elif msg.Id == g_EventSobServerUpdateState:
        pData = SNtlEventSobServerUpdateState(msg.pData)
        if pData.hSerialId == Logic_GetAvatarHandle():
            UpdateAllSlot(CHECK_FLAG_AVATARSTATE)
    elif msg.Id == g_EventSobServerUpdateCondition:
        pData = SNtlEventSobServerUpdateCondition(msg.pData)
        if pData.hSerialId == Logic_GetAvatarHandle():
            UpdateAllSlot(CHECK_FLAG_AVATARSTATE)
    elif msg.Id == g_EventSkillSelectMode:
        pData = SNtlEventSkillSelectMode(msg.pData)

        if pData.bSelect:
            for j in range(0, QUICKSLOT_MAXROW):
                for i in range(0, QUICKSLOT_MAXCOL):
                    nDataRowIndex = GetDataRowIndex(j)

                    if nDataRowIndex >= 0:
                        if m_aQuickSlotItem[nDataRowIndex][i].IsValid():
                            pCurrentIcon = m_aQuickSlotItem[nDataRowIndex][i].GetFirstIcon()
                            if pCurrentIcon:
                                if pCurrentIcon.GetSobObj().GetSerialID() == pData.hSerialId:
                                    CreateFlashEffect(ROWCOL_TO_SLOTID(j, i))
                                    break
        else:
            for j in range(0, QUICKSLOT_MAXROW):
                for i in range(0, QUICKSLOT_MAXCOL):
                    nDataRowIndex = GetDataRowIndex(j)

                    if nDataRowIndex >= 0:
                        if m_aQuickSlotItem[nDataRowIndex][i].IsValid():
                            pCurrentIcon = m_aQuickSlotItem[nDataRowIndex][i].GetFirstIcon()
                            if pCurrentIcon:
                                if pCurrentIcon.GetSobObj().GetSerialID() == pData.hSerialId:
                                    DestroyFlashEffect(ROWCOL_TO_SLOTID(j, i))
                                    break
    #else  if( msg.Id == g_EventIconPopupResult )
    #{
    #	SDboEventIconPopupResult* pData = reinterpret_cast<SDboEventIconPopupResult*>( msg.pData );

    #	if( pData->nSrcPlace == PLACE_QUICKSLOT )
    #	{
    #		if( pData->nWorkId == PMW_USE )
    #		{
    #			// ���
    #			IconUseProc( pData->nSrcSlotIdx );
    #		}
    #		else if( pData->nWorkId == PMW_PULLOUT )
    #		{
    #			// 占쏙옙占쏙옙占쌉울옙占쏙옙 占쏙옙占쏙옙
    #			if( m_aQuickSlotItem[m_nCurrentRow][pData->nSrcSlotIdx].hSerial == pData->uiSerial )
    #			{
    #				UnsetIconFromQuickSlot( m_nCurrentRow, pData->nSrcSlotIdx );
    #				GetDboGlobal()->GetGamePacketGenerator()->SendUnsetIconFromQuickSlot( ROWCOL_TO_SLOTID( m_nCurrentRow, pData->nSrcSlotIdx ) );
    #				UpdateAllSlot();
    #			}
    #		}
    #	}
    #}

def LinkActionMap(self) -> "VOID":
    GetInputActionMap().LinkSkillQuickSlotChange( self, CQuickSlotGui.ActionMapQuickSlotChange )
    GetInputActionMap().LinkSkillQuickSlotUp( self, CQuickSlotGui.ActionMapQuickSlotUp )
    GetInputActionMap().LinkSkillQuickSlotDown( self, CQuickSlotGui.ActionMapQuickSlotDown )
    GetInputActionMap().LinkSkillQuickSlotExUp( self, CQuickSlotGui.ActionMapQuickSlotExUp )
    GetInputActionMap().LinkSkillQuickSlotExDown( self, CQuickSlotGui.ActionMapQuickSlotExDown )
    GetInputActionMap().LinkSkillQuickSlotEx2Up( self, CQuickSlotGui.ActionMapQuickSlotEx2Up )
    GetInputActionMap().LinkSkillQuickSlotEx2Down( self, CQuickSlotGui.ActionMapQuickSlotEx2Down )

def UnLinkActionMap(self) -> "VOID":
    GetInputActionMap().UnLinkSkillQuickSlotChange()
    GetInputActionMap().UnLinkSkillQuickSlotDown()
    GetInputActionMap().UnLinkSkillQuickSlotUp()
    GetInputActionMap().UnLinkSkillQuickSlotExUp()
    GetInputActionMap().UnLinkSkillQuickSlotExDown()
    GetInputActionMap().UnLinkSkillQuickSlotEx2Up()
    GetInputActionMap().UnLinkSkillQuickSlotEx2Down()

def GetInitialRowPosOffset(self, arg1) -> "CPos":
    pos: "CPos" = None
    nRowIndex = GetVisibleRowIndex( 0 )
    pos.x = m_artQuickSlot[nRowIndex][0].left - m_artQuickSlot[0][0].left
    pos.y = m_artQuickSlot[nRowIndex][0].top - m_artQuickSlot[0][0].top

    return pos

def HasAvatarSkillInFirstSlot(self, arg1) -> "RwBool":
    sItem = m_aQuickSlotItem[0][0]
    if sItem.GetSLClassID() != SLCLASS_SKILL_ICON:
        return False

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    pSkill = GetNtlSobManager().GetSobObject( sItem.GetFirstSerialID() )
    if not pAvatar or not pSkill or pSkill.GetClassID() != SLCLASS_SKILL:
        return False

    return pSkill.GetOwnerID() == pAvatar.GetSerialID()

def ActionMapQuickSlotChange(self, uiParam) -> "RwInt32":
    if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_QUICK_SLOT_CHANGE ):
        return 1

    if uiParam == 0:
        if m_nCurrentRow -= 1 < 0:
            m_nCurrentRow = QUICKSLOT_MAXROW - 1
    else:
        if m_nCurrentRow += 1 >= QUICKSLOT_MAXROW:
            m_nCurrentRow = 0

    m_pRowNum.SetText( m_nCurrentRow + 1 )
    UpdateAllSlot( CHECK_FLAG_ALL )

    return 1

def ActionMapQuickSlotDown(self, uiKey) -> "RwInt32":
    if uiKey == 0:
        if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_QUICK_SLOT_1 ):
            return 1
    else:
        if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_QUICK_SLOT_2_LAST ):
            return 1

    nSlotIdx = -1
    nVisibleRowIndex = -1

    match m_nVisibleRowCount:
        case 1:
            nVisibleRowIndex = 0
            break
        case 2:
            nVisibleRowIndex = 1
            break
        case 3:
            nVisibleRowIndex = 2
            break
        case _:
            return 1

    nSlotIdx = ROWCOL_TO_SLOTID( nVisibleRowIndex, uiKey )

    # 처占쏙옙 占쏙옙占싫다몌옙 占쌓울옙 占승댐옙 占쏙옙占쏙옙占쏙옙 占십깍옙화
    if KeyClickEffect( True, nSlotIdx ):
        # GetAlarmManager()->AlarmMessage( L"Key Down" );
        m_afPushDownKeyElapsed[nVisibleRowIndex][uiKey] = 0.0
        m_abEnableIgnoreUp[nVisibleRowIndex][uiKey] = False
        m_abIsProcDownKey[nVisibleRowIndex][uiKey] = False

    return 1

def ActionMapQuickSlotUp(self, uiKey) -> "RwInt32":
    if uiKey == 1:
        if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_QUICK_SLOT_1 ):
            return 1
    else:
        if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_QUICK_SLOT_2_LAST ):
            return 1

    # GetAlarmManager()->AlarmMessage( L"Key Up" );

    nSlotIdx = -1
    nVisibleRowIndex = -1

    match m_nVisibleRowCount:
        case 1:
            nVisibleRowIndex = 0
            break
        case 2:
            nVisibleRowIndex = 1
            break
        case 3:
            nVisibleRowIndex = 2
            break
        case _:
            return 1

    nSlotIdx = ROWCOL_TO_SLOTID( nVisibleRowIndex, uiKey )

    # Key �� Up�� ���·� �̹����� ������ְ�, m_abEnableignoreUp ����� ����
    # �������� Icon�� ������� ������ �����ش�.
    if KeyClickEffect( False, nSlotIdx ):
        # peessi : 키占쏙옙占쌌울옙 占승곤옙 Row占쏙옙占쏙옙 占쌕뀐옙占쏙옙 占쏙옙.
        if m_abIsProcDownKey[nVisibleRowIndex][uiKey] == False:
            m_abIsProcDownKey[nVisibleRowIndex][uiKey] = True

        if m_abEnableIgnoreUp[nVisibleRowIndex][uiKey] == False:
            IconUseProc( nSlotIdx )

    return 1

def ActionMapQuickSlotExDown(self, uiKey) -> "RwInt32":
    nSlotIdx = -1
    nVisibleRowIndex = -1

    match m_nVisibleRowCount:
        case 2:
            nVisibleRowIndex = 0
            break
        case 3:
            nVisibleRowIndex = 1
            break
        case 1:
            nVisibleRowIndex = 2
            break
        case _:
            return 1

    nSlotIdx = ROWCOL_TO_SLOTID( nVisibleRowIndex, uiKey )

    if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_QUICK_SLOT_2_LAST ):
        return 1

    # 처占쏙옙 占쏙옙占싫다몌옙 占쌓울옙 占승댐옙 占쏙옙占쏙옙占쏙옙 占십깍옙화
    if KeyClickEffect( True, nSlotIdx ):
        # peessi : 키占쏙옙占쌌울옙 占승곤옙 Row占쏙옙占쏙옙 占쌕뀐옙占쏙옙 占쏙옙.
        # GetAlarmManager()->AlarmMessage( L"Key Down" );
        m_afPushDownKeyElapsed[nVisibleRowIndex][uiKey] = 0.0
        m_abEnableIgnoreUp[nVisibleRowIndex][uiKey] = False
        m_abIsProcDownKey[nVisibleRowIndex][uiKey] = False

    return 1

def ActionMapQuickSlotExUp(self, uiKey) -> "RwInt32":
    nSlotIdx = -1
    nVisibleRowIndex = -1

    match m_nVisibleRowCount:
        case 2:
            nVisibleRowIndex = 0
            break
        case 3:
            nVisibleRowIndex = 1
            break
        case 1:
            nVisibleRowIndex = 2
            break
        case _:
            return 1

    nSlotIdx = ROWCOL_TO_SLOTID( nVisibleRowIndex, uiKey )

    if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_QUICK_SLOT_2_LAST ):
        return 1

    # GetAlarmManager()->AlarmMessage( L"Key Up" );

    # Key �� Up�� ���·� �̹����� ������ְ�, m_abEnableignoreUp ����� ����
    # �������� Icon�� ������� ������ �����ش�.
    if KeyClickEffect( False, nSlotIdx ):
        # peessi : 키占쏙옙占쌌울옙 占승곤옙 Row占쏙옙占쏙옙 占쌕뀐옙占쏙옙 占쏙옙.
        if m_abIsProcDownKey[nVisibleRowIndex][uiKey] == False:
            m_abIsProcDownKey[nVisibleRowIndex][uiKey] = True

        if m_abEnableIgnoreUp[nVisibleRowIndex][uiKey] == False:
            IconUseProc( nSlotIdx )

    return 1

def ActionMapQuickSlotEx2Down(self, uiKey) -> "RwInt32":
    nSlotIdx = -1
    nVisibleRowIndex = -1

    match m_nVisibleRowCount:
        case 3:
            nVisibleRowIndex = 0
            break
        case 1:
            nVisibleRowIndex = 1
            break
        case 2:
            nVisibleRowIndex = 2
            break
        case _:
            return 1

    nSlotIdx = ROWCOL_TO_SLOTID( nVisibleRowIndex, uiKey )

    if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_QUICK_SLOT_2_LAST ):
        return 1

    # 처占쏙옙 占쏙옙占싫다몌옙 占쌓울옙 占승댐옙 占쏙옙占쏙옙占쏙옙 占십깍옙화
    if KeyClickEffect( True, nSlotIdx ):
        # peessi : 키占쏙옙占쌌울옙 占승곤옙 Row占쏙옙占쏙옙 占쌕뀐옙占쏙옙 占쏙옙.
        # GetAlarmManager()->AlarmMessage( L"Key Down" );
        m_afPushDownKeyElapsed[nVisibleRowIndex][uiKey] = 0.0
        m_abEnableIgnoreUp[nVisibleRowIndex][uiKey] = False
        m_abIsProcDownKey[nVisibleRowIndex][uiKey] = False

    return 1

def ActionMapQuickSlotEx2Up(self, uiKey) -> "RwInt32":
    nSlotIdx = -1
    nVisibleRowIndex = -1

    match m_nVisibleRowCount:
        case 3:
            nVisibleRowIndex = 0
            break
        case 1:
            nVisibleRowIndex = 1
            break
        case 2:
            nVisibleRowIndex = 2
            break
        case _:
            return 1

    nSlotIdx = ROWCOL_TO_SLOTID( nVisibleRowIndex, uiKey )

    if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_QUICK_SLOT_2_LAST ):
        return 1

    # GetAlarmManager()->AlarmMessage( L"Key Up" );

    # Key �� Up�� ���·� �̹����� ������ְ�, m_abEnableignoreUp ����� ����
    # �������� Icon�� ������� ������ �����ش�.
    if KeyClickEffect( False, nSlotIdx ):
        # peessi : 키占쏙옙占쌌울옙 占승곤옙 Row占쏙옙占쏙옙 占쌕뀐옙占쏙옙 占쏙옙.
        if m_abIsProcDownKey[nVisibleRowIndex][uiKey] == False:
            m_abIsProcDownKey[nVisibleRowIndex][uiKey] = True

        if m_abEnableIgnoreUp[nVisibleRowIndex][uiKey] == False:
            IconUseProc( nSlotIdx )

    return 1

#//////////////////////////////////////////////////////////////////////////////
# ! Implementation

def LoadQuickSlot(self, arg1) -> "VOID":
    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()

    m_bLock = False

    if not pAvatarInfo.bySetQuickSlotInfo:
        return

    for i in range(0, pAvatarInfo.byQuickSlotInfoCount):
        pQuickSlotData = &pAvatarInfo.sQuickSlotInfo[i]

        # peessi: In the tutorial, there are times when a packet is being sent to the server before the avatar is created to clear the skill.
        # At that time, the slot information of the quick slot information of the avatar information is modified to INVALID_BYTE and processed.
        # Because the DB information is also deleted when the packet arrives, you do not have to ask the server to delete it.
        if pQuickSlotData.bySlot == INVALID_BYTE:
            continue

        pIcon = None
        pSob = None

        if pQuickSlotData.byType == QUICK_SLOT_TYPE_SKILL:
            pSob = GetNtlSLGlobal().GetSobAvatar().GetSkillContainer().GetSkillFromTableId( pQuickSlotData.tblidx )
            if not pSob:
                GetDboGlobal().GetGamePacketGenerator().SendUnsetIconFromQuickSlot( pQuickSlotData.bySlot )
                continue

            pIcon = pSob.GetIcon()
            pQuickSlotData.hItem = pIcon.GetSobObj().GetSerialID()
        elif pQuickSlotData.byType == QUICK_SLOT_TYPE_HTB_SKILL:
            pSob = GetNtlSLGlobal().GetSobAvatar().GetSkillContainer().GetHTBSkillFromTableId( pQuickSlotData.tblidx )
            if not pSob:
                GetDboGlobal().GetGamePacketGenerator().SendUnsetIconFromQuickSlot( pQuickSlotData.bySlot )
                continue

            pIcon = pSob.GetIcon()
            pQuickSlotData.hItem = pIcon.GetSobObj().GetSerialID()
        elif pQuickSlotData.byType == QUICK_SLOT_TYPE_SOCIALACTION:
            pSob = GetNtlSLGlobal().GetSobAvatar().GetSkillContainer().GetActionSkillFromTableId( pQuickSlotData.tblidx )
            if not pSob:
                GetDboGlobal().GetGamePacketGenerator().SendUnsetIconFromQuickSlot( pQuickSlotData.bySlot )
                continue

            pIcon = pSob.GetIcon()
            pQuickSlotData.hItem = pIcon.GetSobObj().GetSerialID()
        elif pQuickSlotData.byType == QUICK_SLOT_TYPE_ITEM:
            pSob = GetNtlSobManager().GetSobObject( pQuickSlotData.hItem )
            if not pSob:
                GetDboGlobal().GetGamePacketGenerator().SendUnsetIconFromQuickSlot( pQuickSlotData.bySlot )
                continue

            pIcon = pSob.GetIcon()
        else:
            GetDboGlobal().GetGamePacketGenerator().SendUnsetIconFromQuickSlot( pQuickSlotData.bySlot )
            continue

        SetIconToQuickSlot( SLOTID_TO_ROW( pQuickSlotData.bySlot ), SLOTID_TO_COL( pQuickSlotData.bySlot ), pQuickSlotData.hItem, pIcon )

    UpdateAllSlot( CHECK_FLAG_ALL )

def ClearQuickSlot(self, arg1) -> "VOID":
    for j in range(0, QUICKSLOT_MAXCOL):
        for i in range(0, QUICKSLOT_MAXROW):
            m_aQuickSlotItem[i][j].UnSetItem()

            if i < QUICKSLOT_MAX_VISIBLE_ROW:
                m_CoolTimeEffect[i][j].EndProc()

    UpdateAllSlot()

def SetIconToQuickSlot(self, nRow, nCol, hSerialID, pSetIcon) -> "VOID":
    if m_bLock:
        return

    if not IsValidSlotIdx( ROWCOL_TO_SLOTID( nRow, nCol ) ):
        return

    if nRow == 0 and nCol == 0:
        if Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_QUICK_SLOT_1_REG ):
            if pSetIcon.GetClassID() == SLCLASS_SKILL_ICON:
                Logic_SendTutorialCondition(ETL_CONDITION_TYPE_QUICK_SLOT_1_REG_SKILL)

    # Delete previous content
    m_aQuickSlotItem[nRow][nCol].UnSetItem()

    if pSetIcon.GetClassID() == SLCLASS_ITEM_ICON:
        pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()
        pSetItemAttr = CNtlSobItemAttr( pSetIcon.GetSobObj().GetSobAttr() )
        m_aQuickSlotItem[nRow][nCol].SetItem( pSetIcon.GetSobObj().GetSerialID(), pSetIcon, ROWCOL_TO_SLOTID( nRow, nCol ) )

        for i in range(0, NTL_MAX_BAGSLOT_COUNT):
            hBagSerial = pInventory.GetBagItem( i )
            if hBagSerial == INVALID_SERIAL_ID:
                continue

            pBagItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hBagSerial ) )

            for j in range(0, pBagItem.GetChildNum()):
                pItem = pBagItem.GetChildItem( j )

                if not pItem:
                    continue

                pItemAttr = CNtlSobItemAttr( pItem.GetSobAttr() )

                if pSetItemAttr.GetTblIdx() == pItemAttr.GetTblIdx() and hSerialID != pItem.GetSerialID():
                    m_aQuickSlotItem[nRow][nCol].SetItem( pItem.GetSerialID(), pItem.GetIcon(), ROWCOL_TO_SLOTID( nRow, nCol ) )

        m_aQuickSlotItem[nRow][nCol].SetEnableState( CQuickSlotItem.ENABLE )
    else:
        m_aQuickSlotItem[nRow][nCol].SetItem( hSerialID, pSetIcon, ROWCOL_TO_SLOTID( nRow, nCol ) )
        m_aQuickSlotItem[nRow][nCol].SetEnableState( CQuickSlotItem.ENABLE )

def UnsetIconFromQuickSlot(self, nRow, nCol, hSerialID=INVALID_SERIAL_ID */, bSendPacket=True */) -> "VOID":
    if m_bLock:
        return

    if not IsValidSlotIdx(ROWCOL_TO_SLOTID(nRow, nCol)):
        return

    if nRow == 0 and nCol == 0:
        if Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_QUICK_SLOT_1_REG ):
            if m_aQuickSlotItem[nRow][nCol].GetSLClassID() == SLCLASS_SKILL_ICON:
                Logic_SendTutorialCondition(ETL_CONDITION_TYPE_QUICK_SLOT_1_REG_SKILL)

    if hSerialID == INVALID_SERIAL_ID:
        m_aQuickSlotItem[nRow][nCol].UnSetItem()

        if bSendPacket:
            GetDboGlobal().GetGamePacketGenerator().SendUnsetIconFromQuickSlot( ROWCOL_TO_SLOTID( nRow, nCol ) )
    else:
        if m_aQuickSlotItem[nRow][nCol].UnSetItem( hSerialID ):
            if bSendPacket:
                GetDboGlobal().GetGamePacketGenerator().SendUnsetIconFromQuickSlot( ROWCOL_TO_SLOTID( nRow, nCol ) )

def SendPacketToSetIcon(self, nRow, nCol, pIcon) -> "VOID":
    uiTblIdx = INVALID_DWORD
    ucType = INVALID_BYTE
    ucPlace = INVALID_BYTE
    ucPos = INVALID_BYTE

    match pIcon.GetClassID():
        case SLCLASS_ITEM_ICON:
            pItem = CNtlSobItem( pIcon.GetSobObj() )
            pItemAttr = CNtlSobItemAttr( pIcon.GetSobObj().GetSobAttr() )

            uiTblIdx = pItemAttr.GetTblIdx()
            ucType = QUICK_SLOT_TYPE_ITEM
            ucPlace = pItem.GetParentItemSlotIdx() + CONTAINER_TYPE_BAG1
            ucPos = pItem.GetItemSlotIdx()
        break
        case SLCLASS_SKILL_ICON:
            pSkillAttr = CNtlSobSkillAttr( pIcon.GetSobObj().GetSobAttr() )

            uiTblIdx = pSkillAttr.GetSkillTbl().tblidx
            ucType = QUICK_SLOT_TYPE_SKILL
        break
        case SLCLASS_HTBSKILL_ICON:
            pHTBSkillAttr = CNtlSobHTBSkillAttr( pIcon.GetSobObj().GetSobAttr() )

            uiTblIdx = pHTBSkillAttr.GetHTBSkillTbl().tblidx
            ucType = QUICK_SLOT_TYPE_HTB_SKILL
        break
        case SLCLASS_ACTIONSKILL_ICON:
            pActionSkillAttr = CNtlSobActionSkillAttr( pIcon.GetSobObj().GetSobAttr() )

            uiTblIdx = pActionSkillAttr.GetActionSkillTbl().tblidx
            ucType = QUICK_SLOT_TYPE_SOCIALACTION
        break
        case _:
            NTL_ASSERTFAIL( "CQuickSlotGui::SendPacketToSetIcon : Invalid SobObject Type" )
        break

    GetDboGlobal().GetGamePacketGenerator().SendSetIconToQuickSlot( uiTblIdx, ROWCOL_TO_SLOTID( nRow, nCol ), ucType, ucPlace, ucPos )

#
# \brief 占쏙옙표占쏙옙 占쏙옙치占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占싸듸옙占쏙옙占쏙옙 占쏙옙占쏙옙占승댐옙.
# \param	nX				X 占쏙옙표
# \param	nY				Y 占쏙옙표
# \return	퀵슬롯의 인덱스(-1 이라면 좌표가 인덱스에서 벗어났다는 것)
def GetQuickSlotIdx(self, nX, nY) -> "RwInt32":
    for j in range(0, QUICKSLOT_MAX_VISIBLE_ROW):
        for i in range(0, QUICKSLOT_MAXCOL):
            if m_artQuickSlot[j][i].PtInRect( CPos( nX, nY ) ):
                return ROWCOL_TO_SLOTID( j, i )
    return -1

def IsEnableClick(self, nSlotIdx) -> "RwBool":
    if not IsValidVisibleSlotIdx( nSlotIdx ):
        return False

    nVisiblwRow = SLOTID_TO_ROW( nSlotIdx )
    nDataRow = GetDataRowIndex( nVisiblwRow )
    nCol = SLOTID_TO_COL( nSlotIdx )

    if not IsValidRowIndex( nDataRow ):
        return False

    if not m_aQuickSlotItem[nDataRow][nCol].IsValid():
        return False

    if m_aQuickSlotItem[nDataRow][nCol].GetEnableState() != CQuickSlotItem.ENABLE:
        return False

    return True

def IsEnablePutDown(self, nSlotIdx) -> "RwBool":
    if CheckIconMoveLock():
        return False

    if not IsValidVisibleSlotIdx( nSlotIdx ):
        return False

    nVisiblwRow = SLOTID_TO_ROW( nSlotIdx )
    nDataRow = GetDataRowIndex( nVisiblwRow )
    nCol = SLOTID_TO_COL( nSlotIdx )

    if not IsValidRowIndex( nDataRow ):
        return False

    if m_aQuickSlotItem[nDataRow][nCol].GetEnableState() != CQuickSlotItem.ENABLE:
        return False

    return True

def ShowIconDestination(self, arg1) -> "VOID":
    if GetIconMoveManager().IsActive():
        pSob = GetNtlSobManager().GetSobObject( GetIconMoveManager().GetSrcSerial() )

        if not pSob:
            return

        if GetIconMoveManager().GetSrcPlace() != PLACE_SKILL and GetIconMoveManager().GetSrcPlace() != PLACE_BAG and GetIconMoveManager().GetSrcPlace() != PLACE_QUICKSLOT:
            return

        if GetIconMoveManager().GetSrcPlace() == PLACE_BAG:
            if CanPlaceItem(pSob.GetIcon()) == False:
                return

        for j in range(0, QUICKSLOT_MAX_VISIBLE_ROW):
            for i in range(0, QUICKSLOT_MAXCOL):
                CreateFlashEffect(ROWCOL_TO_SLOTID(j, i))
    else:
        for j in range(0, QUICKSLOT_MAX_VISIBLE_ROW):
            for i in range(0, QUICKSLOT_MAXCOL):
                DestroyFlashEffect(ROWCOL_TO_SLOTID(j, i))

#
# \brief 占쏙옙占쏙옙占쏙옙占쏙옙 占쌘쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占싹듸옙占쌘듸옙
def SetSlotRectHardCode(self, arg1) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    for j in range(0, QUICKSLOT_MAX_VISIBLE_ROW):
        # m_asurKeyImage[j][0].SetSurface( GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "QuickSlot.srf", "srfKey1" ) );
        # m_asurKeyImage[j][1].SetSurface( GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "QuickSlot.srf", "srfKey2" ) );
        # m_asurKeyImage[j][2].SetSurface( GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "QuickSlot.srf", "srfKey3" ) );
        # m_asurKeyImage[j][3].SetSurface( GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "QuickSlot.srf", "srfKey4" ) );
        # m_asurKeyImage[j][4].SetSurface( GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "QuickSlot.srf", "srfKey5" ) );
        # m_asurKeyImage[j][5].SetSurface( GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "QuickSlot.srf", "srfKey6" ) );
        # m_asurKeyImage[j][6].SetSurface( GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "QuickSlot.srf", "srfKey7" ) );
        # m_asurKeyImage[j][7].SetSurface( GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "QuickSlot.srf", "srfKey8" ) );
        # m_asurKeyImage[j][8].SetSurface( GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "QuickSlot.srf", "srfKey9" ) );
        # m_asurKeyImage[j][9].SetSurface( GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "QuickSlot.srf", "srfKey0" ) );
        # m_asurKeyImage[j][10].SetSurface( GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "QuickSlot.srf", "srfKey-" ) );
        # m_asurKeyImage[j][11].SetSurface( GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "QuickSlot.srf", "srfKey=" ) );

        for i in range(0, QUICKSLOT_MAXCOL):
            m_artQuickSlot[j][i].SetRectWH( i * 35 + 1, j * 36 + 3, NTL_ITEM_ICON_SIZE, NTL_ITEM_ICON_SIZE )

            nLeft = rtScreen.left + m_artQuickSlot[j][i].left
            nTop = rtScreen.top + m_artQuickSlot[j][i].top
            nRight = rtScreen.left + m_artQuickSlot[j][i].right
            nBottom = rtScreen.top + m_artQuickSlot[j][i].bottom
            m_asurIcon[j][i].SetRect( nLeft, nTop, nRight, nBottom )

            m_asurFocusSlot[j][i].SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotFocusEffect" ) )
            m_asurFocusSlot[j][i].SetRect( nLeft, nTop, nRight, nBottom )

            m_asurSlot[j][i].SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "QuickSlot.srf", "srfQuickSlotBack" ) )
            m_asurSlot[j][i].SetRect( nLeft, nTop, nRight + 2, nBottom + 4 )

            #m_asurKeyImage[j][i].SetPosition( nLeft, nTop );

            m_CoolTimeEffect[j][i].SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotGrayedEffect" ) )
            m_CoolTimeEffect[j][i].SetPosition( nLeft, nTop )

            m_asurDisableSlot[j][i].SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotDisableEffect" ) )

            m_asurDisableSkill[j][i].SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotGrayedEffect" ) )

            m_asurRPType[j][i].SetPositionfromParent( m_artQuickSlot[j][i].left + QUICK_RPTYPE_OFFSET, m_artQuickSlot[j][i].top + QUICK_RPTYPE_OFFSET )

            # peessi : Flash는 로딩시 부하가 심해, 미리 로딩해서 사용한다.
            rect: "CRectangle" = None
            rect.SetRectWH( m_artQuickSlot[j][i].left - 5, m_artQuickSlot[j][i].top - 5, 42, 42 )
            m_apflaEffect[j][i] = NTL_NEW gui.CFlash( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), "Skill_action.swf" )
            m_apflaEffect[j][i].Show( False )
            m_apflaEffect[j][i].Enable( False )
            #

#
# \brief 반드시 기존의 CQuickSlotGui::SetSlotHardCodeRect 함수 실행 후에 실행되어야 한다.
def CreateShortCutKeyName(self) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()
    rtRect: "CRectangle" = None

    for j in range(0, QUICKSLOT_MAX_VISIBLE_ROW):
        for i in range(0, QUICKSLOT_MAXCOL):
            nLeft = m_artQuickSlot[j][i].left
            nTop = m_artQuickSlot[j][i].top
            nRight = m_artQuickSlot[j][i].right
            nBottom = m_artQuickSlot[j][i].bottom

            # Static Box占쏙옙 占쏙옙치
            rtRect.SetRect( nLeft, nTop, nRight, nBottom )

            m_apStbShortCutName[j][i] = NTL_NEW gui.CStaticBox( rtRect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), DBOGUI_SLOT_KEYNAME_ALIGN )
            m_apStbShortCutName[j][i].CreateFontStd( DBOGUI_SLOT_KEYNAME_FONT, DBOGUI_SLOT_KEYNAME_FONTHEIGHT, DBOGUI_SLOT_KEYNAME_FONTATTR )
            m_apStbShortCutName[j][i].SetEffectMode( TE_OUTLINE )
            m_apStbShortCutName[j][i].SetLineSpace( 0 )
            m_apStbShortCutName[j][i].Enable( False )

def DestroyShortCutKeyName(self) -> "VOID":
    for j in range(0, QUICKSLOT_MAX_VISIBLE_ROW):
        for i in range(0, QUICKSLOT_MAXCOL):
            NTL_DELETE( m_apStbShortCutName[j][i] )

#
# \brief 占쏙옙占십울옙 占쏙옙占쏙옙占쌉울옙 占쏙옙占쏙옙키 占싱몌옙占쏙옙 SetText 占싼댐옙.
def RegisterShortCutkeyName(self) -> "VOID":
    for i in range(ACTION_QUICK_1, ACTION_QUICK_PLUS + 1):
        m_apStbShortCutName[m_anQuickSlotRow[ROW_DEFAULT]][i-ACTION_QUICK_1].SetText( GetInputActionMap().GetKeyName( i ).c_str() )

    for i in range(ACTION_QUICK_1_EX, ACTION_QUICK_PLUS_EX + 1):
        m_apStbShortCutName[m_anQuickSlotRow[ROW_EX]][i-ACTION_QUICK_1_EX].SetText( GetInputActionMap().GetKeyName( i ).c_str() )

    for i in range(ACTION_QUICK_1_EX2, ACTION_QUICK_PLUS_EX2 + 1):
        m_apStbShortCutName[m_anQuickSlotRow[ROW_EX2]][i-ACTION_QUICK_1_EX2].SetText( GetInputActionMap().GetKeyName( i ).c_str() )

def IconPutDownProc(self, hSerial, ePlace, nSlotIdx) -> "VOID":
    if CheckIconMoveLock():
        return

    # 占쏙옙占쏙옙 처占쏙옙
    if not IsValidVisibleSlotIdx( nSlotIdx ):
        return

    if hSerial == INVALID_SERIAL_ID:
        return

    nVisibleRow = SLOTID_TO_ROW( nSlotIdx )
    nCol = SLOTID_TO_COL( nSlotIdx )
    nDataRow = GetDataRowIndex( nVisibleRow )

    if not IsValidRowIndex( nDataRow ):
        return

    if ePlace == PLACE_SKILL or ePlace == PLACE_BAG:
        pIcon = (GetNtlSobManager().GetSobObject(hSerial)).GetIcon()

        if ePlace == PLACE_BAG:
            if CanPlaceItem(pIcon) == False:
                GetAlarmManager().AlarmMessage("DST_ITEM_CAN_NOT_MOVE_THERE")
                return

        # Duplicate check missing.
        #DeleteOverlapIcon( hSerial );

        # Data Set
        SetIconToQuickSlot( nDataRow, nCol, hSerial, pIcon )

        # 占쏙옙킷 占쏙옙占쏙옙占쏙옙
        nSlotID = ROWCOL_TO_SLOTID( nDataRow, nCol )
        NTL_ASSERT( nSlotID >= 0 and nSlotID < 48, "CQuickSlotItem::IconPutDownProc : SlotID Error!(" << nSlotID << ")" )
        SendPacketToSetIcon( nDataRow, nCol, pIcon )
    elif ePlace == PLACE_QUICKSLOT:
        nSrcVisibleRow = SLOTID_TO_ROW( GetIconMoveManager().GetSrcSlotIdx() )
        nSrcCol = SLOTID_TO_COL( GetIconMoveManager().GetSrcSlotIdx() )
        nSrcDataRow = GetDataRowIndex( nSrcVisibleRow )

        if IsValidRowIndex( nSrcDataRow ):
            # Data Set
            TempQuickSlot = m_aQuickSlotItem[nDataRow][nCol]
            m_aQuickSlotItem[nDataRow][nCol] = m_aQuickSlotItem[nSrcDataRow][nSrcCol]
            m_aQuickSlotItem[nSrcDataRow][nSrcCol] = TempQuickSlot

            # 占쏙옙킷 占쏙옙占쏙옙占쏙옙
            if m_aQuickSlotItem[nDataRow][nCol].IsValid():
                nSlotID = ROWCOL_TO_SLOTID( nDataRow, nCol )
                NTL_ASSERT( nSlotID >= 0 and nSlotID < 48, "CQuickSlotItem::IconPutDownProc by PLACE_QUICKSLOT New : SlotID Error!(" << nSlotID << ")" )
                SendPacketToSetIcon( nDataRow, nCol, m_aQuickSlotItem[nDataRow][nCol].GetFirstIcon() )
            else:
                GetDboGlobal().GetGamePacketGenerator().SendUnsetIconFromQuickSlot( ROWCOL_TO_SLOTID( nDataRow, nCol ) )

            if m_aQuickSlotItem[nSrcDataRow][nSrcCol].IsValid():
                nSlotID = ROWCOL_TO_SLOTID( nSrcDataRow, nSrcCol )
                NTL_ASSERT( nSlotID >= 0 and nSlotID < 48, "CQuickSlotItem::IconPutDownProc by PLACE_QUICKSLOT Old : SlotID Error!(" << nSlotID << ")" )
                SendPacketToSetIcon( nSrcDataRow, nSrcCol, m_aQuickSlotItem[nSrcDataRow][nSrcCol].GetFirstIcon() )
            else:
                GetDboGlobal().GetGamePacketGenerator().SendUnsetIconFromQuickSlot( ROWCOL_TO_SLOTID( nSrcDataRow, nSrcCol ) )
    else:
        GetAlarmManager().AlarmMessage( "DST_ITEM_CAN_NOT_MOVE_THERE" )
        return

    # Display Icon Update
    UpdateAllSlot( CHECK_FLAG_ALL )

    # IconMoveManager Reset
    GetIconMoveManager().IconMoveEnd()

    # Sound
    Logic_PlayGUISound(GSD_SYSTEM_ICON_SET)

def IconUseProc(self, nSlotIdx) -> "VOID":
    if not IsValidVisibleSlotIdx( nSlotIdx ):
        return

    nVisibleRowIndex = SLOTID_TO_ROW( nSlotIdx )
    nColIndex = SLOTID_TO_COL( nSlotIdx )
    nDataRowIndex = GetDataRowIndex( nVisibleRowIndex )

    if not IsValidRowIndex( nDataRowIndex ):
        return

    hSerial = m_aQuickSlotItem[nDataRowIndex][nColIndex].GetFirstSerialID()
    nEnableState = m_aQuickSlotItem[nDataRowIndex][nColIndex].GetEnableState()

    if hSerial == INVALID_SERIAL_ID or nEnableState != CQuickSlotItem.ENABLE:
        return

    # Icon이 스킬일 경우 현재 RpBonus Dialog가 떠 있으면 사용안되게 해야 한다.
    if m_aQuickSlotItem[nDataRowIndex][nColIndex].GetSLClassID() == SLCLASS_SKILL_ICON:
        if GetDialogManager().IsOpenDialog( DIALOG_SKILL_RPBONUS ):
            return

    Logic_UseProc( hSerial )

def AddItemIcon(self, hSerial) -> "VOID":
    pItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hSerial ) )
    if not pItem:
        return

    pItemAttr = CNtlSobItemAttr( pItem.GetSobAttr() )

    for i in range(0, QUICKSLOT_MAXROW):
        for j in range(0, QUICKSLOT_MAXCOL):
            pQuickSlotItem = &m_aQuickSlotItem[i][j]

            if pQuickSlotItem.IsItem():
                if pItemAttr.GetTblIdx() == CNtlSobItemAttr( pQuickSlotItem.GetFirstIcon().GetSobObj().GetSobAttr() ).GetTblIdx():
                    pQuickSlotItem.SetItem( pItem.GetSerialID(), pItem.GetIcon(), ROWCOL_TO_SLOTID( i, j ) )

                    if i == m_nCurrentRow:
                        UpdateAllSlot()

def DeleteItemIcon(self, hSerial) -> "VOID":
    for i in range(0, QUICKSLOT_MAXROW):
        for j in range(0, QUICKSLOT_MAXCOL):
            if m_aQuickSlotItem[i][j].HasObj( hSerial ):
                UnsetIconFromQuickSlot( i, j, hSerial )

                if i < QUICKSLOT_MAX_VISIBLE_ROW:
                    m_CoolTimeEffect[i][j].EndProc()

                Logic_PlayGUISound(GSD_SYSTEM_ICON_WASTE)

                if i == m_nCurrentRow:
                    UpdateAllSlot()

def EnableStateIcon(self, hSerial, nEnableState) -> "VOID":
    bUpdate = False

    for i in range(0, QUICKSLOT_MAXROW):
        for j in range(0, QUICKSLOT_MAXCOL):
            if m_aQuickSlotItem[i][j].HasObj( hSerial ):
                if nEnableState == CQuickSlotItem.ICONPICK_ENABLE:
                    if m_aQuickSlotItem[i][j].GetEnableState() == CQuickSlotItem.DISABLE:
                        continue
                    else:
                        m_aQuickSlotItem[i][j].SetEnableState( CQuickSlotItem.ENABLE )
                else:
                    m_aQuickSlotItem[i][j].SetEnableState( nEnableState )

                if IsVisibleRow( i ):
                    bUpdate = True

    if bUpdate:
        UpdateAllSlot()

def CanPlaceItem(self, pIcon) -> "bool":
    pSobItem = CNtlSobItem(pIcon.GetSobObj())
    pSobItemAttr = CNtlSobItemAttr(pSobItem.GetSobAttr())

    if pSobItemAttr.IsExpired():
        return False

    if pSobItemAttr.GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_SEAL:
        return False

    if pSobItemAttr.IsNeedToIdentify():
        return False

    pITEM_TBLDAT = pSobItemAttr.GetItemTbl()

    if pITEM_TBLDAT.byItem_Type == ITEM_TYPE_CAPSULE:  # return true if vehicle
        return True

    if pITEM_TBLDAT.Use_Item_Tblidx == INVALID_TBLIDX:
        return False

    pUseItemTable = API_GetTableContainer().GetUseItemTable()
    pUseItemData = sUSE_ITEM_TBLDAT(pUseItemTable.FindData(pITEM_TBLDAT.Use_Item_Tblidx))
    if not pUseItemData:
        return False

    #DBO_WARNING_MESSAGE("tblidx: " << (int)pUseItemData->tblidx << ", wFunction_Bit_Flag: " << (int)pUseItemData->wFunction_Bit_Flag << ", byItem_Type: " << (int)pITEM_TBLDAT->byItem_Type);
    #DBO_WARNING_MESSAGE("byBuff_Group: " << (int)pUseItemData->byBuff_Group << ", byBuffKeepType: " << (int)pUseItemData->byBuffKeepType << ", byUse_Item_Active_Type: " << (int)pUseItemData->byUse_Item_Active_Type);

    if pUseItemData.byUse_Item_Active_Type != SKILL_ACTIVE_TYPE_DH and pUseItemData.byUse_Item_Active_Type != SKILL_ACTIVE_TYPE_HOT and pUseItemData.byUse_Item_Active_Type != SKILL_ACTIVE_TYPE_BB and pUseItemData.byUse_Item_Active_Type != SKILL_ACTIVE_TYPE_DB:
        return False

    match pITEM_TBLDAT.byItem_Type:
        case ITEM_TYPE_GAMBLE:  # return false if gamble like box
            case ITEM_TYPE_QUICK_TELEPORT:
                case ITEM_TYPE_CRESCENT_POPO:
                    case ITEM_TYPE_CHARACTER_NAME_CHANGE:
                        case ITEM_TYPE_GUILD_NAME_CHANGE:
                            case ITEM_TYPE_SKILL_POINT_RESET:
                                case ITEM_TYPE_SKILL_POINT_RESET_PLUS:
                                    case ITEM_TYPE_SKILL_ONE_POINT_RESET:

                                        return False
        break


        case _:
            break

    return True

# Desc : UpdateAllSlot占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙 QuickSlot占쏙옙占쏙옙占싶곤옙 占싣댐옙 Cool-time, Stack, QuickSlotRow占쏙옙 占쏙옙화占쏙옙 占쏙옙占쏙옙占싼댐옙.
def UpdateAllSlot(self, flagUseableCheck=0 */) -> "VOID":
    for j in range(0, m_nVisibleRowCount):
        for i in range(0, QUICKSLOT_MAXCOL):
            nDataRowIndex = GetDataRowIndex( j )

            if nDataRowIndex >= 0:
                if m_aQuickSlotItem[nDataRowIndex][i].IsValid():
                    pCurrentIcon = m_aQuickSlotItem[nDataRowIndex][i].GetFirstIcon()

                    m_asurIcon[j][i].SetTexture( gui.CTexture( pCurrentIcon.GetImage() ) )

                    if pCurrentIcon.GetClassID() == SLCLASS_ITEM_ICON:
                        pItem = CNtlSobItem( pCurrentIcon.GetSobObj() )
                        nStackNumber = m_aQuickSlotItem[nDataRowIndex][i].GetStackCount()

                        if pItem.IsStackable() and nStackNumber > 0:
                            CreateStackNumber( ROWCOL_TO_SLOTID( j, i ), nStackNumber )
                        else:
                            DestroyStackNumber( ROWCOL_TO_SLOTID( j, i ) )

                        m_asurRPType[j][i].Show( False )
                        m_asurDisableSkill[j][i].Show( False )
                        #	DestroyFlashEffect( ROWCOL_TO_SLOTID( j, i ) );
                    elif pCurrentIcon.GetClassID() == SLCLASS_SKILL_ICON:
                        pSkill = CNtlSobSkill( pCurrentIcon.GetSobObj() )
                        pSkillAttr = CNtlSobSkillAttr( pSkill.GetSobAttr() )

                        if pSkillAttr.m_bRPBonusAutoMode:
                            m_asurRPType[j][i].SetSurface( Logic_GetSmallRPTypeMark( pSkillAttr.m_byRPBonusType ) )
                            m_asurRPType[j][i].Show( True )

                            rect = m_pThis.GetScreenRect()
                            m_asurRPType[j][i].SetPositionbyParent( rect.left, rect.top )
                        else:
                            m_asurRPType[j][i].Show( False )

                        #	DestroyFlashEffect( ROWCOL_TO_SLOTID( j, i ) );
                        DestroyStackNumber( ROWCOL_TO_SLOTID( j, i ) )
                        m_asurDisableSkill[j][i].Show( False )  # 占십깍옙화

                        if flagUseableCheck & CHECK_FLAG_LPEPRP:
                            if not UseableCheck_LPEPRP( pSkillAttr ):
                                m_aQuickSlotItem[nDataRowIndex][i].SetUseableCheckFlag( m_aQuickSlotItem[nDataRowIndex][i].GetUseableCheckFlag() | CHECK_FLAG_LPEPRP )
                            else:
                                m_aQuickSlotItem[nDataRowIndex][i].SetUseableCheckFlag( m_aQuickSlotItem[nDataRowIndex][i].GetUseableCheckFlag() & ~CHECK_FLAG_LPEPRP )

                        if flagUseableCheck & CHECK_FLAG_TARGETSTATE:
                            if not UseableCheck_TargetState( pSkillAttr.GetSkillTbl() ):
                                m_aQuickSlotItem[nDataRowIndex][i].SetUseableCheckFlag( m_aQuickSlotItem[nDataRowIndex][i].GetUseableCheckFlag() | CHECK_FLAG_TARGETSTATE )
                            else:
                                m_aQuickSlotItem[nDataRowIndex][i].SetUseableCheckFlag( m_aQuickSlotItem[nDataRowIndex][i].GetUseableCheckFlag() & ~CHECK_FLAG_TARGETSTATE )

                        if flagUseableCheck & CHECK_FLAG_ITEMNEED:
                            if not UseableCheck_ItemNeed( pSkillAttr.GetSkillTbl() ):
                                m_aQuickSlotItem[nDataRowIndex][i].SetUseableCheckFlag( m_aQuickSlotItem[nDataRowIndex][i].GetUseableCheckFlag() | CHECK_FLAG_ITEMNEED )
                            else:
                                m_aQuickSlotItem[nDataRowIndex][i].SetUseableCheckFlag( m_aQuickSlotItem[nDataRowIndex][i].GetUseableCheckFlag() & ~CHECK_FLAG_ITEMNEED )

                        # if ( flagUseableCheck & CHECK_FLAG_TARGETAPPLY )
                        # {
                        # if( !UseableCheck_TargetApply( pSkillAttr->GetSkillTbl() ) )
                        # m_aQuickSlotItem[nDataRowIndex][i].SetUseableCheckFlag( m_aQuickSlotItem[nDataRowIndex][i].GetUseableCheckFlag() | CHECK_FLAG_TARGETAPPLY );
                        # else
                        # m_aQuickSlotItem[nDataRowIndex][i].SetUseableCheckFlag( m_aQuickSlotItem[nDataRowIndex][i].GetUseableCheckFlag() & ~CHECK_FLAG_TARGETAPPLY );
                        # }

                        if flagUseableCheck & CHECK_FLAG_AVATARSTATE:
                            if not UseableCheck_AvatarState( pSkillAttr.GetSkillTbl() ):
                                m_aQuickSlotItem[nDataRowIndex][i].SetUseableCheckFlag( m_aQuickSlotItem[nDataRowIndex][i].GetUseableCheckFlag() | CHECK_FLAG_AVATARSTATE )
                            else:
                                m_aQuickSlotItem[nDataRowIndex][i].SetUseableCheckFlag( m_aQuickSlotItem[nDataRowIndex][i].GetUseableCheckFlag() & ~CHECK_FLAG_AVATARSTATE )

                        if m_aQuickSlotItem[nDataRowIndex][i].GetUseableCheckFlag():
                            m_asurDisableSkill[j][i].Show( True )
                    elif pCurrentIcon.GetClassID() == SLCLASS_HTBSKILL_ICON:
                        pHTBSkill = CNtlSobHTBSkill( pCurrentIcon.GetSobObj() )
                        pHTBSkillAttr = CNtlSobHTBSkillAttr( pHTBSkill.GetSobAttr() )
                        pSkillTable = API_GetTableContainer().GetSkillTable()
                        pSkillData = None

                        for k in range(0, NTL_HTB_MAX_SKILL_COUNT_IN_SET):
                            if pHTBSkillAttr.GetHTBSkillTbl().aHTBAction[k].skillTblidx != INVALID_TBLIDX:
                                pSkillData = sSKILL_TBLDAT( pSkillTable.FindData( pHTBSkillAttr.GetHTBSkillTbl().aHTBAction[k].skillTblidx ) )
                                break

                        m_asurRPType[j][i].Show( False )
                        #	DestroyFlashEffect( ROWCOL_TO_SLOTID( j, i ) );
                        DestroyStackNumber( ROWCOL_TO_SLOTID( j, i ) )
                        m_asurDisableSkill[j][i].Show( False )

                        if flagUseableCheck & CHECK_FLAG_LPEPRP:
                            if not UseableCheck_LPEPRP( pHTBSkillAttr ):
                                m_aQuickSlotItem[nDataRowIndex][i].SetUseableCheckFlag( m_aQuickSlotItem[nDataRowIndex][i].GetUseableCheckFlag() | CHECK_FLAG_LPEPRP )
                            else:
                                m_aQuickSlotItem[nDataRowIndex][i].SetUseableCheckFlag( m_aQuickSlotItem[nDataRowIndex][i].GetUseableCheckFlag() & ~CHECK_FLAG_LPEPRP )

                        if flagUseableCheck & CHECK_FLAG_TARGETSTATE:
                            if not UseableCheck_TargetState( pSkillData ):
                                m_aQuickSlotItem[nDataRowIndex][i].SetUseableCheckFlag( m_aQuickSlotItem[nDataRowIndex][i].GetUseableCheckFlag() | CHECK_FLAG_TARGETSTATE )
                            else:
                                m_aQuickSlotItem[nDataRowIndex][i].SetUseableCheckFlag( m_aQuickSlotItem[nDataRowIndex][i].GetUseableCheckFlag() & ~CHECK_FLAG_TARGETSTATE )

                        if flagUseableCheck & CHECK_FLAG_ITEMNEED:
                            if not UseableCheck_ItemNeed( pSkillData ):
                                m_aQuickSlotItem[nDataRowIndex][i].SetUseableCheckFlag( m_aQuickSlotItem[nDataRowIndex][i].GetUseableCheckFlag() | CHECK_FLAG_ITEMNEED )
                            else:
                                m_aQuickSlotItem[nDataRowIndex][i].SetUseableCheckFlag( m_aQuickSlotItem[nDataRowIndex][i].GetUseableCheckFlag() & ~CHECK_FLAG_ITEMNEED )

                        # if ( flagUseableCheck & CHECK_FLAG_TARGETAPPLY )
                        # {
                        # if( !UseableCheck_TargetApply( pSkillData ) )
                        # m_aQuickSlotItem[nDataRowIndex][i].SetUseableCheckFlag( m_aQuickSlotItem[nDataRowIndex][i].GetUseableCheckFlag() | CHECK_FLAG_TARGETAPPLY );
                        # else
                        # m_aQuickSlotItem[nDataRowIndex][i].SetUseableCheckFlag( m_aQuickSlotItem[nDataRowIndex][i].GetUseableCheckFlag() & ~CHECK_FLAG_TARGETAPPLY );
                        # }

                        if flagUseableCheck & CHECK_FLAG_AVATARSTATE:
                            if not UseableCheck_AvatarState( pSkillData ):
                                m_aQuickSlotItem[nDataRowIndex][i].SetUseableCheckFlag( m_aQuickSlotItem[nDataRowIndex][i].GetUseableCheckFlag() | CHECK_FLAG_AVATARSTATE )
                            else:
                                m_aQuickSlotItem[nDataRowIndex][i].SetUseableCheckFlag( m_aQuickSlotItem[nDataRowIndex][i].GetUseableCheckFlag() & ~CHECK_FLAG_AVATARSTATE )

                        if m_aQuickSlotItem[nDataRowIndex][i].GetUseableCheckFlag():
                            m_asurDisableSkill[j][i].Show( True )
                    elif pCurrentIcon.GetClassID() == SLCLASS_ACTIONSKILL_ICON:
                        pActionSkill = CNtlSobActionSkill( pCurrentIcon.GetSobObj() )
                        pActionSkillAttr = CNtlSobActionSkillAttr( pActionSkill.GetSobAttr() )
                        pActionTblDat = pActionSkillAttr.GetActionSkillTbl()

                        if pActionTblDat.byAction_Type == ACTION_TYPE_NORMAL_ACTION:
                            if pActionTblDat.byETC_Action_Type == ACTION_FUNC_TYPE_BASIC_ATTACK and m_bAttackMode:
                                CreateFlashEffect( ROWCOL_TO_SLOTID( j, i ) )
                            else:
                                DestroyFlashEffect( ROWCOL_TO_SLOTID( j, i ) )
                        #	else
                        #		DestroyFlashEffect( ROWCOL_TO_SLOTID( j, i ) );

                        m_asurDisableSkill[j][i].Show( False )  # 占십깍옙화

                        # if( flagUseableCheck & CHECK_FLAG_TARGETAPPLY )
                        # {
                        # if( !UseableCheck_TargetApply( pActionTblDat ) )
                        # m_aQuickSlotItem[nDataRowIndex][i].SetUseableCheckFlag( m_aQuickSlotItem[nDataRowIndex][i].GetUseableCheckFlag() | CHECK_FLAG_TARGETAPPLY );
                        # else
                        # m_aQuickSlotItem[nDataRowIndex][i].SetUseableCheckFlag( m_aQuickSlotItem[nDataRowIndex][i].GetUseableCheckFlag() & ~CHECK_FLAG_TARGETAPPLY );
                        # }

                        if flagUseableCheck & CHECK_FLAG_AVATARSTATE:
                            if not UseableCheck_AvatarState():
                                m_aQuickSlotItem[nDataRowIndex][i].SetUseableCheckFlag( m_aQuickSlotItem[nDataRowIndex][i].GetUseableCheckFlag() | CHECK_FLAG_AVATARSTATE )
                            else:
                                m_aQuickSlotItem[nDataRowIndex][i].SetUseableCheckFlag( m_aQuickSlotItem[nDataRowIndex][i].GetUseableCheckFlag() & ~CHECK_FLAG_AVATARSTATE )

                        if m_aQuickSlotItem[nDataRowIndex][i].GetUseableCheckFlag():
                            m_asurDisableSkill[j][i].Show( True )

                        DestroyStackNumber( ROWCOL_TO_SLOTID( j, i ) )
                        m_asurRPType[j][i].Show( False )
                    else:
                        #	DestroyFlashEffect( ROWCOL_TO_SLOTID( j, i ) );
                        DestroyStackNumber( ROWCOL_TO_SLOTID( j, i ) )
                        m_asurDisableSkill[j][i].Show( False )  # 占십깍옙화
                        m_asurRPType[j][i].Show( False )

                    if pCurrentIcon.GetIconState() == CNtlSobIcon.ICON_STATE_COOLING:
                        m_CoolTimeEffect[j][i].StartProc( pCurrentIcon.GetMaxCoolingTime() )
                    else:
                        m_CoolTimeEffect[j][i].EndProc()

                    if m_aQuickSlotItem[nDataRowIndex][i].GetEnableState() == CQuickSlotItem.ENABLE:
                        m_asurDisableSlot[j][i].Show( False )
                    else:
                        m_asurDisableSlot[j][i].Show( True )
                else:
                    m_asurIcon[j][i].UnsetTexture()
                    #	DestroyFlashEffect( ROWCOL_TO_SLOTID( j, i ) );
                    DestroyStackNumber( ROWCOL_TO_SLOTID( j, i ) )
                    m_CoolTimeEffect[j][i].EndProc()
                    m_asurDisableSlot[j][i].Show( False )
                    m_asurDisableSkill[j][i].Show( False )
                    m_asurRPType[j][i].Show( False )

def CreateStackNumber(self, nSlotIdx, nValue) -> "RwBool":
    NTL_FUNCTION( "CQuickSlotGui::CreateStackNumber" )

    if not IsValidVisibleSlotIdx( nSlotIdx ):
        NTL_RETURN( False )

    nRowIdx = SLOTID_TO_ROW( nSlotIdx )
    nColIdx = SLOTID_TO_COL( nSlotIdx )

    if m_apstbStackNum[nRowIdx][nColIdx]:
        m_apstbStackNum[nRowIdx][nColIdx].SetText( nValue )
        NTL_RETURN( True )

    rect: "CRectangle" = None
    rect.SetRect( m_artQuickSlot[nRowIdx][nColIdx].left, m_artQuickSlot[nRowIdx][nColIdx].bottom - QUICK_STACK_HEIGHT, m_artQuickSlot[nRowIdx][nColIdx].right + QUICK_STACK_WIDTH, m_artQuickSlot[nRowIdx][nColIdx].bottom )

    m_apstbStackNum[nRowIdx][nColIdx] = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), DBOGUI_STACKNUM_ALIGN )
    if not m_apstbStackNum[nRowIdx][nColIdx]:
        NTL_RETURN( False )

    m_apstbStackNum[nRowIdx][nColIdx].CreateFontStd(DBOGUI_STACKNUM_FONT, DBOGUI_STACKNUM_FONTHEIGHT, DBOGUI_STACKNUM_FONTATTR)
    m_apstbStackNum[nRowIdx][nColIdx].SetTextStyle(COMP_TEXT_LEFT)  # < for some reason, the number is not shown without this.
    m_apstbStackNum[nRowIdx][nColIdx].SetEffectMode(DBOGUI_STACKNUM_FONTEFFECTMODE)
    m_apstbStackNum[nRowIdx][nColIdx].SetText( nValue )
    m_apstbStackNum[nRowIdx][nColIdx].Enable( False )

    NTL_RETURN( True )

def DestroyStackNumber(self, nSlotIdx) -> "VOID":
    if not IsValidVisibleSlotIdx( nSlotIdx ):
        return

    nRowIdx = SLOTID_TO_ROW( nSlotIdx )
    nColIdx = SLOTID_TO_COL( nSlotIdx )

    NTL_DELETE( m_apstbStackNum[nRowIdx][nColIdx] )

def CreateFlashEffect(self, nSlotIdx) -> "RwBool":
    NTL_FUNCTION( "CQuickSlotGui::CreateFlashEffect" )

    if not IsValidVisibleSlotIdx( nSlotIdx ):
        NTL_RETURN( False )

    nRowIdx = SLOTID_TO_ROW( nSlotIdx )
    nColIdx = SLOTID_TO_COL( nSlotIdx )

    if m_apflaEffect[nRowIdx][nColIdx].IsVisible():
        NTL_RETURN( True )

    #
    m_apflaEffect[nRowIdx][nColIdx].GotoFrame( m_uiEffectFrame )
    m_apflaEffect[nRowIdx][nColIdx].PlayMovie( True )
    m_apflaEffect[nRowIdx][nColIdx].Show( True )
    #

    # peessi : Flash �ε��� ���ϰ� ���� �̸� �ε��ؼ� �����.
    #if( m_apflaEffect[nRowIdx][nColIdx] )
    #	NTL_RETURN( TRUE );

    #CRectangle rect;
    #rect.SetRectWH( m_artQuickSlot[nRowIdx][nColIdx].left - 5, m_artQuickSlot[nRowIdx][nColIdx].top - 5, 42, 42 );

    #m_apflaEffect[nRowIdx][nColIdx] = NTL_NEW gui::CFlash( rect, m_pThis, GetNtlGuiManager()->GetSurfaceManager(), "Skill_action.swf" );
    #if( !m_apflaEffect[nRowIdx][nColIdx] )
    #	NTL_RETURN( FALSE );

    #m_apflaEffect[nRowIdx][nColIdx]->PlayMovie( TRUE );
    #m_apflaEffect[nRowIdx][nColIdx]->Enable( false );

    NTL_RETURN( True )

def DestroyFlashEffect(self, nSlotIdx) -> "VOID":
    if not IsValidVisibleSlotIdx( nSlotIdx ):
        return

    nRowIdx = SLOTID_TO_ROW( nSlotIdx )
    nColIdx = SLOTID_TO_COL( nSlotIdx )

    if not m_apflaEffect[nRowIdx][nColIdx].IsVisible():
        return

    #
    m_apflaEffect[nRowIdx][nColIdx].PlayMovie( False )
    m_apflaEffect[nRowIdx][nColIdx].Show( False )
    #

    # peessi : Flash �ε��� ���ϰ� ���� �̸� �ε��ؼ� �����.
    #NTL_DELETE( m_apflaEffect[nRowIdx][nColIdx] );

def CoolingEffectProc(self, hSerial, bStart) -> "VOID":
    for i in range(0, m_nVisibleRowCount):
        for j in range(0, QUICKSLOT_MAXCOL):
            nDataRowIndex = GetDataRowIndex( i )

            if nDataRowIndex >= 0:
                pQuickSlotObj = m_aQuickSlotItem[nDataRowIndex][j].HasObj( hSerial )
                if pQuickSlotObj:
                    if bStart:
                        m_CoolTimeEffect[i][j].StartProc( pQuickSlotObj.pIcon.GetMaxCoolingTime() )
                    else:
                        m_CoolTimeEffect[i][j].EndProc()

def ClickEffect(self, bPush, nSlotIdx=-1 */) -> "RwBool":
    rtScreen = m_pThis.GetScreenRect()

    # TRUE = 占쌕울옙, FALSE = 占쏙옙
    if bPush:
        if not IsValidVisibleSlotIdx( nSlotIdx ):
            return False

        nRowIdx = SLOTID_TO_ROW( nSlotIdx )
        nColIdx = SLOTID_TO_COL( nSlotIdx )

        # 이미 키보드로 눌려져 있는 키라면 막아준다.
        if m_abPushDownKey[nRowIdx][nColIdx]:
            return False

        m_asurIcon[nRowIdx][nColIdx].SetRect( rtScreen.left + m_artQuickSlot[nRowIdx][nColIdx].left + ICONPUSH_SIZEDIFF, rtScreen.top + m_artQuickSlot[nRowIdx][nColIdx].top + ICONPUSH_SIZEDIFF, rtScreen.left + m_artQuickSlot[nRowIdx][nColIdx].right - ICONPUSH_SIZEDIFF, rtScreen.top + m_artQuickSlot[nRowIdx][nColIdx].bottom - ICONPUSH_SIZEDIFF )
    elif m_nPushDownIndex >= 0:
        nRowIdx = SLOTID_TO_ROW( m_nPushDownIndex )
        nColIdx = SLOTID_TO_COL( m_nPushDownIndex )

        m_asurIcon[nRowIdx][nColIdx].SetRect( rtScreen.left + m_artQuickSlot[nRowIdx][nColIdx].left, rtScreen.top + m_artQuickSlot[nRowIdx][nColIdx].top, rtScreen.left + m_artQuickSlot[nRowIdx][nColIdx].right, rtScreen.top + m_artQuickSlot[nRowIdx][nColIdx].bottom )
    else:
        return False

    # ���콺�� ���� Index�� ������ Index
    m_nPushDownIndex = nSlotIdx

    return True

def KeyClickEffect(self, bPush, nSlotIdx) -> "RwBool":
    if m_nPushDownIndex == nSlotIdx:
        return False

    if not IsValidVisibleSlotIdx( nSlotIdx ):
        return False

    rtScreen = m_pThis.GetScreenRect()

    nRowIdx = SLOTID_TO_ROW( nSlotIdx )
    nColIdx = SLOTID_TO_COL( nSlotIdx )

    if bPush:
        m_asurIcon[nRowIdx][nColIdx].SetRect( rtScreen.left + m_artQuickSlot[nRowIdx][nColIdx].left + ICONPUSH_SIZEDIFF, rtScreen.top + m_artQuickSlot[nRowIdx][nColIdx].top + ICONPUSH_SIZEDIFF, rtScreen.left + m_artQuickSlot[nRowIdx][nColIdx].right - ICONPUSH_SIZEDIFF, rtScreen.top + m_artQuickSlot[nRowIdx][nColIdx].bottom - ICONPUSH_SIZEDIFF )

        # 占싱뱄옙 占쏙옙占쏙옙占쏙옙 占쌍다몌옙 FALSE占쏙옙 占쏙옙占쏙옙
        if m_abPushDownKey[nRowIdx][nColIdx]:
            return False
        else:
            m_abPushDownKey[nRowIdx][nColIdx] = True
    else:
        m_asurIcon[nRowIdx][nColIdx].SetRect( rtScreen.left + m_artQuickSlot[nRowIdx][nColIdx].left, rtScreen.top + m_artQuickSlot[nRowIdx][nColIdx].top, rtScreen.left + m_artQuickSlot[nRowIdx][nColIdx].right, rtScreen.top + m_artQuickSlot[nRowIdx][nColIdx].bottom )

        m_abPushDownKey[nRowIdx][nColIdx] = False

    return True

def UseableCheck_LPEPRP(self, pAttr) -> "RwBool":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    pAvatarAttr = CNtlSobAvatarAttr( pAvatar.GetSobAttr() )

    if pAttr.GetClassID() == SLCLASS_SKILL:
        pSkillAttr = CNtlSobSkillAttr( pAttr )

        if pSkillAttr.GetSkillTbl().dwRequire_LP > pAvatarAttr.GetLp():
            return False

        if pSkillAttr.GetSkillTbl().wRequire_EP > pAvatarAttr.GetEp():
            return False

        if pSkillAttr.GetSkillTbl().dwFunction_Bit_Flag & SKILL_FUNCTION_ONLY_LOW_LP:  # Enum Definition Required
            if pAvatarAttr.GetLp() > pAvatarAttr.GetMaxLp() / 2:
                return False
    elif pAttr.GetClassID() == SLCLASS_HTBSKILL:
        pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()

        if pAvatarInfo.sCharPf.byCurRPBall <= 0:
            return False

    return True

def UseableCheck_TargetState(self, pData) -> "RwBool":
    if not pData:
        return True

    return True

def UseableCheck_ItemNeed(self, pData) -> "RwBool":
    if not pData:
        return True

    byRequireItemType = pData.byRequire_Item_Type

    if byRequireItemType != INVALID_BYTE:
        # 占쏙옙占쏙옙 占십울옙 占쏙옙占쏙옙占쏙옙 타占쏙옙占쏙옙 占쏙옙占쏙옙, 占쏙옙占쏙옙占쏙옙占썩만占쏙옙占쏙옙 占쏙옙占쏙옙占실억옙 占쌍댐옙.
        if Check_EquippedSlot( EQUIP_SLOT_TYPE_HAND, byRequireItemType ):
            return True

        if Check_EquippedSlot( EQUIP_SLOT_TYPE_SUB_WEAPON, byRequireItemType ):
            return True

        return False

    return True

def UseableCheck_TargetApply(self, pData) -> "RwBool":
    if not pData:
        return False

    if pData.byAppoint_Target == DBO_SKILL_APPOINT_TARGET_SELF:
        return True
    elif pData.byAppoint_Target == DBO_SKILL_APPOINT_TARGET_TARGET:
        hTargetSerial = Logic_GetAvatarTargetHandle()

        if not Dbo_IsHarmfulEffectType( pData.bySkill_Active_Type ) and not Logic_IsSkillSystemEffectCode( pData.tblidx, ACTIVE_WARP ):
            return True

        if hTargetSerial == INVALID_SERIAL_ID:
            return False
        else:
            pSobObj = GetNtlSobManager().GetSobObject( hTargetSerial )

            if not pSobObj:
                return False

            if pData.byApply_Range == DBO_SKILL_APPLY_RANGE_SINGLE:
                if pSobObj.GetClassID() == SLCLASS_AVATAR:
                    if pData.byApply_Target == DBO_SKILL_APPLY_TARGET_SELF or pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ALLIANCE or pData.byApply_Target == DBO_SKILL_APPLY_TARGET_PARTY or pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ANY or pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ANY_ALLIANCE:
                        return True
                    else:
                        return False
                elif pSobObj.GetClassID() == SLCLASS_NPC:
                    if pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ALLIANCE or pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ANY or pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ANY_NPC or pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ANY_ALLIANCE:
                        return True
                    else:
                        return False
                elif pSobObj.GetClassID() == SLCLASS_MONSTER:
                    if pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ENEMY or pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ANY or pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ANY_MOB:
                        return True
                    else:
                        return False
                elif pSobObj.GetClassID() == SLCLASS_PLAYER or pSobObj.GetClassID() == SLCLASS_PET:
                    if GetNtlWorldConcept().IsEnemyTargetFromAvatarActor( None, hTargetSerial ):
                        if pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ENEMY or pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ANY or pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ANY_ALLIANCE:
                            return True
                        else:
                            return False
                    else:
                        if pSobObj.GetClassID() == SLCLASS_PET:
                            if pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ALLIANCE or pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ANY or pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ANY_ALLIANCE:
                                return True
                            else:
                                return False
                        else:
                            if Logic_IsMyPartyMember( hTargetSerial ):
                                if pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ALLIANCE or pData.byApply_Target == DBO_SKILL_APPLY_TARGET_PARTY or pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ANY or pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ANY_ALLIANCE:
                                    return True
                                else:
                                    return False
                            else:
                                if pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ALLIANCE or pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ANY or pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ANY_ALLIANCE:
                                    return True
                                else:
                                    return False
            else:
                return True
    else:
        DBO_WARNING_MESSAGE("byAppoint_Target not set: " << pData.byAppoint_Target)

    return True

def UseableCheck_TargetApply(self, pData) -> "RwBool":
    if not pData:
        return False

    if pData.byAction_Type == ACTION_TYPE_NORMAL_ACTION:
        hTargetSerial = Logic_GetAvatarTargetHandle()

        if pData.byETC_Action_Type == ACTION_FUNC_TYPE_BASIC_ATTACK:
            if hTargetSerial == INVALID_SERIAL_ID:
                return False

            pSobObj = GetNtlSobManager().GetSobObject( hTargetSerial )

            if pSobObj.GetClassID() == SLCLASS_MONSTER:
                return True
            elif pSobObj.GetClassID() == SLCLASS_PLAYER or pSobObj.GetClassID() == SLCLASS_PET:
                if GetNtlWorldConcept().IsEnemyTargetFromAvatarActor( None, hTargetSerial ):
                    return True

            return False
        elif pData.byETC_Action_Type == ACTION_FUNC_TYPE_ASSIST:
            if hTargetSerial == INVALID_SERIAL_ID:
                return False

            pSobObj = GetNtlSobManager().GetSobObject( hTargetSerial )

            if pSobObj.GetClassID() == SLCLASS_PLAYER:
                if GetNtlWorldConcept().IsEnemyTargetFromAvatarActor( None, hTargetSerial ):
                    return False

                return True

            return False

    return True

def UseableCheck_AvatarState(self, pData) -> "RwBool":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()

    pState = pAvatar.GetServerFullState()
    if not pState:
        NTL_RETURN(False)

    wTemp: "WORD" = None

    pBeData = CNtlBeCharData(pAvatar.GetBehaviorData())

    # only check aspectstate
    byCharState = CHARSTATE_STANDING
    stunType = INVALID_BYTE  # pBeData->GetCtrlStuff()->uExtra.sStun.byStunType;
    aspectStateID = pAvatar.GetAspectState().sAspectStateBase.byAspectStateId
    qwCurCharCondition = pState.sCharStateBase.dwConditionFlag
    bIsSwimming = False
    bIsJumping = False
    airState = AIR_STATE_OFF

    bValidState = Dbo_IsValidStateToUseSkill(pData.dwTransform_Use_Info_Bit_Flag, byCharState, stunType, aspectStateID, qwCurCharCondition, bIsSwimming, bIsJumping, airState, wTemp)

    if not bValidState:
        NTL_RETURN(False)

    return True

def UseableCheck_AvatarState(self, arg1) -> "RwBool":
    # �������϶��� �Ϲ� ��ų�� ������� ���Ѵ�
    if Logic_IsTransform(GetNtlSLGlobal().GetSobAvatar()):
        byAspectStateID = GetNtlSLGlobal().GetSobAvatar().GetAspectState().sAspectStateBase.byAspectStateId
        match byAspectStateID:
            case ASPECTSTATE_SPINNING_ATTACK:
                return False

            case ASPECTSTATE_VEHICLE:
                return False

            case ASPECTSTATE_ROLLING_ATTACK:
                return False

    return True

def Check_EquippedSlot(self, nEquipSlot, byRequireItemType) -> "RwBool":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    hEquipSerial = pAvatar.GetInventory().GetEquipItem( nEquipSlot )
    pEquipItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hEquipSerial ) )
    pEquipItemAttr = None

    if pEquipItem:
        pEquipItemAttr = CNtlSobItemAttr( pEquipItem.GetSobAttr() )
        if pEquipItemAttr.GetItemTbl().byItem_Type == byRequireItemType:
            return True

    return False

def GetInfoWndType(self, uiSLClassID) -> "RwInt32":
    eType = CInfoWndManager.INFOWND_NOTSHOW

    match uiSLClassID:
        case SLCLASS_ITEM_ICON:
            eType = CInfoWndManager.INFOWND_ITEM
            break
        case SLCLASS_SKILL_ICON:
            eType = CInfoWndManager.INFOWND_SKILL
            break
        case SLCLASS_HTBSKILL_ICON:
            eType = CInfoWndManager.INFOWND_HTBSKILL
            break
        case SLCLASS_ACTIONSKILL_ICON:
            eType = CInfoWndManager.INFOWND_ACTIONSKILL
            break

    return eType

def GetDataRowIndex(self, nVisibleRowIndex) -> "RwInt32":
    nResult = -1

    if nVisibleRowIndex < 0 or nVisibleRowIndex >= m_nVisibleRowCount:
        DBO_ASSERTE( "CQuickSlotGui::GetDataRowIndex : Wrong Parameter, nVisibleRow" )
        return nResult

    nVisibleCurrentIndex = m_nVisibleRowCount - 1
    nIndexOffset = nVisibleCurrentIndex - nVisibleRowIndex  # 占쌓삼옙 CurrentIndex占쏙옙 크占쏙옙.
    nResult = ( m_nCurrentRow + nIndexOffset ) % QUICKSLOT_MAXROW

    return nResult

def GetVisibleRowIndex(self, nDataRowIndex) -> "RwInt32":
    if nDataRowIndex < 0 or nDataRowIndex >= QUICKSLOT_MAXROW:
        DBO_ASSERTE( "CQuickSlotGui::GetVisibleRowIndex : Wrong Parameter, nDataRow" )
        return -1

    nVisibleCurrentIndex = m_nVisibleRowCount - 1
    nTempDataIndex = m_nCurrentRow

    while True:  # was: for(RwInt32 i = nVisibleCurrentIndex ; i >= 0 ; --i)  TODO(snake): figure out what this loop does
        if nDataRowIndex == nTempDataIndex:
            return i

        nTempDataIndex = ( nTempDataIndex + 1 ) % QUICKSLOT_MAXROW

    return -1

def IsValidRowIndex(self, nRowIndex) -> "RwBool":
    if nRowIndex < 0 or nRowIndex >= QUICKSLOT_MAXROW:
        DBO_ASSERTE( "CQuickSlotGui::IsValidRowIndex : Wrong RowIndex" )
        return False

    return True

def IsValidColIndex(self, nColIndex) -> "RwBool":
    if nColIndex < 0 or nColIndex >= QUICKSLOT_MAXCOL:
        DBO_ASSERTE( "CQuickSlotGui::IsValidColIndex : Wrong ColIndex" )
        return False

    return True

def IsValidVisibleRowIndex(self, nVisibleRowIndex) -> "RwBool":
    if nVisibleRowIndex < 0 or nVisibleRowIndex >= m_nVisibleRowCount:
        DBO_ASSERTE( "CQuickSlotGui::IsValidVisibleRowIndex : Wrong VisibleRowIndex" )
        return False

    return True

def IsValidSlotIdx(self, nSlotIdx) -> "RwBool":
    nRowIndex = SLOTID_TO_ROW( nSlotIdx )
    nColIndex = SLOTID_TO_COL( nSlotIdx )

    if not IsValidRowIndex( nRowIndex ):
        return False

    if not IsValidColIndex( nColIndex ):
        return False

    return True

def IsValidVisibleSlotIdx(self, nVisibleSlotIdx) -> "RwBool":
    nVisibleRowIndex = SLOTID_TO_ROW( nVisibleSlotIdx )
    nColIndex = SLOTID_TO_COL( nVisibleSlotIdx )

    if not IsValidVisibleRowIndex( nVisibleRowIndex ):
        return False

    if not IsValidColIndex( nColIndex ):
        return False

    return True

def IsVisibleRow(self, nDataRow) -> "RwBool":
    nVisibleIndex = GetVisibleRowIndex( nDataRow )

    if nVisibleIndex < 0 or nVisibleIndex >= m_nVisibleRowCount:
        return False

    return True

def SetVisibleRowCount(self, nVisibleRowCount) -> "VOID":
    DBO_ASSERT( nVisibleRowCount > 0 and nVisibleRowCount < 4, "Quickslot VisibleCount Error!!!" )

    m_pThis.SetHeight( ( nVisibleRowCount * 36 ) + 3 )
    m_pRowNum.SetPosition( 422, ( nVisibleRowCount - 1 ) * 36 + 12 )
    m_pUpRowBtn.SetPosition( 421, ( nVisibleRowCount - 1 ) * 36 + 2 )
    m_pDownRowBtn.SetPosition( 421, ( nVisibleRowCount - 1 ) * 36 + 25 )

    match nVisibleRowCount:
        case 1:
            for i in range(0, QUICKSLOT_MAXCOL):
                m_apStbShortCutName[0][i].Show( True )
                m_apStbShortCutName[1][i].Show( False )
                m_apStbShortCutName[2][i].Show( False )

        m_anQuickSlotRow[ROW_DEFAULT] = 0
        m_anQuickSlotRow[ROW_EX] = 1
        m_anQuickSlotRow[ROW_EX2] = 2

        break
        case 2:
            for i in range(0, QUICKSLOT_MAXCOL):
                m_apStbShortCutName[0][i].Show( True )
                m_apStbShortCutName[1][i].Show( True )
                m_apStbShortCutName[2][i].Show( False )

        m_anQuickSlotRow[ROW_DEFAULT] = 1
        m_anQuickSlotRow[ROW_EX] = 0
        m_anQuickSlotRow[ROW_EX2] = 2

        break
        case 3:
            for i in range(0, QUICKSLOT_MAXCOL):
                m_apStbShortCutName[0][i].Show( True )
                m_apStbShortCutName[1][i].Show( True )
                m_apStbShortCutName[2][i].Show( True )

        m_anQuickSlotRow[ROW_DEFAULT] = 2
        m_anQuickSlotRow[ROW_EX] = 1
        m_anQuickSlotRow[ROW_EX2] = 0

        break

    # peessi : GUIComponent는 삭제해줘야 한다.
    for i in range(nVisibleRowCount, QUICKSLOT_MAX_VISIBLE_ROW):
        for j in range(0, QUICKSLOT_MAXCOL):
            #	DestroyFlashEffect( ROWCOL_TO_SLOTID( i, j ) );
            DestroyStackNumber( ROWCOL_TO_SLOTID( i, j ) )

    SwapKeyInputData( m_nVisibleRowCount, nVisibleRowCount )

    m_nVisibleRowCount = nVisibleRowCount

    UpdateAllSlot( CHECK_FLAG_ALL )

    # 변경된 사항에 따라 단축키 이름을 다시 세팅한다.
    RegisterShortCutkeyName()

    GetDialogManager().LocationDialogs( GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight() )

def CheckIconMoveLock(self, arg1) -> "RwBool":
    if m_bIconMoveLock:
        GetAlarmManager().AlarmMessage( "DST_QUICKSLOT_IS_LOCK" )

    return m_bIconMoveLock

def SwapKeyInputData(self, nCurrentVisibleCount, nChangeVisibleCount) -> "VOID":
    RwInt32 abTempPushDownKey[QUICKSLOT_MAX_VISIBLE_ROW][QUICKSLOT_MAXCOL] = [ 0, ]
    RwReal afTempPushDownKeyElapsed[QUICKSLOT_MAX_VISIBLE_ROW][QUICKSLOT_MAXCOL] = [ 0.0, ]
    RwBool abTempIsProcDownKey[QUICKSLOT_MAX_VISIBLE_ROW][QUICKSLOT_MAXCOL] = [ False, ]
    RwInt32 abTempEnableIgnoreUp[QUICKSLOT_MAX_VISIBLE_ROW][QUICKSLOT_MAXCOL] = [ 0, ]

    i = 0, j = 0
    nOffset = nChangeVisibleCount - nCurrentVisibleCount

    if nOffset < 0:
        nValue = 0
        while True:  # was: for(i = 0 ; i > nOffset ; --i)  TODO(snake): figure out what this loop does
            if nValue -= 1 < 0:
                nValue = QUICKSLOT_MAX_VISIBLE_ROW - 1

        nOffset = nValue

    if nOffset == 0:
        return

    for i in range(0, QUICKSLOT_MAX_VISIBLE_ROW):
        nDestRowIndex = ( i + nOffset ) % QUICKSLOT_MAX_VISIBLE_ROW

        for j in range(0, QUICKSLOT_MAXCOL):
            abTempPushDownKey[nDestRowIndex][j] = m_abPushDownKey[i][j]
            afTempPushDownKeyElapsed[nDestRowIndex][j] = m_afPushDownKeyElapsed[i][j]
            abTempIsProcDownKey[nDestRowIndex][j] = m_abIsProcDownKey[i][j]
            abTempEnableIgnoreUp[nDestRowIndex][j] = m_abEnableIgnoreUp[i][j]

            if m_abPushDownKey[i][j]:
                rtScreen = m_pThis.GetScreenRect()

                m_asurIcon[i][j].SetRect( rtScreen.left + m_artQuickSlot[i][j].left, rtScreen.top + m_artQuickSlot[i][j].top, rtScreen.left + m_artQuickSlot[i][j].right, rtScreen.top + m_artQuickSlot[i][j].bottom )

    for i in range(0, QUICKSLOT_MAX_VISIBLE_ROW):
        for j in range(0, QUICKSLOT_MAXCOL):
            m_abPushDownKey[i][j] = abTempPushDownKey[i][j]
            m_afPushDownKeyElapsed[i][j] = afTempPushDownKeyElapsed[i][j]
            m_abIsProcDownKey[i][j] = abTempIsProcDownKey[i][j]
            m_abEnableIgnoreUp[i][j] = abTempEnableIgnoreUp[i][j]

            if m_abPushDownKey[i][j]:
                rtScreen = m_pThis.GetScreenRect()

                m_asurIcon[i][j].SetRect( rtScreen.left + m_artQuickSlot[i][j].left + ICONPUSH_SIZEDIFF, rtScreen.top + m_artQuickSlot[i][j].top + ICONPUSH_SIZEDIFF, rtScreen.left + m_artQuickSlot[i][j].right - ICONPUSH_SIZEDIFF, rtScreen.top + m_artQuickSlot[i][j].bottom - ICONPUSH_SIZEDIFF )

#//////////////////////////////////////////////////////////////////////////////
# ! CallBack

def OnClickedUpRow(self, pComponent) -> "VOID":
    if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_QUICK_SLOT_CHANGE ):
        return

    if m_nCurrentRow -= 1 < 0:
        m_nCurrentRow = QUICKSLOT_MAXROW - 1

    m_pRowNum.SetText( m_nCurrentRow + 1 )
    UpdateAllSlot( CHECK_FLAG_ALL )

def OnClickedDownRow(self, pComponent) -> "VOID":
    if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_QUICK_SLOT_CHANGE ):
        return

    if m_nCurrentRow += 1 >= QUICKSLOT_MAXROW:
        m_nCurrentRow = 0

    m_pRowNum.SetText( m_nCurrentRow + 1 )
    UpdateAllSlot( CHECK_FLAG_ALL )

def OnMouseDown(self, key) -> "VOID":
    # When OnMouseDown is called, take the index of the quick slot with the current mouse position
    # If the mouse is included in each index of the quick slot, it gives the pressed effect on the index.

    nClickIdx = GetQuickSlotIdx( key.m_fX, key.m_fY )

    if nClickIdx >= 0 and not GetIconMoveManager().IsActive():
        ClickEffect( True, nClickIdx )

    if key.m_nID == UD_LEFT_BUTTON:
        if GetIconMoveManager().IsActive():
            if IsEnablePutDown(nClickIdx):
                m_nLSelectedSlotIdx = nClickIdx
        else:
            if not CheckIconMoveLock():
                if IsEnableClick( nClickIdx ):
                    m_nLSelectedSlotIdx = nClickIdx
    elif key.m_nID == UD_RIGHT_BUTTON:
        if not GetIconMoveManager().IsActive():
            if IsEnableClick( nClickIdx ):
                m_nRSelectedSlotIdx = nClickIdx
                m_fPushDownMouseElapsed = 0.0
                m_nEnableIgnoreIndex = -1
                m_bIsProcMouseSelected = False

    m_pThis.CaptureMouse()

    if m_nLSelectedSlotIdx >= 0 and m_nRSelectedSlotIdx >= 0:
        m_nLSelectedSlotIdx = -1
        m_nRSelectedSlotIdx = -1
        ClickEffect( False )
        m_pThis.ReleaseMouse()

def OnMouseUp(self, key) -> "VOID":
    # 1. Left button or right button
    # 2. Select Src or Dest.

    nSlotIdx = GetQuickSlotIdx( key.m_fX, key.m_fY )
    bClick = ClickEffect( False )

    m_pThis.ReleaseMouse()

    if nSlotIdx < 0 or not IsShow():
        m_nLSelectedSlotIdx = -1
        m_nRSelectedSlotIdx = -1
        return

    if key.m_nID == UD_LEFT_BUTTON:
        if nSlotIdx == m_nLSelectedSlotIdx:
            if GetIconMoveManager().IsActive():
                bReg: "RwBool" = None
                if m_nLSelectedSlotIdx == ROWCOL_TO_SLOTID( GetVisibleRowIndex( 0 ), 0 ):
                    bReg = Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_QUICK_SLOT_1_REG )
                else:
                    bReg = Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_QUICK_SLOT_2_LAST_REG )

                # 占쏙옙占쏙옙占쏙옙 PutDown
                if bReg:
                    IconPutDownProc( GetIconMoveManager().GetSrcSerial(), GetIconMoveManager().GetSrcPlace(), nSlotIdx )
            else:
                bUnreg = True
                if m_nLSelectedSlotIdx == ROWCOL_TO_SLOTID( GetVisibleRowIndex( 0 ), 0 ):
                    bUnreg = Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_QUICK_SLOT_1_UNREG )
                else:
                    bUnreg = Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_QUICK_SLOT_2_LAST_UNREG )

                if bUnreg:
                    nVisibleRowIndex = SLOTID_TO_ROW( nSlotIdx )
                    nColIndex = SLOTID_TO_COL( nSlotIdx )
                    nDataRowIndex = GetDataRowIndex( nVisibleRowIndex )

                    if nDataRowIndex >= 0:
                        if key.m_dwVKey & UD_MK_CONTROL:
                            if not CheckIconMoveLock():
                                if nVisibleRowIndex < QUICKSLOT_MAX_VISIBLE_ROW and nColIndex < QUICKSLOT_MAXCOL:
                                    m_CoolTimeEffect[nVisibleRowIndex][nColIndex].EndProc()
                                UnsetIconFromQuickSlot( nDataRowIndex, nColIndex )
                                UpdateAllSlot()
                        else:
                            if not CheckIconMoveLock():
                                GetIconMoveManager().IconMovePickUp( m_aQuickSlotItem[nDataRowIndex][nColIndex].GetFirstSerialID(), PLACE_QUICKSLOT, ROWCOL_TO_SLOTID( nVisibleRowIndex, nColIndex ), 0, m_aQuickSlotItem[nDataRowIndex][nColIndex].GetFirstIcon().GetImage() )
        elif m_nLSelectedSlotIdx == -1:
            nVisiblwRow = SLOTID_TO_ROW(nSlotIdx)
            nDataRow = GetDataRowIndex(nVisiblwRow)
            nCol = SLOTID_TO_COL(nSlotIdx)

            if not IsValidRowIndex(nDataRow):
                return

            if m_aQuickSlotItem[nDataRow][nCol].GetFirstSerialID() == GetIconMoveManager().GetSrcSerial():  # if we move same icon over same icon..
                GetIconMoveManager().IconMoveEnd()
                return

        m_nLSelectedSlotIdx = -1
    elif key.m_nID == UD_RIGHT_BUTTON:
        if nSlotIdx == m_nRSelectedSlotIdx:
            m_bIsProcMouseSelected = False

            if bClick:
                # ���� �ε����� �����ϱ�� �� �ε����� �ƴ϶�� ����
                if m_nEnableIgnoreIndex != nSlotIdx:
                    bExcute = False

                    if m_nRSelectedSlotIdx == ROWCOL_TO_SLOTID( 0, 0 ):
                        if Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_QUICK_SLOT_1_EXCUTE ):
                            bExcute = True
                    else:
                        if Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_QUICK_SLOT_2_LAST_EXCUTE ):
                            bExcute = True

                    if bExcute:
                        IconUseProc( nSlotIdx )

        m_nRSelectedSlotIdx = -1

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    bFlag = False

    for j in range(0, m_nVisibleRowCount):
        for i in range(0, QUICKSLOT_MAXCOL):
            if m_artQuickSlot[j][i].PtInRect( nX, nY ):
                bFlag = True
                m_anFocusEffect[j][i] = m_anFocusEffect[j][i] | SLOT_FOCUS
                nCurrentMouseIndex = ROWCOL_TO_SLOTID( j, i )

                if m_nMouseOnIndex != nCurrentMouseIndex:
                    nDataRowIndex = GetDataRowIndex( j )

                    if nDataRowIndex >= 0:
                        pQuickSlotItem = &m_aQuickSlotItem[nDataRowIndex][i]
                        if pQuickSlotItem.IsValid():
                            rtScreen = m_pThis.GetScreenRect()
                            m_nMouseOnIndex = nCurrentMouseIndex
                            GetInfoWndManager().ShowInfoWindow( True, GetInfoWndType( pQuickSlotItem.GetSLClassID() ), m_artQuickSlot[j][i].left + rtScreen.left, m_artQuickSlot[j][i].top + rtScreen.top, pQuickSlotItem.GetFirstIcon().GetSobObj(), DIALOG_QUICKSLOT )


                            #//////////////////////////////////////////////////////////////////////////
                            #// Range Skill Effect
                            #CNtlSobSkillAttr* pSkillAttr = reinterpret_cast<CNtlSobSkillAttr*>(pQuickSlotItem->GetFirstIcon()->GetSobObj()->GetSobAttr());
                            #sSKILL_TBLDAT *pSkillTblData = pSkillAttr->GetSkillTbl();

                            #CNtlSobAvatar* pAvatar = GetNtlSLGlobal()->GetSobAvatar();

                            #if (pSkillTblData->byApply_Range == DBO_SKILL_APPLY_RANGE_CIRCLE)
                            #{
                            #	std::string strEffectName;
                            #	RwV3d vPos = ZeroAxis;
                            #	CNtlSob* pSobTarget = pAvatar;

                            #	if (Logic_IsSkillSystemEffectCode(pSkillTblData->tblidx, SKILL_ACTIVE_TYPE_DH) ||
                            #		Logic_IsSkillSystemEffectCode(pSkillTblData->tblidx, SKILL_ACTIVE_TYPE_HOT))
                            #	{
                            #		strEffectName = "GME_HEAL_RANGE";
                            #	}
                            #	else
                            #	{
                            #		strEffectName = "GME_ENABLE_SPAWN_DECAL";
                            #	}

                            #	if (pSkillTblData->byAppoint_Target == DBO_SKILL_APPOINT_TARGET_TARGET)
                            #	{
                            #		pSobTarget = GetNtlSobManager()->GetSobObject(pAvatar->GetTargetID());
                            #	}

                            #	if (pSobTarget)
                            #	{
                            #		pEffectRange = pSobTarget->GetSobProxy()->CreatePLEffect(strEffectName.c_str(), &pSobTarget->GetPosition());
                            #		pEffectRange->SetScale((float)pSkillTblData->byApply_Area_Size_1);

                            #		CNtlInstanceEffect *pPLEffect = reinterpret_cast<CNtlInstanceEffect*>(pEffectRange);
                            #		DBO_WARNING_MESSAGE("NO AUTO DELETE: " << pPLEffect->IsVisible());
                            #	}
                            #}
                        else:
                            bFlag = False
                    else:
                        bFlag = False

                    if nCurrentMouseIndex == m_nPushDownIndex:
                        ClickEffect( True, nCurrentMouseIndex )
                    elif m_nPushDownIndex >= 0:
                        ClickEffect( False, m_nPushDownIndex )
            else:
                m_anFocusEffect[j][i] = m_anFocusEffect[j][i] & ~SLOT_FOCUS

    if not bFlag and m_nMouseOnIndex != -1:
        GetInfoWndManager().ShowInfoWindow( False )
        if m_nPushDownIndex >= 0:
            ClickEffect( False, m_nPushDownIndex )
        m_nMouseOnIndex = -1
        m_nRSelectedSlotIdx = -1

def OnMouseLeave(self, pComponent) -> "VOID":
    for j in range(0, QUICKSLOT_MAX_VISIBLE_ROW):
        for i in range(0, QUICKSLOT_MAXCOL):
            m_anFocusEffect[j][i] = m_anFocusEffect[j][i] & ~SLOT_FOCUS

        if m_nMouseOnIndex != -1:
            GetInfoWndManager().ShowInfoWindow( False )
            if m_nPushDownIndex >= 0:
                ClickEffect( False, m_nPushDownIndex )
            m_nMouseOnIndex= -1
            m_nRSelectedSlotIdx = -1

def OnPaint(self, arg1) -> "VOID":
    for j in range(0, m_nVisibleRowCount):
        for i in range(0, QUICKSLOT_MAXCOL):
            m_asurSlot[j][i].Render()

            if m_asurIcon[j][i].GetTexture():
                m_asurIcon[j][i].Render()

            m_asurRPType[j][i].Render()

            if m_anFocusEffect[j][i]:
                m_asurFocusSlot[j][i].Render()

            m_CoolTimeEffect[j][i].Render()

            m_asurDisableSkill[j][i].Render()
            m_asurDisableSlot[j][i].Render()
            # m_asurKeyImage[j][i].Render();

def OnMove(self, nX, nY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    for j in range(0, QUICKSLOT_MAX_VISIBLE_ROW):
        for i in range(0, QUICKSLOT_MAXCOL):
            m_asurSlot[j][i].SetPosition( rtScreen.left + m_artQuickSlot[j][i].left, rtScreen.top + m_artQuickSlot[j][i].top )

            if m_nPushDownIndex == ROWCOL_TO_SLOTID( j, i ) or m_abPushDownKey[j][i]:
                m_asurIcon[j][i].SetPosition( rtScreen.left + m_artQuickSlot[j][i].left + ICONPUSH_SIZEDIFF, rtScreen.top + m_artQuickSlot[j][i].top + ICONPUSH_SIZEDIFF )
            else:
                m_asurIcon[j][i].SetPosition( rtScreen.left + m_artQuickSlot[j][i].left, rtScreen.top + m_artQuickSlot[j][i].top )

            m_asurFocusSlot[j][i].SetPosition( rtScreen.left + m_artQuickSlot[j][i].left, rtScreen.top + m_artQuickSlot[j][i].top )
            # m_asurKeyImage[j][i].SetPosition( rtScreen.left + m_artQuickSlot[j][i].left, rtScreen.top + m_artQuickSlot[j][i].top );
            m_CoolTimeEffect[j][i].SetPosition( rtScreen.left + m_artQuickSlot[j][i].left, rtScreen.top + m_artQuickSlot[j][i].top )
            m_asurDisableSlot[j][i].SetPosition( rtScreen.left + m_artQuickSlot[j][i].left, rtScreen.top + m_artQuickSlot[j][i].top )
            m_asurDisableSkill[j][i].SetPosition( rtScreen.left + m_artQuickSlot[j][i].left, rtScreen.top + m_artQuickSlot[j][i].top )
            m_asurRPType[j][i].SetPositionbyParent( rtScreen.left, rtScreen.top )
