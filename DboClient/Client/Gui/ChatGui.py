# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ChatGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/ChatGui.cpp` (1240 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from ChatGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from InputActionMap import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobPlayerAttr import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)

# dbo
from DboDef import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from ChatOptionGui import *  # noqa: F403 (it is fine)
from ChatDisplayGui import *  # noqa: F403 (it is fine)
from ChatReceiver import *  # noqa: F403 (it is fine)
from ChatSender import *  # noqa: F403 (it is fine)
from OptionWindowGui import *  # noqa: F403 (it is fine)

# util
from NtlTokenizer import *  # noqa: F403 (it is fine)


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )
    ,m_bChatModeEndReturn( False )
,m_eChatType( CHAT_TYPE_GENERAL )
,m_pChatOptionGui( None )
,m_pChatReceiver( None )
,m_pSender( None )
,m_bRenderBackground(False)
,m_bInitializedOption(False)


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CChatGui::Create" )

    if not CNtlPLGui.Create( "", "gui\\Chat.srf", "gui\\Chat.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( CNtlPLGuiManager.GetInstance().GetGuiManager() )

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )
    m_pManagerDialog = (gui.CDialog*)GetComponent( "dlgManager" )
    m_pSelBtn = (gui.CButton*)GetComponent( "btnModeSel" )
    m_pOptionBtn= (gui.CButton*)GetComponent( "btnOption" )
    m_pInput = (gui.CInputBox*)GetComponent( "inbChat" )

    m_pstbTextType = (gui.CStaticBox*)GetComponent("stbTextType")
    m_pstbTextTypeSmall = (gui.CStaticBox*)GetComponent("stbTextTypeSmall")

    m_pSelBtn.SetToolTip( str( GetDisplayStringManager().GetString( "DST_CHAT_FILTER" ) ) )
    m_pOptionBtn.SetToolTip( GetDisplayStringManager().GetString( "DST_OPTION_CONTROL_ACTION_WINDOW_OPTION" ) )

    m_pInput.SetCaretSize(dINPUTBOX_CARET_WIDTH, dINPUTBOX_CARET_HEIGHT)
    m_pInput.SetMaxLength(NTL_MAX_LENGTH_OF_CHAT_MESSAGE)

    m_pChatTypeButton[CHAT_TYPE_GENERAL] = (gui.CButton*)GetComponent( "btnGeneral" )
    m_pChatTypeButton[CHAT_TYPE_TRADE] = (gui.CButton*)GetComponent( "btnTrade" )
    m_pChatTypeButton[CHAT_TYPE_GUILD] = (gui.CButton*)GetComponent( "btnGuild" )
    m_pChatTypeButton[CHAT_TYPE_PARTY] = (gui.CButton*)GetComponent( "btnParty" )
    m_pChatTypeButton[CHAT_TYPE_WHISPER] = (gui.CButton*)GetComponent( "btnWhisper" )
    m_pChatTypeButton[CHAT_TYPE_SHOUT] = (gui.CButton*)GetComponent( "btnShout" )
    m_pChatTypeButton[CHAT_TYPE_FIND_PARTY] = (gui.CButton*)GetComponent("btnFindParty")
    #m_pChatTypeButton[CHAT_TYPE_RAID] = (gui::CButton*)GetComponent("btnRaid");

    m_pChatTypeButton[CHAT_TYPE_GENERAL].SetToolTip( GetDisplayStringManager().GetString("DST_CHAT_MODE_GENERAL") )
    m_pChatTypeButton[CHAT_TYPE_TRADE] .SetToolTip( GetDisplayStringManager().GetString("DST_CHAT_MODE_TRADE") )
    m_pChatTypeButton[CHAT_TYPE_GUILD] .SetToolTip( GetDisplayStringManager().GetString("DST_CHAT_MODE_GUILD") )
    m_pChatTypeButton[CHAT_TYPE_PARTY] .SetToolTip( GetDisplayStringManager().GetString("DST_CHAT_MODE_PARTY") )
    m_pChatTypeButton[CHAT_TYPE_WHISPER].SetToolTip( GetDisplayStringManager().GetString("DST_CHAT_MODE_WHISPER") )
    m_pChatTypeButton[CHAT_TYPE_SHOUT] .SetToolTip( GetDisplayStringManager().GetString("DST_CHAT_MODE_SHOUT") )
    m_pChatTypeButton[CHAT_TYPE_FIND_PARTY].SetToolTip(GetDisplayStringManager().GetString("DST_CHAT_MODE_FIND_PARTY"))
    #m_pChatTypeButton[CHAT_TYPE_RAID]->SetToolTip(GetDisplayStringManager()->GetString("DST_CHAT_MODE_RAID"));

    for i in range(0, NUM_NET_CHAT_TYPE):
        m_slotChatButton[i] = m_pChatTypeButton[i].SigClicked().Connect(self, CChatGui.OnChatTypeButton)

    m_pChatTypePanel[CHAT_TYPE_GENERAL] = (gui.CPanel*)GetComponent( "pnlGeneral" )
    m_pChatTypePanel[CHAT_TYPE_TRADE] = (gui.CPanel*)GetComponent( "pnlTrade" )
    m_pChatTypePanel[CHAT_TYPE_GUILD] = (gui.CPanel*)GetComponent( "pnlGuild" )
    m_pChatTypePanel[CHAT_TYPE_PARTY] = (gui.CPanel*)GetComponent( "pnlParty" )
    m_pChatTypePanel[CHAT_TYPE_WHISPER] = (gui.CPanel*)GetComponent( "pnlWhisper" )
    m_pChatTypePanel[CHAT_TYPE_SHOUT] = (gui.CPanel*)GetComponent( "pnlShout" )
    m_pChatTypePanel[CHAT_TYPE_FIND_PARTY] = (gui.CPanel*)GetComponent("pnlFindParty")
    #m_pChatTypePanel[CHAT_TYPE_RAID]		= (gui::CPanel*)GetComponent("pnlRaid");

    m_pChatTypePanel[CHAT_TYPE_GENERAL] .SetToolTip( GetDisplayStringManager().GetString("DST_CHAT_MODE_GENERAL") )
    m_pChatTypePanel[CHAT_TYPE_TRADE] .SetToolTip( GetDisplayStringManager().GetString("DST_CHAT_MODE_TRADE") )
    m_pChatTypePanel[CHAT_TYPE_GUILD] .SetToolTip( GetDisplayStringManager().GetString("DST_CHAT_MODE_GUILD") )
    m_pChatTypePanel[CHAT_TYPE_PARTY] .SetToolTip( GetDisplayStringManager().GetString("DST_CHAT_MODE_PARTY") )
    m_pChatTypePanel[CHAT_TYPE_WHISPER] .SetToolTip( GetDisplayStringManager().GetString("DST_CHAT_MODE_WHISPER") )
    m_pChatTypePanel[CHAT_TYPE_SHOUT] .SetToolTip( GetDisplayStringManager().GetString("DST_CHAT_MODE_SHOUT") )
    m_pChatTypePanel[CHAT_TYPE_FIND_PARTY].SetToolTip(GetDisplayStringManager().GetString("DST_CHAT_MODE_FIND_PARTY"))
    #m_pChatTypePanel[CHAT_TYPE_RAID]->SetToolTip(GetDisplayStringManager()->GetString("DST_CHAT_MODE_RAID"));

    m_pThis.SetPriority(dDIALOGPRIORITY_CHATTING)

    m_InputBackground.SetSurface(0, GetNtlGuiManager().GetSurfaceManager().GetSurface( "Chat.srf", "srfInputBackLeft" ) )
    m_InputBackground.SetSurface(1, GetNtlGuiManager().GetSurfaceManager().GetSurface( "Chat.srf", "srfInputBackCenter" ) )
    m_InputBackground.SetSurface(2, GetNtlGuiManager().GetSurfaceManager().GetSurface( "Chat.srf", "srfInputBackRight" ) )
    m_InputBackground.SetSize(312, 24)

    m_pChatOptionGui = NTL_NEW CChatOptionGui("ChatOption")
    if not m_pChatOptionGui.Create(self):
        m_pChatOptionGui.Destroy()
        NTL_DELETE(m_pChatOptionGui)
        NTL_RETURN( False )

    m_pChatReceiver = NTL_NEW CChatReceiver
    if not m_pChatReceiver.Create(self):
        m_pChatReceiver.Destroy()
        NTL_DELETE(m_pChatReceiver)
        NTL_RETURN( False )

    m_pSender = NTL_NEW CChatSender
    if not m_pSender.Create(self):
        m_pSender.Destroy()
        NTL_DELETE(m_pSender)
        NTL_RETURN( False )

    if not AddDisplayGui(0):
        return False

    SetChatType(CHAT_TYPE_GENERAL)  # set default chat type. Must be above CallBack connection
    # remove input focus
    GetNtlGuiManager().GetGuiManager().SetFocus(GetNtlGuiManager().GetGuiManager())

    # CallBack
    m_slotGotFocus = m_pInput.SigGotFocus().Connect( self, CChatGui.OnGotFocus )
    m_slotLostFocus = m_pInput.SigLostFocus().Connect( self, CChatGui.OnLostFocus )
    m_slotReturn = m_pInput.SigReturnPressed().Connect( self, CChatGui.OnInputReturn )
    m_slotSpaceUp = m_pInput.SigSpaceUp().Connect(self, CChatGui.OnInputSpaceUp)
    m_slotModeSelBtnClick = m_pSelBtn.SigClicked().Connect( self, CChatGui.OnModeSelBtnClick )
    m_slotOption = m_pOptionBtn.SigClicked().Connect( self, CChatGui.OnOptionButton )
    m_slotMove = m_pThis.SigMove().Connect( self, CChatGui.OnMove )
    m_slotResize = m_pThis.SigResize().Connect( self, CChatGui.OnResize )
    m_slotESCKeyUp = m_pInput.SigEscKeyUp().Connect( self, CChatGui.OnESCKeyUp )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CChatGui.OnPaint )

    # Initial setting
    gui.CInputBox.SetNativeModeDefault()

    m_tPositionInfo.iOldScreenHeight = 0

    if GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_TUTORIAL):
        m_bRenderBackground = True

    m_pThis.SetPosition(dDIALOG_CLEINT_EDGE_GAP, GetDboGlobal().GetScreenHeight() - m_pThis.GetHeight() - dDIALOG_CLEINT_EDGE_GAP)

    # Event link.
    LinkMsg( g_EventChatGuiMode, 0 )
    LinkMsg( g_EventSetTextToChatInput, 0 )
    LinkMsg( g_EventPartyUpdateValue, 0 )
    LinkMsg( g_EventNotifyGuild, 0 )
    LinkMsg( g_EventGameServerChangeOut, 0 )
    LinkMsg( g_EventGameChatOption, 0 )
    LinkMsg( g_EventChangeWorldConceptState, 0 )
    LinkMsg( g_EventSobInfoUpdate, 0 )
    LinkMsg( g_EventResize, 0 )

    GetInputActionMap().LinkTabKey( self, CChatGui.ActionMapTabKey )
    GetInputActionMap().LinkChatPageChange( self, CChatGui.ActionMapChangeTab )

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    NTL_FUNCTION( "CChatGui::Destroy" )

    # Event unlink
    UnLinkMsg( g_EventChatGuiMode )
    UnLinkMsg( g_EventSetTextToChatInput )
    UnLinkMsg( g_EventPartyUpdateValue )
    UnLinkMsg( g_EventNotifyGuild )
    UnLinkMsg( g_EventGameServerChangeOut )
    UnLinkMsg( g_EventGameChatOption )
    UnLinkMsg( g_EventChangeWorldConceptState )
    UnLinkMsg( g_EventSobInfoUpdate )
    UnLinkMsg( g_EventResize )

    GetInputActionMap().UnLinkTabKey()
    GetInputActionMap().UnLinkChatPageChane()

    if m_pSender:
        m_pSender.Destroy()
        NTL_DELETE( m_pSender )

    if m_pChatReceiver:
        m_pChatReceiver.Destroy()
        NTL_DELETE( m_pChatReceiver )

    if m_pChatOptionGui:
        m_pChatOptionGui.Destroy()
        NTL_DELETE( m_pChatOptionGui )

    for each( CChatDisplayGui* pDisplayGui in m_listDisplayGui )
        pDisplayGui.Destroy()
        NTL_DELETE( pDisplayGui )
    m_listDisplayGui.clear()

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def ActionMapTabKey(self, arg1) -> "RwInt32":
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pSobAvatar:
        DBO_FAIL("Not exist avatar instance")
        return 1

    eType = m_eChatType

    while True:
        eType = (eType + 1)

        if eType == NUM_NET_CHAT_TYPE:
            eType = CHAT_TYPE_GENERAL

        if eType == CHAT_TYPE_TRADE:
            break
        elif eType == CHAT_TYPE_FIND_PARTY:
            break
        elif eType == CHAT_TYPE_GUILD:
            if pSobAvatar.GetGuild().IsHaveGroup():
                break
        elif eType == CHAT_TYPE_PARTY:
            if pSobAvatar.GetParty().IsHaveGroup():
                break
        elif eType == CHAT_TYPE_WHISPER:
            if GetLastSentWhisperName().empty() == False:
                break
        else:
            break

    SetChatType( eType, GetLastSentWhisperName().c_str() )
    return 1

