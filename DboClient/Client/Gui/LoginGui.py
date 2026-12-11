# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/LoginGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/LoginGui.cpp` (682 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from LoginGui import *  # noqa: F403 (it is fine)

# shared
from NtlResultCode import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlEventQueue import *  # noqa: F403 (it is fine)
from NtlSystemInfo import *  # noqa: F403 (it is fine)

# sound
from NtlSoundEventGenerator import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# Simulation
from InputActionMap import *  # noqa: F403 (it is fine)
from NtlStorageManager import *  # noqa: F403 (it is fine)

# dbo
from DboDef import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from LogInStageState import *  # noqa: F403 (it is fine)

from DboApplication import *  # noqa: F403 (it is fine)
from MoviePlayer import *  # noqa: F403 (it is fine)
from DialogDefine import *  # noqa: F403 (it is fine)

from VirtualKeyboardGui import *  # noqa: F403 (it is fine)
from BugTrap import *  # noqa: F403 (it is fine)

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION("CLogInGui::Create")

    if GetDboGlobal().GetDBOUIConfig().GetLoginTerrain().bIsEnable:
        if not CNtlPLGui.Create("gui\\Login.rsr", "gui\\Login.srf", "gui\\LoginWorld.frm"):
            NTL_RETURN(False)
    else:
        if not CNtlPLGui.Create("gui\\Login.rsr", "gui\\Login.srf", "gui\\Login.frm"):
            NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())  # this lags a bit because of flaCredit

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    rect: "CRectangle" = None

    m_pFrame = (gui.CFrame*)GetComponent("frmParent")

    # flash背景
    m_pFlashBackground = (gui.CFlash*)GetComponent("flaBackground")

    m_pFlashCredit = (gui.CFlash*)GetComponent("flaCredit")
    m_pFlashCredit.Show(False)


    # moive电影按钮
    m_pCinemaButton = (gui.CButton*)GetComponent("CinemaButton")
    m_pCinemaButton.SetTextFont(DEFAULT_FONT, 105, DEFAULT_FONT_ATTR)
    m_pCinemaButton.SetTextFocusColor(INFOCOLOR_LOBBY_FOC)
    m_pCinemaButton.SetTextDownColor(INFOCOLOR_LOBBY_DOWN)
    m_pCinemaButton.SetText(GetDisplayStringManager().GetString("DST_LOGIN_PLAY_MOVIE"))
    m_slotCinemaButton = m_pCinemaButton.SigClicked().Connect(self, CLogInGui.ClickedCinemaButton)

    # 制作组按钮
    m_pCreditButton = (gui.CButton*)GetComponent("CreditButton")
    m_pCreditButton.SetTextFont(DEFAULT_FONT, 105, DEFAULT_FONT_ATTR)
    m_pCreditButton.SetTextFocusColor(INFOCOLOR_LOBBY_FOC)
    m_pCreditButton.SetTextDownColor(INFOCOLOR_LOBBY_DOWN)
    m_pCreditButton.SetText(GetDisplayStringManager().GetString("DST_LOGIN_CREDIT"))
    m_slotCreditButton = m_pCreditButton.SigClicked().Connect(self, CLogInGui.ClickedCreditButton)

    # 游戏政策按钮
    m_pGamePolicyButton = (gui.CButton*)GetComponent("GamePolicyButton")
    m_pGamePolicyButton.SetTextFont(DEFAULT_FONT, 105, DEFAULT_FONT_ATTR)
    m_pGamePolicyButton.SetTextFocusColor(INFOCOLOR_LOBBY_FOC)
    m_pGamePolicyButton.SetTextDownColor(INFOCOLOR_LOBBY_DOWN)
    m_pGamePolicyButton.SetText(GetDisplayStringManager().GetString("DST_LOGIN_CONTRACT"))
    m_slotGamePolicyButton = m_pGamePolicyButton.SigClicked().Connect(self, CLogInGui.ClickedGamePolicyButton)

    # 创建新账号按钮
    m_pNewAccountButton = (gui.CButton*)GetComponent("NewAccountButton")
    m_pNewAccountButton.SetTextFont(DEFAULT_FONT, 105, DEFAULT_FONT_ATTR)
    m_pNewAccountButton.SetTextFocusColor(INFOCOLOR_LOBBY_FOC)
    m_pNewAccountButton.SetTextDownColor(INFOCOLOR_LOBBY_DOWN)
    m_pNewAccountButton.SetText(GetDisplayStringManager().GetString("DST_LOGIN_NEW_ACCOUNT"))
    m_slotNewAccountButton = m_pNewAccountButton.SigClicked().Connect(self, CLogInGui.ClickedNewAccountButton)

    # 登录按钮
    m_pLoginButton = (gui.CButton*)GetComponent("LoginButton")
    m_pLoginButton.SetTextFont(DEFAULT_FONT, 105, DEFAULT_FONT_ATTR)
    m_pLoginButton.SetTextFocusColor(INFOCOLOR_LOBBY_FOC)
    m_pLoginButton.SetTextDownColor(INFOCOLOR_LOBBY_DOWN)
    m_pLoginButton.SetText(GetDisplayStringManager().GetString("DST_LOGIN"))
    m_slotLoginButton = m_pLoginButton.SigClicked().Connect(self, CLogInGui.ClickedLoginButton)

    # 退出按钮
    m_pExitButton = (gui.CButton*)GetComponent("ExitButton")
    m_pExitButton.SetTextFont(DEFAULT_FONT, 105, DEFAULT_FONT_ATTR)
    m_pExitButton.SetTextFocusColor(INFOCOLOR_LOBBY_FOC)
    m_pExitButton.SetTextDownColor(INFOCOLOR_LOBBY_DOWN)
    m_pExitButton.SetText(GetDisplayStringManager().GetString("DST_LOBBY_EXIT"))
    m_slotExitButton = m_pExitButton.SigClicked().Connect(self, CLogInGui.ClickedExitButton)

    # 虚拟键盘按钮
    m_pVirtualKeyButton = (gui.CButton*)GetComponent("VirtualKeyButton")
    m_slotVirtualKeyButton = m_pVirtualKeyButton.SigClicked().Connect(self, CLogInGui.ClickedVirtualKeyButton)
    m_pVirtualKeyButton.Enable(False)

    if GetDboGlobal().GetDBOUIConfig().GetLoginTerrain().bIsEnable:
        m_srfTitle.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("Login.srf", "srfTitle"))

    # Input box 背景
    m_srfInputDialogBack.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("Login.srf", "srfTWInputDialogBack"))

    # 未知 下划线?
    m_NoticeUnderLine.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("Login.srf", "underLine"))

    # 账号ID文本
    rect.SetRectWH(417, 588, 60, 30)
    m_pAccountName = NTL_NEW gui.CStaticBox(rect, m_pFrame, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_LEFT)
    m_pAccountName.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pAccountName.SetText(GetDisplayStringManager().GetString("DST_LOGIN_ID"))
    m_pAccountName.Enable(False)

    # 密码文本
    rect.SetRectWH(417, 616, 60, 30)
    m_pPassward = NTL_NEW gui.CStaticBox(rect, m_pFrame, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_LEFT)
    m_pPassward.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pPassward.SetText(GetDisplayStringManager().GetString("DST_LOGIN_PASSWARD"))
    m_pPassward.Enable(False)

    # 提示/通知文本
    rect.SetRectWH(773, 436, 220, 30)
    m_pNotive = NTL_NEW gui.CStaticBox(rect, m_pFrame, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER)
    m_pNotive.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pNotive.SetTextColor(RGB(255, 255, 255))
    m_pNotive.Enable(False)

    # Username Input
    m_pAccountInput = (gui.CInputBox*)GetComponent("AccountInput")
    m_pAccountInput.SetCaretSize(dINPUTBOX_CARET_WIDTH, dINPUTBOX_CARET_HEIGHT)
    m_pAccountInput.SetMaxLength(NTL_MAX_SIZE_USERID)
    m_slotEnterAccount = m_pAccountInput.SigReturnPressed().Connect(self, CLogInGui.PressEnder_in_AccountBox)
    m_slotAccountInputGotFocus = m_pAccountInput.SigGotFocus().Connect(self, CLogInGui.OnAccountInput_GotFocus)

    # Password Input
    m_pPasswardInput = (gui.CInputBox*)GetComponent("PasswardInput")
    m_pPasswardInput.SetCaretSize(dINPUTBOX_CARET_WIDTH, dINPUTBOX_CARET_HEIGHT)
    m_pPasswardInput.SetMaxLength(NTL_MAX_SIZE_USERPW)
    m_pPasswardInput.SetPasswordMode(True)
    m_slotEnterPassward = m_pPasswardInput.SigReturnPressed().Connect(self, CLogInGui.PressEnder_in_PasswarsBox)
    m_slotPasswarsInputGotFocus = m_pPasswardInput.SigGotFocus().Connect(self, CLogInGui.OnPasswarsInput_GotFocus)


    m_pVirtualKeyboard = NTL_NEW CVirtualKeyboardGui("VirtualKeyboardGui")
    if not m_pVirtualKeyboard.Create():  # 如果创建ui成功
        if m_pVirtualKeyboard:
            m_pVirtualKeyboard.Destroy()
            NTL_DELETE(m_pVirtualKeyboard)
            m_pVirtualKeyboard = None

    # Locate Component
    LocateComponent(GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight())

    # sig
    m_slotMove = m_pThis.SigMove().Connect(self, CLogInGui.OnMove)
    m_slotPaint = m_pFlashBackground.SigPaint().Connect(self, CLogInGui.OnPaint)
    m_creditPaint = m_pFlashCredit.SigMovieEnd().Connect(self, CLogInGui.OnCreditPaintEnd)


    GetNtlGuiManager().AddUpdateFunc(self)

    # Input Handle
    GetInputActionMap().SetActive(False)
    GetInputActionMap().LinkTabKey(self, CLogInGui.TabButtonHandle)

    m_handleKeyDown = CInputHandler.GetInstance().LinkKeyDown(self, CLogInGui.KeyboardDownHandler)

    # event 殿废.
    LinkMsg(g_EventLoginGuiEnable, 0)
    LinkMsg(g_EventLogInStageStateEnter, 0)
    LinkMsg(g_EventLogInStageStateExit, 0)
    LinkMsg(g_EventLogInStageTimeOut, 0)
    LinkMsg(g_EventResize, 0)
    LinkMsg(g_EventLoginSuccess, 0)
    LinkMsg(g_EventVirtualKeyboard, 0)

    Show(False)

    NTL_RETURN(True)


