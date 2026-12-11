# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/BuffDispObject.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/BuffDispObject.cpp` (941 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from BuffDispObject import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from NtlObject import *  # noqa: F403 (it is fine)
from SystemEffectTable import *  # noqa: F403 (it is fine)
from SkillTable import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)
from UseItemTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# gui
from gui_renderer import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobBuff import *  # noqa: F403 (it is fine)
from NtlSobBuffAttr import *  # noqa: F403 (it is fine)
from NtlBuffContainer import *  # noqa: F403 (it is fine)
from NtlSobIcon import *  # noqa: F403 (it is fine)
from NtlSobFeelingActor import *  # noqa: F403 (it is fine)

# dbo
from DboGlobal import *  # noqa: F403 (it is fine)
from DboPacketGenerator import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)




BUFF_ROW_MARGIN = 3 // Distance between buffs
BUFF_COL_MARGIN = 1
BUFF_MAX_DISP_COUNT = 16
BUFF_UPDATE_TIME = 1.0

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# ! CBuff
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def SetMove(self, nScreenX, nScreenY) -> "VOID":
    m_Surface.SetPosition( nScreenX + m_Rect.left, nScreenY + m_Rect.top )
    m_KeepTimeEffect.SetPosition( nScreenX + m_Rect.left, nScreenY + m_Rect.top )
    m_surDisableSlot.SetPosition(nScreenX + m_Rect.left, nScreenY + m_Rect.top)

def SetRect(self, nX, nY, nSize, KeepTimeSurface, DisableSurface) -> "VOID":
    m_Rect.left = nX
    m_Rect.top = nY
    m_Rect.right = nX + nSize
    m_Rect.bottom = nY + nSize

    m_Surface.SetRect( m_Rect )

    m_KeepTimeEffect.SetSurface(KeepTimeSurface)

    m_surDisableSlot.SetSurface(DisableSurface)
    m_surDisableSlot.SetWidth(nSize)
    m_surDisableSlot.SetHeight(nSize)

def Render(self, arg1) -> "VOID":
    if m_eType != TYPE_NONE:
        m_Surface.Render()
        m_KeepTimeEffect.Render()
        m_surDisableSlot.Render()

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# ! CSobBuff
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def SetBuff(self, pBuff, eType) -> "VOID":
    pSobBuff = CNtlSobBuff( pBuff )

    if pSobBuff:
        m_pBuff = pSobBuff
        m_eType = eType
        m_Surface.SetTexture( gui.CTexture( pSobBuff.GetIcon().GetImage() ) )
        m_KeepTimeEffect.StartProc( m_pBuff.GetIcon().GetMaxCoolingTime(), True, True )
    else:
        m_pBuff = None
        m_eType = TYPE_NONE
        m_KeepTimeEffect.EndProc()

def DropBuff(self, arg1) -> "VOID":
    if m_eType != TYPE_NONE:
        pBuffAttr = CNtlSobBuffAttr( m_pBuff.GetSobAttr() )

        if pBuffAttr.CanDrop() == False:
            GetAlarmManager().AlarmMessage(WCHAR(GetDisplayStringManager().GetString("DST_BUFF_CAN_NOT_DELETE_SUB_BUFF_MSG")), CAlarmManager.ALARM_ACTION_NOTIFY | CAlarmManager.ALARM_TYPE_CHAT_WARN)
            return

        if pBuffAttr.GetBuffType() == DBO_OBJECT_SOURCE_ITEM:
            pBuffParam = pBuffAttr.GetBuffParameter(0)

            if pBuffParam.byBuffParameterType == DBO_BUFF_PARAMETER_TYPE_ACTIVE_LP_EP_AUTO_RECOVER and m_KeepTimeEffect.GetUpdateElapsedTime() > 0.0:  # check if auto-pot and dont allow to drop while in cooldown
                return

            # sub buff items (auto pots): confirm first, the server then switches an auto pot on/off
            if pBuffAttr.NeedDropConfirm():
                sData: "sMsgBoxData" = None
                sData.sBuffInfo.byBuffIndex = pBuffAttr.GetBuffIndex()
                sData.sBuffInfo.byBuffSourceType = pBuffAttr.GetBuffType()
                sData.sBuffInfo.buffSourceTblidx = pBuffAttr.GetTblIdx()

                GetAlarmManager().FormattedAlarmMessage("DST_BUFF_MB_DELETE_SUB_BUFF_MSG", False, sData, Logic_GetItemName(pBuffAttr.GetTblIdx()))
                return

        if pBuffAttr.IsBlessType():
            GetDboGlobal().GetGamePacketGenerator().SendBuffDropReq(pBuffAttr.GetBuffIndex(), pBuffAttr.GetBuffType(), pBuffAttr.GetTblIdx())

