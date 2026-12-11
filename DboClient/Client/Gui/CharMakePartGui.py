# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/CharMakePartGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/CharMakePartGui.cpp` (725 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from CharMakePartGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from NtlStringUtil import *  # noqa: F403 (it is fine)

# share
from NtlCharacter import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from CharStageState import *  # noqa: F403 (it is fine)
from CharCreateGui import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    for i in range(0, dNUM_LEFT_RIGHT_BUTTONS):
        m_aptAttributeDisplay[i] = None

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self, pCreateGui) -> "RwBool":
    NTL_FUNCTION( "CCharMakePartGui::Create" )

    if not CNtlPLGui.Create("", "gui\\CharMakePart.srf", "gui\\CharMakePart.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    rect: "CRectangle" = None

    # Create GUI의 포인터를 보관
    m_pCreateGui = pCreateGui

    # 배경 상단
    m_Background.SetType(CWindowby3.WT_HORIZONTAL)
    m_Background.SetSurface(0, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CharMakePart.srf", "srfBackgroundUp" ))
    m_Background.SetSurface(1, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CharMakePart.srf", "srfBackgroundCenter" ))
    m_Background.SetSurface(2, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CharMakePart.srf", "srfBackgroundBottom" ))
    m_Background.SetSize(222, 605)


    rect.SetRect(52, 6, 172, 26)
    m_pTitleStatic = NTL_NEW gui.CStaticBox(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_LEFT)
    m_pTitleStatic.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pTitleStatic.SetText(GetDisplayStringManager().GetString("DST_LOBBY_CHARACTER_ATTRIBUTE"))


    # 종족 버튼
    pRaceDisplay = NTL_NEW sDISPLAY_RACE_BUTTONS
    m_aptAttributeDisplay[ATTIRIBUTE_RACE] = pRaceDisplay

    rect.SetRect(64, 42, 164, 56)
    pRaceDisplay.pAttributeName = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER )
    pRaceDisplay.pAttributeName.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    pRaceDisplay.pAttributeName.SetText(GetDisplayStringManager().GetString("DST_LOBBY_RACE"))
    pRaceDisplay.pAttributeName.Enable(False)

    pRaceDisplay.pRaceButton[RACE_HUMAN] = (gui.CButton*)GetComponent("btnHuman")
    pRaceDisplay.pRaceButton[RACE_NAMEK] = (gui.CButton*)GetComponent("btnNamek")
    pRaceDisplay.pRaceButton[RACE_MAJIN] = (gui.CButton*)GetComponent("btnMajin")

    pRaceDisplay.pRaceButton[RACE_HUMAN].SetToolTip(Logic_GetPlayerRaceName(RACE_HUMAN))
    pRaceDisplay.pRaceButton[RACE_NAMEK].SetToolTip(Logic_GetPlayerRaceName(RACE_NAMEK))
    pRaceDisplay.pRaceButton[RACE_MAJIN].SetToolTip(Logic_GetPlayerRaceName(RACE_MAJIN))

    for i in range(0, RACE_COUNT):
        pRaceDisplay.slotButton[i]
        = pRaceDisplay.pRaceButton[i].SigClicked().Connect(self, CCharMakePartGui.OnClick_RaceButton)

    pRaceDisplay.srfSelect.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "CharMakePart.srf", "srfSelect" ))


    # 클래스 버튼
    pClassDisplay = NTL_NEW sDISPLAY_CLASS_BUTTONS
    m_aptAttributeDisplay[ATTIRIBUTE_CLASS] = pClassDisplay

    rect.SetRect(64, 131, 164, 145)
    pClassDisplay.pAttributeName = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER )
    pClassDisplay.pAttributeName.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    pClassDisplay.pAttributeName.SetText(GetDisplayStringManager().GetString("DST_LOBBY_CLASS"))
    pClassDisplay.pAttributeName.Enable(False)

    pClassDisplay.pClassButton[DEFAULT_CLASS_HUMAN_FIGHTER]= (gui.CButton*)GetComponent("btnHumanFighter")
    pClassDisplay.pClassButton[DEFAULT_CLASS_HUMAN_MYSTIC] = (gui.CButton*)GetComponent("btnHumanMystic")
    pClassDisplay.pClassButton[DEFAULT_CLASS_HUMAN_ENGINEER] = (gui.CButton*)GetComponent("btnHumanEngineer")
    pClassDisplay.pClassButton[DEFAULT_CLASS_HUMAN_ENGINEER].Enable(False)
    pClassDisplay.pClassButton[DEFAULT_CLASS_HUMAN_ENGINEER].ClickEnable(False)
    pClassDisplay.pClassButton[DEFAULT_CLASS_HUMAN_ENGINEER].Show(False)
    pClassDisplay.pClassButton[DEFAULT_CLASS_NAMEK_FIGHTER]= (gui.CButton*)GetComponent("btnNamekFighter")
    pClassDisplay.pClassButton[DEFAULT_CLASS_NAMEK_MYSTIC] = (gui.CButton*)GetComponent("btnNamekMystic")
    pClassDisplay.pClassButton[DEFAULT_CLASS_MAJIN_MIGHTY] = (gui.CButton*)GetComponent("btnMajinMighty")
    pClassDisplay.pClassButton[DEFAULT_CLASS_MAJIN_WONDER] = (gui.CButton*)GetComponent("btnMajinWonder")

    pClassDisplay.pClassButton[DEFAULT_CLASS_HUMAN_FIGHTER].SetToolTip( GetDisplayStringManager().GetString("DST_HUMAN_FIGHTER") )
    pClassDisplay.pClassButton[DEFAULT_CLASS_HUMAN_MYSTIC] .SetToolTip( GetDisplayStringManager().GetString("DST_HUMAN_MYSTIC") )
    pClassDisplay.pClassButton[DEFAULT_CLASS_HUMAN_ENGINEER].SetToolTip(GetDisplayStringManager().GetString("DST_ENGINEER"))
    pClassDisplay.pClassButton[DEFAULT_CLASS_NAMEK_FIGHTER].SetToolTip( GetDisplayStringManager().GetString("DST_NAMEK_FIGHTER") )
    pClassDisplay.pClassButton[DEFAULT_CLASS_NAMEK_MYSTIC] .SetToolTip( GetDisplayStringManager().GetString("DST_NAMEK_MYSTIC") )
    pClassDisplay.pClassButton[DEFAULT_CLASS_MAJIN_MIGHTY] .SetToolTip( GetDisplayStringManager().GetString("DST_MIGHTY_MAJIN") )
    pClassDisplay.pClassButton[DEFAULT_CLASS_MAJIN_WONDER] .SetToolTip( GetDisplayStringManager().GetString("DST_WONDER_MAJIN") )

    for i in range(0, NUM_DEFAULT_CLASS):
        pClassDisplay.slotButton[i] = pClassDisplay.pClassButton[i].SigClicked().Connect(self, CCharMakePartGui.OnClick_ClassButton)

    pClassDisplay.srfSelect.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "CharMakePart.srf", "srfSelect" ))


    # 성별 버튼
    pSexDisplay = NTL_NEW sDISPLAY_SEX_BUTTONS
    m_aptAttributeDisplay[ATTIRIBUTE_SEX] = pSexDisplay

    rect.SetRect(64, 217, 164, 231)
    pClassDisplay.pAttributeName = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER )
    pClassDisplay.pAttributeName.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    pClassDisplay.pAttributeName.SetText(GetDisplayStringManager().GetString("DST_LOBBY_GENDER"))
    pClassDisplay.pAttributeName.Enable(False)

    pSexDisplay.pSexButton[GENDER_MALE] = (gui.CButton*)GetComponent("btnMale")
    pSexDisplay.pSexButton[GENDER_FEMALE] = (gui.CButton*)GetComponent("btnFemale")

    pSexDisplay.pSexButton[GENDER_MALE] .SetToolTip( GetDisplayStringManager().GetString("DST_AVATAR_SEX_MALE") )
    pSexDisplay.pSexButton[GENDER_FEMALE] .SetToolTip( GetDisplayStringManager().GetString("DST_AVATAR_SEX_FEMALE") )

    for i in range(0, dNUM_SEX):
        pSexDisplay.slotButton[i]
        = pSexDisplay.pSexButton[i].SigClicked().Connect(self, CCharMakePartGui.OnClick_SexButton)

    pSexDisplay.srfSelect.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "CharMakePart.srf", "srfSelect" ))


    # 머리, 머리색, 얼굴, 피부색
    iStartLeftRightY = 327
    for i in range(ATTIRIBUTE_HAIR, ATTIRIBUTE_NUM):
        pDisplayLR = NTL_NEW sDISPLAY_LEFT_RIGHT_BUTTONS
        m_aptAttributeDisplay[i] = pDisplayLR

        # 왼쪽 버튼
        rect.SetRectWH(35, iStartLeftRightY, 20, 20)
        pDisplayLR.pLeftButton = (gui.CButton*) NTL_NEW gui.CButton(rect, "", GetNtlGuiManager().GetSurfaceManager().GetSurface( "CharMakePart.srf", "srfLeftBtnUp" ), GetNtlGuiManager().GetSurfaceManager().GetSurface( "CharMakePart.srf", "srfLeftBtnDown" ), GetNtlGuiManager().GetSurfaceManager().GetSurface( "CharMakePart.srf", "srfLeftBtnDis" ), GetNtlGuiManager().GetSurfaceManager().GetSurface( "CharMakePart.srf", "srfLeftBtnFoc" ), NTL_BUTTON_UP_COLOR, NTL_BUTTON_DOWN_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_UP_COLOR, GUI_BUTTON_DOWN_COORD_X, GUI_BUTTON_DOWN_COORD_Y, m_pThis, GetNtlGuiManager().GetSurfaceManager() )
        pDisplayLR.m_slotLeftButton = pDisplayLR.pLeftButton.SigClicked().Connect(self, CCharMakePartGui.OnClick_LeftButton)

        # 오른쪽 버튼
        rect.SetRectWH(168, iStartLeftRightY, 20, 20)
        pDisplayLR.pRightButton = (gui.CButton*) NTL_NEW gui.CButton(rect, "", GetNtlGuiManager().GetSurfaceManager().GetSurface( "CharMakePart.srf", "srfRightBtnUp" ), GetNtlGuiManager().GetSurfaceManager().GetSurface( "CharMakePart.srf", "srfRightBtnDown" ), GetNtlGuiManager().GetSurfaceManager().GetSurface( "CharMakePart.srf", "srfRightBtnDis" ), GetNtlGuiManager().GetSurfaceManager().GetSurface( "CharMakePart.srf", "srfRightBtnFoc" ), NTL_BUTTON_UP_COLOR, NTL_BUTTON_DOWN_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_UP_COLOR, GUI_BUTTON_DOWN_COORD_X, GUI_BUTTON_DOWN_COORD_Y, m_pThis, GetNtlGuiManager().GetSurfaceManager() )
        pDisplayLR.m_slotRightButton = pDisplayLR.pRightButton.SigClicked().Connect(self, CCharMakePartGui.OnClick_RightButton)

        # 속성 이름
        rect.SetRectWH(64, iStartLeftRightY + 3, 100, 14)
        pDisplayLR.pAttributeName = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER )
        pDisplayLR.pAttributeName.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)

        if i == ATTIRIBUTE_HAIR:
            pDisplayLR.pAttributeName.SetText(GetDisplayStringManager().GetString("DST_LOBBY_HAIR"))
        elif i == ATTIRIBUTE_HAIR_COLOR:
            pDisplayLR.pAttributeName.SetText(GetDisplayStringManager().GetString("DST_LOBBY_HAIRCOLOR"))
        elif i == ATTIRIBUTE_FACE:
            pDisplayLR.pAttributeName.SetText(GetDisplayStringManager().GetString("DST_LOBBY_FACE"))
        elif i == ATTIRIBUTE_SKIN:
            pDisplayLR.pAttributeName.SetText(GetDisplayStringManager().GetString("DST_LOBBY_SKIN"))

        pDisplayLR.pAttributeName.Enable(False)

        # 배경바
        pDisplayLR.srfBackground.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "CharMakePart.srf", "srfLeftRightBackground" ))
        pDisplayLR.srfBackground.SetPositionfromParent(49, iStartLeftRightY + 1)

        iStartLeftRightY += 46

    # 자동 선택 버튼
    m_pRendomButton = (gui.CButton*)GetComponent("btnRendom")
    m_pRendomButton.SetText( GetDisplayStringManager().GetString("DST_LOBBY_RANDOM_CHOICE") )
    m_slotRendomButton = m_pRendomButton.SigClicked().Connect(self, CCharMakePartGui.OnClick_RendomButton)


    # default value
    m_atAttributeChar[ATTIRIBUTE_RACE].byMaxValue = RACE_COUNT
    m_atAttributeChar[ATTIRIBUTE_HAIR].byMaxValue = DBO_CHAR_HAIR_SHAPE_COUNT
    m_atAttributeChar[ATTIRIBUTE_HAIR_COLOR].byMaxValue = DBO_CHAR_HAIR_COLOR_COUNT
    m_atAttributeChar[ATTIRIBUTE_FACE].byMaxValue = DBO_CHAR_FACE_SHAPE_COUNT
    m_atAttributeChar[ATTIRIBUTE_SKIN].byMaxValue = DBO_CHAR_SKIN_COLOR_COUNT


    # sig
    m_slotMove = m_pThis.SigMove().Connect(self, CCharMakePartGui.OnMove )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CCharMakePartGui.OnPaint )
    m_slotPostPaint = m_pRendomButton.SigPaint().Connect( self, CCharMakePartGui.OnPostPaint )

    LinkMsg(g_EventCharStageStateEnter)
    LinkMsg(g_EventLobbyMessage)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CCharMakePartGui::Destroy")

    for i in range(0, ATTIRIBUTE_NUM):
        NTL_DELETE(m_aptAttributeDisplay[i])


    UnLinkMsg(g_EventCharStageStateEnter)
    UnLinkMsg(g_EventLobbyMessage)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def SetPosition(self, iXPos, iYPos) -> "VOID":
    m_pThis.SetPosition(iXPos, iYPos)

    iStartX = iXPos
    iStartY = iYPos

    m_Background.SetPosition(iStartX, iStartY)