def ActionMapChangeTab(self, uiOption) -> "RwInt32":
    for each( CChatDisplayGui* pDisplayGui in m_listDisplayGui )
        if uiOption:
            pDisplayGui.PageDown()
        else:
            pDisplayGui.PageUp()

    return 1

def AddDisplayGui(self, byIndex) -> "RwBool":
    pDisplayGui = NTL_NEW CChatDisplayGui("ChatDisplay")
    if not pDisplayGui.Create(self):
        pDisplayGui.Destroy()
        NTL_DELETE(pDisplayGui)
        return False

    pDisplayGui.SetIndex(byIndex)
    pDisplayGui.Lock(m_ChatOption.bLockChatDisplay)
    pDisplayGui.SetAlphaWeight(m_ChatOption.byAlpha)

    m_pChatReceiver.RegisterNotify(pDisplayGui)
    m_listDisplayGui.push_back(pDisplayGui)
    return True

def RemoveDisplayGui(self, byDisplayIndex) -> "VOID":
    it_displayGui = m_listDisplayGui.begin()
    while True:  # was: for(; it_displayGui != m_listDisplayGui.end() ; ++it_displayGui)  TODO(snake): figure out what this loop does
        pDisplayGui = *it_displayGui

        if pDisplayGui.GetIndex() == byDisplayIndex:
            m_pChatReceiver.UnregisterNotify(pDisplayGui)
            pDisplayGui.Destroy()
            NTL_DELETE(pDisplayGui)
            m_listDisplayGui.erase(it_displayGui)
            break

    byCount = 0
    it_displayGui = m_listDisplayGui.begin()
    for each( CChatDisplayGui* pDisplayGui in m_listDisplayGui )
        pDisplayGui.SetIndex(byCount)
        byCount += 1

