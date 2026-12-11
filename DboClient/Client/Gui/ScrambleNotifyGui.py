# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ScrambleNotifyGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/ScrambleNotifyGui.cpp` (744 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from ScrambleNotifyGui import *  # noqa: F403 (it is fine)


# shared
from DojoTable import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlDTCinematicManager import *  # noqa: F403 (it is fine)

#client
from DboGlobal import *  # noqa: F403 (it is fine)
from DialogPriority import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from ResultNarrationGui import *  # noqa: F403 (it is fine)


dCINEMATIC_GUI_KEYWARD_NAME = "DojoTeamInfoGui"


dFLASH_SCRAMBLE_TITLE = "Dojo_Scramble_Title.swf"
dFLASH_SCRAMBLE_START = "Dojo_Scramble_Start.swf"
dFLASH_SCRAMBLE_WARNING = "Dojo_Screamble_Warnning.swf"
dFLASH_SCRAMBLE_RESULT = "Dojo_Scramble_Conclusion.swf"
dFLASH_SCRAMBLE_REWARD = "Dojo_Scramble_Result.swf"
dFLASH_SCRAMBLE_REWARD_NPC = "Dojo_Scramble_Result_npc.swf"

dWARNING_REST_TIME = (180.) ///< 경고를 하기 위한 최소 휴지 시간(단위 : 초)
dWARNING_POINT_GAP = (90) ///< 지고 있을 경우 경고를 하기 위한 점수차
dWARNING_BE_STEALED_SEAL_COUNT = (5) ///< 인장을 뺏겼을 경우 경고를 하기 위한 최소 갯수


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    m_tREWARD_WIDGET.pResultNarration = None

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION( "CScrambleNotifyGui::Create" )

    if not CNtlPLGui.Create("", "", "gui\\ScrambleNotify.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority(dDIALOGPRIORITY_NOTIFY)

    # notify
    pFlash_Notify = (gui.CFlash*)GetComponent("flashNotify")
    pFlash_Notify2 = (gui.CFlash*)GetComponent("flashNotify2")

    m_slotMovieEnd_Notify = pFlash_Notify.SigMovieEnd().Connect( self, CScrambleNotifyGui.OnMovieEnd_Notify )

    # StartWidget
    m_tSTART_WIDGET.pParentDialog = (gui.CDialog*)GetComponent("dlgStart")
    m_tSTART_WIDGET.pFlash = (gui.CFlash*)GetComponent("flash")
    m_tSTART_WIDGET.pOffenceGuildName = (gui.CStaticBox*)GetComponent("stbStart_OffenceGuildName")
    m_tSTART_WIDGET.pDefenceGuildName = (gui.CStaticBox*)GetComponent("stbStart_DefenceGuildName")
    m_tSTART_WIDGET.pRuleTitle = (gui.CStaticBox*)GetComponent("stbStart_RuleTitle")
    m_tSTART_WIDGET.pRule = (gui.CHtmlBox*)GetComponent("hbxStart_Rule")

    m_tSTART_WIDGET.pOffenceGuildName.CreateFontStd(DEFAULT_FONT, 110, DEFAULT_FONT_ATTR)
    m_tSTART_WIDGET.pDefenceGuildName.CreateFontStd(DEFAULT_FONT, 110, DEFAULT_FONT_ATTR)
    m_tSTART_WIDGET.pRuleTitle .CreateFontStd(DEFAULT_FONT, 110, DEFAULT_FONT_ATTR)

    m_tSTART_WIDGET.pRule.SetLineSpace(8)

    m_tSTART_WIDGET.slotFSCallback = m_tSTART_WIDGET.pFlash.SigFSCallBack().Connect( self, CScrambleNotifyGui.OnFSCallback_StartWidget )
    m_tSTART_WIDGET.slotMovieEnd = m_tSTART_WIDGET.pFlash.SigMovieEnd().Connect( self, CScrambleNotifyGui.OnMovieEnd_Notify )


    # REWARD_WIDGET
    m_tREWARD_WIDGET.pParentDialog = (gui.CDialog*)GetComponent("dlgReward")
    m_tREWARD_WIDGET.pFlash = (gui.CFlash*)GetComponent("flashReward")
    m_tREWARD_WIDGET.pGuildNameStatic = (gui.CStaticBox*)GetComponent("stbGuildNameStatic")
    m_tREWARD_WIDGET.pDojoNameStatic = (gui.CStaticBox*)GetComponent("stbDojoNameStatic")
    m_tREWARD_WIDGET.pRewardReputationPointStatic= (gui.CStaticBox*)GetComponent("stbRewardReputationStatic")
    m_tREWARD_WIDGET.pRewardItemStatic = (gui.CStaticBox*)GetComponent("stbRewardItemStatic")
    m_tREWARD_WIDGET.pGuildName = (gui.CStaticBox*)GetComponent("stbGuildName")
    m_tREWARD_WIDGET.pDojoName = (gui.CStaticBox*)GetComponent("stbDojoName")
    m_tREWARD_WIDGET.pRewardReputationPoint = (gui.CStaticBox*)GetComponent("stbRewardReputation")
    m_tREWARD_WIDGET.pRewardItem = (gui.CStaticBox*)GetComponent("stbRewardItem")

    m_tREWARD_WIDGET.bShowRewardItem = False

    m_tREWARD_WIDGET.srfRewardItem.Create(m_pThis, DIALOG_SCRAMBLE_NOTIFY, REGULAR_SLOT_ITEM_TABLE, SDS_COUNT)
    m_tREWARD_WIDGET.srfRewardItem.SetPosition_fromParent(495, 389)

    m_tREWARD_WIDGET.pGuildNameStatic .CreateFontStd(DEFAULT_FONT, 110, DEFAULT_FONT_ATTR)
    m_tREWARD_WIDGET.pDojoNameStatic .CreateFontStd(DEFAULT_FONT, 110, DEFAULT_FONT_ATTR)
    m_tREWARD_WIDGET.pRewardReputationPointStatic.CreateFontStd(DEFAULT_FONT, 110, DEFAULT_FONT_ATTR)
    m_tREWARD_WIDGET.pRewardItemStatic .CreateFontStd(DEFAULT_FONT, 110, DEFAULT_FONT_ATTR)
    m_tREWARD_WIDGET.pGuildName .CreateFontStd(DEFAULT_FONT, 110, DEFAULT_FONT_ATTR)
    m_tREWARD_WIDGET.pDojoName .CreateFontStd(DEFAULT_FONT, 110, DEFAULT_FONT_ATTR)
    m_tREWARD_WIDGET.pRewardReputationPoint .CreateFontStd(DEFAULT_FONT, 110, DEFAULT_FONT_ATTR)
    m_tREWARD_WIDGET.pRewardItem .CreateFontStd(DEFAULT_FONT, 110, DEFAULT_FONT_ATTR)

    m_tREWARD_WIDGET.pGuildNameStatic .SetTextColor(RGB(255, 255, 255))
    m_tREWARD_WIDGET.pDojoNameStatic .SetTextColor(RGB(255, 255, 255))
    m_tREWARD_WIDGET.pRewardReputationPointStatic .SetTextColor(RGB(255, 255, 255))
    m_tREWARD_WIDGET.pRewardItemStatic .SetTextColor(RGB(255, 255, 255))

    m_tREWARD_WIDGET.pGuildName .SetTextColor(RGB(255, 252, 0))
    m_tREWARD_WIDGET.pDojoName .SetTextColor(RGB(255, 252, 0))
    m_tREWARD_WIDGET.pRewardReputationPoint .SetTextColor(RGB(255, 252, 0))
    m_tREWARD_WIDGET.pRewardItem .SetTextColor(RGB(255, 252, 0))

    m_tREWARD_WIDGET.slotFSCallback = m_tREWARD_WIDGET.pFlash.SigFSCallBack().Connect( self, CScrambleNotifyGui.OnFSCallback_RewardWidget )
    m_tREWARD_WIDGET.slotMovieEnd = m_tREWARD_WIDGET.pFlash.SigMovieEnd().Connect( self, CScrambleNotifyGui.OnMovieEnd_Reward )


    # default value
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pAvatar:
        pDojo = pAvatar.GetDojo()

        pOFFENCE_SCRAMBLE_TEAM = pDojo.GetTeam(SCRAMBLE_TEAM_OFFENCE)
        if pOFFENCE_SCRAMBLE_TEAM:
            m_tSTART_WIDGET.pOffenceGuildName.SetText(pOFFENCE_SCRAMBLE_TEAM.awcGuildName)

        pDEFENCE_SCRAMBLE_TEAM = pDojo.GetTeam(SCRAMBLE_TEAM_DEFENCE)
        if pDEFENCE_SCRAMBLE_TEAM:
            m_tSTART_WIDGET.pDefenceGuildName.SetText(pDEFENCE_SCRAMBLE_TEAM.awcGuildName)


    m_tSTART_WIDGET.pRuleTitle .SetText( GetDisplayStringManager().GetString("DST_DOJO_SCRAMBLE_RULE_TITLE") )

    pwcRule = GetDisplayStringManager().GetString("DST_DOJO_SCRAMBLE_RULE")
    if pwcRule:
        m_tSTART_WIDGET.pRule.SetHtmlFromMemory(pwcRule, wcslen(pwcRule))

    m_tSTART_WIDGET.pOffenceGuildName .Show(False)
    m_tSTART_WIDGET.pDefenceGuildName .Show(False)
    m_tSTART_WIDGET.pRuleTitle .Show(False)
    m_tSTART_WIDGET.pRule .Show(False)



    m_tREWARD_WIDGET.pGuildNameStatic .SetText(GetDisplayStringManager().GetString("DST_DOJO_INFO_GUILD_NAME"))
    m_tREWARD_WIDGET.pDojoNameStatic .SetText(GetDisplayStringManager().GetString("DST_DOJO_NAME"))
    m_tREWARD_WIDGET.pRewardReputationPointStatic.SetText(GetDisplayStringManager().GetString("DST_DOJO_SCRAMBLE_REWARD_REPUTATION"))
    m_tREWARD_WIDGET.pRewardItemStatic .SetText(GetDisplayStringManager().GetString("DST_DOJO_SCRAMBLE_REWARD_ITEM"))

    m_tREWARD_WIDGET.pGuildNameStatic .Show(False)
    m_tREWARD_WIDGET.pDojoNameStatic .Show(False)
    m_tREWARD_WIDGET.pRewardReputationPointStatic.Show(False)
    m_tREWARD_WIDGET.pRewardItemStatic .Show(False)
    m_tREWARD_WIDGET.pGuildName .Show(False)
    m_tREWARD_WIDGET.pDojoName .Show(False)
    m_tREWARD_WIDGET.pRewardReputationPoint .Show(False)
    m_tREWARD_WIDGET.pRewardItem .Show(False)

    m_tREWARD_WIDGET.uiGuildReputation = 0
    m_tREWARD_WIDGET.uiItemTableIndex = INVALID_SERIAL_ID
    m_tREWARD_WIDGET.byItemCount = 0

    m_tWARNING_INFO.bCanWarningSeal = True
    m_tWARNING_INFO.bCanWarningPoint = True
    m_tWARNING_INFO.fWarningElapsed = 0.

    GetNtlGuiManager().AddUpdateFunc( self )

    # sig
    m_slotMouseMove = m_tREWARD_WIDGET.pFlash.SigMouseMove().Connect( self, CScrambleNotifyGui.OnMouseMove )
    m_slotMouseLeave = m_tREWARD_WIDGET.pFlash.SigMouseLeave().Connect( self, CScrambleNotifyGui.OnMouseLeave )
    m_slotPaint = m_tREWARD_WIDGET.pFlash.SigPaint().Connect( self, CScrambleNotifyGui.OnPaint )

    LinkMsg(g_EventDojoNotify)
    LinkMsg(g_EventDojoStateNotify)
    LinkMsg(g_EventCinematicGuiCommand)
    LinkMsg(g_EventResize)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CScrambleNotifyGui::Destroy")

    m_tREWARD_WIDGET.srfRewardItem.Destroy()

    DestroyResultNarration()
    GetNtlGuiManager().RemoveUpdateFuncWithoutRefCheck( self )

    UnLinkMsg(g_EventDojoNotify)
    UnLinkMsg(g_EventDojoStateNotify)
    UnLinkMsg(g_EventCinematicGuiCommand)
    UnLinkMsg(g_EventResize)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def CheckInfoWindow(self) -> "VOID":
    if GetInfoWndManager().GetInfoWndState() == CInfoWndManager.INFOWND_TABLE_ITEM and GetInfoWndManager().GetRequestGui() == DIALOG_SCRAMBLE_NOTIFY:
        GetInfoWndManager().ShowInfoWindow( False )

def DestroyResultNarration(self) -> "VOID":
    if m_tREWARD_WIDGET.pResultNarration:
        CNtlPLGuiManager.GetInstance().RemoveGui( m_tREWARD_WIDGET.pResultNarration )
        m_tREWARD_WIDGET.pResultNarration.Destroy()
        NTL_DELETE( m_tREWARD_WIDGET.pResultNarration )

def Update(self, fElapsed) -> "VOID":
    m_tWARNING_INFO.fWarningElapsed -= fElapsed
    if m_tWARNING_INFO.fWarningElapsed < 0.:
        m_tWARNING_INFO.fWarningElapsed = 0.

    if IsShow() == False:
        return

    m_tSTART_WIDGET.pFlash .Update(fElapsed)
    m_tREWARD_WIDGET.pFlash .Update(fElapsed)
    pFlash_Notify .Update(fElapsed)
    pFlash_Notify2 .Update(fElapsed)

def PlayReward(self) -> "VOID":
    FinishFlash()
    LoadFlash(m_tREWARD_WIDGET.pFlash, dFLASH_SCRAMBLE_REWARD)
    GetDialogManager().OpenDialog(DIALOG_SCRAMBLE_NOTIFY)

    Enable(True)

def LoadFlash(self, pFlash, acFileName) -> "RwBool":
    if pFlash.Load(acFileName) == False:
        DBO_FAIL("Not eixst file : " << acFileName << ". You can continue the game.")
        FinishFlash()
        GetDialogManager().CloseDialog(DIALOG_SCRAMBLE_NOTIFY)
        return False

    LocateComponent()
    pFlash.SetFrameCallback(False)
    pFlash.PlayMovie(True)

    m_strFileName = acFileName

    return True

def LocateComponent(self) -> "VOID":
    rtFlash = m_tSTART_WIDGET.pFlash.GetFrameResolution()
    iWidth = rtFlash.GetWidth()
    iHeight = rtFlash.GetHeight()
    iCleintWidth = GetDboGlobal().GetScreenWidth()
    iCleintHeight = GetDboGlobal().GetScreenHeight()

    rtFlash.left = (iCleintWidth - iWidth)/2
    rtFlash.right = rtFlash.left + iWidth
    rtFlash.top = (iCleintHeight - iHeight)/2
    rtFlash.bottom = rtFlash.top + iHeight

    m_tSTART_WIDGET.pParentDialog.SetPosition(rtFlash)
    m_tSTART_WIDGET.pFlash.SetSize(iWidth, iHeight)


    rtFlash = m_tREWARD_WIDGET.pFlash.GetFrameResolution()
    iWidth = rtFlash.GetWidth()
    iHeight = rtFlash.GetHeight()

    rtFlash.left = (iCleintWidth - iWidth)/2
    rtFlash.right = rtFlash.left + iWidth
    rtFlash.top = (iCleintHeight - iHeight)/2
    rtFlash.bottom = rtFlash.top + iHeight

    m_tREWARD_WIDGET.pParentDialog.SetPosition(rtFlash)
    m_tREWARD_WIDGET.pFlash.SetSize(iWidth, iHeight)

    m_tREWARD_WIDGET.srfRewardItem.SetParentPosition(rtFlash.left, rtFlash.top)



    rtFlash = pFlash_Notify.GetFrameResolution()
    iWidth = rtFlash.GetWidth()
    iHeight = rtFlash.GetHeight()
    rtFlash.left = (iCleintWidth - iWidth)/2
    rtFlash.right = rtFlash.left + iWidth
    rtFlash.top = (iCleintHeight - iHeight)/2
    rtFlash.bottom = rtFlash.top + iHeight
    pFlash_Notify.SetPosition(rtFlash)

    rtFlash.left = (iCleintWidth - iWidth)/2
    rtFlash.right = rtFlash.left + iWidth
    rtFlash.top = (iCleintHeight - iHeight)/2
    rtFlash.bottom = rtFlash.top + iHeight
    pFlash_Notify2.SetPosition(rtFlash)



    rtFlash.left = 0
    rtFlash.top = 0
    rtFlash.right = iCleintWidth
    rtFlash.bottom = iCleintHeight
    pFlash_Notify2.SetPosition(rtFlash)


    m_pThis.SetWidth(iCleintWidth)
    m_pThis.SetHeight(iCleintHeight)

def FinishFlash(self) -> "VOID":
    m_strFileName.clear()

    pFlash_Notify.Unload()
    pFlash_Notify2.Unload()

    m_tSTART_WIDGET.pFlash.Unload()

    m_tREWARD_WIDGET.bShowRewardItem = False

    DestroyResultNarration()

    Enable(False)

def OnFSCallback_StartWidget(self, pcString, pcString2) -> "VOID":
    if not pcString:
        return

    if strcmp(pcString, "Text1") == 0:
        m_tSTART_WIDGET.pOffenceGuildName.Show(True)
    elif strcmp(pcString, "Text2") == 0:
        m_tSTART_WIDGET.pDefenceGuildName.Show(True)
    elif strcmp(pcString, "Text1End") == 0:
        m_tSTART_WIDGET.pOffenceGuildName.Show(False)
    elif strcmp(pcString, "Text2End") == 0:
        m_tSTART_WIDGET.pDefenceGuildName.Show(False)
    elif strcmp(pcString, "Text3") == 0:
        m_tSTART_WIDGET.pRuleTitle .Show(True)
        m_tSTART_WIDGET.pRule .Show(True)
    elif strcmp(pcString, "Text3End") == 0:
        m_tSTART_WIDGET.pRuleTitle .Show(False)
        m_tSTART_WIDGET.pRule .Show(False)

def OnFSCallback_RewardWidget(self, pcString, pcString2) -> "VOID":
    if not pcString:
        return

    if strcmp(pcString, "npc") != 0:
        return

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        DBO_FAIL("Not exist avatar instance")
        return


    pGuild = pAvatar.GetGuild()

    m_tREWARD_WIDGET.pGuildNameStatic .Show(True)
    m_tREWARD_WIDGET.pDojoNameStatic .Show(True)
    m_tREWARD_WIDGET.pRewardReputationPointStatic.Show(True)
    m_tREWARD_WIDGET.pRewardItemStatic .Show(True)
    m_tREWARD_WIDGET.pGuildName .Show(True)
    m_tREWARD_WIDGET.pDojoName .Show(True)
    m_tREWARD_WIDGET.pRewardReputationPoint .Show(True)
    m_tREWARD_WIDGET.pRewardItem .Show(True)

    m_tREWARD_WIDGET.bShowRewardItem = True

    # 이긴 길드 이름
    m_tREWARD_WIDGET.pGuildName.SetText( pGuild.GetGuildName() )

    # 획득 유파 포인트
    m_tREWARD_WIDGET.pRewardReputationPoint.SetText( m_tREWARD_WIDGET.uiGuildReputation )

    # 도장 지역 이름 얻어오기
    wstrDojoName = pGuild.GetGuildName()
    wstrDojoName += L" "
    wstrDojoName += GetDisplayStringManager().GetString("DST_DOJO")
    m_tREWARD_WIDGET.pDojoName.SetText( wstrDojoName.c_str() )

    # 획득 아이템
    if INVALID_TBLIDX == m_tREWARD_WIDGET.uiItemTableIndex:
        m_tREWARD_WIDGET.pRewardItem.SetText(L"-")
    else:
        m_tREWARD_WIDGET.srfRewardItem.SetIcon(m_tREWARD_WIDGET.uiItemTableIndex, m_tREWARD_WIDGET.byItemCount)

        pITEM_TBLDAT = Logic_GetItemDataFromTable(m_tREWARD_WIDGET.uiItemTableIndex)
        if pITEM_TBLDAT:
            pItemTextTable = API_GetTableContainer().GetTextAllTable().GetItemTbl()
            strItemName = pItemTextTable.GetText(pITEM_TBLDAT.Name)

            GetAlarmManager().FormattedAlarmMessage("DST_DOJO_REWARD_ITEM", False, None, strItemName.c_str(), m_tREWARD_WIDGET.byItemCount)

            m_tREWARD_WIDGET.pRewardItem.Show(False)
        else:
            DBO_FAIL("Not exist item table of index : " << m_tREWARD_WIDGET.uiItemTableIndex)

    # NPC 나레이션
    if not m_tREWARD_WIDGET.pResultNarration:
        m_tREWARD_WIDGET.pResultNarration = NTL_NEW CResultNarrationGui( "ScrambleResultNarration" )
        if not m_tREWARD_WIDGET.pResultNarration.Create():
            m_tREWARD_WIDGET.pResultNarration.Destroy()
            NTL_DELETE( m_tREWARD_WIDGET.pResultNarration )
            return
        CNtlPLGuiManager.GetInstance().AddGui( m_tREWARD_WIDGET.pResultNarration )

        pwcResultMessage = GetDisplayStringManager().GetString("DST_DOJO_REWARD_NPC_NARRATION")

        m_tREWARD_WIDGET.pResultNarration.Show(True)
        m_tREWARD_WIDGET.pResultNarration.SetData(dFLASH_SCRAMBLE_REWARD_NPC, pwcResultMessage)
    else:
        DBO_FAIL("Already created scramble reward NPC narration instance")

def OnMovieEnd_Notify(self, pComponent) -> "VOID":
    bPlayReward = False

    Enable(False)

    if dFLASH_SCRAMBLE_RESULT == m_strFileName:
        bPlayReward = True

    GetDialogManager().CloseDialog(DIALOG_SCRAMBLE_NOTIFY)

    if bPlayReward:
        PlayReward()

def OnMovieEnd_Reward(self, pComponent) -> "VOID":
    m_tREWARD_WIDGET.bShowRewardItem = False

    Enable(False)
    CheckInfoWindow()
    DestroyResultNarration()
    GetDialogManager().CloseDialog(DIALOG_SCRAMBLE_NOTIFY)

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    if m_tREWARD_WIDGET.srfRewardItem.PtInRect(nX, nY):
        if m_tREWARD_WIDGET.srfRewardItem.GetSerial() != INVALID_SERIAL_ID:
            if GetInfoWndManager().GetInfoWndState() != CInfoWndManager.INFOWND_TABLE_ITEM and GetInfoWndManager().GetRequestGui() != DIALOG_SCRAMBLE_NOTIFY:
                GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_TABLE_ITEM, m_tREWARD_WIDGET.srfRewardItem.GetParentX() + m_tREWARD_WIDGET.srfRewardItem.GetX_fromParent(), m_tREWARD_WIDGET.srfRewardItem.GetParentY() + m_tREWARD_WIDGET.srfRewardItem.GetY_fromParent(), m_tREWARD_WIDGET.srfRewardItem.GetItemTable(), DIALOG_SCRAMBLE_NOTIFY )

        return

    GetInfoWndManager().ShowInfoWindow( False )