def ShowInfoWnd(self, nParentX, nParentY, nDlgType) -> "VOID":
    GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_BUFF, m_Rect.left + nParentX, m_Rect.top + nParentY, m_pBuff, nDlgType )

def Update(self, fElapsedTime) -> "VOID":
    if m_eType != TYPE_NONE:
        pBuffAttr = CNtlSobBuffAttr(m_pBuff.GetSobAttr())
        if pBuffAttr == None:
            DBO_WARNING_MESSAGE("pBuffAttr IS NULL")
            return

        if pBuffAttr.GetBuffActive():  # check if buff is active
            if m_surDisableSlot.IsShow():
                m_surDisableSlot.Show(False)

            m_KeepTimeEffect.Update(m_pBuff.GetIcon().GetCoolingTime())

            if m_KeepTimeEffect.GetUpdateElapsedTime() > 0.0 and m_pBuff.GetIcon().GetCoolingTime() == 0.0:
                m_KeepTimeEffect.StartProc(m_pBuff.GetIcon().GetMaxCoolingTime(), True, True)
        else:
            if m_surDisableSlot.IsShow() == False:
                m_surDisableSlot.Show(True)

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# ! CFakeBuff
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def SetBuff(self, pBuff, eType) -> "VOID":
    pFakeBuff = sNtlFakeBuff( pBuff )

    if pFakeBuff:
        m_pBuff = pFakeBuff
        m_eType = eType
        m_Surface.SetTexture( gui.CTexture( pFakeBuff.pImage ) )
        m_KeepTimeEffect.StartProc( pFakeBuff.fMaxTime, True, True )
    else:
        m_pBuff = None
        m_eType = TYPE_NONE
        m_KeepTimeEffect.EndProc()

def ShowInfoWnd(self, nParentX, nParentY, nDlgType) -> "VOID":
    GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_FAKEBUFF, m_Rect.left + nParentX, m_Rect.top + nParentY, m_pBuff, nDlgType )

def Update(self, fElapsedTime) -> "VOID":
    if m_eType != TYPE_NONE:
        if m_pBuff.bActive:  # check if buff is active
            if m_surDisableSlot.IsShow():
                m_surDisableSlot.Show(False)

            m_KeepTimeEffect.Update(m_pBuff.fTime)

            if m_KeepTimeEffect.GetUpdateElapsedTime() > 0.0 and m_pBuff.fTime == 0.0:
                m_KeepTimeEffect.StartProc(m_pBuff.fMaxTime, True, True)
        else:
            if m_surDisableSlot.IsShow() == False:
                m_surDisableSlot.Show(True)

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# ! CBuffDispBar
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self, eBuffType):
    super().__init__()  # was a C++ initializer list: m_pDialog( NULL ), m_ppArrBuff( NULL ), m_nBuffCnt( 0 ), m_nMouseOnIndex( -1 )

    m_nBuffPerRowCnt = 0
    m_eBuffType = eBuffType

def __del__(self, arg1):
    Destroy()