def SetDismovableDisplayPositioin(self, bForce=False */) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()
    iHeight = rtScreen.top
    for each( CChatDisplayGui* pDisplayGui in m_listDisplayGui )
        # 첫 번째 디스플레이창은 항상 붙어다닌다
        iHeight -= pDisplayGui.GetHeight()
        pDisplayGui.SetPosition(rtScreen.left, iHeight)

        if not bForce:
            return

def ShowChatGui(self, bShow) -> "VOID":
    pWorldConcept = GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_TUTORIAL)
    if pWorldConcept:
        if pWorldConcept.GetState() != WORLD_STATE_EXIT:
            return

    m_bRenderBackground = bShow
    m_pManagerDialog.Show(bShow)

def IsFocused(self, arg1) -> "RwBool":
    if GetNtlGuiManager().GetGuiManager().GetFocus() == m_pInput:
        return True
    else:
        return False

def FocusToInput(self, arg1) -> "VOID":
    m_pInput.SetFocus()

def ShowChatButton(self, eType, bShow) -> "VOID":
    if eType >= NUM_NET_CHAT_TYPE:
        return

    m_pChatTypeButton[eType].Show(bShow)

    if bShow:
        if eType == m_eChatType:
            m_pChatTypePanel[eType].Show(True)
    else:
        m_pChatTypePanel[eType].Show(False)

    SetComponentPosition()