def EnableButtons(self, bEnable) -> "VOID":
    for i in range(0, ATTIRIBUTE_NUM):
        m_aptAttributeDisplay[i].Enable(bEnable)

    m_pRendomButton.ClickEnable(bEnable)

def UpdateAttribute(self) -> "VOID":
    match m_atAttributeChar[ATTIRIBUTE_RACE].byValue:
        case RACE_HUMAN:
            m_atAttributeChar[ATTIRIBUTE_SEX].byMaxValue = dNUM_SEX
            m_atAttributeChar[ATTIRIBUTE_CLASS].byMaxValue = dNUM_HUMAN_DEFAULT_CLASS
            break
        case RACE_NAMEK:
            m_atAttributeChar[ATTIRIBUTE_SEX].byMaxValue = 0  # 성별이 없다
            m_atAttributeChar[ATTIRIBUTE_CLASS].byMaxValue = dNUM_NAMEK_DEFAULT_CLASS
            break
        case RACE_MAJIN:
            m_atAttributeChar[ATTIRIBUTE_SEX].byMaxValue = dNUM_SEX
            m_atAttributeChar[ATTIRIBUTE_CLASS].byMaxValue = dNUM_MAJIN_DEFAULT_CLASS
            break
        case _:
            NTL_ASSERT(False, "CCharMakePartGui::UpdateAttribute, Invalid race type : " << m_atAttributeChar[ATTIRIBUTE_RACE].byValue)
            return

    # 기본값
    for i in range(ATTIRIBUTE_CLASS, ATTIRIBUTE_NUM):
        m_atAttributeChar[i].Select(0)
        m_atAttributeChar[i].byPostValue = 0

    # 종족별 기본 클래스 보여주기
    pDisplay = sDISPLAY_CLASS_BUTTONS( m_aptAttributeDisplay[ATTIRIBUTE_CLASS] )
    pDisplay.ActivateClass(m_atAttributeChar[ATTIRIBUTE_RACE].byValue)

    # 리스트가 바뀌면 모델은 정지한 상태로 정면을 바라보나
    CDboEventGenerator.LobbyEvent(LMT_ROTATION_FOREWARD)