def Destroy(self) -> "VOID":
    NTL_FUNCTION("CLogInGui::Destroy")

    m_pVirtualKeyboard.Destroy()

    NTL_DELETE(m_pAccountName)
    NTL_DELETE(m_pPassward)
    NTL_DELETE(m_pNotive)
    NTL_DELETE(m_pVirtualKeyboard)

    m_pFlashBackground.Unload()
    m_pFlashCredit.Unload()

    GetNtlGuiManager().RemoveUpdateFunc(self)

    GetInputActionMap().SetActive(True)
    GetInputActionMap().UnLinkTabKey()

    CInputHandler.GetInstance().UnLinkKeyDown(m_handleKeyDown)

    UnLinkMsg(g_EventLoginGuiEnable)
    UnLinkMsg(g_EventLogInStageStateEnter)
    UnLinkMsg(g_EventLogInStageStateExit)
    UnLinkMsg(g_EventLogInStageTimeOut)
    UnLinkMsg(g_EventResize)
    UnLinkMsg(g_EventLoginSuccess)
    UnLinkMsg(g_EventVirtualKeyboard)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    if IsShow() == False:
        return

    if m_pFlashCredit.IsVisible():
        m_pFlashCredit.Update(fElapsed)
    else:
        m_pFlashBackground.Update(fElapsed)