def SetChatType(self, eType, wchReceiverName=None*/) -> "VOID":
    if eType >= NUM_NET_CHAT_TYPE:
        return

    if eType == CHAT_TYPE_WHISPER:
        m_pChatOptionGui.EnableCatting(CHAT_TYPE_WHISPER, True)
    else:
        m_pChatOptionGui.EnableCatting(CHAT_TYPE_WHISPER, False)

    uiColor: "RwUInt32" = None

    m_eChatType = eType

    match m_eChatType:
        case CHAT_TYPE_GENERAL:
            uiColor = CHATGUI_COLOR_GLOBAL

            m_pstbTextType.SetTextColor(uiColor)
            m_pstbTextType.SetText(GetDisplayStringManager().GetString("DST_CHAT_MODE_GENERAL"))

            m_pstbTextTypeSmall.SetTextColor(uiColor)
            m_pstbTextTypeSmall.SetText(L":")
        break
        case CHAT_TYPE_TRADE:
            uiColor = CHATGUI_COLOR_TRADE

            m_pstbTextType.SetTextColor(uiColor)
            m_pstbTextType.SetText(GetDisplayStringManager().GetString("DST_CHAT_MODE_TRADE"))

            m_pstbTextTypeSmall.SetTextColor(uiColor)
            m_pstbTextTypeSmall.SetText(L":")
        break
        case CHAT_TYPE_FIND_PARTY:
            uiColor = CHATGUI_COLOR_FIND_PARTY

            m_pstbTextType.SetTextColor(uiColor)
            m_pstbTextType.SetText(GetDisplayStringManager().GetString("DST_CHAT_MODE_FIND_PARTY"))

            m_pstbTextTypeSmall.SetTextColor(uiColor)
            m_pstbTextTypeSmall.SetText(L":")
        break
        case CHAT_TYPE_WHISPER:
            uiColor = CHATGUI_COLOR_WHISPER

            m_pstbTextType.SetTextColor(uiColor)

            m_pstbTextType.Format(L"%s %s", GetDisplayStringManager().GetString("DST_CHAT_MODE_WHISPER"), wchReceiverName)

            m_pstbTextTypeSmall.SetTextColor(uiColor)
            m_pstbTextTypeSmall.SetText(L":")

            m_wstrLastSentWhisperName = wchReceiverName
        break
        case CHAT_TYPE_PARTY:
            uiColor = CHATGUI_COLOR_PARTY

            m_pstbTextType.SetTextColor(uiColor)
            m_pstbTextType.SetText(GetDisplayStringManager().GetString("DST_CHAT_MODE_PARTY"))

            m_pstbTextTypeSmall.SetTextColor(uiColor)
            m_pstbTextTypeSmall.SetText(L":")
        break
        case CHAT_TYPE_GUILD:
            uiColor = CHATGUI_COLOR_GUILD

            m_pstbTextType.SetTextColor(uiColor)
            m_pstbTextType.SetText(GetDisplayStringManager().GetString("DST_CHAT_MODE_GUILD"))

            m_pstbTextTypeSmall.SetTextColor(uiColor)
            m_pstbTextTypeSmall.SetText(L":")
        break
        case CHAT_TYPE_SHOUT:
            uiColor = CHATGUI_COLOR_SHOUT

            m_pstbTextType.SetTextColor(uiColor)
            m_pstbTextType.SetText(GetDisplayStringManager().GetString("DST_CHAT_MODE_SHOUT"))

            m_pstbTextTypeSmall.SetTextColor(uiColor)
            m_pstbTextTypeSmall.SetText(L":")
        break
        #	case CHAT_TYPE_RAID:		uiColor = CHATGUI_COLOR_RAID;		break;
        case _:
            m_pstbTextType.Clear()
            m_pstbTextTypeSmall.Clear()
            uiColor = CHATGUI_COLOR_GLOBAL
            DBO_FAIL("Invalid chat type")
        break


    strText = m_pInput.GetText()
    m_pInput.Clear()
    m_pInput.SetTextColor( uiColor )
    m_pInput.SetText( strText.c_str() )
    m_pInput.SetFocus()  # Give focus

    for i in range(0, NUM_NET_CHAT_TYPE):
        m_pChatTypePanel[i].Show(False)

    if m_pChatTypeButton[m_eChatType].IsVisible():
        m_pChatTypePanel[m_eChatType].Show(True)

    SetComponentPosition()

