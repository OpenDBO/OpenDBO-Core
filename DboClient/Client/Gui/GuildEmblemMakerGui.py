# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/GuildEmblemMakerGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/GuildEmblemMakerGui.cpp` (678 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from GuildEmblemMakerGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEmblemMaker import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGuild import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)

# dbo
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)


dEMBLEM_STUFF_START_X = (52)
dEMBLEM_STUFF_START_Y = (77)
dEMBLEM_STUFF_SIZE = (32)
dEMBLEM_STUFF_COLUMN_GAP = (9)
dEMBLEM_STUFF_ROW_GAP = (8)

dPALETTE_START_X = (98)
dPALETTE_START_Y = (204)
dPALETTE_SIZE = (16)
dPALETTE_GAP = (3)

dSLOTSTUFF_TYPE_PALETTE = NUM_EMBLEMTYPE
dSLOTSTUFF_TYPE_INAVLID = 0xff



def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    ,m_bUpdateEmblem(True)
,m_bStuffFocus(False)
,m_byCurStuffRow(INVALID_BYTE)
,m_byPaletteFocus(INVALID_BYTE)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION( "CGuildEmblemMakerGui::Create" )

    if not CNtlPLGui.Create("gui\\GuildEmblemMaker.rsr", "gui\\GuildEmblemMaker.srf", "gui\\GuildEmblemMaker.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    m_pTitle = (gui.CStaticBox*)GetComponent("stbTitle")
    m_pExplain = (gui.CStaticBox*)GetComponent("stbExplain")
    m_pExplain2 = (gui.CStaticBox*)GetComponent("stbExplain2")

    m_pstbColorExplain = (gui.CStaticBox*)GetComponent("stbColorExplain")

    m_pTitle.SetText(GetDisplayStringManager().GetString("DST_GUILD_EMBLEM_TITLE"))
    m_pExplain.SetText(GetDisplayStringManager().GetString("DST_GUILD_EMBLEM_EXPLAIN_1"))
    m_pExplain2.SetText(GetDisplayStringManager().GetString("DST_GUILD_EMBLEM_EXPLAIN_2"))
    m_pstbColorExplain.SetText(GetDisplayStringManager().GetString("DST_GUILD_SETUP_EMBLEM_COLOR"))

    m_pLeftAButton = (gui.CButton*)GetComponent("btnLeftAType")
    m_pLeftBButton = (gui.CButton*)GetComponent("btnLeftBType")
    m_pRightAButton = (gui.CButton*)GetComponent("btnRightAType")
    m_pRightBButton = (gui.CButton*)GetComponent("btnRightBType")

    m_pbtnMarkColor = (gui.CButton*)GetComponent("btnMarkColor")
    m_pbtnFrameColor = (gui.CButton*)GetComponent("btnFrameColor")
    m_pbtnBackgroundColor = (gui.CButton*)GetComponent("btnBackgroundColor")

    m_pExitButton = (gui.CButton*)GetComponent("btnExit")
    m_pOKButton = (gui.CButton*)GetComponent("btnOK")
    m_pCancelButton = (gui.CButton*)GetComponent("btnCancel")

    m_pOKButton.SetText(GetDisplayStringManager().GetString("DST_LOBBY_OK"))
    m_pCancelButton.SetText(GetDisplayStringManager().GetString("DST_LOBBY_CANCLE2"))

    # 재료 텍스처의 서페이스
    iStuffX = dEMBLEM_STUFF_START_X
    iStuffY = dEMBLEM_STUFF_START_Y
    for i in range(0, dSTUFF_TEXTURE_ROW):
        for k in range(0, dSTUFF_TEXTURE_COLUMN):
            m_StuffSlot[i][k].srfStuff.SetPositionfromParent(iStuffX, iStuffY)
            m_StuffSlot[i][k].srfStuff.SetSize(dEMBLEM_STUFF_SIZE, dEMBLEM_STUFF_SIZE)
            iStuffX += dEMBLEM_STUFF_COLUMN_GAP + dEMBLEM_STUFF_SIZE

        iStuffX = dEMBLEM_STUFF_START_X
        iStuffY += dEMBLEM_STUFF_ROW_GAP + dEMBLEM_STUFF_SIZE

    # 팔레트 영역
    iPaletteX = dPALETTE_START_X
    iPaletteY = dPALETTE_START_Y
    for i in range(0, dPALETTE_ROW):
        for k in range(0, dPALETTE_COLUMN):
            m_rtPalette[i*dPALETTE_COLUMN + k].SetRectWH(iPaletteX, iPaletteY, dPALETTE_SIZE, dPALETTE_SIZE)
            iPaletteX += dPALETTE_GAP + dPALETTE_SIZE

        iPaletteX = dPALETTE_START_X
        iPaletteY += dPALETTE_GAP + dPALETTE_SIZE

    # 셀렉트 & 포커스 서페이스
    for i in range(0, dSTUFF_TEXTURE_ROW):
        m_srfEmblemSelect[i].SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GuildEmblemMaker.srf", "srfSelectEmblem" ) )

    m_srfEmblemFocus.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GuildEmblemMaker.srf", "srfSelectEmblem" ) )
    m_srfPaletteFocus.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GuildEmblemMaker.srf", "srfSelectColor" ) )

    # Emblem 구성 요소
    m_pEmblemFactor = NTL_NEW sEmblemFactor

    # 재료 텍스처 리스트 초기화
    m_mapStuffTypeA = GetEmblemMaker().GetStuffList(EMBLEMTYPE_A)
    m_mapStuffTypeB = GetEmblemMaker().GetStuffList(EMBLEMTYPE_B)

    if m_mapStuffTypeA.size() > 0:
        SetTextureStuff(EMBLEMTYPE_A, m_mapStuffTypeA.begin().second)

    if m_mapStuffTypeB.size() > 0:
        SetTextureStuff(EMBLEMTYPE_B, m_mapStuffTypeB.begin().second)

    m_MouseInfo.bySlotType = dSLOTSTUFF_TYPE_INAVLID
    m_MouseInfo.bySlotIndex = INVALID_BYTE

    for i in range(0, dSTUFF_TEXTURE_ROW):
        m_StuffSelect[i].bySelectStuffIndex = INVALID_INDEX


    m_slotLeftAButton = m_pLeftAButton.SigClicked().Connect(self, CGuildEmblemMakerGui.OnClicked_LeftAButton)
    m_slotLeftBButton = m_pLeftBButton.SigClicked().Connect(self, CGuildEmblemMakerGui.OnClicked_LeftBButton)
    m_slotRightAButton = m_pRightAButton.SigClicked().Connect(self, CGuildEmblemMakerGui.OnClicked_RightAButton)
    m_slotRightBButton = m_pRightBButton.SigClicked().Connect(self, CGuildEmblemMakerGui.OnClicked_RightBButton)

    m_slotMarkColorButton = m_pbtnMarkColor.SigClicked().Connect(self, CGuildEmblemMakerGui.OnClicked_MarkColorButton)
    m_slotFrameColorButton = m_pbtnFrameColor.SigClicked().Connect(self, CGuildEmblemMakerGui.OnClicked_FrameColorButton)
    m_slotBackgroundColorButton = m_pbtnBackgroundColor.SigClicked().Connect(self, CGuildEmblemMakerGui.OnClicked_BackgroundColorButton)

    m_slotExitButton = m_pExitButton.SigClicked().Connect(self, CGuildEmblemMakerGui.OnClicked_CancelButton)
    m_slotOKButton = m_pOKButton.SigClicked().Connect(self, CGuildEmblemMakerGui.OnClicked_OKButton)
    m_slotCancelButton = m_pCancelButton.SigClicked().Connect(self, CGuildEmblemMakerGui.OnClicked_CancelButton)

    # Link updatebefore
    GetNtlGuiManager().AddUpdateBeforeFunc( self )

    m_slotMouseDown = m_pThis.SigMouseDown().Connect( self, CGuildEmblemMakerGui.OnMouseDown )
    m_slotMouseUp = m_pThis.SigMouseUp().Connect( self, CGuildEmblemMakerGui.OnMouseUp )
    m_slotMove = m_pThis.SigMove().Connect( self, CGuildEmblemMakerGui.OnMove )
    m_slotMouseMove = m_pThis.SigMouseMove().Connect( self, CGuildEmblemMakerGui.OnMouseMove )
    m_slotMouseLeave = m_pThis.SigMouseLeave().Connect( self, CGuildEmblemMakerGui.OnMouseLeave )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CGuildEmblemMakerGui.OnPaint )
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect( self, CGuildEmblemMakerGui.OnCaptureMouseDown )

    LinkMsg(g_EventPostDialog)

    Show(True)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CGuildEmblemMakerGui::Destroy")

    for i in range(0, dSTUFF_TEXTURE_ROW):
        for k in range(0, dSTUFF_TEXTURE_COLUMN):
            Logic_DeleteTexture( m_StuffSlot[i][k].srfStuff.GetTexture() )

    if not m_strEmblemTextureName.empty():
        GetEmblemMaker().DestoyEmblem( m_strEmblemTextureName.c_str() )
        m_strEmblemTextureName.clear()

    NTL_DELETE(m_pEmblemFactor)

    # Unlink updatebefore
    GetNtlGuiManager().RemoveUpdateBeforeFunc( self )

    UnLinkMsg(g_EventPostDialog)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def UpdateBeforeCamera(self, fElapsed) -> "VOID":
    if not m_bUpdateEmblem:
        return

    if not m_strEmblemTextureName.empty():
        GetEmblemMaker().DestoyEmblem( m_strEmblemTextureName.c_str() )
        m_strEmblemTextureName.clear()

    m_srfEmblem.UnsetTexture()

    pEmblemTexture = GetEmblemMaker().CreateEmblem(m_pEmblemFactor)
    if pEmblemTexture:
        m_strEmblemTextureName = RwTextureGetNameMacro(pEmblemTexture)
        m_EmblemTexture.Load(pEmblemTexture)
        m_srfEmblem.SetTexture(m_EmblemTexture)

    m_bUpdateEmblem = False