def LocateComponent(self, iWidth, iHeight) -> "VOID":
    rect: "CRectangle" = None

    rect.left = 0
    rect.top = 0
    rect.right = iWidth
    rect.bottom = iHeight

    m_pThis.SetPosition(rect)

    if GetDboGlobal().GetDBOUIConfig().GetLoginTerrain().bIsEnable:
        m_srfTitle.SetPosition((rect.GetWidth() - m_srfTitle.GetWidth()) / 2, (rect.GetHeight() - m_srfTitle.GetHeight()) / 2 - 270)


    m_pFrame.SetPosition(rect)
    m_pFlashBackground.SetPosition(rect)
    m_pFlashCredit.SetPosition(rect)

    rect = m_pCinemaButton.GetPosition()

    m_pCinemaButton.SetPosition(rect.left, iHeight - 196)
    m_pCreditButton.SetPosition(rect.left, iHeight - 156)
    m_pGamePolicyButton.SetPosition(rect.left, iHeight - 116)
    m_pNewAccountButton.SetPosition(rect.left, iHeight - 70)

    m_pExitButton.SetPosition(iWidth - 176, iHeight - 116)

    m_srfInputDialogBack.SetPosition(iWidth / 2 - m_srfInputDialogBack.GetWidth() / 2, iHeight - 300)
    m_srfInputDialogBack.GetRect(rect)

    if m_pVirtualKeyboard != None:
        m_pVirtualKeyboard.GetDialog().SetPosition(rect.left, rect.top + 130)

    m_pVirtualKeyButton.SetPosition(rect.left + 39, rect.top + 86)

    m_pLoginButton.SetPosition(rect.left + 132, rect.top + 86)

    m_pAccountName.SetPosition(rect.left + 40, rect.top + 20)
    m_pPassward.SetPosition(rect.left + 40, rect.top + 49)

    m_pAccountInput.SetPosition(rect.left + 139, rect.top + 30)
    m_pPasswardInput.SetPosition(rect.left + 139, rect.top + 58)


    m_pNotive.SetPosition(iWidth - 251, iHeight - 332)
    m_NoticeUnderLine.SetPosition(iWidth - 251, iHeight - 311)



    if IsShow():
        if GetNtlGuiManager().GetGuiManager().GetFocus() == m_pAccountInput:
            # 如果您再次将焦点放在同一个组件上，它将返回并编写快捷方式
            #m_pPasswardInput->SetFocus();
            m_pAccountInput.SetFocus()
        elif GetNtlGuiManager().GetGuiManager().GetFocus() == m_pPasswardInput:
            #m_pAccountInput->SetFocus();
            m_pPasswardInput.SetFocus()