def SetAttribute(self, byAttribute, byIndex) -> "VOID":
    m_atAttributeChar[byAttribute].Select(byIndex)


    if byAttribute == ATTIRIBUTE_RACE:
        UpdateAttribute()
        ChangeModel(True)
    else:
        ChangeModel(False)


    # Determine whether button is used
    CheckEnableButton()

def CheckEnableButton(self) -> "VOID":
    # 종족 비활성화 여부 판단
    pDisplayRace = sDISPLAY_RACE_BUTTONS( m_aptAttributeDisplay[ATTIRIBUTE_RACE] )
    for i in range(0, DBO_ALLOWED_FUNC_FOR_DEV_COUNT):
        if GetDboGlobal().HaveFunction(i):
            pDisplayRace.pRaceButton[i].Show(True)
        else:
            pDisplayRace.pRaceButton[i].Show(False)


    for i in range(0, ATTIRIBUTE_NUM):
        m_aptAttributeDisplay[i].Enable(True)


    match m_atAttributeChar[ATTIRIBUTE_RACE].byValue:
        case RACE_HUMAN:
            if m_atAttributeChar[ATTIRIBUTE_SEX].byValue == GENDER_MALE:
                if m_atAttributeChar[ATTIRIBUTE_HAIR].byValue == 1:
                    # 휴먼 대머리는 머리색을 선택할 수 없다
                    m_aptAttributeDisplay[ATTIRIBUTE_HAIR_COLOR].Enable(False)
                elif m_atAttributeChar[ATTIRIBUTE_HAIR].byPostValue == 1 and m_atAttributeChar[ATTIRIBUTE_HAIR].byPostValue != m_atAttributeChar[ATTIRIBUTE_HAIR].byValue:
                    # 대머리였다
                    m_aptAttributeDisplay[ATTIRIBUTE_HAIR_COLOR].Enable(True)
                    m_atAttributeChar[ATTIRIBUTE_HAIR_COLOR].Select( m_atAttributeChar[ATTIRIBUTE_HAIR_COLOR].byValue )
                else:
                    for i in range(0, ATTIRIBUTE_NUM):
                        m_aptAttributeDisplay[i].Enable(True)
            else:
                for i in range(0, ATTIRIBUTE_NUM):
                    m_aptAttributeDisplay[i].Enable(True)

                # 남자로 선택되어 있을 때 대머리였을지도 모르기에 다시 설정
                m_atAttributeChar[ATTIRIBUTE_HAIR_COLOR].Select( m_atAttributeChar[ATTIRIBUTE_HAIR_COLOR].byValue )
            break
        case RACE_NAMEK:
            # 나메크인의 경우 성별, 머리색을 고를 수 없다
            m_aptAttributeDisplay[ATTIRIBUTE_SEX].Enable(False)
            m_aptAttributeDisplay[ATTIRIBUTE_HAIR_COLOR].Enable(False)
            break
        case RACE_MAJIN:
            # 마인의 경우 머리색을 고를 수 없다
            m_aptAttributeDisplay[ATTIRIBUTE_HAIR_COLOR].Enable(False)
            break
        case _:
            NTL_ASSERT(False, "CCharMakePartGui::CheckEnableButton, Invalid race index : " << m_atAttributeChar[ATTIRIBUTE_RACE].byValue )