def Active(self, bOpen) -> "VOID":
    RaiseTop()
    Show(bOpen)

def SetTextureStuff(self, byStuffType, uiStuffTextureIndex) -> "VOID":
    TEMP_STUFF_TEXTURE = dict

    acBuffer = ""
    pmapStuffType = None
    it: "MAP_STUFF_ITER" = None
    mapTempTexture: "TEMP_STUFF_TEXTURE" = None

    match byStuffType:
        case EMBLEMTYPE_A:
            pmapStuffType = m_mapStuffTypeA
            break
        case EMBLEMTYPE_B:
            pmapStuffType = m_mapStuffTypeB
            break
        case _:
            DBO_FAIL("Invalid stuff type : " << byStuffType)
            return

    # 기존에 존재하는 텍스처를 재활용하기 위해 로딩된 텍스처 보관
    for i in range(0, dSTUFF_TEXTURE_COLUMN):
        if m_StuffSlot[byStuffType][i].srfStuff.GetTexture():
            mapTempTexture[ m_StuffSlot[byStuffType][i].byStuffTextureIndex ] = m_StuffSlot[byStuffType][i].srfStuff.GetTexture()

        m_StuffSlot[byStuffType][i].srfStuff.UnsetTexture()

    # 화면에 보여지는 재료 텍스처의 재구성
    it = pmapStuffType.find(uiStuffTextureIndex)
    if it != pmapStuffType.end():
        # 화면에 보여줄 연속된 4개의 재료 텍스처를 찾는다
        uiMaxStuff = pmapStuffType.size()

        if uiMaxStuff > dSTUFF_TEXTURE_COLUMN:
            uiMaxStuff = dSTUFF_TEXTURE_COLUMN

        for i in range(0, uiMaxStuff):
            it_tempFind = mapTempTexture.find(it.second)
            if it_tempFind != mapTempTexture.end():
                # 재료 텍스처의 인덱스가 메모리에 존재하면
                m_StuffSlot[byStuffType][i].srfStuff.SetTexture( it_tempFind.second )
                m_StuffSlot[byStuffType][i].byStuffTextureIndex = it.second
                mapTempTexture.erase(it_tempFind)
            else:
                # 메모리로 새로운 재료 텍스처를 읽어들인다
                ZeroMemory(acBuffer, len(acBuffer))
                GetEmblemMaker().MakeEmblemResourceName(byStuffType, it.second, acBuffer, 64)
                m_StuffSlot[byStuffType][i].srfStuff.SetTexture( Logic_CreateTexture(acBuffer, TEXTTYPE_EMBLEM) )
                m_StuffSlot[byStuffType][i].byStuffTextureIndex = it.second

            it += 1

            if it == pmapStuffType.end():
                it = pmapStuffType.begin()

    # 재사용되지 않은 텍스처는 메모리에서 삭제한다
    dict.iterator it_TempTexture = mapTempTexture.begin()
    while True:  # was: for(; it_TempTexture != mapTempTexture.end() ; ++it_TempTexture)  TODO(snake): figure out what this loop does
        Logic_DeleteTexture(it_TempTexture.second)