def GetChatType(self) -> "eChatType":
    return m_eChatType

def SetLastRecieveWhisperName(self, pwcName) -> "VOID":
    if not pwcName:
        return

    if _wcsicmp(Logic_GetAvatarName(), pwcName) == 0:
        return

    m_wstrLastRecieveWhisterName = pwcName

def SetLastSentWhisperName(self, pwcName) -> "VOID":
    if not pwcName:
        return

    if _wcsicmp(Logic_GetAvatarName(), pwcName) == 0:
        return

    m_wstrLastSentWhisperName = pwcName

def SetComponentPosition(self) -> "VOID":
    rect = m_pOptionBtn.GetPosition()
    iX = rect.right

    for i in range(0, NUM_NET_CHAT_TYPE):
        if m_pChatTypeButton[i].IsVisible():
            m_pChatTypeButton[i].SetPosition(iX, rect.top)
            m_pChatTypePanel[i].SetPosition(iX, rect.top)
            iX += m_pChatTypeButton[i].GetWidth()

    iX += 2  # some padding

    rect = m_pstbTextType.GetPosition()
    rect.left = iX
    rect.right = iX + m_pstbTextType.GetWidth()
    m_pstbTextType.SetPosition(rect)

    iX += m_pstbTextType.GetWidth() + 1

    rect = m_pstbTextTypeSmall.GetPosition()
    rect.left = iX
    rect.right = iX + 3
    m_pstbTextTypeSmall.SetPosition(rect)

    iX += 5

    rect = m_pInput.GetPosition()
    rect.left = iX
    rect.right = GetWidth() - 3
    m_pInput.SetPosition(rect)

def Option_AlwaysInput(self, bEnable) -> "VOID":
    if m_bInitializedOption:
        if B2b(m_ChatOption.bAlwaysInput) == bEnable:
            return

    m_ChatOption.bAlwaysInput = bEnable

    pWorldConcept = GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_TUTORIAL)
    if pWorldConcept:
        if pWorldConcept.GetState() != WORLD_STATE_EXIT:
            return

    if m_ChatOption.bAlwaysInput:
        ShowChatGui(True)
    elif GetDboGlobal().GetGameData().bChatMode == False:
        ShowChatGui(False)

def Option_LockChatDisplay(self, bEnable) -> "VOID":
    if m_bInitializedOption:
        if m_ChatOption.bLockChatDisplay == bEnable:
            return

    m_ChatOption.bLockChatDisplay = bEnable

    for each(CChatDisplayGui* pDisplayGui in m_listDisplayGui)
    pDisplayGui.Lock(m_ChatOption.bLockChatDisplay)

def Option_MoreDisplayGui(self, byIndex) -> "VOID":
    # check if the chat window already open.
    for I in :iterator it = m_listDisplayGui.begin(); it != m_listDisplayGui.end(); it += 1:
        pDisplayGui = *it
        if pDisplayGui.GetIndex() == byIndex:
            return

    AddDisplayGui(byIndex)
    SetDismovableDisplayPositioin(True)

def Option_LessDisplayGui(self, byIndex) -> "VOID":
    if m_listDisplayGui.size() == 1:
        return

    for I in :iterator it = m_listDisplayGui.begin(); it != m_listDisplayGui.end(); it += 1:
        pDisplayGui = *it
        if pDisplayGui.GetIndex() == byIndex:
            RemoveDisplayGui(pDisplayGui.GetIndex())

            if GetDialogManager().IsDialogMovable() == False:
                SetDismovableDisplayPositioin()

            break

def Option_Alpha(self, byAlpha) -> "VOID":
    if m_bInitializedOption:
        if m_ChatOption.byAlpha == byAlpha:
            return

    m_ChatOption.byAlpha = byAlpha

    for each(CChatDisplayGui* pDisplayGui in m_listDisplayGui)
    pDisplayGui.SetAlphaWeight(m_ChatOption.byAlpha)

def Option_DisplayChatLogType(self, byDisplayIndex, eType, bEnable) -> "VOID":
    for each( CChatDisplayGui* pDisplayGui in m_listDisplayGui )
        if pDisplayGui.GetIndex() == byDisplayIndex:
            pDisplayGui.EnableLogType(eType, bEnable)
            break

def Option_RefreshDisplayChatLog(self, byDisplayIndex) -> "VOID":
    for each( CChatDisplayGui* pDisplayGui in m_listDisplayGui )
        if pDisplayGui.GetIndex() == byDisplayIndex:
            pDisplayGui.Refresh()
            break

    m_bInitializedOption = True