def ChangeModel(self, bSetDefaultCamera) -> "VOID":
    RwUInt8 byGender, byClass

    if m_atAttributeChar[ATTIRIBUTE_RACE].byValue == RACE_NAMEK or m_atAttributeChar[ATTIRIBUTE_RACE].byValue == RACE_MAJIN:
        # The skin color and hair color of Namekin and Majin are the same
        m_atAttributeChar[ATTIRIBUTE_HAIR_COLOR].byValue = m_atAttributeChar[ATTIRIBUTE_SKIN].byValue

    byClass = ConverIndexToClass( m_atAttributeChar[ATTIRIBUTE_CLASS].byValue )
    byGender = ConverIndexToGenderbyRace( m_atAttributeChar[ATTIRIBUTE_RACE].byValue )

    # +1 : Model indexes start at 1
    CDboEventGenerator.CharMaking(bSetDefaultCamera, m_atAttributeChar[ATTIRIBUTE_RACE].byValue, byClass, m_atAttributeChar[ATTIRIBUTE_HAIR].byValue + 1, m_atAttributeChar[ATTIRIBUTE_HAIR_COLOR].byValue + 1, m_atAttributeChar[ATTIRIBUTE_FACE].byValue + 1, m_atAttributeChar[ATTIRIBUTE_SKIN].byValue + 1, byGender)