def Create(self, nBuffCount, eDlgType, nIconSize, eBuffOrigin) -> "VOID":
    NTL_FUNCTION( "CBuffDispBar:Create" )

    m_nBuffCnt = nBuffCount

    m_ppArrBuff = NTL_NEW CBuff*[nBuffCount]

    if eBuffOrigin == CBuffDispGui.SOBBUFF:
        for i in range(0, nBuffCount):
            m_ppArrBuff[i] = NTL_NEW CSobBuff
    elif eBuffOrigin == CBuffDispGui.FAKEBUFF:
        for i in range(0, nBuffCount):
            m_ppArrBuff[i] = NTL_NEW CFakeBuff
    else:
        NTL_ASSERTFAIL("The buffer origin is invalid.")

    m_eDlgType = eDlgType

    m_pDialog = NTL_NEW gui.CDialog( CRectangle( 0, 0, 0, 0 ), GetNtlGuiManager().GetGuiManager(), GetNtlGuiManager().GetSurfaceManager() )
    NTL_ASSERT( m_pDialog, "CBuffDispBar::Create : m_pDialog is not allocated, Not enough Memory!" )

    if m_eDlgType == DIALOG_HP:
        m_slotMouseDown = m_pDialog.SigMouseDown().Connect( self, CBuffDispBar.OnMouseDown )
    m_slotMouseMove = m_pDialog.SigMouseMove().Connect( self, CBuffDispBar.OnMouseMove )
    m_slotMouseLeave = m_pDialog.SigMouseLeave().Connect( self, CBuffDispBar.OnMouseLeave )
    m_slotMove = m_pDialog.SigMove().Connect( self, CBuffDispBar.OnMove )
    m_slotPaint = m_pDialog.SigPaint().Connect( self, CBuffDispBar.OnPaint )

    SetBuffRect( nIconSize, 0 )

    NTL_RETURNVOID()

def Destroy(self, arg1) -> "VOID":
    if m_ppArrBuff:
        for i in range(0, m_nBuffCnt):
            NTL_DELETE( m_ppArrBuff[i] )

        NTL_ARRAY_DELETE( m_ppArrBuff )

    if m_pDialog:
        NTL_DELETE( m_pDialog )

def Update(self, fElapsedTime) -> "VOID":
    for i in range(0, m_nBuffCnt):
        m_ppArrBuff[i].Update( fElapsedTime )

def SetBuff(self, pSobBuff, eType, nSlot) -> "VOID":
    if nSlot >= m_nBuffCnt:
        DBO_WARNING_MESSAGE("Invalid buff index, max count : " << m_nBuffCnt << ", current index : " << nSlot)
        return

    m_ppArrBuff[nSlot].SetBuff( pSobBuff, eType )

def SetMove(self, nScreenX, nScreenY) -> "VOID":
    m_pDialog.SetPosition( nScreenX, nScreenY )

def SetSize(self, nWidth, nHeight) -> "VOID":
    m_pDialog.SetSize( nWidth, nHeight )

def Show(self, bShow) -> "VOID":
    m_pDialog.Show( bShow )

    if not bShow:
        OnMouseLeave( None )

def RefreshInfoWnd(self, arg1) -> "VOID":
    if m_nMouseOnIndex < 0:
        return

    if m_ppArrBuff[m_nMouseOnIndex].m_eType != CBuff.TYPE_NONE:
        rtScreen = m_pDialog.GetScreenRect()
        m_ppArrBuff[m_nMouseOnIndex].ShowInfoWnd( rtScreen.left, rtScreen.top, m_eDlgType )
    else:
        if GetInfoWndManager().GetRequestGui() == m_eDlgType:
            GetInfoWndManager().ShowInfoWindow( False )