def PtInRectStuffEmblem(self, byRow, nX, nY) -> "RwUInt8":
    rtScreen = m_pThis.GetScreenRect()

    for i in range(0, dSTUFF_TEXTURE_COLUMN):
        if m_StuffSlot[byRow][i].srfStuff.PtInRect(rtScreen.left + nX, rtScreen.top + nY):
            if m_StuffSlot[byRow][i].byStuffTextureIndex != dPLEMBLEM_INVALID_FACTOR:
                return i
            else:
                return INVALID_BYTE

    return INVALID_BYTE

def PtInRectPalette(self, nX, nY) -> "RwUInt8":
    for i in range(0, dPALETTE_ROW):
        for k in range(0, dPALETTE_COLUMN):
            if m_rtPalette[i*dPALETTE_COLUMN + k].PtInRect(nX, nY):
                return i*dPALETTE_COLUMN + k

    return INVALID_BYTE

def OnClicked_LeftAButton(self, pComponent) -> "VOID":
    it = m_mapStuffTypeA.find( m_StuffSlot[EMBLEMTYPE_A][0].byStuffTextureIndex )

    if it == m_mapStuffTypeA.end():
        return

    if it != m_mapStuffTypeA.begin():
        it -= 1
    elif it == m_mapStuffTypeA.begin():
        it = m_mapStuffTypeA.end()
        it -= 1

    SetTextureStuff(EMBLEMTYPE_A, it.second)