def SwitchEnableButtons(self, bEnable) -> "VOID":
    pass  # TODO(snake): port the rest of this

# 点击观看视频按钮
def ClickedCinemaButton(self, pComponent) -> "VOID":
    # 观看视频

    if GetMoviePlayer().Play(dOPENING_MOVIE, MOVIE_SIZE_RATIO_FULL):
        Logic_SetOptionMoviePlay()
        GetMoviePlayer().SetCallBack(self, CLogInGui.CallBackMoviePlayStop)
        CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_IMMEDIATELY_END_MAIN_THEME)

def CallBackMoviePlayStop(self) -> "int":
    Logic_SetOptionMovieStop()
    CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_START_MAIN_THEME)
    return True

def ClickedCreditButton(self, pComponent) -> "VOID":
    m_pFlashCredit.Load("DBO_Credit.swf")

    m_pFlashCredit.RestartMovie()
    m_pFlashCredit.Show(True)

    m_pFrame.Show(False)

    if m_pVirtualKeyboard:
        m_pVirtualKeyboard.Show(False)

def ClickedGamePolicyButton(self, pComponent) -> "VOID":
    # 显示游戏政策
    CDboEventGenerator.LoginEvent(LOGIN_EVENT_SHOW_CONTRACT_PAGE, True)


def ClickedNewAccountButton(self, pComponent) -> "VOID":
    #新建账号弹出注册官网
    ShellExecute(None, _T("open"), _T("explorer.exe"), Ntl_WC2MB(GetDisplayStringManager().GetString("DST_PAY_REGISTER")), None, SW_SHOW)