def SetBuffRect(self, nIconSize, nBuffPerRowCnt) -> "VOID":
    nCount = nBuffPerRowCnt
    if nCount >= m_nBuffCnt:
        nCount = m_nBuffCnt

    m_nBuffPerRowCnt = nCount

    if m_nBuffCnt < 0 or m_nBuffCnt == 0:
        return

    KeepTimeSurface = GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotGrayedEffect")
    KeepTimeSurface.m_Original.rtRect.right = KeepTimeSurface.m_Original.rtRect.left + nIconSize
    KeepTimeSurface.m_Original.rtRect.bottom = KeepTimeSurface.m_Original.rtRect.top + nIconSize

    DisableSurface = GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotDisableEffect")
    DisableSurface.m_Original.rtRect.right = DisableSurface.m_Original.rtRect.left + nIconSize
    DisableSurface.m_Original.rtRect.bottom = DisableSurface.m_Original.rtRect.top + nIconSize

    int nRow, nCol

    for i in range(0, m_nBuffCnt):
        if nCount:
            nCol = i / nCount
            nRow = i % nCount
        else:
            nCol = 0
            nRow = i

        m_ppArrBuff[i].SetRect(nRow * (nIconSize + BUFF_ROW_MARGIN), nCol * (nIconSize + BUFF_COL_MARGIN), nIconSize, KeepTimeSurface, DisableSurface)

def GetColumn(self) -> "int":
    if m_nBuffPerRowCnt == 0:
        return 0

    nColCnt = m_nBuffCnt / m_nBuffPerRowCnt

    if nColCnt == 0:
        return 0

    nIndex = nColCnt * m_nBuffPerRowCnt

    while nColCnt != 0:
        if nIndex < m_nBuffCnt:
            pBuff = m_ppArrBuff[nIndex]
            if pBuff:
                if pBuff.m_eType:  # not sure
                    break

        nColCnt -= 1

        nIndex += -m_nBuffPerRowCnt

        if nColCnt == 0:
            return 0

    return nColCnt

def OnMouseDown(self, key) -> "VOID":
    for i in range(0, m_nBuffCnt):
        if m_ppArrBuff[i].m_Rect.PtInRect( key.m_fX, key.m_fY ):
            m_ppArrBuff[i].DropBuff()

def OnMouseMove(self, nKey, nXPos, nYPos) -> "VOID":
    for i in range(0, m_nBuffCnt):
        if m_ppArrBuff[i].m_Rect.PtInRect( nXPos, nYPos ):
            if m_nMouseOnIndex == i:
                return

            if m_ppArrBuff[i].m_eType != CBuff.TYPE_NONE:
                rtScreen = m_pDialog.GetScreenRect()
                m_nMouseOnIndex = i
                m_ppArrBuff[m_nMouseOnIndex].ShowInfoWnd( rtScreen.left, rtScreen.top, m_eDlgType )
            return

    if m_nMouseOnIndex != -1:
        if GetInfoWndManager().GetRequestGui() == m_eDlgType:
            GetInfoWndManager().ShowInfoWindow( False )

        m_nMouseOnIndex = -1

def OnMouseLeave(self, pComponent) -> "VOID":
    if m_nMouseOnIndex != -1:
        if GetInfoWndManager().GetRequestGui() == m_eDlgType:
            GetInfoWndManager().ShowInfoWindow( False )

        m_nMouseOnIndex = -1

def OnMove(self, nX, nY) -> "VOID":
    rtScreen = m_pDialog.GetScreenRect()

    for i in range(0, m_nBuffCnt):
        m_ppArrBuff[i].SetMove( rtScreen.left, rtScreen.top )

def OnPaint(self, arg1) -> "VOID":
    for i in range(0, m_nBuffCnt):
        m_ppArrBuff[i].Render()


#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# ! CBuffDispGui
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self, arg1):
    super().__init__()  # was a C++ initializer list: m_byShowBuffFlag(0), m_eIconSize( NORMAL_ICONSIZE ),
    m_nOffsetX( 0 ), m_nOffsetY( 0 ), m_fUpdateInfoTime( 0.0 ),
m_bEnable( False ), m_bShow(False)
    m_pBuffDisplayBless = None
    m_pBuffDisplayCurse = None
    m_pBuffDisplaySub = None
    m_hOwnerSerial = INVALID_SERIAL_ID
    m_pBuffContainer = None

def __del__(self, arg1):
    Destroy()