def OnGotFocus(self, arg1) -> "VOID":
    GetDboGlobal().GetGameData().bChatMode = True
    ShowChatGui(True)

def OnLostFocus(self, arg1) -> "VOID":
    GetDboGlobal().GetGameData().bChatMode = False

def OnInputReturn(self, arg1) -> "VOID":
    if m_pInput.GetLength():
        m_pSender.InputText( m_pInput.GetText() )
        m_pInput.Clear()

        if m_ChatOption.bAlwaysInput:
            pass  # TODO(snake): port the rest of this

        else:
            GetNtlGuiManager().GetGuiManager().SetFocus( GetNtlGuiManager().GetGuiManager() )
            m_bChatModeEndReturn = True
            ShowChatGui(False)
    else:
        HideInput()

def OnInputSpaceUp(self) -> None:
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pSobAvatar:
        DBO_FAIL("Not exist avatar instance")

    wstrText = m_pInput.GetText()

    # 1. Check if text starts with '/'
    if wstrText[0] != L'/':
        return

    #2. Check ShortCut
    wstrOutputText: "str" = None

    # Normal (General)
    if m_eChatType != CHAT_TYPE_GENERAL:
        if m_pSender.HaveShortCut(wstrOutputText, wstrText, "DST_CHAT_SHORT_CUT_GENERAL", "DST_CHAT_SHORT_CUT_GENERAL_LOCAL"):
            SetChatType(CHAT_TYPE_GENERAL)
            m_pInput.Clear()
            return

    # trade
    if m_eChatType != CHAT_TYPE_TRADE:
        if m_pSender.HaveShortCut(wstrOutputText, wstrText, "DST_CHAT_SHORT_CUT_TRADE", "DST_CHAT_SHORT_CUT_TRADE_LOCAL"):
            SetChatType(CHAT_TYPE_TRADE)
            m_pInput.Clear()
            return

    # find party
    if m_eChatType != CHAT_TYPE_FIND_PARTY:
        if m_pSender.HaveShortCut(wstrOutputText, wstrText, "DST_CHAT_SHORT_CUT_FIND_PARTY", "DST_CHAT_SHORT_CUT_FIND_PARTY_LOCAL"):
            SetChatType(CHAT_TYPE_FIND_PARTY)
            m_pInput.Clear()
            return

    # party
    if m_eChatType != CHAT_TYPE_PARTY:
        if m_pSender.HaveShortCut(wstrOutputText, wstrText, "DST_CHAT_SHORT_CUT_PARTY", "DST_CHAT_SHORT_CUT_PARTY_LOCAL"):
            m_pInput.Clear()

            if not pSobAvatar.GetParty().IsHaveGroup():
                GetAlarmManager().AlarmMessage("DST_CHAT_FAIL_TO_NO_PARTY")
                return

            SetChatType(CHAT_TYPE_PARTY)
            return

    # guild
    if m_eChatType != CHAT_TYPE_GUILD:
        if m_pSender.HaveShortCut(wstrOutputText, wstrText, "DST_CHAT_SHORT_CUT_GUILD", "DST_CHAT_SHORT_CUT_GUILD_LOCAL"):
            m_pInput.Clear()

            if not pSobAvatar.GetGuild().IsHaveGroup():
                GetAlarmManager().AlarmMessage("DST_CHAT_FAIL_TO_NO_GUILD")
                return

            SetChatType(CHAT_TYPE_GUILD)
            return

    # shout
    if m_eChatType != CHAT_TYPE_SHOUT:
        if m_pSender.HaveShortCut(wstrOutputText, wstrText, "DST_CHAT_SHORT_CUT_SHOUT", "DST_CHAT_SHORT_CUT_SHOUT_LOCAL"):
            SetChatType(CHAT_TYPE_SHOUT)
            m_pInput.Clear()
            return

    # whisper
    if m_pSender.HaveShortCut(wstrOutputText, wstrText, "DST_CHAT_SHORT_CUT_WHISPER", "DST_CHAT_SHORT_CUT_WHISPER_LOCAL"):
        CNtlTokenizerW lexer(m_pInput.GetText())
        iLine: "int" = None

        lexer.PopToPeek()
        wstrToken = lexer.PeekNextToken(None, iLine)

        lexer.PopToPeek()
        wstrToken = lexer.PeekNextToken(None, iLine)

        lexer.PopToPeek()
        wstrToken = lexer.PeekNextToken(None, iLine)

        if Logic_IsUsableCharacterName(wstrToken.c_str()):
            m_pInput.Clear()  # clear input AFTER tokenizer

            if wstrToken == Logic_GetAvatarName():
                GetAlarmManager().AlarmMessage("DST_CHAT_CAN_SEND_WHISPER_TO_ME")
                return

            SetChatType(CHAT_TYPE_WHISPER, wstrToken.c_str())

        return

    # reply whisper user
    if m_pSender.HaveShortCut(wstrOutputText, wstrText, "DST_CHAT_SHORT_CUT_LAST_WHISPER_USER", "DST_CHAT_SHORT_CUT_LAST_WHISPER_USER_LOCAL"):
        m_pInput.Clear()

        if GetLastRecieveWhisperName().empty():
            return

        SetChatType(CHAT_TYPE_WHISPER, GetLastRecieveWhisperName().c_str())

        return