def OnClicked_LeftBButton(self, pComponent) -> "VOID":
    it = m_mapStuffTypeB.find( m_StuffSlot[EMBLEMTYPE_B][0].byStuffTextureIndex )

    if it == m_mapStuffTypeB.end():
        return

    if it != m_mapStuffTypeB.begin():
        it -= 1
    elif it == m_mapStuffTypeB.begin():
        it = m_mapStuffTypeB.end()
        it -= 1

    SetTextureStuff(EMBLEMTYPE_B, it.second)

def OnClicked_RightAButton(self, pComponent) -> "VOID":
    it = m_mapStuffTypeA.find( m_StuffSlot[EMBLEMTYPE_A][1].byStuffTextureIndex )

    if it == m_mapStuffTypeA.end():
        return

    SetTextureStuff(EMBLEMTYPE_A, it.second)

def OnClicked_RightBButton(self, pComponent) -> "VOID":
    it = m_mapStuffTypeB.find( m_StuffSlot[EMBLEMTYPE_B][1].byStuffTextureIndex )

    if it == m_mapStuffTypeB.end():
        return

    SetTextureStuff(EMBLEMTYPE_B, it.second)

def OnClicked_MarkColorButton(self, pComponent) -> None:
    m_byCurStuffRow = EMBLEMTYPE_A

    m_pbtnMarkColor.Enable(False)
    m_pbtnFrameColor.Enable(True)
    m_pbtnBackgroundColor.Enable(True)