# 点击登录按钮
def ClickedLoginButton(self, pComponent) -> "VOID":
    # Sign in

    if m_pAccountInput.GetLength() == 0:
        GetAlarmManager().AlarmMessage("DST_INPUT_YOUR_ID")
        return

    if m_pPasswardInput.GetLength() == 0:
        GetAlarmManager().AlarmMessage("DST_INPUT_YOUR_PASSWORD")
        return

    SwitchEnableButtons(False)

    # Do not erase it (Fluorite)
    #请求登录到服务器
    pID = m_pAccountInput.GetText()
    # TODO: We need to use hash md5 encryption here to send directly to the server encrypted.
    pPW = m_pPasswardInput.GetText()
    pUserData = GetDboGlobal().GetUserData()
    wcscpy_s(pUserData.wchUserID, NTL_MAX_SIZE_USERID + 1, pID)
    wcscpy_s(pUserData.wchPassword, NTL_MAX_SIZE_USERPW + 1, pPW)

    pMacAddress = GetSystemMacAddress()

    if pMacAddress:

        # like retail, an account logging in for the first time must accept the contract first,
        # agreeing goes back to LOGIN_STATE_IDLE which sends the login (CLogInStage)
        if Logic_IsAccountContractAccepted():
            GetDboGlobal().GetLoginPacketGenerator().SendLonInReq(pID, pPW, CLIENT_LVER, CLIENT_RVER, pMacAddress)
        else:
            GetLogInStageState().ChangeState(LOGIN_STATE_CONTRACT)
    else:
        GetAlarmManager().AlarmMessage(L"读取MAC地址失败", CAlarmManager.ALARM_TYPE_LOBBY_MSGBOX)

def ClickedExitButton(self, pComponent) -> "VOID":
    # Leave game
    PostQuitMessage(0)

def PressEnder_in_AccountBox(self) -> "VOID":
    if not IsShow():
        return

    # When you press Enter on the account input, the focus moves to the password input
    m_pPasswardInput.SetFocus()

def PressEnder_in_PasswarsBox(self) -> "VOID":
    if not IsShow():
        return

    # Enter in the password input is the same as pressing the login button
    ClickedLoginButton(None)

def OnPasswarsInput_GotFocus(self) -> "VOID":
    if m_pVirtualKeyboard:
        m_pVirtualKeyButton.Enable(True)
        m_pVirtualKeyboard.GetDialog().Show(True)


def OnAccountInput_GotFocus(self) -> "VOID":
    if m_pVirtualKeyboard:
        m_pVirtualKeyboard.GetDialog().Show(False)
        m_pVirtualKeyButton.Enable(False)

def ClickedVirtualKeyButton(self, pComponent) -> "VOID":
    if m_pVirtualKeyboard:
        if m_pVirtualKeyboard.GetDialog().IsVisible():
            m_pVirtualKeyboard.GetDialog().Show(False)
        else:
            m_pVirtualKeyboard.GetDialog().Show(True)

def TabButtonHandle(self) -> "RwInt32":
    if not IsShow():
        return 1

    if GetNtlGuiManager().GetGuiManager().GetFocus() == m_pAccountInput:
        m_pPasswardInput.SetFocus()
    elif GetNtlGuiManager().GetGuiManager().GetFocus() == m_pPasswardInput:
        m_pAccountInput.SetFocus()

    return 1

def OnMove(self, iOldX, iOldY) -> "VOID":
    pass  # TODO(snake): port the rest of this


def OnPaint(self) -> "VOID":
    m_srfInputDialogBack.Render()
    m_NoticeUnderLine.Render()
    m_srfTitle.Render()