def OnModeSelBtnClick(self, pComponent) -> "VOID":
    if m_pChatOptionGui.IsShow():
        m_pChatOptionGui.SwitchDialog(False)
    else:
        m_pChatOptionGui.SwitchDialog(True)

def OnOptionButton(self, pComponent) -> "VOID":
    if GetDialogManager().IsOpenDialog(DIALOG_OPTIONWND):
        if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_OPTION_CLOSE ):
            return

        GetDialogManager().CloseDialog( DIALOG_OPTIONWND )
    else:
        if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MAINMENU_OPTION_OPEN ):
            return

        pOptionGui = COptionWindowGui( GetDialogManager().GetDialog(DIALOG_OPTIONWND) )
        if not pOptionGui:
            return

        GetDialogManager().OpenDialog( DIALOG_OPTIONWND )
        pOptionGui.SelectOptionTab( COptionWindowGui.GAME_CHATTING )

def OnChatTypeButton(self, pComponent) -> "VOID":
    for i in range(0, NUM_NET_CHAT_TYPE):
        if m_pChatTypeButton[i] == pComponent:

            SetChatType(i, m_wstrLastSentWhisperName.c_str())

            break

def OnMove(self, nOldX, nOldY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    SetDismovableDisplayPositioin()

    m_InputBackground.SetRect(rtScreen)
    m_pChatOptionGui.SetPosition(rtScreen.left, rtScreen.top - m_pChatOptionGui.GetHeight())

    SetComponentPosition()

    m_tPositionInfo.iOldScreenHeight = GetDboGlobal().GetScreenHeight()

def OnResize(self, iOldW, iOldH) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()
    m_pManagerDialog.SetWidth( rtScreen.GetWidth() )

    m_InputBackground.SetRect(rtScreen)
    m_pChatOptionGui.SetPosition(rtScreen.left, rtScreen.top - m_pChatOptionGui.GetHeight())

    SetComponentPosition()

def OnESCKeyUp(self, arg1) -> "VOID":
    GetNtlGuiManager().GetGuiManager().SetFocus( GetNtlGuiManager().GetGuiManager() )
    m_bChatModeEndReturn = True

    # dialog manager 占쏙옙 占쏙옙회 cancel process disable setting
    CDboEventGenerator.DialogEvent(DIALOGEVENT_INPUTEDITBOX_LOST_FOCUS_WITH_ESC_KEY)

def OnPaint(self, arg1) -> "VOID":
    if m_bRenderBackground:
        m_InputBackground.Render()

def HideInput(self) -> None:
    GetNtlGuiManager().GetGuiManager().SetFocus(GetNtlGuiManager().GetGuiManager())
    m_bChatModeEndReturn = True

    if not m_ChatOption.bAlwaysInput:
        ShowChatGui(False)

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show( bOpen )

    for each( CChatDisplayGui* pDisplayGui in m_listDisplayGui )
    pDisplayGui.Show( bOpen )

    if not bOpen:
        eMode = GetDialogManager().GetMode()

        if eMode == DIALOGMODE_CHATTING_RESIZE_HORI or eMode == DIALOGMODE_CHATTING_RESIZE_RIGHTUP or eMode == DIALOGMODE_CHATTING_RESIZE_VERT or eMode == DIALOGMODE_CHATTING_RESIZE_RIGHTDOWN:
            GetDialogManager().OffMode()

        m_pChatOptionGui.SwitchDialog(False)

    return 1

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventChatGuiMode:
        if m_bChatModeEndReturn:
            # EventChatGuiMode comes through the GUI keyboard processing routine
            # Prevent the focus from changing so that it does not get into the input again
            # m_bChatModeEndReturn == If TRUE, focus has already been released.
            m_bChatModeEndReturn = False
        else:
            pData = SDboEventChatGuiMode( msg.pData )

            if pData.bMode:
                if GetDialogManager().IsMode( DIALOGMODE_NARRATION ):
                    return

                if GetNtlGuiManager().GetGuiManager().GetFocus() != m_pInput:
                    m_pInput.SetFocus()
            else:
                if GetNtlGuiManager().GetGuiManager().GetFocus() == m_pInput:
                    GetNtlGuiManager().GetGuiManager().SetFocus( GetNtlGuiManager().GetGuiManager() )
    elif msg.Id == g_EventSetTextToChatInput:
        CDboEventGenerator.ChatGuiMode(True)
        m_pInput.SetText( msg.pData )

        OnInputSpaceUp()  # call this, in-case we use whisper or change chat type
    elif msg.Id == g_EventPartyUpdateValue:
        pEvent = SNtlEventPartyUpdate(msg.pData)

        if pEvent.iMessage == PMT_PARTY_LEAVE:
            if m_eChatType == CHAT_TYPE_PARTY:
                SetChatType(CHAT_TYPE_GENERAL)
    elif msg.Id == g_EventNotifyGuild:
        pEvent = SNtlEventNotifyGuild( msg.pData )

        if pEvent.iMessage == SLGE_DISBAND:
            if m_eChatType == CHAT_TYPE_GUILD:
                SetChatType(CHAT_TYPE_GENERAL)
    elif msg.Id == g_EventGameServerChangeOut:
        m_pSender.UnregAllSocialAction()

        if m_eChatType == CHAT_TYPE_PARTY or m_eChatType == CHAT_TYPE_GUILD:
            SetChatType(CHAT_TYPE_GENERAL)
    elif msg.Id == g_EventGameChatOption:
        pEvent = SNtlEventGameChatOption( msg.pData )

        match pEvent.byData1:
            case OPTION_CHAT_INPUTMODE:
                Option_AlwaysInput(B2b(pEvent.byData2))
                break
            case OPTION_CHAT_WINDOWLOCK:
                Option_LockChatDisplay(B2b(pEvent.byData2))
                break
            case OPTION_CHAT_ADDEDWINDOW:
                if pEvent.byData2:
                    Option_MoreDisplayGui(pEvent.byData3)
                else:
                    Option_LessDisplayGui(pEvent.byData3)
            break
            case OPTION_CHAT_WINDOWOPACITY:
                Option_Alpha(pEvent.byData2)
                break
            case OPTION_CHAT_NORMAL:
                Option_DisplayChatLogType(pEvent.byData2, CHAT_TYPE_GENERAL, pEvent.byData3)
                break
            case OPTION_CHAT_WISPHER:
                Option_DisplayChatLogType(pEvent.byData2, CHAT_TYPE_WHISPER, pEvent.byData3)
                break
            case OPTION_CHAT_PARTY:
                Option_DisplayChatLogType(pEvent.byData2, CHAT_TYPE_PARTY, pEvent.byData3)
                break
            case OPTION_CHAT_GUILD:
                Option_DisplayChatLogType(pEvent.byData2, CHAT_TYPE_GUILD, pEvent.byData3)
                break
            case OPTION_CHAT_TRADE:
                Option_DisplayChatLogType(pEvent.byData2, CHAT_TYPE_TRADE, pEvent.byData3)
                break
            case OPTION_CHAT_SHOUT:
                Option_DisplayChatLogType(pEvent.byData2, CHAT_TYPE_SHOUT, pEvent.byData3)
                break
            case OPTION_CHAT_FIND_PARTY:
                Option_DisplayChatLogType(pEvent.byData2, CHAT_TYPE_FIND_PARTY, pEvent.byData3)
                break
            # case OPTION_CHAT_RAID:
            # {
            # Option_DisplayChatLogType(pEvent->byData2, CHAT_TYPE_RAID, pEvent->byData3);
            # break;
            # }
            case OPTION_CHAT_SYSTEM:
                Option_DisplayChatLogType(pEvent.byData2, CHAT_TYPE_SYSTEM, pEvent.byData3)
                Option_DisplayChatLogType(pEvent.byData2, CHAT_TYPE_NOTIFY, pEvent.byData3)
                break
            case OPTION_CHAT_REFRESH:
                for i in range(0, m_listDisplayGui.size()):
                    Option_RefreshDisplayChatLog(i)

                break
    elif msg.Id == g_EventChangeWorldConceptState:
        pEvent = SNtlEventWorldConceptState( msg.pData )

        if pEvent.eWorldConcept == WORLD_PLAY_TUTORIAL:
            if pEvent.uiState == WORLD_STATE_EXIT:
                ShowChatGui(B2b(m_ChatOption.bAlwaysInput))
    elif msg.Id == g_EventSobInfoUpdate:
        if Logic_IsUpdateType(EVENT_AIUT_SKILL, msg.pData) == False:
            NTL_RETURNVOID()

        pAvatar = GetNtlSLGlobal().GetSobAvatar()
        if not pAvatar:
            NTL_RETURNVOID()

        pSkillContainer = pAvatar.GetSkillContainer()
        pSobActionSkill = None

        for i in range(0, NTL_MAX_PC_HAVE_ACTION_SKILL):
            pSobActionSkill = pSkillContainer.GetActionSkill(i)
            if pSobActionSkill:
                m_pSender.RegSocialAction(pSobActionSkill)
    elif msg.Id == g_EventResize:
        RwInt32 iNewX, iNewY
        rtScreen = m_pThis.GetScreenRect()
        iCleintWidth = GetDboGlobal().GetScreenWidth()
        iCleintHeight = GetDboGlobal().GetScreenHeight()

        if abs(rtScreen.left) < 100:
            iNewX = dDIALOG_CLEINT_EDGE_GAP
        else:
            if rtScreen.right >= iCleintWidth:
                iNewX = iCleintWidth - 150
            else:
                iNewX = rtScreen.left

        iNewY = rtScreen.top + (iCleintHeight - m_tPositionInfo.iOldScreenHeight)

        if iNewX != rtScreen.left or iNewY != rtScreen.top:
            m_pThis.SetPosition(iNewX, iNewY)