def OnClicked_FrameColorButton(self, pComponent) -> None:
    m_byCurStuffRow = EMBLEMTYPE_B

    m_pbtnMarkColor.Enable(True)
    m_pbtnFrameColor.Enable(False)
    m_pbtnBackgroundColor.Enable(True)

def OnClicked_BackgroundColorButton(self, pComponent) -> None:
    m_byCurStuffRow = EMBLEMTYPE_C

    m_pbtnMarkColor.Enable(True)
    m_pbtnFrameColor.Enable(True)
    m_pbtnBackgroundColor.Enable(False)

def OnClicked_OKButton(self, pComponent) -> "VOID":
    if m_pEmblemFactor.byTypeA == dPLEMBLEM_INVALID_FACTOR or m_pEmblemFactor.byTypeB == dPLEMBLEM_INVALID_FACTOR or m_pEmblemFactor.byTypeC == dPLEMBLEM_INVALID_FACTOR:
        GetAlarmManager().AlarmMessage( "DST_GUILD_NOT_SELECT_EMBLEM" )
        return

    pGuild = GetNtlSLGlobal().GetSobAvatar().GetGuild()

    if pGuild.IsHaveEmblem():
        GetDboGlobal().GetGamePacketGenerator().SendGuildChangeEmblemReq( m_pEmblemFactor.byTypeA, m_pEmblemFactor.byTypeAColor, m_pEmblemFactor.byTypeB, m_pEmblemFactor.byTypeBColor, m_pEmblemFactor.byTypeC, m_pEmblemFactor.byTypeCColor)
    else:
        GetDboGlobal().GetGamePacketGenerator().SendGuildCreateEmblemReq( m_pEmblemFactor.byTypeA, m_pEmblemFactor.byTypeAColor, m_pEmblemFactor.byTypeB, m_pEmblemFactor.byTypeBColor, m_pEmblemFactor.byTypeC, m_pEmblemFactor.byTypeCColor)

def OnClicked_CancelButton(self, pComponent) -> "VOID":
    Enable(False)
    CDboEventGenerator.DialogPostEvent(DIALOGEVENT_CLOSE_EMBLEM_MAKER)

def OnMouseDown(self, key) -> "VOID":
    for i in range(0, dSTUFF_TEXTURE_ROW):
        m_MouseInfo.bySlotIndex = PtInRectStuffEmblem(i, key.m_fX, key.m_fY)
        if m_MouseInfo.bySlotIndex != INVALID_BYTE:
            m_MouseInfo.bySlotType = i
            return

    m_MouseInfo.bySlotIndex = PtInRectPalette(key.m_fX, key.m_fY)
    if m_MouseInfo.bySlotIndex != INVALID_BYTE:
        m_MouseInfo.bySlotType = dSLOTSTUFF_TYPE_PALETTE