def OnMouseLeave(self, pComponent) -> "VOID":
    GetInfoWndManager().ShowInfoWindow( False )

def OnPaint(self) -> "VOID":
    if m_tREWARD_WIDGET.bShowRewardItem:
        m_tREWARD_WIDGET.srfRewardItem.Paint()

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        pass  # TODO(snake): port the rest of this
    else:
        FinishFlash()

    Show(bOpen)
    return 1

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CScrambleNotifyGui::HandleEvents")

    if msg.Id == g_EventDojoNotify:
        pEvent = SNtlEventDojo( msg.pData )

        match pEvent.byDojoEvent:
            case DOJO_EVENT_SCRAMBLE_SCORE:
                # 다른 정보가 더 중요하기에 우선 순위를 낮췄다.
                # 플래쉬가 이미 연출중이면 경고 플래쉬는 보여주지 않는다
                if IsShow():
                    NTL_RETURNVOID()

                if m_tWARNING_INFO.fWarningElapsed > 0.:
                    NTL_RETURNVOID()

                pAvatar = GetNtlSLGlobal().GetSobAvatar()
                if not pAvatar:
                    NTL_RETURNVOID()

                pDojo = pAvatar.GetDojo()
                pSCRAMBLE_INFO = pDojo.GetScramble()
                pDOJO_SCRAMBLE_POINT = pEvent.pExData

                bPlayFlash = False
                iPointGap = pDOJO_SCRAMBLE_POINT.dwAttPoint - pDOJO_SCRAMBLE_POINT.dwDefPoint

                match pSCRAMBLE_INFO.eAvatarTeam:
                    case SCRAMBLE_TEAM_OFFENCE:
                        if -(dWARNING_POINT_GAP) > iPointGap:
                            if m_tWARNING_INFO.bCanWarningPoint:
                                bPlayFlash = True
                                m_tWARNING_INFO.bCanWarningPoint = False
                        else:
                            m_tWARNING_INFO.bCanWarningPoint = True

                        if dWARNING_BE_STEALED_SEAL_COUNT <= pDOJO_SCRAMBLE_POINT.byDefSealCount:
                            if m_tWARNING_INFO.bCanWarningSeal:
                                bPlayFlash = True
                                m_tWARNING_INFO.bCanWarningSeal = False
                        else:
                            m_tWARNING_INFO.bCanWarningSeal = True
                        break
                    case SCRAMBLE_TEAM_DEFENCE:
                        if dWARNING_POINT_GAP < iPointGap:
                            if m_tWARNING_INFO.bCanWarningPoint:
                                bPlayFlash = True
                                m_tWARNING_INFO.bCanWarningSeal = False
                        else:
                            m_tWARNING_INFO.bCanWarningPoint = True

                        if dWARNING_BE_STEALED_SEAL_COUNT <= pDOJO_SCRAMBLE_POINT.byAttSealCount:
                            if m_tWARNING_INFO.bCanWarningSeal:
                                bPlayFlash = True
                                m_tWARNING_INFO.bCanWarningSeal = False
                        else:
                            m_tWARNING_INFO.bCanWarningSeal = True
                        break

                if bPlayFlash:
                    m_tWARNING_INFO.fWarningElapsed = dWARNING_REST_TIME

                    FinishFlash()
                    LoadFlash(pFlash_Notify, dFLASH_SCRAMBLE_WARNING)
                    GetDialogManager().OpenDialog(DIALOG_SCRAMBLE_NOTIFY)

                break
            # a seal changing owner only shows the yellow message (latest retail), no flash
            case DOJO_EVENT_SCRAMBLE_RESULT:
                winnerGuildID = pEvent.uiParam
                pAvatar = GetNtlSLGlobal().GetSobAvatar()
                if not pAvatar:
                    break

                pGuild = pAvatar.GetGuild()

                FinishFlash()

                # the result flash shows the win or the loss
                LoadFlash(pFlash_Notify, dFLASH_SCRAMBLE_RESULT)
                pFlash_Notify.Invoke("Conclusion", "%d", pGuild.GetGuildID() == winnerGuildID ? 1 : 0)

                GetDialogManager().OpenDialog(DIALOG_SCRAMBLE_NOTIFY)
                break
            case DOJO_EVENT_SCRAMBLE_REWARD:
                m_tREWARD_WIDGET.uiGuildReputation = pEvent.uiParam
                m_tREWARD_WIDGET.uiItemTableIndex = *pEvent.pExData
                m_tREWARD_WIDGET.byItemCount = *pEvent.pExData2

                if m_strFileName.empty():
                    # 아무런 연출중이 아닐 때만 보상 연출을 바로 보여준다
                    # 만약 결과창을 보여주고 있다면 결과창 이후에 보상 연출을 보여줄 것이다
                    PlayReward()

                break
    elif msg.Id == g_EventDojoStateNotify:
        pEvent = SNtlEventDojoMessage( msg.pData )

        if eDBO_DOJO_STATUS_START == pEvent.byDojoState:
            FinishFlash()
            LoadFlash(pFlash_Notify, dFLASH_SCRAMBLE_START)
            GetDialogManager().OpenDialog(DIALOG_SCRAMBLE_NOTIFY)

            GetNtlDTCinematicManager().Clear()
    elif msg.Id == g_EventCinematicGuiCommand:
        pEvent = SNtlEventCinematicGuiCommand( msg.pData )

        if not pEvent.szCommand:
            NTL_RETURNVOID()

        if strcmp(dCINEMATIC_GUI_KEYWARD_NAME, pEvent.szCommand ) != 0:
            NTL_RETURNVOID()

        pAvatar = GetNtlSLGlobal().GetSobAvatar()
        if not pAvatar:
            NTL_RETURNVOID()

        pDojo = pAvatar.GetDojo()
        pSCRAMBLE_INFO = pDojo.GetScramble()

        if eDBO_DOJO_STATUS_READY != pSCRAMBLE_INFO.eDojoState:
            NTL_RETURNVOID()


        # 도장 쟁탈전 대기중 GUI 연출
        if pEvent.bShow:
            LoadFlash(m_tSTART_WIDGET.pFlash, dFLASH_SCRAMBLE_TITLE)
            GetDialogManager().OpenDialog(DIALOG_SCRAMBLE_NOTIFY)
    elif msg.Id == g_EventResize:
        LocateComponent()

    NTL_RETURNVOID()