def Create(self, byShowBuffFlag, eIconSize, nOffsetX, nOffsetY, eDlgType, eOrigin) -> "VOID":
    NTL_FUNCTION( "CBuffDispGui::Create" )

    m_byShowBuffFlag = byShowBuffFlag
    m_eIconSize = eIconSize

    m_nOffsetX = nOffsetX
    m_nOffsetY = nOffsetY
    m_eDlgType = eDlgType
    m_eOrigin = eOrigin

    if BIT_FLAG_TEST(byShowBuffFlag, MAKE_BIT_FLAG(BUFF_TYPE_BLESS)):
        m_pBuffDisplayBless = CBuffDispBar(BUFF_TYPE_BLESS)
        NTL_ASSERT(m_pBuffDisplayBless, "CBuffDispGui::Create : BuffBar Alloc Fail, Not Enougn Memory")
        m_pBuffDisplayBless.Create(NTL_MAX_BLESS_BUFF_CHARACTER_HAS, eDlgType, eIconSize, eOrigin)

    if BIT_FLAG_TEST(byShowBuffFlag, MAKE_BIT_FLAG(BUFF_TYPE_CURSE)):
        m_pBuffDisplayCurse = CBuffDispBar(BUFF_TYPE_CURSE)
        NTL_ASSERT(m_pBuffDisplayCurse, "CBuffDispGui::Create : BuffBar Alloc Fail, Not Enougn Memory")
        m_pBuffDisplayCurse.Create(NTL_MAX_CURSE_BUFF_CHARACTER_HAS, eDlgType, eIconSize, eOrigin)

    if BIT_FLAG_TEST(byShowBuffFlag, MAKE_BIT_FLAG(BUFF_TYPE_SUB)):
        m_pBuffDisplaySub = CBuffDispBar(BUFF_TYPE_SUB)
        NTL_ASSERT(m_pBuffDisplaySub, "CBuffDispGui::Create : BuffBar Alloc Fail, Not Enougn Memory")
        m_pBuffDisplaySub.Create(NTL_MAX_SUB_BUFF_CHARACTER_HAS, eDlgType, eIconSize, eOrigin)

    NTL_RETURNVOID()

def Destroy(self, arg1) -> "VOID":
    if m_pBuffDisplayBless:
        m_pBuffDisplayBless.Destroy()
        NTL_DELETE(m_pBuffDisplayBless)

    if m_pBuffDisplayCurse:
        m_pBuffDisplayCurse.Destroy()
        NTL_DELETE(m_pBuffDisplayCurse)

    if m_pBuffDisplaySub:
        m_pBuffDisplaySub.Destroy()
        NTL_DELETE(m_pBuffDisplaySub)

def Update(self, fElapsedTime) -> "VOID":
    if not m_bEnable or not m_bShow:
        return

    if m_pBuffDisplayBless:
        m_pBuffDisplayBless.Update(fElapsedTime)

    if m_pBuffDisplayCurse:
        m_pBuffDisplayCurse.Update(fElapsedTime)

    if m_pBuffDisplaySub:
        m_pBuffDisplaySub.Update(fElapsedTime)

    m_fUpdateInfoTime += fElapsedTime

    if m_fUpdateInfoTime > BUFF_UPDATE_TIME:
        if m_pBuffDisplayBless:
            m_pBuffDisplayBless.RefreshInfoWnd()

        if m_pBuffDisplayCurse:
            m_pBuffDisplayCurse.RefreshInfoWnd()

        if m_pBuffDisplaySub:
            m_pBuffDisplaySub.RefreshInfoWnd()

def SetBuffAll(self, hSerial) -> "VOID":
    pSobObj = GetNtlSobManager().GetSobObject( hSerial )
    if pSobObj:
        eClassID = pSobObj.GetClassID()

        if eClassID == SLCLASS_AVATAR or eClassID == SLCLASS_PLAYER or eClassID == SLCLASS_MONSTER or eClassID == SLCLASS_PET:
            pFeeling = CNtlSobFeelingActor(pSobObj)
            NTL_ASSERT(pFeeling, "Can not convert the feel actor")

            BuffRegisterProc(pFeeling.GetBuffContainer())
            m_hOwnerSerial = hSerial
            m_bEnable = True

            UpdateBarLocation()
        else:
            ClearBuff()