def OnCreditPaintEnd(self, pComponent) -> "VOID":
    m_pFlashCredit.Show(False)
    m_pFrame.Show(True)

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CLogInGui::HandleEvents")

    if msg.Id == g_EventLoginGuiEnable:
        SwitchEnableButtons(True)
    elif msg.Id == g_EventLogInStageStateEnter:
        LogInStageEnterEventHandler(msg)
    elif msg.Id == g_EventLogInStageStateExit:
        LogInStageExitEventHandler(msg)
    elif msg.Id == g_EventLogInStageTimeOut:
        LogInStageTimeOutEventHandler(msg)
    elif msg.Id == g_EventResize:
        ResizeEventHandler(msg)
    elif msg.Id == g_EventLoginSuccess:
        # event 关闭登录按钮模板
        CDboEventGenerator.LoginGuiEnable()
    elif msg.Id == g_EventVirtualKeyboard:
        Data = SDboEventKeyboard(msg.pData)

        if Data.key == "51":  # 删除一个
            text = ws2s(m_pPasswardInput.GetText())
            text.pop_back()
            m_pPasswardInput.SetText(text)
        elif Data.key == "52":  # 全部删除
            m_pPasswardInput.SetText("")
        else:
            text = ws2s(m_pPasswardInput.GetText())
            text += Data.key
            m_pPasswardInput.SetText(text)


    NTL_RETURNVOID()

def LogInStageEnterEventHandler(self, msg) -> "VOID":
    pStageStateEnter = SDboEventLogInStageStateEnter(msg.pData)

    eState = pStageStateEnter.byState
    match eState:
        case LOGIN_STATE_LOGO:
            m_pLoginButton.ClickEnable(False)
        break
        case LOGIN_STATE_SERVER_CONNECT:
            CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_START_MAIN_THEME)
        m_pLoginButton.ClickEnable(False)
        m_pAccountInput.SetFocus()
        Show(True)
        break
        case LOGIN_STATE_SERVER_CONNECT_FAIL:
            GetAlarmManager().AlarmMessage("DST_CHAR_SERVER_CONNECT_FAIL")
        break
        case LOGIN_STATE_IDLE:
            m_pLoginButton.ClickEnable(True)
        break
        case LOGIN_STATE_CONTRACT:
            case LOGIN_STATE_LOGINREQ:
                case LOGIN_STATE_CHAR_SERVER_CONNECT:
                    case LOGIN_STATE_CHAR_SERVER_LOGIN:
                        m_pLoginButton.ClickEnable(False)
        break

def LogInStageExitEventHandler(self, msg) -> "VOID":
    pStageStateExit = SDboEventLogInStageStateExit(msg.pData)

    eState = pStageStateExit.byState
    #DBO_WARNING_MESSAGE("State: " << eState);
    match eState:
        case LOGIN_STATE_LOGO:

            m_pLoginButton.ClickEnable(True)
        break
        case LOGIN_STATE_SERVER_CONNECT:
            m_pLoginButton.ClickEnable(True)
        CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_START_MAIN_THEME)
        break
        case LOGIN_STATE_SERVER_CONNECT_FAIL:
            break
        case LOGIN_STATE_IDLE:
            break
        case LOGIN_STATE_LOGINREQ:
            m_pLoginButton.ClickEnable(True)
        break
        case LOGIN_STATE_CHAR_SERVER_CONNECT:
            m_pLoginButton.ClickEnable(True)
        break
        case LOGIN_STATE_CHAR_SERVER_LOGIN:
            break

def LogInStageTimeOutEventHandler(self, msg) -> "VOID":
    pStageTimeOut = SDboEventLogInStageTimeOut(msg.pData)

    eState = pStageTimeOut.byState
    match eState:
        case LOGIN_STATE_LOGO:
            break
        case LOGIN_STATE_SERVER_CONNECT:
            break
        case LOGIN_STATE_SERVER_CONNECT_FAIL:
            break
        case LOGIN_STATE_IDLE:
            break
        case LOGIN_STATE_LOGINREQ:
            break
        case LOGIN_STATE_CHAR_SERVER_CONNECT:
            break
        case LOGIN_STATE_CHAR_SERVER_LOGIN:
            break

def ResizeEventHandler(self, msg) -> "VOID":
    pPacket = SNtlPLEventResize(msg.pData)
    LocateComponent(pPacket.iWidht, pPacket.iHeight)

def KeyboardDownHandler(self, uiKeyData) -> "int":
    pData = uiKeyData

    if pData.uiChar == NTL_KEY_ESCAPE:
        if m_pFlashCredit.IsVisible():
            m_pFlashCredit.Unload()
            m_pFlashCredit.Show(False)
            m_pFrame.Show(True)

    return True
