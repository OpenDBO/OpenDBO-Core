# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/CautionNotifyGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/CautionNotifyGui.cpp` (511 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from CautionNotifyGui import *  # noqa: F403 (it is fine)

# Sound
from GUISoundDefine import *  # noqa: F403 (it is fine)

# shared
from NtlBattle import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)

# dbo
from DboGlobal import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DialogPriority import *  # noqa: F403 (it is fine)

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CNotifyTimer
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////

#
# \brief Constructions
def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pCallTimer(0)
    def m_fCurrentTime(f) -> ",":
        def m_fIntervalTime(dDEFAULT_NOTIFY_TIMER_INVERVAL_TIME) -> ",":
            pass  # TODO(snake): port the rest of this


#
# \brief Constructions
def __init__(self, fIntervalTime):
    super().__init__()  # was a C++ initializer list: m_pCallTimer(0)
    def m_fCurrentTime(f) -> ",":
        m_fIntervalTime = fIntervalTime

#
# \brief Destruction
def __del__(self):
    UnLinkIntervalTimer()

#
# \brief 타이머가 발동될 간격을 설정해준다.
# \param fIntervalTIme	(RwReal) 타이머가 발동될 간격
def SetIntervalTime(self, fIntervalTime) -> None:
    m_fIntervalTime = fIntervalTime

#
# \brief Update
# \param fElapsed	(RwReal) 이전 업데이트에서 경과된 시간
def Update(self, fElapsed) -> None:
    m_fCurrentTime += fElapsed

    if m_fCurrentTime > m_fIntervalTime:
        m_fCurrentTime = 0.0

        if m_pCallTimer:
            m_pCallTimer.Call( m_fIntervalTime )


#
# \brief CNtlCallbackParam1float 에 Callback이 등록되어 있다면 해제해준다.
def UnLinkIntervalTimer(self) -> None:
    if m_pCallTimer:
        NTL_DELETE( m_pCallTimer )

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CCautionNotifyContinuance
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////

#
# \brief Constructions
def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pNotifyGui(NULL)
    def m_strStringID() -> ",":
        def m_fRemainTime(f) -> ",":
            pass  # TODO(snake): port the rest of this


#
# \brief Constructions
def __init__(self, pNotify, uiStringID, fLimitTime, fIntervalTime):
    m_pNotifyGui = pNotify
    m_strStringID = uiStringID
    m_fRemainTime = fLimitTime

    m_Timer.SetIntervalTime( fIntervalTime )
    m_Timer.LinkIntervalTimer( self, CCautionNotifyContinuance.OnIntervalTimer )

#
# \brief Destruction
def __del__(self):
    m_Timer.UnLinkIntervalTimer()

#
# \brief Update
# \param fElapsed	(RwReal) 이전 업데이트에서 경과된 시간
def Update(self, fElapsed) -> None:
    m_Timer.Update( fElapsed )

#
# \brief 남은 시간을 찾는다.
# \return 남은 시간
def IsRemain(self) -> "RwReal":
    return m_fRemainTime

#
# \brief CNotifyTimer에 등록된 Callback
# \param fElapsed	(RwReal) IntervalTime
def OnIntervalTimer(self, fIntervalTime) -> "int":
    m_fRemainTime -= fIntervalTime

    awcBuffer = [None] * 256  # was WCHAR[256]
    swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( m_strStringID ), m_fRemainTime )
    m_pNotifyGui.ShowCautionNotify( True, m_strStringID, awcBuffer )

    return 1

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CCautionNotifyGui
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////

#
# \brief Constructions
def __init__(self):
    m_pStbOut = None

    m_bFinish = True
    m_fLifeTime = 0.0
    m_fCurrentTime = 0.0

    m_bFadeOut = False
    m_fFadeOutTime = 0.0

    m_strStringID = ""


#
# \brief Constructions
def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    m_pStbOut = None

    m_bFinish = True
    m_fLifeTime = 0.0
    m_fCurrentTime = 0.0

    m_bFadeOut = False
    m_fFadeOutTime = 0.0

    m_strStringID = ""

#
# \brief Destruction
def __del__(self):
    for T in :iterator it = m_listContinuance.begin(); it != m_listContinuance.end(); it += 1:
        NTL_DELETE( (*it) )
    m_listContinuance.clear()