def OnMouseUp(self, key) -> "VOID":
    if m_MouseInfo.bySlotIndex == INVALID_BYTE:
        return

    if m_MouseInfo.bySlotIndex == PtInRectStuffEmblem(m_MouseInfo.bySlotType, key.m_fX, key.m_fY):
        m_bUpdateEmblem = True

        match m_MouseInfo.bySlotType:
            case EMBLEMTYPE_A:
                m_pEmblemFactor.byTypeA = m_StuffSlot[EMBLEMTYPE_A][m_MouseInfo.bySlotIndex].byStuffTextureIndex
                m_StuffSelect[EMBLEMTYPE_A].bySelectStuffIndex = m_pEmblemFactor.byTypeA
            break
            case EMBLEMTYPE_B:
                m_pEmblemFactor.byTypeB = m_StuffSlot[EMBLEMTYPE_B][m_MouseInfo.bySlotIndex].byStuffTextureIndex
                m_StuffSelect[EMBLEMTYPE_B].bySelectStuffIndex = m_pEmblemFactor.byTypeB

                m_pEmblemFactor.byTypeC = m_StuffSlot[EMBLEMTYPE_B][m_MouseInfo.bySlotIndex].byStuffTextureIndex
            break
            # case EMBLEMTYPE_C:
            # {
            # m_pEmblemFactor->byTypeC = m_StuffSlot[EMBLEMTYPE_C][m_MouseInfo.bySlotIndex].byStuffTextureIndex;
            # m_StuffSelect[EMBLEMTYPE_C].bySelectStuffIndex = m_pEmblemFactor->byTypeC;
            # break;
            # }
            case _:
                DBO_FAIL("Ivalid emblem stuff type : " << m_MouseInfo.bySlotType)
    elif m_MouseInfo.bySlotType == dSLOTSTUFF_TYPE_PALETTE:
        if m_MouseInfo.bySlotIndex == PtInRectPalette(key.m_fX, key.m_fY):
            if m_byCurStuffRow != INVALID_BYTE:
                # 팔레트를 선택했다
                match m_byCurStuffRow:
                    case 0:
                        m_pEmblemFactor.byTypeAColor = m_MouseInfo.bySlotIndex
                        break
                    case 1:
                        m_pEmblemFactor.byTypeBColor = m_MouseInfo.bySlotIndex
                        break
                    case 2:
                        m_pEmblemFactor.byTypeCColor = m_MouseInfo.bySlotIndex
                        break
                    case _:
                        DBO_FAIL("dSLOTSTUFF_TYPE_PALETTE == m_MouseInfo.bySlotType, Invalid stuff row : " << m_byCurStuffRow)

                m_bUpdateEmblem = True

    m_MouseInfo.bySlotIndex = INVALID_BYTE
    m_MouseInfo.bySlotType = dSLOTSTUFF_TYPE_INAVLID

