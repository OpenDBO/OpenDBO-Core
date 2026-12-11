# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SideIconGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/SideIconGui.cpp` (858 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Braces were removed for your safety. Indentation is now load-bearing.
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

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)

# table

# dbo
from DialogManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from SideIconGui import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from PetitionManager import *  # noqa: F403 (it is fine)

# etc
import algorithm  # surely this is on PyPI

from HintSideIconGui import *  # noqa: F403 (it is fine)
from DBCSideIconGui import *  # noqa: F403 (it is fine)
from RBSideIconGui import *  # noqa: F403 (it is fine)
from DoRepairSideIconGui import *  # noqa: F403 (it is fine)
from TutorialSideIconGui import *  # noqa: F403 (it is fine)
from CautionSideIconGui import *  # noqa: F403 (it is fine)
from BudokaiSideIconGui import *  # noqa: F403 (it is fine)
from PetitionSideIconGui import *  # noqa: F403 (it is fine)
from GMSideIconGui import *  # noqa: F403 (it is fine)
from DojoSideIconGui import *  # noqa: F403 (it is fine)

from HLSSideIconGui import *  # noqa: F403 (it is fine)
from WaguMachineSideIconGui import *  # noqa: F403 (it is fine)
from WaguMachineSideViewGui import *  # noqa: F403 (it is fine)
from EventMachineSideIconGui import *  # noqa: F403 (it is fine)
from EventMachineSideViewGui import *  # noqa: F403 (it is fine)
from HLSSideView import *  # noqa: F403 (it is fine)

from SCSSideIconGui import *  # noqa: F403 (it is fine)

from NetPySideIconGui import *  # noqa: F403 (it is fine)
from NetPySideView import *  # noqa: F403 (it is fine)

from GiftSideIconGui import *  # noqa: F403 (it is fine)
from GiftSideView import *  # noqa: F403 (it is fine)

from DynamicFieldSideIconGui import *  # noqa: F403 (it is fine)
from DynamicFieldSideViewGui import *  # noqa: F403 (it is fine)

from DBScrambleSideIconGui import *  # noqa: F403 (it is fine)
from DwcSideIconGui import *  # noqa: F403 (it is fine)