def CreateCharacter(self) -> "VOID":
    if GetCharStageState().GetCurrentState() != CHAR_STATE_MAKE_IDLE:
        return

    pwcNameText = m_pCreateGui.GetInputText()

    if False == Logic_IsUsableCharacterName_with_WarningMessage(pwcNameText):
        return


    RwUInt8 byGender, byClass

    byClass = ConverIndexToClass(m_atAttributeChar[ATTIRIBUTE_CLASS].byValue)
    byGender = ConverIndexToGenderbyRace(m_atAttributeChar[ATTIRIBUTE_RACE].byValue)

    # +1 : 모델 인덱스가 1부터 시작하는 것도 있다
    GetDboGlobal().GetLobbyPacketGenerator().SendCharAddReq(pwcNameText, m_atAttributeChar[ATTIRIBUTE_RACE].byValue, byClass, byGender, m_atAttributeChar[ATTIRIBUTE_FACE].byValue + 1, m_atAttributeChar[ATTIRIBUTE_HAIR].byValue + 1, m_atAttributeChar[ATTIRIBUTE_HAIR_COLOR].byValue + 1, m_atAttributeChar[ATTIRIBUTE_SKIN].byValue + 1, 0)

    GetCharStageState().ChangeState(CHAR_STATE_MAKE_REQUEST)