#
# \brief Create
# \return 성공여부
def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION("CCautionNotifyGui::Create")

    # Create Components
    if not CNtlPLGui.Create("", "", "gui\\CautionNotify.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority( dDIALOGPRIORITY_NOTIFY )

    m_pStbOut = (gui.CStaticBox*)GetComponent("sttOut")


    Enable(False)

    # Add Update
    GetNtlGuiManager().AddUpdateFunc(self)

    # Link Message
    LinkMsg( g_EventTimeFixedNotify, 0 )
    LinkMsg( g_EventResize, 0 )

    # Event를 등록한다.
    RegisterHandler()

    NTL_RETURN(True)

#
# \brief Destroy
def Destroy(self, arg1) -> "VOID":
    NTL_FUNCTION( "CCautionNotifyGui::Destroy")

    UnLinkMsg( g_EventTimeFixedNotify )
    UnLinkMsg( g_EventResize )

    GetNtlGuiManager().RemoveUpdateFunc(self)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

#
# \brief Update
# \param fElapsed	(RwReal) 이전 업데이트에서 경과된 시간
def Update(self, fElapsed) -> "VOID":
    # 만약 Continuance 의 리스트가 비어 있지 않다면 업데이트 해준다.
    if not m_listContinuance.empty():
        it = m_listContinuance.begin()

        while it != m_listContinuance.end():
            # 업데이트하고 RemainTime이 1.0 초보다 낮다면 삭제해준다. ( 그전에 이미 Callback은 호출된 상태 )
            (*it).Update( fElapsed )
            if (*it).IsRemain() <= 1.0:
                # 삭제
                pContinuance = (*it)
                it = m_listContinuance.erase(it)
                NTL_DELETE( pContinuance )

                continue

            it += 1

    if m_bFinish:
        return

    m_fCurrentTime += fElapsed

    # 지속시간보다 현재 시간이 더 지났으면 Fade Out시킨다.
    if m_fCurrentTime > m_fLifeTime:
        m_bFadeOut = True

    # FadeOut 되고, FadeOut이 완료가 되면 지워진다.
    if m_bFadeOut:
        m_fFadeOutTime += fElapsed
        if m_fFadeOutTime >= CAUTION_NOTIFY_FADEOUT_TIME:
            m_bFinish = True
            m_fCurrentTime = 0.0
            Show(False)

            return

        byAlpha = ((CAUTION_NOTIFY_FADEOUT_TIME - m_fFadeOutTime)*255.0/CAUTION_NOTIFY_FADEOUT_TIME)
        m_pStbOut.SetAlpha(byAlpha)

#
# \brief HandleEvents
# \param msg	(RWS::CMsg*) 이벤트 메시지 구조체
def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventTimeFixedNotify:
        pNotify = SDboEventTimeFixedNotify( msg.pData )

        # 핸들러에 등록되어 있다면 관련 함수를 호출하고 Return한다.
        it = m_mapNotifyHandler.find( pNotify.strStringID )
        if it != m_mapNotifyHandler.end():
            (self.*((*it).second))(pNotify.bActive, pNotify.strStringID)
            return

        ShowCautionNotify( pNotify.bActive, pNotify.strStringID, pNotify.pString )

        # 같은 메세지 중복시 현재는 메세지 들어올때마다 출력, 중복을 시킬라면  ShowCautionNotify 내에서 처리할것,
        Logic_PlayGUISound(GSD_SYSTEM_WARNING_NOTIFY)
    # 해상도가 변경되었을 때 날라오는 이벤트
    elif msg.Id == g_EventResize:
        pData = SNtlPLEventResize( msg.pData )

        # 리사이즈
        PositionAlign( pData.iWidht, pData.iHeight )

#
# \brief 출력될 텍스트의 위치를 정렬한다.
def PositionAlign(self, nScreenWidth, nScreenHeight) -> "VOID":
    m_pThis.SetPosition( ( (nScreenWidth - m_pThis.GetPosition().GetWidth() ) /2 ), ( (nScreenHeight * GetDboGlobal().GetDBOUIConfig().GetNotifyConfig().fCautionNotiry_YPosRate ) ) )

#
# \brief 현재의 Caution 에 Text를 세팅하고 초기화한다.
def SetCurrentCautionNotify(self, strStringID, pwcString) -> "VOID":
    m_fCurrentTime = 0.0
    m_fFadeOutTime = 0.0
    m_fLifeTime = CAUTION_NOTIFY_LIFE_TIME

    m_strStringID = strStringID
    m_pStbOut.SetText( pwcString )
    m_pStbOut.SetAlpha(CAUTION_NOTIFY_DEFAULT_ALPHA)

    PositionAlign( GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight() )

    m_bFinish = False
    m_bFadeOut = False

    Show(True)

#
# \brief 경고메시지를 출력하는 함수 ( 이미 띄우고 있으면 기존에 있던 것을 SideIcon으로 보내버린다. )
def ShowCautionNotify(self, bActive, strStringID, pwcString) -> "VOID":
    if bActive:
        # 이미 출력하고 있는 CautionNotify가 없다면 바로 출력한다.
        if m_bFinish:
            SetCurrentCautionNotify( strStringID, pwcString )
        else:
            # 출력하고 있는 CautionNotify가 있다면 SideIcon으로 현재의 출력되고 있는 CautionNotify를 보내버리고
            # 새로운 CautionNotify를 등록한다.
            CDboEventGenerator.CautionSideNotify( True, strStringID, m_pStbOut.GetText().c_str(), m_fLifeTime-m_fCurrentTime)

            SetCurrentCautionNotify( strStringID, pwcString )
    else:
        # 현재 출력되고 있는 ID와 삭제하라고 날라온 ID가 동일한 경우 지워준다.
        if m_bFinish:
            if m_strStringID == strStringID:
                ClearCurrentCautionNotify()

#
# \brief 현재의 CautionNotify를 초기화한다.
def ClearCurrentCautionNotify(self) -> "VOID":
    m_fCurrentTime = 0.0
    m_fLifeTime = 0.0
    m_fFadeOutTime = 0.0

    m_strStringID = ""

    m_pStbOut.SetAlpha(CAUTION_NOTIFY_DEFAULT_ALPHA)
    m_pStbOut.Clear()

    m_bFinish = True

    Show(False)

#
# \brief Free PVP 장외 처리 아웃 메시지의 핸들러
# \param bActive	(RwBool) 등록인지 삭제인지
# \param uiStringID	(RwUInt32) 문자열 인덱스
def FreePvpOutSideHandler(self, bActive, strStringID) -> "VOID":
    # bActive 가 FALSE면 제거한다.
    if bActive:
        if not m_listContinuance.empty():
            DeleteContinuance( strStringID )

        # 등록
        AddContinuance( strStringID, dFREEPVP_OUTSIDE_STAGE_LIMIT_TIME, dDEFAULT_NOTIFY_TIMER_INVERVAL_TIME )

        # 한번은 출력해준다.
        awcBuffer = [None] * 256  # was WCHAR[256]
        swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_FREEPVP_OUTSIDE_STAGE" ), dFREEPVP_OUTSIDE_STAGE_LIMIT_TIME )
        ShowCautionNotify( True, strStringID, awcBuffer )

    else:
        # 리스트에 아무것도 안 들어 있다면 그냥 리턴시킨다.
        if not m_listContinuance.empty():
            DeleteContinuance( strStringID )

#
# \brief 핸들러에 등록될 것들을 등록한다.
def RegisterHandler(self) -> "VOID":
    m_mapNotifyHandler["DST_FREEPVP_OUTSIDE_STAGE"] = CCautionNotifyGui.FreePvpOutSideHandler

#
# \brief StringID를 Continuance로 등록한다.
# \param uiStringID		(RwUInt32) 문자열 인덱스
# \param fLimitTime		(RwReal) 제한시간
# \param fIntervalTime	(RwReal) 간격
def AddContinuance(self, strStringID, fLimitTime, fIntervalTime) -> "VOID":
    pContinuance = NTL_NEW CCautionNotifyContinuance( self, strStringID, fLimitTime, fIntervalTime )
    m_listContinuance.push_back( pContinuance )

#
# \brief Continuance List에 등록되어 있는 동일한 StringID를 가진 Continuance를 삭제한다.
# \param uiStringID		(RwUInt32) 문자열 인덱스
def DeleteContinuance(self, strStringID) -> "VOID":
    it = m_listContinuance.begin()
    while it != m_listContinuance.end():
        if (*it).GetStringID() == strStringID:
            # 삭제
            pContinuance = (*it)
            it = m_listContinuance.erase(it)
            NTL_DELETE( pContinuance )

            continue

        it += 1