def SetBuffAll(self, pFakeBuffContainer) -> "VOID":
    BuffRegisterProc( pFakeBuffContainer )
    m_bEnable = True

def ClearBuff(self, arg1) -> "VOID":
    BuffUnregisterProc()
    m_bEnable = False

def SetMove(self, rtScreen) -> "VOID":
    nBuffPerRowCnt = 0

    if m_eDlgType == DIALOG_HP or m_eDlgType == DIALOG_TARGER_UI:
        bIsHpDialog = (m_eDlgType == DIALOG_HP) ? True : False

        pCurGui = GetDialogManager().GetDialog(m_eDlgType)
        pDestGui = GetDialogManager().GetDialog(bIsHpDialog == True ? DIALOG_TARGER_UI : DIALOG_MINIMAP)  # if this is HP gui, we get target gui, otherwise, if its target gui, we get minimap gui

        if pCurGui and pDestGui:
            nTemp = pDestGui.GetPosition().left - ((bIsHpDialog == True) ? 18 : 0) - m_nOffsetX
            nBuffPerRowCnt = (nTemp - pCurGui.GetPosition().right) / (m_eIconSize + BUFF_ROW_MARGIN)

    nOffsetBonus = 0

    if m_pBuffDisplayBless:
        m_pBuffDisplayBless.SetBuffRect(m_eIconSize, nBuffPerRowCnt)
        m_pBuffDisplayBless.SetMove(rtScreen.right + m_nOffsetX, rtScreen.top + m_nOffsetY)

        nOffsetBonus = (m_pBuffDisplayBless.GetColumn() + 1) * (m_eIconSize + BUFF_COL_MARGIN)

    if m_pBuffDisplayCurse:
        m_pBuffDisplayCurse.SetBuffRect(m_eIconSize, nBuffPerRowCnt)
        m_pBuffDisplayCurse.SetMove(rtScreen.right + m_nOffsetX, nOffsetBonus + rtScreen.top + m_nOffsetY)

        nOffsetBonus += (m_pBuffDisplayCurse.GetColumn() + 1) * (m_eIconSize + BUFF_COL_MARGIN)

    if m_pBuffDisplaySub:
        m_pBuffDisplaySub.SetBuffRect(m_eIconSize, nBuffPerRowCnt)
        m_pBuffDisplaySub.SetMove(rtScreen.right + m_nOffsetX, nOffsetBonus + rtScreen.top + m_nOffsetY)

    SetBuffAll(m_hOwnerSerial)

    if m_pBuffContainer:
        BuffRegisterProc(m_pBuffContainer)

def Show(self, bShow) -> "VOID":
    if m_pBuffDisplayBless:
        m_pBuffDisplayBless.Show( bShow )

    if m_pBuffDisplayCurse:
        m_pBuffDisplayCurse.Show(bShow)

    if m_pBuffDisplaySub:
        m_pBuffDisplaySub.Show(bShow)

    m_bShow = bShow

def UpdateBarLocation(self) -> None:
    if m_pBuffDisplayCurse:
        rect = m_pBuffDisplayBless.GetDialog().GetScreenRect()

        m_pBuffDisplayCurse.SetMove(rect.left, rect.bottom + BUFF_COL_MARGIN)
    if m_pBuffDisplaySub:
        rect = m_pBuffDisplayCurse.GetDialog().GetScreenRect()

        m_pBuffDisplaySub.SetMove(rect.left, rect.bottom + BUFF_COL_MARGIN)