def OnClick_RaceButton(self, pComponent) -> "VOID":
    if GetCharStageState().GetCurrentState() != CHAR_STATE_MAKE_IDLE:
        return

    pDisplay = sDISPLAY_RACE_BUTTONS( m_aptAttributeDisplay[ATTIRIBUTE_RACE] )

    for i in range(0, RACE_COUNT):
        if pDisplay.pRaceButton[i] == pComponent:
            SetAttribute(ATTIRIBUTE_RACE, i)
            break

def OnClick_ClassButton(self, pComponent) -> "VOID":
    if GetCharStageState().GetCurrentState() != CHAR_STATE_MAKE_IDLE:
        return

    pDisplay = sDISPLAY_CLASS_BUTTONS( m_aptAttributeDisplay[ATTIRIBUTE_CLASS] )
    it = pDisplay.listActiveClass.begin()

    while True:  # was: for(RwUInt8 i = 0 ; i < pDisplay->listActiveClass.size() ; ++i, ++it)  TODO(snake): figure out what this loop does
        if *it == pComponent:
            SetAttribute(ATTIRIBUTE_CLASS, i)
            break

def OnClick_SexButton(self, pComponent) -> "VOID":
    if GetCharStageState().GetCurrentState() != CHAR_STATE_MAKE_IDLE:
        return

    pDisplay = sDISPLAY_SEX_BUTTONS( m_aptAttributeDisplay[ATTIRIBUTE_SEX] )

    for i in range(0, dNUM_SEX):
        if pDisplay.pSexButton[i] == pComponent:
            SetAttribute(ATTIRIBUTE_SEX, i)
            break

def OnClick_LeftButton(self, pComponent) -> "VOID":
    if GetCharStageState().GetCurrentState() != CHAR_STATE_MAKE_IDLE:
        return

    for i in range(0, ATTIRIBUTE_NUM):
        pDisplayLR = sDISPLAY_LEFT_RIGHT_BUTTONS( m_aptAttributeDisplay[i] )
        if pDisplayLR.pLeftButton == pComponent:
            if m_atAttributeChar[i].byValue > 0:
                SetAttribute(i, m_atAttributeChar[i].byValue - 1)
            else:
                SetAttribute(i, m_atAttributeChar[i].GetMaxValue() - 1)

            break

def OnClick_RightButton(self, pComponent) -> "VOID":
    if GetCharStageState().GetCurrentState() != CHAR_STATE_MAKE_IDLE:
        return

    for i in range(0, ATTIRIBUTE_NUM):
        pDisplayLR = sDISPLAY_LEFT_RIGHT_BUTTONS( m_aptAttributeDisplay[i] )
        if pDisplayLR.pRightButton == pComponent:
            if m_atAttributeChar[i].byValue < m_atAttributeChar[i].GetMaxValue() - 1:
                SetAttribute(i, m_atAttributeChar[i].byValue + 1)
            else:
                SetAttribute(i, 0)

            break

def OnClick_RendomButton(self, pComponent) -> "VOID":
    if GetCharStageState().GetCurrentState() != CHAR_STATE_MAKE_IDLE:
        return

    # 랜덤값 얻어오기
    m_atAttributeChar[ATTIRIBUTE_HAIR] .Select(NtlRandomNumber(0, DBO_CHAR_HAIR_SHAPE_COUNT - 1))
    m_atAttributeChar[ATTIRIBUTE_HAIR_COLOR].Select(NtlRandomNumber(0, DBO_CHAR_HAIR_COLOR_COUNT - 1))
    m_atAttributeChar[ATTIRIBUTE_FACE] .Select(NtlRandomNumber(0, DBO_CHAR_FACE_SHAPE_COUNT - 1))
    m_atAttributeChar[ATTIRIBUTE_SKIN] .Select(NtlRandomNumber(0, DBO_CHAR_SKIN_COLOR_COUNT - 1))

    CheckEnableButton()

    # 실제 모델 바꾸기
    ChangeModel(False)