def OnMove(self, iOldX, iOldY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    for i in range(0, dSTUFF_TEXTURE_ROW):
        for k in range(0, dSTUFF_TEXTURE_COLUMN):
            m_StuffSlot[i][k].srfStuff.SetPositionbyParent(rtScreen.left, rtScreen.top)

    m_srfEmblem.SetRectWH(rtScreen.left + 15, rtScreen.top + 211, dEMBLEM_TEXTURE_DEFAULT_SIZE, dEMBLEM_TEXTURE_DEFAULT_SIZE)

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    # 재료 텍스처 포커스
    byStuffFocus = INVALID_BYTE
    for i in range(0, dSTUFF_TEXTURE_ROW):
        byStuffFocus = PtInRectStuffEmblem(i, nX, nY)
        if byStuffFocus != INVALID_BYTE:
            rtRect: "CRectangle" = None
            m_StuffSlot[i][byStuffFocus].srfStuff.GetRect(rtRect)
            m_srfEmblemFocus.SetRect(rtRect)
            m_bStuffFocus = True
            return

    m_bStuffFocus = False

    # 팔레트 포커스
    m_byPaletteFocus = PtInRectPalette(nX, nY)
    if m_byPaletteFocus != INVALID_BYTE:
        rtScreen = m_pThis.GetScreenRect()
        m_srfPaletteFocus.SetRectWH(rtScreen.left + m_rtPalette[m_byPaletteFocus].left, rtScreen.top + m_rtPalette[m_byPaletteFocus].top, m_rtPalette[m_byPaletteFocus].GetWidth(), m_rtPalette[m_byPaletteFocus].GetHeight())

def OnMouseLeave(self, pComponent) -> "VOID":
    m_bStuffFocus = False
    m_byPaletteFocus = INVALID_BYTE

def OnCaptureMouseDown(self, key) -> "VOID":
    CAPTURE_MOUSEDOWN_RAISE_TOP_LINKED( DIALOG_COMMUNITY, key.m_fX, key.m_fY )

def OnPaint(self) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    for i in range(0, dSTUFF_TEXTURE_ROW):
        for k in range(0, dSTUFF_TEXTURE_COLUMN):
            if m_StuffSlot[i][k].srfStuff.GetTexture():
                m_StuffSlot[i][k].srfStuff.Render()

    for k in range(0, dSTUFF_TEXTURE_COLUMN):
        if m_StuffSelect[0].bySelectStuffIndex != INVALID_INDEX:
            if m_pEmblemFactor.byTypeA == m_StuffSlot[0][k].byStuffTextureIndex:
                iXPos = dEMBLEM_STUFF_START_X + (dEMBLEM_STUFF_SIZE + dEMBLEM_STUFF_COLUMN_GAP)*k
                iYPos = dEMBLEM_STUFF_START_Y

                m_srfEmblemSelect[0].SetRectWH(rtScreen.left + iXPos, rtScreen.top + iYPos, dEMBLEM_STUFF_SIZE, dEMBLEM_STUFF_SIZE)
                m_srfEmblemSelect[0].Render()

        if m_StuffSelect[1].bySelectStuffIndex != INVALID_INDEX:
            if m_pEmblemFactor.byTypeB == m_StuffSlot[1][k].byStuffTextureIndex:
                iXPos = dEMBLEM_STUFF_START_X + (dEMBLEM_STUFF_SIZE + dEMBLEM_STUFF_COLUMN_GAP)*k
                iYPos = dEMBLEM_STUFF_START_Y + (dEMBLEM_STUFF_SIZE + dEMBLEM_STUFF_ROW_GAP)

                m_srfEmblemSelect[1].SetRectWH(rtScreen.left + iXPos, rtScreen.top + iYPos, dEMBLEM_STUFF_SIZE, dEMBLEM_STUFF_SIZE)
                m_srfEmblemSelect[1].Render()

        # if( m_StuffSelect[2].bySelectStuffIndex != INVALID_INDEX )
        # {
        # if( m_pEmblemFactor->byTypeC == m_StuffSlot[2][k].byStuffTextureIndex )
        # {
        # RwInt32 iXPos = dEMBLEM_STUFF_START_X + (dEMBLEM_STUFF_SIZE + dEMBLEM_STUFF_COLUMN_GAP)*k;
        # RwInt32 iYPos = dEMBLEM_STUFF_START_Y + (dEMBLEM_STUFF_SIZE + dEMBLEM_STUFF_ROW_GAP)*2;
        #
        # m_srfEmblemSelect[2].SetRectWH(rtScreen.left + iXPos, rtScreen.top + iYPos, dEMBLEM_STUFF_SIZE, dEMBLEM_STUFF_SIZE);
        # m_srfEmblemSelect[2].Render();
        # }
        # }

    if m_bStuffFocus:
        m_srfEmblemFocus.Render()

    if m_byPaletteFocus != INVALID_BYTE:
        m_srfPaletteFocus.Render()

    if m_srfEmblem.GetTexture():
        m_srfEmblem.Render()

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CGuildEmblemMakerGui::HandleEvents")

    if msg.Id == g_EventPostDialog:
        pEvent = msg.pData

        if pEvent.iType == DIALOGEVENT_FAIL_CLOSE_EMBLEM_MAKER:
            Enable(True)

    NTL_RETURNVOID()