def BuffRegisterProc(self, pBuffContainer) -> "VOID":
    it: "CNtlBuffContainer.ListBuff.iterator" = None
    nBuffIdx = 0, nDeBuffIdx = 0, nSubBuffIdx = 0, i

    for it in range(pBuffContainer.GetBeginBuff(), pBuffContainer.GetEndBuff()):
        pBuff = (*it)
        pBuffAttr = CNtlSobBuffAttr( pBuff.GetSobAttr() )
        eBuffAttrType = BUFF_TYPE_CURSE
        eBuffType = CBuff.TYPE_NONE

        if pBuffAttr.GetBuffType() == DBO_OBJECT_SOURCE_SKILL:
            eBuffType = CBuff.TYPE_SKILL

            if pBuffAttr.IsBlessType():
                eBuffAttrType = BUFF_TYPE_BLESS
        elif pBuffAttr.GetBuffType() == DBO_OBJECT_SOURCE_ITEM:
            eBuffType = CBuff.TYPE_ITEM

            eBuffAttrType = BUFF_TYPE_SUB

        if eBuffAttrType == BUFF_TYPE_BLESS:
            RegisterBuffToSlot(pBuff, eBuffAttrType, eBuffType, nBuffIdx )
            nBuffIdx += 1
        elif eBuffAttrType == BUFF_TYPE_CURSE:
            RegisterBuffToSlot(pBuff, eBuffAttrType, eBuffType, nDeBuffIdx )
            nDeBuffIdx += 1
        elif eBuffAttrType == BUFF_TYPE_SUB:
            RegisterBuffToSlot(pBuff, eBuffAttrType, eBuffType, nSubBuffIdx)
            nSubBuffIdx += 1

    for i in range(nBuffIdx, NTL_MAX_BLESS_BUFF_CHARACTER_HAS):
        RegisterBuffToSlot(None, BUFF_TYPE_BLESS, CBuff.TYPE_NONE, i)

    for i in range(nDeBuffIdx, NTL_MAX_CURSE_BUFF_CHARACTER_HAS):
        RegisterBuffToSlot(None, BUFF_TYPE_CURSE, CBuff.TYPE_NONE, i)

    for i in range(nSubBuffIdx, NTL_MAX_SUB_BUFF_CHARACTER_HAS):
        RegisterBuffToSlot(None, BUFF_TYPE_SUB, CBuff.TYPE_NONE, i)


    FitBuffBarRect(nBuffIdx, nDeBuffIdx, nSubBuffIdx)


    if m_pBuffDisplayBless:
        m_pBuffDisplayBless.RefreshInfoWnd()

    if m_pBuffDisplayCurse:
        m_pBuffDisplayCurse.RefreshInfoWnd()

    if m_pBuffDisplaySub:
        m_pBuffDisplaySub.RefreshInfoWnd()

def BuffRegisterProc(self, pFakeBuffContainer) -> "VOID":
    it: "LIST_FAKE_BUFF_ITER" = None
    nBuffIdx = 0, nDeBuffIdx = 0, nSubBuffIdx = 0, i

    for it in range(pFakeBuffContainer.GetBeginBuff(), pFakeBuffContainer.GetEndBuff()):
        pFakeBuff = (*it)
        eBuffAttrType = BUFF_TYPE_CURSE
        eBuffType = CBuff.TYPE_NONE

        if pFakeBuff.eType == DBO_OBJECT_SOURCE_SKILL:
            eBuffType = CBuff.TYPE_SKILL

            if pFakeBuff.bBlessType:
                eBuffAttrType = BUFF_TYPE_BLESS
        elif pFakeBuff.eType == DBO_OBJECT_SOURCE_ITEM:
            eBuffType = CBuff.TYPE_ITEM
            eBuffAttrType = BUFF_TYPE_SUB

        if eBuffAttrType == BUFF_TYPE_BLESS:
            RegisterBuffToSlot(pFakeBuff, eBuffAttrType, eBuffType, nBuffIdx)
            nBuffIdx += 1
        elif eBuffAttrType == BUFF_TYPE_CURSE:
            RegisterBuffToSlot(pFakeBuff, eBuffAttrType, eBuffType, nDeBuffIdx)
            nDeBuffIdx += 1
        elif eBuffAttrType == BUFF_TYPE_SUB:
            RegisterBuffToSlot(pFakeBuff, eBuffAttrType, eBuffType, nSubBuffIdx)
            nSubBuffIdx += 1

    for i in range(nBuffIdx, NTL_MAX_BLESS_BUFF_CHARACTER_HAS):
        RegisterBuffToSlot(None, BUFF_TYPE_BLESS, CBuff.TYPE_NONE, i)

    for i in range(nDeBuffIdx, NTL_MAX_CURSE_BUFF_CHARACTER_HAS):
        RegisterBuffToSlot(None, BUFF_TYPE_CURSE, CBuff.TYPE_NONE, i)

    for i in range(nSubBuffIdx, NTL_MAX_SUB_BUFF_CHARACTER_HAS):
        RegisterBuffToSlot(None, BUFF_TYPE_SUB, CBuff.TYPE_NONE, i)

    FitBuffBarRect(nBuffIdx, nDeBuffIdx, nSubBuffIdx)

    if m_pBuffDisplayBless:
        m_pBuffDisplayBless.RefreshInfoWnd()

    if m_pBuffDisplayCurse:
        m_pBuffDisplayCurse.RefreshInfoWnd()

    if m_pBuffDisplaySub:
        m_pBuffDisplaySub.RefreshInfoWnd()