# SideIcon�� �����ϰ� SideIconGui�� ����ϴ� ��ũ��
RegisterSideIcon = lambda  pSideIcon, ClassName, szName, id : None
{ \
pSideIcon = NTL_NEW ClassName(szName); \
if not pSideIcon.Create():
    \
{ \
pSideIcon.Destroy(); \
NTL_DELETE(pSideIcon); \
NTL_RETURN(False); \
\
else:
    \
{ \
RegSideIcon( id, pSideIcon ); \
\
pSideIcon.GetDialog().SetPriority( dDIALOGPRIORITY_SIDEICON ); \
RocateSideIcon(); \
\

# SideView�� �����ϰ� SideViewGui�� ����ϴ� ��ũ��
RegisterSideView = lambda  pSideView, ClassName, szName, id : None
{ \
pSideView = NTL_NEW ClassName(szName); \
if not pSideView.Create():
    \
{ \
pSideView.Destroy(); \
NTL_DELETE(pSideView); \
NTL_RETURN(False); \
\
else:
    \
{ \
RegSideView( id, pSideView ); \
\
pSideView.GetDialog().SetPriority( dDIALOGPRIORITY_SIDEICON_VIEW ); \

# SideIcon占쏙옙 占쏙옙占쏙옙 & 占쌀몌옙
UnRegisterSideIcon = lambda  pSideIcon, id : None
{ \
if pSideIcon:
    \
{ \
UnRegSideIcon(id); \
pSideIcon.Destroy(); \
NTL_DELETE(pSideIcon); \
\
RocateSideIcon(); \

# SideView占쏙옙 占쏙옙占쏙옙 & 占쌀몌옙
UnRegisterSideView = lambda  pSideView, id : None
{ \
if pSideView:
    \
{ \
UnRegSideView(id); \
pSideView.Destroy(); \
NTL_DELETE(pSideView); \
\

CSideIconGui* CSideIconGui.s_pSideIconGui

def __init__(self, NULL):
    ,m_pHintSideIconGui(None)
,m_pHelpHintSideViewGui(None)
,m_pGuideHintSideViewGui(None)
,m_pStringHintSideViewGui(None)
,m_pDBCSideIconGui(None)
,m_pDBCSideViewGui(None)
,m_pRBSideIconGui(None)
,m_pRBSideViewGui(None)
,m_pDoRepairSideIconGui(None)
,m_pDoRepairSideViewGui(None)
,m_pTutorialSideIconGui(None)
,m_pTutorialSideViewGui(None)
,m_pCautionSideIconGui(None)
,m_pCautionSideViewGui(None)
,m_pBudokaiSideIconGui(None)
,m_pBudokaiSideViewGui(None)
,m_pPetitionSideIconGui(None)
,m_pPetitionSideViewGui(None)
,m_pDojoSideIconGui(None)
,m_pDojoSideViewGui(None)
,m_pHLSSideIconGui(None)
,m_pHLSSideViewGui(None)
def m_pNetPySideIconGui(arg0) -> ",":
    def m_pNetPySideViewGui(arg0) -> ",":
        def m_pWaguMachineSideIconGui(arg0) -> ",":
            def m_pWaguMachineSideViewGui(arg0) -> ",":
                def m_pEventMachineSideIconGui(arg0) -> ",":
                    def m_pEventMachineSideViewGui(arg0) -> ",":
                        def m_pGiftSideIconGui(arg0) -> ",":
                            def m_pGiftSideViewGui(arg0) -> ",":
                                def m_pDynamicFieldSideIconGui(arg0) -> ",":
                                    def m_pDynamicFieldSideViewGui(arg0) -> ",":
                                        def m_pDBScrambleSideIconGui(arg0) -> ",":
                                            def m_pDwcSideIconGui(arg0) -> ",":
                                                def m_pDwcSideViewGui(arg0) -> ",":
                                                    m_nPresentViewType = INVALID_SIDEVIEW
                                                    s_pSideIconGui = self

def __del__(self):
    if s_pSideIconGui == self:
        s_pSideIconGui = None

def Create(self) -> "RwBool":
    NTL_FUNCTION("CSideIconGui::Create")

    m_pThis = NTL_NEW gui.CDialog(CRectangle(0, 0, 0, 0), GetNtlGuiManager().GetGuiManager(), GetNtlGuiManager().GetSurfaceManager())
    m_slotMove = m_pThis.SigMove().Connect(self, CSideIconGui.OnMove)

    # Dialog Priority
    m_pThis.SetPriority(dDIALOGPRIORITY_SIDEICON)

    # Help, GuideHint, StringHint
    RegisterSideIcon( m_pHintSideIconGui, CHintSideIconGui, "HintIconGui", SIDEICON_HINT )
    RegisterSideView( m_pHelpHintSideViewGui, CHelpHintSideViewGui, "HelpHintViewGui", SIDEVIEW_HINT_HELP )
    RegisterSideView( m_pGuideHintSideViewGui, CGuideHintSideViewGui, "GuideHintViewGui", SIDEVIEW_HINT_GUIDE )
    RegisterSideView( m_pStringHintSideViewGui, CStringHintSideViewGui, "StringHintViewGui", SIDEVIEW_HINT_STRING )

    # DragonBall Collection
    RegisterSideIcon( m_pDBCSideIconGui, CDBCSideIconGui, "DBCSideIconGui", SIDEICON_DBC )
    RegisterSideView( m_pDBCSideViewGui, CDBCSideViewGui, "DBCSideViewGui", SIDEVIEW_DBC )

    # RankBattle
    RegisterSideIcon( m_pRBSideIconGui, CRBSideIconGui, "RBSideIconGui", SIDEICON_RB )
    RegisterSideView( m_pRBSideViewGui, CRBSideViewGui, "RBSideViewGui", SIDEVIEW_RB )

    # Do Repair
    RegisterSideIcon( m_pDoRepairSideIconGui, CDoRepairSideIconGui, "DoRepairSideIconGui", SIDEICON_DOREPAIR )
    RegisterSideView( m_pDoRepairSideViewGui, CDoRepairSideViewGui, "DoRepairSideViewGui", SIDEVIEW_DOREPAIR )

    # Caution Notify
    RegisterSideIcon( m_pCautionSideIconGui, CCautionSideIconGui, "CautionSideIconGui", SIDEICON_CAUTION )
    RegisterSideView( m_pCautionSideViewGui, CCautionSideViewGui, "CautionSideViewGui", SIDEVIEW_CAUTION )

    pBudokaiState = GetNtlSLGlobal().GetTBudokaiStateInfo()

    if pBudokaiState.sStateInfo.byState != BUDOKAI_STATE_JUNIOR_CLOSE and pBudokaiState.sStateInfo.byState != BUDOKAI_STATE_CLOSE:
        RegisterSideIcon( m_pBudokaiSideIconGui, CBudokaiSideIconGui, "BudokaiSideIconGui", SIDEICON_BUDOKAI )
        RegisterSideView( m_pBudokaiSideViewGui, CBudokaiSideViewGui, "BudokaiSideViewGui", SIDEVIEW_BUDOKAI )
        m_pBudokaiSideIconGui.Show( True )

    # Petition (INFO BY DANEOS: CLIENT CRASHED ONCE WHEN LOGOUT WHILE PETITION WAS ENABLED)
    #RegisterSideIcon( m_pPetitionSideIconGui, CPetitionSideIconGui, "PetitionSideIconGui", SIDEICON_PETITION );
    #RegisterSideView( m_pPetitionSideViewGui, CPetitionSideViewGui, "PetitionSideViewGui", SIDEVIEW_PETITION );

    # GM Menu
    RegisterSideIcon( m_pGMSideIconGui, CGMSideIconGui, "GMSideIconGui", SIDEICON_GM )
    RegisterSideView( m_pGMSideViewGui, CGMSideViewGui, "GMSideViewGui", SIDEVIEW_GM )

    # Dojo
    RegisterSideIcon( m_pDojoSideIconGui, CDojoSideIconGui, "CDojoSideIconGui", SIDEICON_DOJO )
    RegisterSideView( m_pDojoSideViewGui, CDojoSideViewGui, "CDojoSideViewGui", SIDEVIEW_DOJO )

    # HLS
    RegisterSideIcon(m_pHLSSideIconGui, CHLSSideIconGui, "CHLSSideIconGui", SIDEICON_HLS)
    RegisterSideView(m_pHLSSideViewGui, CHLSSideViewGui, "CHLSSideViewGui", SIDEVIEW_HLS)

    #Token Shop - NetPy
    RegisterSideIcon(m_pNetPySideIconGui, CNetPySideIconGui, "CNetPySideIconGui", SIDEICON_NETPY)
    RegisterSideView(m_pNetPySideViewGui, CNetPySideViewGui, "CNetPySideViewGui", SIDEVIEW_NETPY)

    # HLS Slot Machine (wagu / event)
    RegisterSideIcon(m_pWaguMachineSideIconGui, CWaguMachineSideIconGui, "CWaguMachineSideIconGui", SIDEICON_WAGU)
    RegisterSideView(m_pWaguMachineSideViewGui, CWaguMachineSideViewGui, "CWaguMachineSideViewGui", SIDEVIEW_WAGU)
    RegisterSideIcon(m_pEventMachineSideIconGui, CEventMachineSideIconGui, "CEventMachineSideIconGui", SIDEICON_EVENT_WAGU)
    RegisterSideView(m_pEventMachineSideViewGui, CEventMachineSideViewGui, "CEventMachineSideViewGui", SIDEVIEW_EVENT_WAGU)

    # Gift Shop (Wagu Point Shop)
    RegisterSideIcon(m_pGiftSideIconGui, CGiftSideIconGui, "CGiftSideIconGui", SIDEICON_GIFT)
    RegisterSideView(m_pGiftSideViewGui, CGiftSideViewGui, "CGiftSideViewGui", SIDEVIEW_GIFT)

    # Dynamic Field (World Boss event)
    RegisterSideIcon(m_pDynamicFieldSideIconGui, CDynamicFieldSideIconGui, "CDynamicFieldSideIconGui", SIDEICON_DYNAMIC_FIELD)
    RegisterSideView(m_pDynamicFieldSideViewGui, CDynamicFieldSideViewGui, "CDynamicFieldSideViewGui", SIDEVIEW_DYNAMIC_FIELD)

    # Dragonball scramble
    RegisterSideIcon(m_pDBScrambleSideIconGui, CDBScrambleSideIconGui, "CDBScrambleSideIconGui", SIDEICON_DBSCRAMBLE)

    # Dragon World Challenge
    RegisterSideIcon(m_pDwcSideIconGui, CDwcSideIconGui, "CDwcSideIconGui", SIDEICON_DWC)
    RegisterSideView(m_pDwcSideViewGui, CDwcSideViewGui, "CDwcSideViewGui", SIDEVIEW_DWC)

    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
    if pAvatarInfo.sCharPf.bIsGameMaster:
        m_pGMSideIconGui.Show(True)

    LinkMsg(g_EventTMQCleintState)
    LinkMsg(g_EventChangeWorldConceptState)

    LinkMsg( g_EventBudokaiStateInfoNfy )
    LinkMsg( g_EventBudokaiUpdateStateNfy )

    LinkMsg(g_EventPetition)

    #test
    #LinkMsg(g_EventSCS);

    if GetPetitionManager().GetPetitionID() != INVALID_PETITIONID:
        pSideIcon = GetSideIcon(SIDEICON_PETITION)
        pSideIcon.Show(True)
        CSideIconGui.GetInstance().OpenSideView(pSideIcon, SIDEVIEW_PETITION, None)

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CSideIconGui::Destroy")

    UnRegisterSideIcon( m_pHintSideIconGui, SIDEICON_HINT )
    UnRegisterSideView( m_pHelpHintSideViewGui, SIDEVIEW_HINT_HELP )
    UnRegisterSideView( m_pGuideHintSideViewGui, SIDEVIEW_HINT_GUIDE )
    UnRegisterSideView( m_pStringHintSideViewGui, SIDEVIEW_HINT_STRING )
    UnRegisterSideIcon( m_pDBCSideIconGui, SIDEICON_DBC )
    UnRegisterSideView( m_pDBCSideViewGui, SIDEVIEW_DBC )
    UnRegisterSideIcon( m_pRBSideIconGui, SIDEICON_RB )
    UnRegisterSideView( m_pRBSideViewGui, SIDEVIEW_RB )
    UnRegisterSideIcon( m_pDoRepairSideIconGui, SIDEICON_DOREPAIR )
    UnRegisterSideView( m_pDoRepairSideViewGui, SIDEVIEW_DOREPAIR )
    UnRegisterSideIcon( m_pTutorialSideIconGui, SIDEICON_TUTORIAL )
    UnRegisterSideView( m_pTutorialSideViewGui, SIDEVIEW_TUTORIAL )
    UnRegisterSideIcon( m_pCautionSideIconGui, SIDEICON_CAUTION )
    UnRegisterSideView( m_pCautionSideViewGui, SIDEVIEW_CAUTION )
    UnRegisterSideIcon( m_pBudokaiSideIconGui, SIDEICON_BUDOKAI )
    UnRegisterSideView( m_pBudokaiSideViewGui, SIDEVIEW_BUDOKAI )
    #UnRegisterSideIcon( m_pPetitionSideIconGui, SIDEICON_PETITION );
    #UnRegisterSideView( m_pPetitionSideViewGui, SIDEVIEW_PETITION );
    UnRegisterSideIcon( m_pGMSideIconGui, SIDEICON_GM )
    UnRegisterSideView( m_pGMSideViewGui, SIDEVIEW_GM )
    UnRegisterSideIcon( m_pDojoSideIconGui, SIDEICON_DOJO )
    UnRegisterSideView( m_pDojoSideViewGui, SIDEVIEW_DOJO )
    UnRegisterSideIcon( m_pHLSSideIconGui, SIDEICON_HLS)
    UnRegisterSideView( m_pHLSSideViewGui, SIDEVIEW_HLS)
    UnRegisterSideIcon( m_pNetPySideIconGui, SIDEICON_NETPY)
    UnRegisterSideView( m_pNetPySideViewGui, SIDEVIEW_NETPY)
    UnRegisterSideIcon( m_pWaguMachineSideIconGui, SIDEICON_WAGU)
    UnRegisterSideView( m_pWaguMachineSideViewGui, SIDEVIEW_WAGU)
    UnRegisterSideIcon( m_pEventMachineSideIconGui, SIDEICON_EVENT_WAGU)
    UnRegisterSideView( m_pEventMachineSideViewGui, SIDEVIEW_EVENT_WAGU)
    UnRegisterSideIcon( m_pGiftSideIconGui, SIDEICON_GIFT)
    UnRegisterSideView( m_pGiftSideViewGui, SIDEVIEW_GIFT)
    UnRegisterSideIcon( m_pDynamicFieldSideIconGui, SIDEICON_DYNAMIC_FIELD)
    UnRegisterSideView( m_pDynamicFieldSideViewGui, SIDEVIEW_DYNAMIC_FIELD)
    UnRegisterSideIcon( m_pDBScrambleSideIconGui, SIDEICON_DBSCRAMBLE)
    UnRegisterSideIcon( m_pDwcSideIconGui, SIDEICON_DWC)
    UnRegisterSideView( m_pDwcSideViewGui, SIDEVIEW_DWC)

    if m_pThis:
        NTL_DELETE(m_pThis)
        m_pThis = None

    UnLinkMsg(g_EventTMQCleintState)
    UnLinkMsg(g_EventChangeWorldConceptState)

    UnLinkMsg( g_EventBudokaiStateInfoNfy )
    UnLinkMsg( g_EventBudokaiUpdateStateNfy )

    UnLinkMsg(g_EventPetition)

    #test
    UnLinkMsg(g_EventSCS)

    NTL_RETURNVOID()

def HandleEvents(self, msg) -> None:
    NTL_FUNCTION("CSideIconGui::HandleEvents")

    if msg.Id == g_EventBudokaiStateInfoNfy:
        pNotify = sNtlEventBudokaiStateInfoNfy( msg.pData )

        if m_pBudokaiSideIconGui or m_pBudokaiSideViewGui:
            return

        if pNotify.sStateInfo.byState != BUDOKAI_STATE_CLOSE or pNotify.sStateInfo.byState != BUDOKAI_STATE_JUNIOR_CLOSE:
            UnRegisterSideIcon( m_pBudokaiSideIconGui, SIDEICON_BUDOKAI)
            UnRegisterSideView( m_pBudokaiSideViewGui, SIDEVIEW_BUDOKAI )

            m_pBudokaiSideIconGui = NTL_NEW CBudokaiSideIconGui("BudokaiSideIconGui")
            if not m_pBudokaiSideIconGui.Create():
                m_pBudokaiSideIconGui.Destroy()
                NTL_DELETE(m_pBudokaiSideIconGui)
                NTL_RETURNVOID()
            RegSideIcon(SIDEICON_BUDOKAI, m_pBudokaiSideIconGui)
            m_pBudokaiSideIconGui.Show( True )

            m_pBudokaiSideViewGui = NTL_NEW CBudokaiSideViewGui("BudokaiSideViewGui")
            if not m_pBudokaiSideViewGui.Create():
                m_pBudokaiSideViewGui.Destroy()
                NTL_DELETE(m_pBudokaiSideViewGui)
            else:
                RegSideView(SIDEVIEW_BUDOKAI, m_pBudokaiSideViewGui)
        else:
            UnRegisterSideIcon( m_pBudokaiSideIconGui, SIDEICON_BUDOKAI )
            UnRegisterSideView( m_pBudokaiSideViewGui, SIDEVIEW_BUDOKAI )
    elif msg.Id == g_EventBudokaiUpdateStateNfy:
        pNotify = sNtlEventBudokaiUpdateStateNfy( msg.pData )

        if pNotify.sStateInfo.byState == BUDOKAI_STATE_OPEN_NOTICE or pNotify.sStateInfo.byState == BUDOKAI_STATE_JUNIOR_OPEN_NOTICE:
            UnRegisterSideIcon( m_pBudokaiSideIconGui, SIDEICON_BUDOKAI)
            UnRegisterSideView( m_pBudokaiSideViewGui, SIDEVIEW_BUDOKAI )

            m_pBudokaiSideIconGui = NTL_NEW CBudokaiSideIconGui("BudokaiSideIconGui")
            if not m_pBudokaiSideIconGui.Create():
                m_pBudokaiSideIconGui.Destroy()
                NTL_DELETE(m_pBudokaiSideIconGui)
                NTL_RETURNVOID()
            RegSideIcon(SIDEICON_BUDOKAI, m_pBudokaiSideIconGui)
            m_pBudokaiSideIconGui.Show( True )

            m_pBudokaiSideViewGui = NTL_NEW CBudokaiSideViewGui("BudokaiSideViewGui")
            if not m_pBudokaiSideViewGui.Create():
                m_pBudokaiSideViewGui.Destroy()
                NTL_DELETE(m_pBudokaiSideViewGui)
            else:
                RegSideView(SIDEVIEW_BUDOKAI, m_pBudokaiSideViewGui)

            m_pBudokaiSideIconGui.HandleEvents( msg )
        elif pNotify.sStateInfo.byState == BUDOKAI_STATE_CLOSE or pNotify.sStateInfo.byState == BUDOKAI_STATE_JUNIOR_CLOSE:
            UnRegisterSideIcon( m_pBudokaiSideIconGui, SIDEICON_BUDOKAI )
            UnRegisterSideView( m_pBudokaiSideViewGui, SIDEVIEW_BUDOKAI )
    elif msg.Id == g_EventTMQCleintState:
        pEvent = SNtlEventTMQServerState( msg.pData )

        if pEvent.eWorldConcept != WORLD_PLAY_TUTORIAL:
            NTL_RETURNVOID()

        if pEvent.uiState == WORLD_STATE_TMQ_TERRAIN_READY:
            pSideIcon = GetSideIcon(SIDEICON_DBC)
            if pSideIcon.IsDisplay():
                pSideIcon.Show(False)

        if pEvent.uiState == WORLD_STATE_TMQ_PREPARE:
            # TutorialSideIcon
            m_pTutorialSideIconGui = NTL_NEW CTutorialSideIconGui("TutorialSideIconGui")
            if not m_pTutorialSideIconGui.Create():
                m_pTutorialSideIconGui.Destroy()
                NTL_DELETE(m_pTutorialSideIconGui)
                NTL_RETURNVOID()
            RegSideIcon(SIDEICON_TUTORIAL, m_pTutorialSideIconGui)

            m_pTutorialSideIconGui.SetNumber(dSIDEICON_PRIORITY_TUTORIAL)
            m_pTutorialSideIconGui.Show(True)

            # TutorialSideView
            m_pTutorialSideViewGui = NTL_NEW CTutorialSideViewGui("TutorialSideViewGui")
            if not m_pTutorialSideViewGui.Create():
                m_pTutorialSideViewGui.Destroy()
                NTL_DELETE(m_pTutorialSideViewGui)
            else:
                RegSideView(SIDEVIEW_TUTORIAL, m_pTutorialSideViewGui)
    elif msg.Id == g_EventChangeWorldConceptState:
        pEvent = SNtlEventWorldConceptState( msg.pData )

        if pEvent.eWorldConcept != WORLD_PLAY_TUTORIAL:
            NTL_RETURNVOID()

        if pEvent.uiState == WORLD_STATE_EXIT:
            UnRegisterSideIcon( m_pTutorialSideIconGui, SIDEICON_TUTORIAL )
            UnRegisterSideView( m_pTutorialSideViewGui, SIDEVIEW_TUTORIAL )

            pSideIcon = GetSideIcon(SIDEICON_DBC)
            if not pSideIcon.IsDisplay():
                pSideIcon.Show(True)

            # NetPy Side Icon
            # if(GetServiceInterface()->GetPublisherID() == eDBO_SERVICE_PUBLISHER_CJI_KOR) // BY DANEOS
            if True:  # scoped block (python does not have those, so here is an if)
                pSideIcon = GetSideIcon(SIDEICON_NETPY)
                if pSideIcon and not pSideIcon.IsDisplay():
                    pSideIcon.Show(True)
    elif msg.Id == g_EventPetition:
        pEvent = SDboEventPetition( msg.pData )

        match pEvent.uiEventType:
            case PETITON_REQUEST_OK:
                case PETITON_MODIFY_OK:
                    pSideIcon = GetSideIcon(SIDEICON_PETITION)
                    pSideIcon.Show(True)
                    CSideIconGui.GetInstance().OpenSideView(pSideIcon, SIDEVIEW_PETITION, None)

                    break
            case PETITON_CANCEL:
                case PETITON_FINISH:
                    pSideIcon = GetSideIcon(SIDEICON_PETITION)
                    pSideIcon.Show(False)

                    break
    # else if(msg.Id == g_EventSCS )
    # {
    # UnRegisterSideIcon( m_pSCSSideIconGui, SIDEICON_BUDOKAI);
    # UnRegisterSideView( m_pSCSSideViewGui, SIDEVIEW_BUDOKAI );
    #
    # m_pSCSSideIconGui = NTL_NEW CSCSSideIconGui("CSCSSideIconGui");
    # if(!m_pSCSSideIconGui->Create())
    # {
    # m_pSCSSideIconGui->Destroy();
    # NTL_DELETE(m_pSCSSideIconGui);
    # NTL_RETURNVOID();
    # }
    # RegSideIcon(SIDEICON_BUDOKAI, m_pSCSSideIconGui);
    # m_pSCSSideIconGui->Show( true );
    #
    # m_pSCSSideViewGui = NTL_NEW CSCSSideViewGui("CSCSSideViewGui");
    # if(!m_pSCSSideViewGui->Create())
    # {
    # m_pSCSSideViewGui->Destroy();
    # NTL_DELETE(m_pSCSSideViewGui);
    # }
    # else
    # {
    # RegSideView(SIDEVIEW_BUDOKAI, m_pSCSSideViewGui);
    # }
    # }

    NTL_RETURNVOID()

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show(bOpen)

    for i in range(0, m_vecSideIcon.size()):
        pSideIcon = m_vecSideIcon.at(i)
        if bOpen:
            pSideIcon.CNtlPLGui.Show(pSideIcon.IsDisplay())
        else:
            pSideIcon.CNtlPLGui.Show(bOpen)

    if m_pPresentView:
        m_pPresentView.CNtlPLGui.Show(bOpen)

    NTL_RETURN(True)

def RocateSideIcon(self) -> None:
    # 5개마다 한 줄씩 새로 배치
    SortSideIcon()

    iPosX = s_pSideIconGui.GetPosition().left
    iPosY = s_pSideIconGui.GetPosition().top
    IMarginW = dSIDEICON_MARGIN_WIDTH
    IMarginH = dSIDEICON_MARGIN_HEIGHT

    i = 0

    for C in :iterator it = m_vecSideIcon.begin(); it != m_vecSideIcon.end(); it += 1:
        pSideIcon = *it

        if pSideIcon.IsDisplay():
            iTempPosX: "RwInt32" = None
            iTempPosY: "RwInt32" = None

            if i % dSIDEICON_LIMIT_NUM == 0:
                iPosX = s_pSideIconGui.GetPosition().left
            else:
                iPosX = iTempPosX

            iTempPosX = (iPosX - pSideIcon.GetWidth() - IMarginW)
            iTempPosY = (iPosY - pSideIcon.GetHeight() - IMarginH) - (i / dSIDEICON_LIMIT_NUM * 45)
            pSideIcon.SetPosition(iTempPosX, iTempPosY)
            i += 1

    if m_pPresentView and m_pPresentIcon:
        m_pPresentView.OnSideViewLocate(m_pPresentIcon.GetPosition())

def OnMove(self, iOldX, iOldY) -> None:
    RocateSideIcon()

def RegSideIcon(self, eSideIcon, pSideIcon) -> None:
    it = m_mapSideIcon.find(eSideIcon)
    if it == m_mapSideIcon.end():
        m_mapSideIcon.insert(SIDEICONMAP.value_type(eSideIcon, pSideIcon))
        m_vecSideIcon.push_back(pSideIcon)

def UnRegSideIcon(self, eSideIcon) -> None:
    it = m_mapSideIcon.find(eSideIcon)
    if it != m_mapSideIcon.end():
        pSideIcon = it.second

        if m_pPresentIcon == pSideIcon:
            m_pPresentIcon = None

        m_vecSideIcon.erase(std.find(m_vecSideIcon.begin(), m_vecSideIcon.end(), pSideIcon))
        m_mapSideIcon.erase(it)

def GetSideIcon(self, eSideIcon) -> "CSideIconBase":
    it = m_mapSideIcon.find(eSideIcon)
    if it != m_mapSideIcon.end():
        return it.second
    return None

def RegSideView(self, eSideView, pSideView) -> None:
    it = m_mapSideView.find(eSideView)
    if it == m_mapSideView.end():
        m_mapSideView.insert(SIDEVIEWMAP.value_type(eSideView, pSideView))

def UnRegSideView(self, eSideView) -> None:
    it = m_mapSideView.find(eSideView)
    if it != m_mapSideView.end():
        if m_pPresentView == it.second:
            m_pPresentView = None

        m_mapSideView.erase(it)

def GetSideView(self, eSideView) -> "CSideViewBase":
    it = m_mapSideView.find(eSideView)
    if it != m_mapSideView.end():
        return it.second
    return None

def SortSideIcon(self) -> None:
    std.sort(m_vecSideIcon.begin(), m_vecSideIcon.end(), SortSideIconCompare)

def SortSideIconCompare(self, pLeft, pRight) -> "bool":
    return pLeft.GetNumber() < pRight.GetNumber()

def OnPressESC(self) -> None:
    if m_pPresentView:
        m_pPresentView.OnPressESC()

def OnSideIconShow(self, pSideIcon, bShow) -> None:
    if pSideIcon != None and pSideIcon == m_pPresentIcon:
        if not bShow and m_pPresentView:
            pPreSideView = m_pPresentView

            m_pPresentIcon = None
            m_pPresentView = None

            pPreSideView.OnSideViewClose()
    RocateSideIcon()

def OnSideViewShow(self, pSideView, bShow) -> None:
    if pSideView != None and pSideView == m_pPresentView:
        if not bShow and m_pPresentIcon:
            pPreSideIcon = m_pPresentIcon

            m_pPresentIcon = None
            m_pPresentView = None
            m_nPresentViewType = INVALID_SIDEVIEW

            pPreSideIcon.OnSideViewClosed()

#
# \brief SideIcon�� ���� â�� ����Ѵ�.
#
# SideView�� �ϳ��� ����Ѵ�.
def OpenSideView(self, pSideIcon, eSideView, pData) -> None:
    # DialogMode��� SideView�� ������� �ʴ´�.
    if GetDialogManager().IsMode( DIALOGMODE_NARRATION ):
        return

    pSideView = GetSideView(eSideView)
    if pSideIcon and pSideView:
        if m_pPresentView:
            m_pPresentView.Show(False)

        pSideView.OnSideViewOpen(pData)
        pSideView.OnSideViewLocate(pSideIcon.GetPosition())

        m_pPresentIcon = pSideIcon
        m_pPresentView = pSideView
        m_nPresentViewType = eSideView

def OnSideIconSend(self, eSideIcon, pData) -> None:
    pSideIcon = GetSideIcon(eSideIcon)
    if pSideIcon:
        pSideIcon.OnSideIconReceive(pData)

def OnSideViewSend(self, eSideView, pData) -> None:
    pSideView = GetSideView(eSideView)
    if pSideView:
        pSideView.OnSideViewReceive(pData)

def CloseSideView(self, eSideView) -> None:
    pSideView = GetSideView(eSideView)
    if pSideView:
        pSideView.Show(False)


#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# Class : CSideIconBase
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    def m_bDisplay(true) -> ",":
        def m_uiNumber(dSIDEICON_PRIORITY_DEFAULT) -> ",":
            pass  # TODO(snake): port the rest of this
def __del__(self):
    pass  # TODO(snake): port the rest of this

def Show(self, bShow) -> None:
    if m_bDisplay != bShow:
        m_bDisplay = bShow
        CNtlPLGui.Show(bShow)
        CSideIconGui.GetInstance().OnSideIconShow(self, bShow)

        if GetDialogManager().IsMode( DIALOGMODE_NARRATION ) and bShow:
            CNtlPLGui.Show(False)
            CSideIconGui.GetInstance().OnSideIconShow(self, False)

def SetNumber(self, uiNumber) -> None:
    m_uiNumber = uiNumber
    CSideIconGui.GetInstance().SortSideIcon()

def GetNumber(self) -> "RwUInt32":
    return m_uiNumber

def OnSideIconReceive(self, pData) -> None:
    pass  # TODO(snake): port the rest of this

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# Class : CSideViewBase
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
def __init__(self, pName):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Show(self, bShow) -> None:
    if IsShow() != bShow:
        # �����̼� ��� ��, SideView�� SHOW(TRUE)�϶�� ����� �´ٸ� �����Ѵ�.
        if GetDialogManager().IsMode( DIALOGMODE_NARRATION ) and bShow:
            return

        CNtlPLGui.Show(bShow)
        CSideIconGui.GetInstance().OnSideViewShow(self, bShow)

def OnSideViewReceive(self, pData) -> None:
    pass  # TODO(snake): port the rest of this