def ConverIndexToClass(self, byIndex) -> "RwUInt8":
    match m_atAttributeChar[ATTIRIBUTE_RACE].byValue:
        case RACE_HUMAN:
            match byIndex:
                case 0:
                    return PC_CLASS_HUMAN_FIGHTER
                case 1:
                    return PC_CLASS_HUMAN_MYSTIC
                case 2:
                    return PC_CLASS_HUMAN_ENGINEER
        case RACE_NAMEK:
            match byIndex:
                case 0:
                    return PC_CLASS_NAMEK_FIGHTER
                case 1:
                    return PC_CLASS_NAMEK_MYSTIC
        case RACE_MAJIN:
            match byIndex:
                case 0:
                    return PC_CLASS_MIGHTY_MAJIN
                case 1:
                    return PC_CLASS_WONDER_MAJIN

    NTL_ASSERT(False, "CCharMakePartGui::ConverIndexToClass, Invalid class " << byIndex)
    return RACE_UNKNOWN

def ConverIndexToGenderbyRace(self, iRace) -> "RwUInt8":
    byGender = INVALID_BYTE

    match iRace:
        case RACE_HUMAN:
            byGender = m_atAttributeChar[ATTIRIBUTE_SEX].byValue
            break
        case RACE_NAMEK:
            byGender = GENDER_ONE_SEX
            break
        case RACE_MAJIN:
            byGender = m_atAttributeChar[ATTIRIBUTE_SEX].byValue
            break
        case _:
            NTL_ASSERT(False, "CCharMakePartGui::ConverIndexToGenderbyRace, Invalid race : " << iRace)
            break

    return byGender

def OnMove(self, iOldX, iOldY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    for i in range(0, ATTIRIBUTE_NUM):
        m_aptAttributeDisplay[i].OnMove(rtScreen.left, rtScreen.top)

def OnPaint(self) -> "VOID":
    m_Background.Render()

    for i in range(0, ATTIRIBUTE_NUM):
        m_aptAttributeDisplay[i].Render()

def OnPostPaint(self) -> "VOID":
    for i in range(0, ATTIRIBUTE_NUM):
        # 나메크 일 때는 성별의 선택사항을 표시하지 않는다
        if m_atAttributeChar[ATTIRIBUTE_RACE].byValue == RACE_NAMEK:
            if ATTIRIBUTE_SEX == i:
                continue

        m_aptAttributeDisplay[i].PostRender( m_atAttributeChar[i].byValue )

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CCharMakePartGui::HandleEvents")

    if msg.Id == g_EventCharStageStateEnter:
        pEvent = SDboEventCharStageStateEnter( msg.pData )

        if GENDER_UNKNOWN == m_atAttributeChar[ATTIRIBUTE_SEX].byValue:
            EnableButtons(False)
        elif pEvent.byState == CHAR_STATE_MAKE_IDLE:
            EnableButtons(True)
        else:
            EnableButtons(False)


        if pEvent.byState == CHAR_STATE_MAKE_ENTER:
            m_atAttributeChar[ATTIRIBUTE_SEX].byValue = GENDER_UNKNOWN

            # 종족 비활성화 여부 판단
            for i in range(0, DBO_ALLOWED_FUNC_FOR_DEV_COUNT):
                if GetDboGlobal().HaveFunction(i):
                    m_atAttributeChar[ATTIRIBUTE_RACE].byValue = i

                    if RACE_NAMEK == i:
                        m_atAttributeChar[ATTIRIBUTE_SEX].byValue = GENDER_ONE_SEX
                    else:
                        m_atAttributeChar[ATTIRIBUTE_SEX].byValue = GENDER_MALE

                    break

            if GENDER_UNKNOWN == m_atAttributeChar[ATTIRIBUTE_SEX].byValue:
                # 서버에서 모든 종족을 만들 수 없게 만든 경우이다
                EnableButtons(False)
                NTL_RETURNVOID()

            UpdateAttribute()
            CheckEnableButton()
            ChangeModel(True)
    elif msg.Id == g_EventLobbyMessage:
        pEvent = SDboEventLobbyMessage( msg.pData )

        if pEvent.byMessage == LMT_CREATE_CHARACTER:
            CreateCharacter()

    NTL_RETURNVOID()