def BuffUnregisterProc(self, arg1) -> "VOID":
    i = 0

    for i in range(0, NTL_MAX_BLESS_BUFF_CHARACTER_HAS):
        RegisterBuffToSlot(None, BUFF_TYPE_BLESS, CBuff.TYPE_NONE, i)

    for i in range(0, NTL_MAX_CURSE_BUFF_CHARACTER_HAS):
        RegisterBuffToSlot(None, BUFF_TYPE_CURSE, CBuff.TYPE_NONE, i)

    for i in range(0, NTL_MAX_SUB_BUFF_CHARACTER_HAS):
        RegisterBuffToSlot(None, BUFF_TYPE_SUB, CBuff.TYPE_NONE, i)

    FitBuffBarRect( 0, 0, 0 )

    if m_pBuffDisplayBless:
        m_pBuffDisplayBless.RefreshInfoWnd()

    if m_pBuffDisplayCurse:
        m_pBuffDisplayCurse.RefreshInfoWnd()

    if m_pBuffDisplaySub:
        m_pBuffDisplaySub.RefreshInfoWnd()

def RegisterBuffToSlot(self, pBuff, eBuffAttrType, eBuffOriginType, nIndex) -> "VOID":
    pDispBar = GetBuffDispBar(eBuffAttrType)
    if pDispBar:
        pDispBar.SetBuff(pBuff, eBuffOriginType, nIndex)

def FitBuffBarRect(self, nBlessBuffCnt, nCurseBuffCnt, nSubBuffCnt) -> "VOID":
    if m_pBuffDisplayBless:
        nHeight = m_pBuffDisplayBless.GetColumn() + 1
        m_pBuffDisplayBless.SetSize(m_pBuffDisplayBless.GetBuffPerRowCnt() * (m_eIconSize + BUFF_ROW_MARGIN), (m_eIconSize + BUFF_COL_MARGIN) * nHeight)

    if m_pBuffDisplayCurse:
        nHeight = m_pBuffDisplayCurse.GetColumn() + 1
        m_pBuffDisplayCurse.SetSize(m_pBuffDisplayCurse.GetBuffPerRowCnt() * (m_eIconSize + BUFF_ROW_MARGIN), (m_eIconSize + BUFF_COL_MARGIN) * nHeight)

    if m_pBuffDisplaySub:
        nHeight = m_pBuffDisplaySub.GetColumn() + 1
        m_pBuffDisplaySub.SetSize(m_pBuffDisplaySub.GetBuffPerRowCnt() * (m_eIconSize + BUFF_ROW_MARGIN), (m_eIconSize + BUFF_COL_MARGIN) * nHeight)

def GetBuffDispBar(self, byBuffBar) -> "CBuffDispBar":
    if byBuffBar == BUFF_TYPE_BLESS:
        return m_pBuffDisplayBless
    elif byBuffBar == BUFF_TYPE_CURSE:
        return m_pBuffDisplayCurse
    elif byBuffBar == BUFF_TYPE_SUB:
        return m_pBuffDisplaySub

    return None
