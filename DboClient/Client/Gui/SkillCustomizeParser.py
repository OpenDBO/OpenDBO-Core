# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SkillCustomizeParser.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/SkillCustomizeParser.cpp` (1633 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# peessi : SCViewer로 빌드할때는 밑의 precomp include를 주석처리하고, SCVIEWER_MODE 정의를 활성화 한다.
from precomp_dboclient import *  # noqa: F403 (it is fine)
##define SCVIEWER_MODE

from SkillCustomizeParser import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)

from gui_componenttokenizer import *  # noqa: F403 (it is fine)

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CSkillCustoizeLineItem

PRIORITY_LINE = 0x7FFF
PRIORITY_SKILL = 0x8000

UPGRADELINE_WIDTH = 47
UPGRADELINE_HEIGHT = 29

UPGRADELINE_ARROW = "srfUpgradeLineArrow"
UPGRADELINE_BAR = "srfUpgradeLineBar"
UPGRADELINE_ARROW_ACTIVE = "srfUpgradeLineArrowActive"
UPGRADELINE_BAR_ACTIVE = "srfUpgradeLineBarActive"

OPTIONLINE_SIZE = 26
OPTIONLINE_HORIZONTAL = "srfOptionLineHorizontal"
OPTIONLINE_VERTICAL = "srfOptionLineVertical"
OPTIONLINE_LEFTUP = "srfOptionLineLeftUp"
OPTIONLINE_RIGHTUP = "srfOptionLineRightUp"
OPTIONLINE_LEFTDOWN = "srfOptionLineLeftDown"
OPTIONLINE_RIGHTDOWN = "srfOptionLineRightDown"
OPTIONLINE_HORIZONTAL_ACTIVE = "srfOptionLineHorizontalActive"
OPTIONLINE_VERTICAL_ACTIVE = "srfOptionLineVerticalActive"
OPTIONLINE_LEFTUP_ACTIVE = "srfOptionLineLeftUpActive"
OPTIONLINE_RIGHTUP_ACTIVE = "srfOptionLineRightUpActive"
OPTIONLINE_LEFTDOWN_ACTIVE = "srfOptionLineLeftDownActive"
OPTIONLINE_RIGHTDOWN_ACTIVE = "srfOptionLineRightDownActive"

SKILLCUSTOMIZE_SUFACEPAGE = "gui\\SkillCustomize.srf"

LINE_OFFSET = 4 // 마스터리 스킬과, 일반스킬의 리소스 차에서 오는 크기.


def __init__(self, pParent, byLineType, byBeginPos, byEndPos, pBeginSkill, pEndSkill, strLineName, strReport):
    super().__init__()  # was a C++ initializer list: m_byLineType( byLineType )
    rtBegin = pBeginSkill.GetSkillPosition()
    rtEnd = pEndSkill.GetSkillPosition()

    if byLineType == LINE_TYPE_UPGRADE:
        rtLine: "CRectangle" = None
        rtArrow: "CRectangle" = None

        # Begin Down, End Up으로 고정.
        nXPos = rtBegin.left + ( rtEnd.right - rtBegin.left ) / 2 - UPGRADELINE_WIDTH / 2
        rtLine.SetRectWH( nXPos, rtBegin.bottom, UPGRADELINE_WIDTH, rtEnd.top - rtBegin.bottom - UPGRADELINE_HEIGHT )
        SetLineSurface( GetLineSurface( UPGRADELINE_BAR ), GetLineSurface( UPGRADELINE_BAR_ACTIVE ), rtLine )

        rtArrow.SetRectWH( nXPos, rtEnd.top - UPGRADELINE_HEIGHT, UPGRADELINE_WIDTH, UPGRADELINE_HEIGHT )
        SetLineSurface( GetLineSurface( UPGRADELINE_ARROW ), GetLineSurface( UPGRADELINE_ARROW_ACTIVE ), rtArrow )
    else:
        stOptionLineBeginPath: "stLINE_PATH" = None
        stOptionLineEndPath: "stLINE_PATH" = None

        GetLinePath( stOptionLineBeginPath, byBeginPos, pBeginSkill, OPTIONLINE_SIZE )
        GetLinePath( stOptionLineEndPath, byEndPos, pEndSkill, OPTIONLINE_SIZE )

        while True:
            if CalcLinePath( stOptionLineBeginPath, stOptionLineEndPath, pBeginSkill, pEndSkill, OPTIONLINE_SIZE, strLineName, strReport ):
                break

    rtLine: "CRectangle" = None
    pSurfaceManager = CSkillCustomizeParser.m_pSurfaceManager
    rtLine.SetRectWH( 0, 0, pParent.GetWidth(), GetBottomPos() )
    m_ppnlLine = NTL_NEW gui.CPanel( rtLine, pParent, pSurfaceManager )
    m_ppnlLine.SetClippingMode( True )
    m_ppnlLine.Enable( False )
    m_ppnlLine.SetPriority( PRIORITY_LINE )
    SetActive( False )

def __del__(self, arg1):
    m_ppnlLine.ClearSurface()
    m_listLineSurface.clear()
    m_listActiveLineSurface.clear()

    NTL_DELETE( m_ppnlLine )

def Show(self, bShow) -> "VOID":
    m_ppnlLine.Show( bShow )

def SetAlpha(self, byAlpha) -> "VOID":
    m_ppnlLine.SetAlpha( byAlpha )

def SetActive(self, bActive) -> "VOID":
    iter: "LIST_SURFACE_ITER" = None

    m_ppnlLine.GetSurface().clear()

    if bActive:
        for iter in range(m_listActiveLineSurface.begin(), m_listActiveLineSurface.end()):
            m_ppnlLine.AddSurface( (*iter) )
    else:
        for iter in range(m_listLineSurface.begin(), m_listLineSurface.end()):
            m_ppnlLine.AddSurface( (*iter) )

def GetBottomPos(self, arg1) -> "RwInt32":
    nBottomY = 0
    iter: "LIST_SURFACE_ITER" = None

    for iter in range(m_listActiveLineSurface.begin(), m_listActiveLineSurface.end()):
        surface = (*iter)
        nBottomPos = surface.m_Original.rtRect.bottom
        if nBottomPos > nBottomY:
            nBottomY = nBottomPos

    return nBottomY

def GetLineSurface(self, surfacename) -> "gui.CSurface":
    pSurfaceManager = CSkillCustomizeParser.m_pSurfaceManager
    return pSurfaceManager.GetSurface( SKILLCUSTOMIZE_SUFACEPAGE, surfacename )

def SetLineSurface(self, Surface, ActiveSurface, rect) -> "VOID":
    surDeactive: "gui.CSurface" = None
    surActive: "gui.CSurface" = None

    surDeactive = Surface
    surActive = ActiveSurface

    surDeactive.m_SnapShot.rtRect = rect
    surDeactive.m_Original.rtRect = rect
    surActive.m_SnapShot.rtRect = rect
    surActive.m_Original.rtRect = rect

    m_listLineSurface.push_back( surDeactive )
    m_listActiveLineSurface.push_back( surActive )

def GetLinePath(self, pLinePath, byLinePos, pSkill, byLineSize) -> "VOID":
    rect = pSkill.GetSkillPosition()

    # begin 값 지정.
    pLinePath.byDirection = byLinePos

    match byLinePos:
        case LINE_POS_LEFT:
            pLinePath.nX = rect.left
        pLinePath.nY = rect.top + ( rect.GetHeight() - byLineSize ) / 2
        break
        case LINE_POS_RIGHT:
            pLinePath.nX = rect.right
        pLinePath.nY = rect.top + ( rect.GetHeight() - byLineSize ) / 2
        break
        case LINE_POS_UP:
            pLinePath.nX = rect.left + ( rect.GetWidth() - byLineSize ) / 2
        pLinePath.nY = rect.top
        break
        case LINE_POS_DOWN:
            pLinePath.nX = rect.left + ( rect.GetWidth() - byLineSize ) / 2
        pLinePath.nY = rect.bottom
        break

def CalcLinePath(self, pCurrentPath, pDestPath, pBeginSkill, pEndSkill, byLineSize, strLineName, strReport) -> "RwBool":
    bEnd = False
    surface: "gui.CSurface" = None
    rtLine: "CRectangle" = None

    # 방향 결정.
    match pCurrentPath.byDirection:
        case LINE_POS_LEFT:
            match pDestPath.byDirection:
                case LINE_POS_RIGHT:
                    if pDestPath.nX <= pCurrentPath.nX:
                        if abs( pDestPath.nY - pCurrentPath.nY ) < byLineSize:
                            if pDestPath.nX != pCurrentPath.nX:
                                rtLine.SetRect( pDestPath.nX, pCurrentPath.nY, pCurrentPath.nX, pCurrentPath.nY + byLineSize )
                                SetLineSurface( GetLineSurface( OPTIONLINE_HORIZONTAL ), GetLineSurface( OPTIONLINE_HORIZONTAL_ACTIVE ), rtLine )

                            bEnd = True
                        else:
                            if pCurrentPath.nX > pDestPath.nX + byLineSize:
                                rtLine.SetRect( pDestPath.nX + byLineSize, pCurrentPath.nY, pCurrentPath.nX, pCurrentPath.nY + byLineSize )
                                SetLineSurface( GetLineSurface( OPTIONLINE_HORIZONTAL ), GetLineSurface( OPTIONLINE_HORIZONTAL_ACTIVE ), rtLine )

                            rtLine.SetRectWH( pDestPath.nX, pCurrentPath.nY, byLineSize, byLineSize )
                            if pDestPath.nY - pCurrentPath.nY > 0:
                                SetLineSurface( GetLineSurface( OPTIONLINE_RIGHTDOWN ), GetLineSurface( OPTIONLINE_RIGHTDOWN_ACTIVE ), rtLine )
                                pCurrentPath.SetLinePath( LINE_POS_DOWN, pDestPath.nX, pCurrentPath.nY + byLineSize )
                            else:
                                SetLineSurface( GetLineSurface( OPTIONLINE_RIGHTUP ), GetLineSurface( OPTIONLINE_RIGHTUP_ACTIVE ), rtLine )
                                pCurrentPath.SetLinePath( LINE_POS_UP, pDestPath.nX, pCurrentPath.nY )
                else:
                    bEnd = True
                    LineError( strLineName, strReport )
                break
                case LINE_POS_UP:
                    if pDestPath.nY - byLineSize >= pCurrentPath.nY:
                        if pDestPath.nX + byLineSize < pCurrentPath.nX:
                            rtLine.SetRect( pDestPath.nX + byLineSize, pCurrentPath.nY, pCurrentPath.nX, pCurrentPath.nY + byLineSize )
                            SetLineSurface( GetLineSurface( OPTIONLINE_HORIZONTAL ), GetLineSurface( OPTIONLINE_HORIZONTAL_ACTIVE ), rtLine )
                            rtLine.SetRectWH( pDestPath.nX, pCurrentPath.nY, byLineSize, byLineSize )
                            SetLineSurface( GetLineSurface( OPTIONLINE_RIGHTDOWN ), GetLineSurface( OPTIONLINE_RIGHTDOWN_ACTIVE ), rtLine )
                            pCurrentPath.SetLinePath( LINE_POS_DOWN, pDestPath.nX, pCurrentPath.nY + byLineSize )
                        else:
                            rtLine.SetRect( pCurrentPath.nX - byLineSize, pCurrentPath.nY, byLineSize, byLineSize )
                            SetLineSurface( GetLineSurface( OPTIONLINE_RIGHTDOWN ), GetLineSurface( OPTIONLINE_RIGHTDOWN_ACTIVE ), rtLine )
                            pCurrentPath.SetLinePath( LINE_POS_DOWN, pCurrentPath.nX - byLineSize, pCurrentPath.nY + byLineSize )
                else:
                    bEnd = True
                    LineError( strLineName, strReport )
                break
                case LINE_POS_DOWN:
                    if pDestPath.nY <= pCurrentPath.nY:
                        if pDestPath.nX + byLineSize < pCurrentPath.nX:
                            rtLine.SetRect( pDestPath.nX + byLineSize, pCurrentPath.nY, pCurrentPath.nX, pCurrentPath.nY + byLineSize )
                            SetLineSurface( GetLineSurface( OPTIONLINE_HORIZONTAL ), GetLineSurface( OPTIONLINE_HORIZONTAL_ACTIVE ), rtLine )
                            rtLine.SetRectWH( pDestPath.nX, pCurrentPath.nY, byLineSize, byLineSize )
                            SetLineSurface( GetLineSurface( OPTIONLINE_RIGHTUP ), GetLineSurface( OPTIONLINE_RIGHTUP_ACTIVE ), rtLine )
                            pCurrentPath.SetLinePath( LINE_POS_UP, pDestPath.nX, pCurrentPath.nY )
                        else:
                            rtLine.SetRect( pCurrentPath.nX - byLineSize, pCurrentPath.nY, byLineSize, byLineSize )
                            SetLineSurface( GetLineSurface( OPTIONLINE_RIGHTUP ), GetLineSurface( OPTIONLINE_RIGHTUP_ACTIVE ), rtLine )
                            pCurrentPath.SetLinePath( LINE_POS_UP, pCurrentPath.nX - byLineSize, pCurrentPath.nY )
                else:
                    bEnd = True
                    LineError( strLineName, strReport )
                break
                case LINE_POS_LEFT:
                    # 역위치
                    bEnd = True
                LineError( strLineName, strReport )
                break
        break
        case LINE_POS_RIGHT:
            match pDestPath.byDirection:
                case LINE_POS_LEFT:
                    if pDestPath.nX >= pCurrentPath.nX:
                        if abs( pDestPath.nY - pCurrentPath.nY ) < byLineSize:
                            if pDestPath.nX != pCurrentPath.nX:
                                rtLine.SetRect( pCurrentPath.nX, pCurrentPath.nY, pDestPath.nX, pCurrentPath.nY + byLineSize )
                                SetLineSurface( GetLineSurface( OPTIONLINE_HORIZONTAL ), GetLineSurface( OPTIONLINE_HORIZONTAL_ACTIVE ), rtLine )

                            bEnd = True
                        else:
                            if pDestPath.nX > pCurrentPath.nX + byLineSize:
                                rtLine.SetRect( pCurrentPath.nX, pCurrentPath.nY, pDestPath.nX - byLineSize, pCurrentPath.nY + byLineSize )
                                SetLineSurface( GetLineSurface( OPTIONLINE_HORIZONTAL ), GetLineSurface( OPTIONLINE_HORIZONTAL_ACTIVE ), rtLine )

                            rtLine.SetRectWH( pDestPath.nX - byLineSize, pCurrentPath.nY, byLineSize, byLineSize )
                            if pDestPath.nY - pCurrentPath.nY > 0:
                                SetLineSurface( GetLineSurface( OPTIONLINE_LEFTDOWN ), GetLineSurface( OPTIONLINE_LEFTDOWN_ACTIVE ), rtLine )
                                pCurrentPath.SetLinePath( LINE_POS_DOWN, pDestPath.nX - byLineSize, pCurrentPath.nY + byLineSize )
                            else:
                                SetLineSurface( GetLineSurface( OPTIONLINE_LEFTUP ), GetLineSurface( OPTIONLINE_LEFTUP_ACTIVE ), rtLine )
                                pCurrentPath.SetLinePath( LINE_POS_UP, pDestPath.nX - byLineSize, pCurrentPath.nY )
                else:
                    bEnd = True
                    LineError( strLineName, strReport )
                break
                case LINE_POS_UP:
                    if pDestPath.nY - byLineSize >= pCurrentPath.nY:
                        if pCurrentPath.nX + byLineSize < pDestPath.nX:
                            rtLine.SetRect( pCurrentPath.nX, pCurrentPath.nY, pDestPath.nX, pCurrentPath.nY + byLineSize )
                            SetLineSurface( GetLineSurface( OPTIONLINE_HORIZONTAL ), GetLineSurface( OPTIONLINE_HORIZONTAL_ACTIVE ), rtLine )
                            rtLine.SetRectWH( pDestPath.nX, pCurrentPath.nY, byLineSize, byLineSize )
                            SetLineSurface( GetLineSurface( OPTIONLINE_LEFTDOWN ), GetLineSurface( OPTIONLINE_LEFTDOWN_ACTIVE ), rtLine )
                            pCurrentPath.SetLinePath( LINE_POS_DOWN, pDestPath.nX, pCurrentPath.nY + byLineSize )
                        else:
                            rtLine.SetRect( pCurrentPath.nX, pCurrentPath.nY, byLineSize, byLineSize )
                            SetLineSurface( GetLineSurface( OPTIONLINE_LEFTDOWN ), GetLineSurface( OPTIONLINE_LEFTDOWN_ACTIVE ), rtLine )
                            pCurrentPath.SetLinePath( LINE_POS_DOWN, pCurrentPath.nX, pCurrentPath.nY + byLineSize )
                else:
                    bEnd = True
                    LineError( strLineName, strReport )
                break
                case LINE_POS_DOWN:
                    if pDestPath.nY <= pCurrentPath.nY:
                        if pCurrentPath.nX + byLineSize < pDestPath.nX:
                            rtLine.SetRect( pCurrentPath.nX, pCurrentPath.nY, pDestPath.nX, pCurrentPath.nY + byLineSize )
                            SetLineSurface( GetLineSurface( OPTIONLINE_HORIZONTAL ), GetLineSurface( OPTIONLINE_HORIZONTAL_ACTIVE ), rtLine )
                            rtLine.SetRectWH( pDestPath.nX, pCurrentPath.nY, byLineSize, byLineSize )
                            SetLineSurface( GetLineSurface( OPTIONLINE_LEFTUP ), GetLineSurface( OPTIONLINE_LEFTUP_ACTIVE ), rtLine )
                            pCurrentPath.SetLinePath( LINE_POS_UP, pDestPath.nX, pCurrentPath.nY )
                        else:
                            rtLine.SetRect( pCurrentPath.nX, pCurrentPath.nY, byLineSize, byLineSize )
                            SetLineSurface( GetLineSurface( OPTIONLINE_LEFTUP ), GetLineSurface( OPTIONLINE_LEFTUP_ACTIVE ), rtLine )
                            pCurrentPath.SetLinePath( LINE_POS_UP, pCurrentPath.nX, pCurrentPath.nY )
                else:
                    bEnd = True
                    LineError( strLineName, strReport )
                break
                case LINE_POS_RIGHT:
                    # 역위치
                    bEnd = True
                LineError( strLineName, strReport )
                break
        break
        case LINE_POS_UP:
            match pDestPath.byDirection:
                case LINE_POS_DOWN:
                    if pDestPath.nY <= pCurrentPath.nY:
                        if abs( pDestPath.nX - pCurrentPath.nX ) < byLineSize:
                            if pDestPath.nY != pCurrentPath.nY:
                                rtLine.SetRect( pCurrentPath.nX, pDestPath.nY, pCurrentPath.nX + byLineSize, pCurrentPath.nY )
                                SetLineSurface( GetLineSurface( OPTIONLINE_VERTICAL ), GetLineSurface( OPTIONLINE_VERTICAL_ACTIVE ), rtLine )

                            bEnd = True
                        else:
                            if pCurrentPath.nY > pDestPath.nX + byLineSize:
                                rtLine.SetRect( pCurrentPath.nX, pDestPath.nY + byLineSize, pCurrentPath.nX + byLineSize, pCurrentPath.nY )
                                SetLineSurface( GetLineSurface( OPTIONLINE_VERTICAL ), GetLineSurface( OPTIONLINE_VERTICAL_ACTIVE ), rtLine )

                            rtLine.SetRectWH( pCurrentPath.nX, pDestPath.nY, byLineSize, byLineSize )
                            if pDestPath.nX - pCurrentPath.nX > 0:
                                SetLineSurface( GetLineSurface( OPTIONLINE_RIGHTDOWN ), GetLineSurface( OPTIONLINE_RIGHTDOWN_ACTIVE ), rtLine )
                                pCurrentPath.SetLinePath( LINE_POS_RIGHT, pCurrentPath.nX + byLineSize, pDestPath.nY )
                            else:
                                SetLineSurface( GetLineSurface( OPTIONLINE_LEFTDOWN ), GetLineSurface( OPTIONLINE_LEFTDOWN_ACTIVE ), rtLine )
                                pCurrentPath.SetLinePath( LINE_POS_LEFT, pCurrentPath.nX, pDestPath.nY )
                else:
                    bEnd = True
                    LineError( strLineName, strReport )
                break
                case LINE_POS_LEFT:
                    if pDestPath.nX >= pCurrentPath.nX + byLineSize:
                        if pDestPath.nY < pCurrentPath.nY - byLineSize:
                            rtLine.SetRect( pCurrentPath.nX, pDestPath.nY + byLineSize, pCurrentPath.nX + byLineSize, pCurrentPath.nY )
                            SetLineSurface( GetLineSurface( OPTIONLINE_VERTICAL ), GetLineSurface( OPTIONLINE_VERTICAL_ACTIVE ), rtLine )
                            rtLine.SetRectWH( pCurrentPath.nX, pDestPath.nY, byLineSize, byLineSize )
                            SetLineSurface( GetLineSurface( OPTIONLINE_RIGHTDOWN ), GetLineSurface( OPTIONLINE_RIGHTDOWN_ACTIVE ), rtLine )
                            pCurrentPath.SetLinePath( LINE_POS_RIGHT, pCurrentPath.nX + byLineSize, pDestPath.nY )
                        else:
                            rtLine.SetRect( pCurrentPath.nX, pCurrentPath.nY - byLineSize, byLineSize, byLineSize )
                            SetLineSurface( GetLineSurface( OPTIONLINE_RIGHTDOWN ), GetLineSurface( OPTIONLINE_RIGHTDOWN_ACTIVE ), rtLine )
                            pCurrentPath.SetLinePath( LINE_POS_RIGHT, pCurrentPath.nX + byLineSize, pCurrentPath.nY - byLineSize )
                else:
                    bEnd = True
                    LineError( strLineName, strReport )
                break
                case LINE_POS_RIGHT:
                    if pDestPath.nX <= pCurrentPath.nX:
                        if pDestPath.nY < pCurrentPath.nY - byLineSize:
                            rtLine.SetRect( pCurrentPath.nX, pDestPath.nY + byLineSize, pCurrentPath.nX + byLineSize, pCurrentPath.nY )
                            SetLineSurface( GetLineSurface( OPTIONLINE_VERTICAL ), GetLineSurface( OPTIONLINE_VERTICAL_ACTIVE ), rtLine )
                            rtLine.SetRectWH( pCurrentPath.nX, pDestPath.nY, byLineSize, byLineSize )
                            SetLineSurface( GetLineSurface( OPTIONLINE_LEFTDOWN ), GetLineSurface( OPTIONLINE_LEFTDOWN_ACTIVE ), rtLine )
                            pCurrentPath.SetLinePath( LINE_POS_LEFT, pCurrentPath.nX, pDestPath.nY )
                        else:
                            rtLine.SetRect( pCurrentPath.nX, pCurrentPath.nY - byLineSize, byLineSize, byLineSize )
                            SetLineSurface( GetLineSurface( OPTIONLINE_LEFTDOWN ), GetLineSurface( OPTIONLINE_LEFTDOWN_ACTIVE ), rtLine )
                            pCurrentPath.SetLinePath( LINE_POS_RIGHT, pCurrentPath.nX, pCurrentPath.nY - byLineSize )
                else:
                    bEnd = True
                    LineError( strLineName, strReport )
                break
                case LINE_POS_UP:
                    # 역위치
                    bEnd = True
                LineError( strLineName, strReport )
                break
        break
        case LINE_POS_DOWN:
            match pDestPath.byDirection:
                case LINE_POS_UP:
                    if pDestPath.nY >= pCurrentPath.nY:
                        if abs( pDestPath.nX - pCurrentPath.nX ) < byLineSize:
                            if pDestPath.nY != pCurrentPath.nY:
                                rtLine.SetRect( pCurrentPath.nX, pCurrentPath.nY, pCurrentPath.nX + byLineSize, pDestPath.nY )
                                SetLineSurface( GetLineSurface( OPTIONLINE_VERTICAL ), GetLineSurface( OPTIONLINE_VERTICAL_ACTIVE ), rtLine )

                            bEnd = True
                        else:
                            rtLine.SetRect( pCurrentPath.nX, pCurrentPath.nY, pCurrentPath.nX + byLineSize, pDestPath.nY - byLineSize )
                            SetLineSurface( GetLineSurface( OPTIONLINE_VERTICAL ), GetLineSurface( OPTIONLINE_VERTICAL_ACTIVE ), rtLine )

                            rtLine.SetRectWH( pCurrentPath.nX, pDestPath.nY - byLineSize, byLineSize, byLineSize )
                            if pDestPath.nX - pCurrentPath.nX > 0:
                                SetLineSurface( GetLineSurface( OPTIONLINE_RIGHTUP ), GetLineSurface( OPTIONLINE_RIGHTUP_ACTIVE ), rtLine )
                                pCurrentPath.SetLinePath( LINE_POS_RIGHT, pCurrentPath.nX + byLineSize, pDestPath.nY - byLineSize )
                            else:
                                SetLineSurface( GetLineSurface( OPTIONLINE_LEFTUP ), GetLineSurface( OPTIONLINE_LEFTUP_ACTIVE ), rtLine )
                                pCurrentPath.SetLinePath( LINE_POS_LEFT, pCurrentPath.nX, pDestPath.nY - byLineSize )
                else:
                    # 역위치
                    bEnd = True
                    LineError( strLineName, strReport )
                break
                case LINE_POS_LEFT:
                    if pDestPath.nX >= pCurrentPath.nX + byLineSize:
                        if pDestPath.nY > pCurrentPath.nY:
                            rtLine.SetRect( pCurrentPath.nX, pCurrentPath.nY, pCurrentPath.nX + byLineSize, pDestPath.nY )
                            SetLineSurface( GetLineSurface( OPTIONLINE_VERTICAL ), GetLineSurface( OPTIONLINE_VERTICAL_ACTIVE ), rtLine )
                            rtLine.SetRectWH( pCurrentPath.nX, pDestPath.nY, byLineSize, byLineSize )
                            SetLineSurface( GetLineSurface( OPTIONLINE_RIGHTUP ), GetLineSurface( OPTIONLINE_RIGHTUP_ACTIVE ), rtLine )
                            pCurrentPath.SetLinePath( LINE_POS_RIGHT, pCurrentPath.nX + byLineSize, pDestPath.nY )
                        else:
                            rtLine.SetRect( pCurrentPath.nX, pCurrentPath.nY, byLineSize, byLineSize )
                            SetLineSurface( GetLineSurface( OPTIONLINE_RIGHTUP ), GetLineSurface( OPTIONLINE_RIGHTUP_ACTIVE ), rtLine )
                            pCurrentPath.SetLinePath( LINE_POS_RIGHT, pCurrentPath.nX + byLineSize, pCurrentPath.nY )
                else:
                    bEnd = True
                    LineError( strLineName, strReport )
                break
                case LINE_POS_RIGHT:
                    if pDestPath.nX <= pCurrentPath.nX:
                        if pDestPath.nY > pCurrentPath.nY:
                            rtLine.SetRect( pCurrentPath.nX, pCurrentPath.nY, pCurrentPath.nX + byLineSize, pDestPath.nY )
                            SetLineSurface( GetLineSurface( OPTIONLINE_VERTICAL ), GetLineSurface( OPTIONLINE_VERTICAL_ACTIVE ), rtLine )
                            rtLine.SetRectWH( pCurrentPath.nX, pDestPath.nY, byLineSize, byLineSize )
                            SetLineSurface( GetLineSurface( OPTIONLINE_LEFTUP ), GetLineSurface( OPTIONLINE_LEFTUP_ACTIVE ), rtLine )
                            pCurrentPath.SetLinePath( LINE_POS_LEFT, pCurrentPath.nX, pDestPath.nY )
                        else:
                            rtLine.SetRect( pCurrentPath.nX, pCurrentPath.nY, byLineSize, byLineSize )
                            SetLineSurface( GetLineSurface( OPTIONLINE_LEFTUP ), GetLineSurface( OPTIONLINE_LEFTUP_ACTIVE ), rtLine )
                            pCurrentPath.SetLinePath( LINE_POS_LEFT, pCurrentPath.nX, pCurrentPath.nY )
                else:
                    bEnd = True
                    LineError( strLineName, strReport )
                break
                case LINE_POS_DOWN:
                    bEnd = True
                break
        break

    return bEnd

def LineError(self, strLineName, strReport) -> "VOID":
    strReport += "[ " + strLineName + " ] line has wrong position"

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CSkillCustoizeSkillItem
SKILLCUSTOMIZE_BTN_SPUSE_UP = "srfSPUseBtnUp"
SKILLCUSTOMIZE_BTN_SPUSE_DOWN = "srfSPUseBtnDown"
SKILLCUSTOMIZE_BTN_SPUSE_FOCUS = "srfSPUseBtnFocus"

SKILLCUSTOMIZE_BTN_RPUSE_UP = "srfRPUseBtnUp"
SKILLCUSTOMIZE_BTN_RPUSE_DOWN = "srfRPUseBtnDown"
SKILLCUSTOMIZE_BTN_RPUSE_FOCUS = "srfRPUseBtnFocus"

SKILLCUSTOMIZE_ICON_SIZE = 32
SKILLCUSTOMIZE_BTN_SIZE = 19

SKILLCUSTOMIZE_MASTERY_WIDTH = 139//152
SKILLCUSTOMIZE_MASTERY_HEIGHT = 45//49

SKILLCUSTOMIZE_MASTERY_OFFSET_X = 4
SKILLCUSTOMIZE_MASTERY_OFFSET_Y = 4

SKILLCUSTOMIZE_MASTERY_ICON_X = 6//6
SKILLCUSTOMIZE_MASTERY_ICON_Y = 7//9

SKILLCUSTOMIZE_MASTERY_NAME_X = 40
SKILLCUSTOMIZE_MASTERY_NAME_Y = 8//4
SKILLCUSTOMIZE_MASTERY_NAME_WIDTH = 90
SKILLCUSTOMIZE_MASTERY_NAME_HEIGHT = 33//37

SKILLCUSTOMIZE_MASTERY_SPUSE_X = 113//124
SKILLCUSTOMIZE_MASTERY_SPUSE_Y = 22//14

SKILLCUSTOMIZE_SKILL_WIDTH = 73
SKILLCUSTOMIZE_SKILL_HEIGHT = 55

SKILLCUSTOMIZE_SKILL_ICON_X = 10
SKILLCUSTOMIZE_SKILL_ICON_Y = 11

SKILLCUSTOMIZE_SKILL_RPUSE_X = 47
SKILLCUSTOMIZE_SKILL_RPUSE_Y = 7

SKILLCUSTOMIZE_SKILL_SPUSE_X = 47
SKILLCUSTOMIZE_SKILL_SPUSE_Y = 28

def __init__(self, pParent, bySkillType, pTblData, bMastery, nX, nY, pSurfaceManager, strReport):
    super().__init__()  # was a C++ initializer list: m_bySkillType( bySkillType ), m_pTblData( pTblData ), m_pstbMasteryName( NULL ), m_ppnlBack( NULL ), m_ppnlIcon( NULL ), m_pbtnSPUse( NULL ), m_pbtnRPUse( NULL ), m_bIconTextureCreated( FALSE ), m_bMastery( bMastery ), m_uiBaseSkillIndex( pTblData->tblidx )
    bRPUseBtn = False
    bSPUseBtn = False

    surIcon: "gui.CSurface" = None
    surIcon.m_Original.rtRect.bottom = SKILLCUSTOMIZE_ICON_SIZE
    surIcon.m_Original.rtRect.right = SKILLCUSTOMIZE_ICON_SIZE
    surIcon.m_SnapShot.rtRect.bottom = SKILLCUSTOMIZE_ICON_SIZE
    surIcon.m_SnapShot.rtRect.right = SKILLCUSTOMIZE_ICON_SIZE

    rtPos: "CRectangle" = None
    rtIconPos: "CRectangle" = None
    rtSPUse: "CRectangle" = None
    rtRPUse: "CRectangle" = None

    if bMastery:
        rtPos.SetRectWH( nX + SKILLCUSTOMIZE_MASTERY_OFFSET_X, nY + SKILLCUSTOMIZE_MASTERY_OFFSET_Y, SKILLCUSTOMIZE_MASTERY_WIDTH, SKILLCUSTOMIZE_MASTERY_HEIGHT )
        rtIconPos.SetRectWH( SKILLCUSTOMIZE_MASTERY_ICON_X, SKILLCUSTOMIZE_MASTERY_ICON_Y, SKILLCUSTOMIZE_ICON_SIZE, SKILLCUSTOMIZE_ICON_SIZE )
        rtSPUse.SetRectWH( SKILLCUSTOMIZE_MASTERY_SPUSE_X, SKILLCUSTOMIZE_MASTERY_SPUSE_Y, SKILLCUSTOMIZE_BTN_SIZE, SKILLCUSTOMIZE_BTN_SIZE )
    else:
        rtPos.SetRectWH( nX, nY, SKILLCUSTOMIZE_SKILL_WIDTH, SKILLCUSTOMIZE_SKILL_HEIGHT )
        rtIconPos.SetRectWH( SKILLCUSTOMIZE_SKILL_ICON_X, SKILLCUSTOMIZE_SKILL_ICON_Y, SKILLCUSTOMIZE_ICON_SIZE, SKILLCUSTOMIZE_ICON_SIZE )
        rtSPUse.SetRectWH( SKILLCUSTOMIZE_SKILL_SPUSE_X, SKILLCUSTOMIZE_SKILL_SPUSE_Y, SKILLCUSTOMIZE_BTN_SIZE, SKILLCUSTOMIZE_BTN_SIZE )
        rtRPUse.SetRectWH( SKILLCUSTOMIZE_SKILL_RPUSE_X, SKILLCUSTOMIZE_SKILL_RPUSE_Y, SKILLCUSTOMIZE_BTN_SIZE, SKILLCUSTOMIZE_BTN_SIZE )

    m_ppnlBack = NTL_NEW gui.CPanel( rtPos, pParent, pSurfaceManager )
    m_ppnlBack.SetClippingMode( True )
    m_ppnlBack.SetPriority( PRIORITY_SKILL )
    m_ppnlIcon = NTL_NEW gui.CPanel( rtIconPos, m_ppnlBack, pSurfaceManager, surIcon )
    m_ppnlIcon.SetClippingMode( True )

    if bMastery:
        rtMasteryName: "CRectangle" = None
        rtMasteryName.SetRectWH( SKILLCUSTOMIZE_MASTERY_NAME_X, SKILLCUSTOMIZE_MASTERY_NAME_Y, SKILLCUSTOMIZE_MASTERY_NAME_WIDTH, SKILLCUSTOMIZE_MASTERY_NAME_HEIGHT )
        m_pstbMasteryName = NTL_NEW gui.CStaticBox( rtMasteryName, m_ppnlBack, pSurfaceManager, COMP_TEXT_UP )
        m_pstbMasteryName.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR )
        m_pstbMasteryName.SetClippingMode( True )

    SetActive( False, strReport, bSPUseBtn, bRPUseBtn )
    SetInitSkill()

    if bSPUseBtn:
        m_pbtnSPUse = NTL_NEW gui.CButton( rtSPUse, m_ppnlBack, pSurfaceManager )
        m_pbtnSPUse.SetClippingMode( True )
        m_pbtnSPUse.AddSurfaceUp( pSurfaceManager.GetSurface( SKILLCUSTOMIZE_SUFACEPAGE, SKILLCUSTOMIZE_BTN_SPUSE_UP ) )
        m_pbtnSPUse.AddSurfaceDown( pSurfaceManager.GetSurface( SKILLCUSTOMIZE_SUFACEPAGE, SKILLCUSTOMIZE_BTN_SPUSE_DOWN ) )
        m_pbtnSPUse.AddSurfaceFocus( pSurfaceManager.GetSurface( SKILLCUSTOMIZE_SUFACEPAGE, SKILLCUSTOMIZE_BTN_SPUSE_FOCUS ) )
        m_pbtnSPUse.AddSurfaceDisabled( pSurfaceManager.GetSurface( SKILLCUSTOMIZE_SUFACEPAGE, SKILLCUSTOMIZE_BTN_SPUSE_DOWN ) )

    if bRPUseBtn:
        m_pbtnRPUse = NTL_NEW gui.CButton( rtRPUse, m_ppnlBack, pSurfaceManager )
        m_pbtnRPUse.SetClippingMode( True )
        m_pbtnRPUse.AddSurfaceUp( pSurfaceManager.GetSurface( SKILLCUSTOMIZE_SUFACEPAGE, SKILLCUSTOMIZE_BTN_RPUSE_UP ) )
        m_pbtnRPUse.AddSurfaceDown( pSurfaceManager.GetSurface( SKILLCUSTOMIZE_SUFACEPAGE, SKILLCUSTOMIZE_BTN_RPUSE_DOWN ) )
        m_pbtnRPUse.AddSurfaceFocus( pSurfaceManager.GetSurface( SKILLCUSTOMIZE_SUFACEPAGE, SKILLCUSTOMIZE_BTN_RPUSE_FOCUS ) )
        m_pbtnRPUse.AddSurfaceDisabled( pSurfaceManager.GetSurface( SKILLCUSTOMIZE_SUFACEPAGE, SKILLCUSTOMIZE_BTN_RPUSE_DOWN ) )

    # #ifdef SCVIEWER_MODE  (preprocessor? i barely know her)
    wstrName: "str" = None

    match bySkillType:
        case SKILL:
            pSkillData = sSKILL_TBLDAT( pTblData )
            CSkillCustomizeParser.m_pTextTable.GetSkillTbl().GetText( pSkillData.Skill_Name, wstrName )
        break
        case HTB:
            pHTBData = sHTB_SET_TBLDAT( pTblData )
            CSkillCustomizeParser.m_pTextTable.GetHTBSetTbl().GetText( pHTBData.HTB_Skill_Name, wstrName )
        break
        case ACTION:
            pActionData = sACTION_TBLDAT( pTblData )
            CSkillCustomizeParser.m_pTextTable.GetActionTbl().GetText( pActionData.Action_Name, wstrName )
        break
    m_ppnlIcon.SetToolTip( wstrName )
    # #endif

def __del__(self, arg1):
    iter: "LIST_LINEITEM_ITER" = None

    for iter in range(m_listLineItem.begin(), m_listLineItem.end()):
        pLineItem = (*iter)
        NTL_DELETE( pLineItem )

    m_listLineItem.clear()

    UnsetIconTexture()

    NTL_DELETE( m_pstbMasteryName )
    NTL_DELETE( m_pbtnRPUse )
    NTL_DELETE( m_pbtnSPUse )
    NTL_DELETE( m_ppnlIcon )
    NTL_DELETE( m_ppnlBack )

def Show(self, bShow) -> "VOID":
    m_ppnlBack.Show( bShow )

def SetAlpha(self, byAlpha) -> "VOID":
    m_ppnlBack.SetAlpha( byAlpha )

def SetColor(self, byRed, byGreen, byBlue) -> "VOID":
    m_ppnlBack.SetColor( byRed, byGreen, byBlue )

def SetActive(self, bActive, pstrReport=None */, pbSPUseBtn=None */, pbRPUseBtn=None */) -> "VOID":
    szSurfaceNameArray = [ "srfBlessSkillBack", "srfBlessSkillLearnBack",
    "srfCurseSkillBack", "srfCurseSkillLearnBack",
    "srfPhysicalSkillBack", "srfPhysicalSkillLearnBack",
    "srfEnergySkillBack", "srfEnergySkillLearnBack",
    "srfHTBSkillBack", "srfHTBSkillLearnBack",
    "srfPassiveSkillBack", "srfPassiveSkillLearnBack",
    "srfMasterySkillBack", "srfMasterySkillLearnBack",
    "srfEtcSkillBack", "srfEtcSkillLearnBack" }

    enum SURFACENAME { SKILLCUSTOMIZE_SURFACE_BLESS = 0,
    SKILLCUSTOMIZE_SURFACE_CURSE = 2,
    SKILLCUSTOMIZE_SURFACE_PHYSICAL = 4,
    SKILLCUSTOMIZE_SURFACE_ENERGY = 6,
    SKILLCUSTOMIZE_SURFACE_HTB = 8,
    SKILLCUSTOMIZE_SURFACE_PASSIVE = 10,
    SKILLCUSTOMIZE_SURFACE_MASTERY = 12,
    SKILLCUSTOMIZE_SURFACE_ETC = 14 }

    buf = [None] * 256  # was RwChar[256]
    surBack: "gui.CSurface" = None
    pSurfaceManager = CSkillCustomizeParser.m_pSurfaceManager

    match m_bySkillType:
        case SKILL:
            pSkillData = sSKILL_TBLDAT( m_pTblData )

            if m_bMastery:
                surBack = pSurfaceManager.GetSurface( SKILLCUSTOMIZE_SUFACEPAGE, szSurfaceNameArray[SKILLCUSTOMIZE_SURFACE_MASTERY + bActive] )
            else:
                if pSkillData.bySkill_Class == NTL_SKILL_CLASS_PASSIVE:
                    surBack = pSurfaceManager.GetSurface( SKILLCUSTOMIZE_SUFACEPAGE, szSurfaceNameArray[SKILLCUSTOMIZE_SURFACE_PASSIVE + bActive] )
                elif pSkillData.bySkill_Class == NTL_SKILL_CLASS_ACTIVE:
                    if pSkillData.bySkill_Type == NTL_SKILL_TYPE_PHYSICAL:
                        surBack = pSurfaceManager.GetSurface( SKILLCUSTOMIZE_SUFACEPAGE, szSurfaceNameArray[SKILLCUSTOMIZE_SURFACE_PHYSICAL + bActive] )
                    elif pSkillData.bySkill_Type == NTL_SKILL_TYPE_ENERGY:
                        surBack = pSurfaceManager.GetSurface( SKILLCUSTOMIZE_SUFACEPAGE, szSurfaceNameArray[SKILLCUSTOMIZE_SURFACE_ENERGY + bActive] )
                    elif pSkillData.bySkill_Type == NTL_SKILL_TYPE_STATE:
                        if Dbo_IsForBlessBuff( pSkillData.bySkill_Active_Type ):
                            surBack = pSurfaceManager.GetSurface( SKILLCUSTOMIZE_SUFACEPAGE, szSurfaceNameArray[SKILLCUSTOMIZE_SURFACE_BLESS + bActive] )
                        elif Dbo_IsForCurseBuff( pSkillData.bySkill_Active_Type ):
                            surBack = pSurfaceManager.GetSurface( SKILLCUSTOMIZE_SUFACEPAGE, szSurfaceNameArray[SKILLCUSTOMIZE_SURFACE_CURSE + bActive] )
                        else:
                            surBack = pSurfaceManager.GetSurface( SKILLCUSTOMIZE_SUFACEPAGE, szSurfaceNameArray[SKILLCUSTOMIZE_SURFACE_ETC + bActive] )
                    else:
                        if pstrReport:
                            sprintf_s( buf, "!!! Mismatched Skill Type : [%u] SkillIdx !!!\\n", pSkillData.tblidx )
                            *pstrReport += buf

                    if pbRPUseBtn:
                        *pbRPUseBtn = True

                else:
                    if pstrReport:
                        sprintf_s( buf, "!!!Mismatched Skill Class : [%u] SkillIdx !!!\\n", pSkillData.tblidx )
                        *pstrReport += buf

            if pbSPUseBtn:
                if pSkillData.dwNextSkillTblidx != INVALID_TBLIDX or pSkillData.bSelfTrain:
                    *pbSPUseBtn = True
        break
        case HTB:
            #sHTB_SET_TBLDAT* pHTBData = reinterpret_cast<sHTB_SET_TBLDAT*>( m_pTblData );
            surBack = pSurfaceManager.GetSurface( SKILLCUSTOMIZE_SUFACEPAGE, szSurfaceNameArray[SKILLCUSTOMIZE_SURFACE_HTB + bActive] )
        break
        case ACTION:
            #sACTION_TBLDAT* pActionData = reinterpret_cast<sACTION_TBLDAT*>( m_pTblData );
            surBack = pSurfaceManager.GetSurface( SKILLCUSTOMIZE_SUFACEPAGE, szSurfaceNameArray[SKILLCUSTOMIZE_SURFACE_PASSIVE + bActive] )
        break
        case _:
            if pstrReport:
                sprintf_s( buf, "!!! Invalid Skill Type : [%u] Idx !!!", m_pTblData.tblidx )
                *pstrReport += buf

    m_ppnlBack.GetSurface().clear()
    m_ppnlBack.AddSurface( surBack )

def SetLineShow(self, bShow, byLineType) -> "VOID":
    iter: "LIST_LINEITEM_ITER" = None

    for iter in range(m_listLineItem.begin(), m_listLineItem.end()):
        pLine = (*iter)

        if pLine.GetLineType() == byLineType:
            pLine.Show( bShow )

def SetLineAlpha(self, byAlpha, byLineType) -> "VOID":
    iter: "LIST_LINEITEM_ITER" = None

    for iter in range(m_listLineItem.begin(), m_listLineItem.end()):
        pLine = (*iter)

        if pLine.GetLineType() == byLineType:
            pLine.SetAlpha( byAlpha )

def SetLineActive(self, bActive, byLineType) -> "VOID":
    iter: "LIST_LINEITEM_ITER" = None

    for iter in range(m_listLineItem.begin(), m_listLineItem.end()):
        pLine = (*iter)

        if pLine.GetLineType() == byLineType:
            pLine.SetActive( bActive )

def SetInitSkill(self, arg1) -> "VOID":
    strIconName: "str" = None

    match GetSkillType():
        case SKILL:
            pSkillData = sSKILL_TBLDAT( CSkillCustomizeParser.m_pSkillTable.FindData( m_uiBaseSkillIndex ) )
            strIconName = pSkillData.szIcon_Name
            SetSkillData( pSkillData )
        break
        case HTB:
            pHTBData = sHTB_SET_TBLDAT( CSkillCustomizeParser.m_pHTBTable.FindData( m_uiBaseSkillIndex ) )
            strIconName = pHTBData.szIcon_Name
            SetSkillData( pHTBData )
        break
        case ACTION:
            pActionData = sACTION_TBLDAT( CSkillCustomizeParser.m_pActionTable.FindData( m_uiBaseSkillIndex ) )
            strIconName = pActionData.szIcon_Name
            SetSkillData( pActionData )
        break
        case _:
            NTL_ASSERTFAIL( "CSkillCustomizeSkillItem::SetInitSkill : Invalid Skill Type" )
        return

    SetIconTexture( strIconName.c_str() )

def SetSkillData(self, pData) -> "VOID":
    m_pTblData = pData

    if m_bMastery and m_pstbMasteryName and GetSkillType() == SKILL:
        pSkillData = sSKILL_TBLDAT( pData )
        wstrMasteryName: "str" = None
        CSkillCustomizeParser.m_pTextTable.GetSkillTbl().GetText( pSkillData.Skill_Name, wstrMasteryName )
        m_pstbMasteryName.SetText( wstrMasteryName.c_str() )

def SetLine(self, pLineItem) -> "VOID":
    m_listLineItem.push_back( pLineItem )

def SetIconTexture(self, pTexture) -> "VOID":
    iter_surface: "list.iterator" = None
    surList = m_ppnlIcon.GetSurface()

    for iter_surface in range(surList.begin(), surList.end()):
        pSurface = &(*iter_surface)

        if m_bIconTextureCreated:
            DeleteTexture( pSurface.m_pTexture, m_bIconTextureCreated )
            pSurface.m_pTexture = pTexture
        else:
            pSurface.m_pTexture = pTexture

def SetIconTexture(self, szFileName) -> "VOID":
    iter_surface: "list.iterator" = None
    surList = m_ppnlIcon.GetSurface()

    for iter_surface in range(surList.begin(), surList.end()):
        pSurface = &(*iter_surface)

        if m_bIconTextureCreated:
            DeleteTexture( pSurface.m_pTexture, m_bIconTextureCreated )
            pSurface.m_pTexture = CreateTexture( szFileName, m_bIconTextureCreated )
        else:
            pSurface.m_pTexture = CreateTexture( szFileName, m_bIconTextureCreated )

def UnsetIconTexture(self, arg1) -> "VOID":
    iter_surface: "list.iterator" = None
    surList = m_ppnlIcon.GetSurface()

    for iter_surface in range(surList.begin(), surList.end()):
        pSurface = &(*iter_surface)

        if m_bIconTextureCreated:
            DeleteTexture( pSurface.m_pTexture, m_bIconTextureCreated )
        else:
            pSurface.m_pTexture = None

def CreateTexture(self, szFileName, bCreateFlag) -> "gui.CTexture":
    buf = "Icon\\"
    buf += szFileName

    pImage = None
    pImage = g_TextureMgr.CreateTexture( buf.c_str() )

    if not pImage:
        pImage = g_TextureMgr.CreateTexture( "icon\\DEF_NTL_ICO.png" )

    if pImage:
        *bCreateFlag = True

    return pImage

def DeleteTexture(self, ppTexture, bCreateFlag) -> "VOID":
    if *ppTexture:
        g_TextureMgr.DeleteTexture( *ppTexture )
        *ppTexture = None
        *bCreateFlag = False

def GetSkillPosition(self, arg1) -> "CRectangle":
    rect = m_ppnlBack.GetPosition()

    if not m_bMastery:
        rect.left += LINE_OFFSET
        rect.top += LINE_OFFSET
        rect.right -= LINE_OFFSET
        rect.bottom -= LINE_OFFSET

    return rect

def GetBottomPos(self, arg1) -> "RwInt32":
    nBottomPos = GetSkillPosition().bottom

    iter: "LIST_LINEITEM_ITER" = None

    for iter in range(m_listLineItem.begin(), m_listLineItem.end()):
        pLineItem = (*iter)
        nLineBottom = pLineItem.GetBottomPos()

        if nBottomPos < nLineBottom:
            nBottomPos = nLineBottom

    return nBottomPos

def GetSkillScreenRect(self) -> "CRectangle":
    return m_ppnlBack.GetScreenRect()

def GetSkillRectangle(self) -> "CRectangle":
    return m_ppnlBack.GetClippingRect()

def IsShow(self, arg1) -> "bool":
    return m_ppnlBack.IsVisible()

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# stSKILLCUSTOMIZEPARSEDDATA

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# stSKILLCUSTOMIZEPARSEDSKILL

def __init__(self, byType):
    super().__init__()  # was a C++ initializer list: stSKILLCUSTOMIZEPARSEDDATA( SKILL ), bySkillType( byType )
    nX = 0
    nY = 0
    bMastery = False
    tblidx = INVALID_TBLIDX

def SetData(self, szDataName, szDataValue, strReport) -> "RwBool":
    bufName = [None] * 256  # was RwChar[256]
    bufValue = [None] * 256  # was RwChar[256]
    strcpy_s( bufName, 256, szDataName )
    _strlwr_s( bufName, 256 )

    if not strcmp( bufName, "x" ):
        nX = atoi( szDataValue )
    elif not strcmp( bufName, "y" ):
        nY = atoi( szDataValue )
    elif not strcmp( bufName, "mastery" ):
        strcpy_s( bufValue, 256, szDataValue )
        _strlwr_s( bufValue, 256 )

        if not strcmp( bufValue, "true" ):
            bMastery = True
        elif not strcmp( bufValue, "false" ):
            bMastery = False
        else:
            strReport += "[ " + m_strName + " ] : type Mastery is Wrong"
            return False
    elif not strcmp( bufName, "base_skillindex" ):
        tblidx = atoi( szDataValue )
    else:
        strReport += "[ " + m_strName + " ] : Value Name is Wrong"
        return False

    return True

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# stSKILLCUSTOMIZEPARSEDLINE

def __init__(self, byType):
    super().__init__()  # was a C++ initializer list: stSKILLCUSTOMIZEPARSEDDATA( LINE ), byLineType ( byType )
    byBeginLinePos = LINE_POS_INVALID
    byEndLinePos = LINE_POS_INVALID

def SetData(self, szDataName, szDataValue, strReport) -> "RwBool":
    bufName = [None] * 256  # was RwChar[256]
    bufValue = [None] * 256  # was RwChar[256]
    strcpy_s( bufName, 256, szDataName )
    _strlwr_s( bufName, 256 )

    if not strcmp( bufName, "begin_skill" ):
        strBeginSkillName = szDataValue
    elif not strcmp( bufName, "end_skill" ):
        strEndSkillName = szDataValue
    elif not strcmp( bufName, "begin_attachpos" ):
        strcpy_s( bufValue, 256, szDataValue )
        _strlwr_s( bufValue, 256 )

        byBeginLinePos = GetPosition( bufValue )

        if byBeginLinePos == INVALID_BYTE:
            strReport += "[ " + m_strName + " ] : Begin LinePos is Wrong"
            return False
    elif not strcmp( bufName, "end_attachpos" ):
        strcpy_s( bufValue, 256, szDataValue )
        _strlwr_s( bufValue, 256 )

        byEndLinePos = GetPosition( bufValue )

        if byEndLinePos == INVALID_BYTE:
            strReport += "[ " + m_strName + " ] : End LinePos is Wrong"
            return False
    else:
        strReport += "[ " + m_strName + " ] : Value Name is Wrong"
        return False

    return True

def GetPosition(self, szValue) -> "RwUInt8":
    bufValue = [None] * 256  # was RwChar[256]
    strcpy_s( bufValue, 256, szValue )
    _strlwr_s( bufValue, 256 )

    if not strcmp( bufValue, "up" ):
        return LINE_POS_UP
    elif not strcmp( bufValue, "down" ):
        return LINE_POS_DOWN
    elif not strcmp( bufValue, "right" ):
        return LINE_POS_RIGHT
    elif not strcmp( bufValue, "left" ):
        return LINE_POS_LEFT

    return INVALID_BYTE

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CSkillCustoizeParser

CSkillTable* CSkillCustomizeParser.m_pSkillTable = None
CHTBSetTable* CSkillCustomizeParser.m_pHTBTable = None
CActionTable* CSkillCustomizeParser.m_pActionTable = None
CTextAllTable* CSkillCustomizeParser.m_pTextTable = None
gui.CSurfaceManager* CSkillCustomizeParser.m_pSurfaceManager = None

def __init__(self, szFileName):
    if not CheckStaticValue():
        return

    str strFileName( szFileName )
    gui.CComponentTokenizer lexer( strFileName )

    if not lexer.IsSuccess():
        m_strError = "[[ " + strFileName + " ]]" + " file does not exist\\n"
        return

    class EParseState(IntEnum):
        PARSE_GLOBAL = auto()  # 전체 frame
        PARSE_COMPONENT_TYPE = auto()  # component type
        PARSE_COMPONENT_NAME = auto()  # component name
        PARSE_COMPONENT = auto()
        PARSE_VARIABLE_NAME = auto()  # variable name
        PARSE_VARIABLE_VALUE = auto()  # variable value

    State = PARSE_GLOBAL
    pParsedData = None
    pLastParsedData = None
    str strVariableName, strVariableValue

    while True:
        token = lexer.PeekNextToken()

        match State:
            case PARSE_GLOBAL:
                pParsedData = IsValidType(token.c_str())
                if pParsedData:
                    # an existing component type is being declared.
                    State = PARSE_COMPONENT_TYPE
                elif token == "":
                    # end of Script.
                    m_strError.clear()
                    return
                else:
                    m_strError = "[" + token + "] Type Name is Wrong\\n"
                    ErrorBeforeThis( pLastParsedData )
                    return
            break
            case PARSE_COMPONENT_TYPE:
                if token == "{":
                    m_strError = "Name is Invalid\\n"
                    NTL_DELETE( pParsedData )
                    ErrorBeforeThis( pLastParsedData )
                    return
                else:
                    if pParsedData.GetType() == stSKILLCUSTOMIZEPARSEDDATA.SKILL:
                        if m_mapParsedSkillData.find( token ) != m_mapParsedSkillData.end():
                            m_strError = "Name Error. Same Skill Name Exist. [" + token + "]\\n"
                            NTL_DELETE( pParsedData )
                            ErrorBeforeThis( pLastParsedData )
                            return

                        pParsedData.SetName( token.c_str() )
                    elif pParsedData.GetType() == stSKILLCUSTOMIZEPARSEDDATA.LINE:
                        if m_mapParsedLineData.find( token ) != m_mapParsedLineData.end():
                            m_strError = "Name Error. Same Line Name Exist. [" + token + "]\\n"
                            NTL_DELETE( pParsedData )
                            ErrorBeforeThis( pLastParsedData )
                            return

                        pParsedData.SetName( token.c_str() )

                    State = PARSE_COMPONENT_NAME
            break
            case PARSE_COMPONENT_NAME:
                if token != "{":
                    m_strError = "Missing '{' following declaration of [ " + pParsedData.GetName() + " ]\\n"
                    NTL_DELETE( pParsedData )
                    return

                State = PARSE_COMPONENT
            break
            case PARSE_COMPONENT:
                if token == "}":
                    # declaration of current component is finished
                    if pParsedData.GetType() == stSKILLCUSTOMIZEPARSEDDATA.SKILL:
                        m_mapParsedSkillData[pParsedData.GetName()] = stSKILLCUSTOMIZEPARSEDSKILL( pParsedData )
                    elif pParsedData.GetType() == stSKILLCUSTOMIZEPARSEDDATA.LINE:
                        m_mapParsedLineData[pParsedData.GetName()] = stSKILLCUSTOMIZEPARSEDLINE( pParsedData )

                    pParsedData = None
                    State = PARSE_GLOBAL
                elif token.length() == 1 and lexer.IsOperator(token[0]):
                    m_strError = "Expected variable-name of '}' of [ " + pParsedData.GetName() + " ]\\n"
                    NTL_DELETE( pParsedData )
                    return
                else:
                    # we've entered the declaration of a VriableName
                    State = PARSE_VARIABLE_NAME
                    strVariableName = token
                    strVariableValue.clear()
            break
            case PARSE_VARIABLE_NAME:
                if token == "=":
                    # a component option with a value is being declared
                    State = PARSE_VARIABLE_VALUE
                elif token == ";":
                    # a component option without a value is being declared
                    m_strError = "No Value in " + strVariableName + "of [ " + pParsedData.GetName() + " ]\\n"
                    strVariableName.clear()
                    NTL_DELETE( pParsedData )
                    return
                else:
                    m_strError = "Expected = Operator " + strVariableValue + "of [ " + pParsedData.GetName() + " ]\\n"
                    NTL_DELETE( pParsedData )
                    return
            break
            case PARSE_VARIABLE_VALUE:
                if token == ";":
                    if not pParsedData.SetData( strVariableName.c_str(), strVariableValue.c_str(), m_strError ):
                        NTL_DELETE( pParsedData )
                        return

                    strVariableName.clear()
                    strVariableValue.clear()
                    State = PARSE_COMPONENT
                else:
                    strVariableValue += token
            break
        lexer.PopToPeek()

def __del__(self, arg1):
    iter: "MAP_SKILLITEM_ITER" = None

    for iter in range(m_mapSkillItem.begin(), m_mapSkillItem.end()):
        pItem = (*iter).second
        NTL_DELETE( pItem )

    m_mapSkillItem.clear()

    DeleteParsedItem()

def GenerateGuiItem(self, pParent) -> "RwBool":
    iter: "MAP_PARSED_SKILLDATA_ITER" = None

    # #ifdef SCVIEWER_MODE
    nYLimit = pParent.GetHeight()
    # #endif

    for iter in range(m_mapParsedSkillData.begin(), m_mapParsedSkillData.end()):
        pData = (*iter).second
        pTableData = None

        match pData.bySkillType:
            case SKILL_TYPE_SKILL:
                pTableData = sTBLDAT( m_pSkillTable.FindData( pData.tblidx ) )
                break
            case SKILL_TYPE_HTB:
                pTableData = sTBLDAT( m_pHTBTable.FindData( pData.tblidx ) )
                break
            case SKILL_TYPE_ACTION:
                pTableData = sTBLDAT( m_pActionTable.FindData( pData.tblidx ) )
                break

        if not pTableData:
            buf = [None] * 256  # was RwChar[256]
            sprintf_s( buf, "\n [ %s ] Skill Component has wrong TblIdx ( %u )\\n", pData.GetName().c_str(), pData.tblidx )
            m_strError += buf
            continue

        pSkillItem = NTL_NEW CSkillCustomizeSkillItem( pParent, pData.bySkillType, pTableData, pData.bMastery, pData.nX, pData.nY, m_pSurfaceManager, m_strError )
        m_mapSkillItem[pData.GetName()] = pSkillItem

        # #ifdef SCVIEWER_MODE
        if pSkillItem.GetSkillPosition().bottom > nYLimit:
            nYLimit = pSkillItem.GetSkillPosition().bottom
        # #endif

    iterline: "MAP_PARSED_LINEDATA_ITER" = None

    for iterline in range(m_mapParsedLineData.begin(), m_mapParsedLineData.end()):
        pData = (*iterline).second

        pBeginSkillItem = None
        pEndSkillItem = None
        iterItem: "MAP_SKILLITEM_ITER" = None

        iterItem = m_mapSkillItem.find( pData.strBeginSkillName )
        if iterItem != m_mapSkillItem.end():
            pBeginSkillItem = (*iterItem).second

        iterItem = m_mapSkillItem.find( pData.strEndSkillName )
        if iterItem != m_mapSkillItem.end():
            pEndSkillItem = (*iterItem).second

        if not pBeginSkillItem:
            m_strError += "\n begin_skill [ " + pData.strBeginSkillName + " ] does not exists\\n"
            continue
        elif not pEndSkillItem:
            m_strError += "\n end_skill [ " + pData.strEndSkillName + " ] does not exists\\n"
            continue

        pLineItem = NTL_NEW CSkillCustomizeLineItem( pParent, pData.byLineType, pData.byBeginLinePos, pData.byEndLinePos, pBeginSkillItem, pEndSkillItem, iterline.first, m_strError )

        # peessi : 업그레이드 여부는 End쪽에서 검사. Option Line은 Begin쪽에서 관리.
        if pData.byLineType == LINE_TYPE_UPGRADE:
            pEndSkillItem.SetLine( pLineItem )
        else:
            pBeginSkillItem.SetLine( pLineItem )

        # #ifdef SCVIEWER_MODE
        if pLineItem.GetBottomPos() > nYLimit:
            nYLimit = pLineItem.GetBottomPos()
        # #endif

    DeleteParsedItem()

    # #ifdef SCVIEWER_MODE
    #	부모 높이 설정은 기본적으로 안보이는 스킬 때문에 하부로 이동... 뷰어모드로 빌드할때는 다 보이게 한다.
    if nYLimit > pParent.GetHeight():
        pParent.SetHeight( nYLimit )
    # #endif

    return True

def IsValidType(self, szTypeName) -> "stSKILLCUSTOMIZEPARSEDDATA":
    pData = None
    bufType = [None] * 256  # was RwChar[256]
    strcpy_s( bufType, 256, szTypeName )
    _strlwr_s( bufType, 256 )

    if not strcmp( bufType, "skill" ):
        pData = NTL_NEW stSKILLCUSTOMIZEPARSEDSKILL( SKILL_TYPE_SKILL )
    elif not strcmp( bufType, "htb" ):
        pData = NTL_NEW stSKILLCUSTOMIZEPARSEDSKILL( SKILL_TYPE_HTB )
    elif not strcmp( bufType, "action" ):
        pData = NTL_NEW stSKILLCUSTOMIZEPARSEDSKILL( SKILL_TYPE_ACTION )
    elif not strcmp( bufType, "upgradeline" ):
        pData = NTL_NEW stSKILLCUSTOMIZEPARSEDLINE( LINE_TYPE_UPGRADE )
    elif not strcmp( bufType, "optionline" ):
        pData = NTL_NEW stSKILLCUSTOMIZEPARSEDLINE( LINE_TYPE_OPTION )

    return pData

def SetCommonData(self, pSkillTable, pHTBTable, pActionTable, pTextTable, pSurfaceManager) -> "VOID":
    m_pSkillTable = pSkillTable
    m_pHTBTable = pHTBTable
    m_pActionTable = pActionTable
    m_pTextTable = pTextTable
    m_pSurfaceManager = pSurfaceManager

def CheckStaticValue(self, arg1) -> "RwBool":
    bRes = True

    if not m_pSkillTable:
        m_strError = "[[ SkillTable  ]] table does not exist\\n"
        bRes = False

    if not m_pHTBTable:
        m_strError += "[[ HTBTable ]] table does not exist\\n"
        bRes = False

    if not m_pActionTable:
        m_strError += "[[ ActionTable ]] table does not exist\\n"
        bRes = False

    if not m_pSurfaceManager:
        m_strError += "[[ SurfaceManager ]] does not exist\\n"
        bRes = False

    return bRes

def DeleteParsedItem(self, arg1) -> "VOID":
    iter_line: "MAP_PARSED_LINEDATA_ITER" = None

    for iter_line in range(m_mapParsedLineData.begin(), m_mapParsedLineData.end()):
        pLine = (*iter_line).second
        NTL_DELETE( pLine )

    m_mapParsedLineData.clear()

    iter_skill: "MAP_PARSED_SKILLDATA_ITER" = None

    for iter_skill in range(m_mapParsedSkillData.begin(), m_mapParsedSkillData.end()):
        pSkill = (*iter_skill).second
        NTL_DELETE( pSkill )

    m_mapParsedSkillData.clear()

def ErrorBeforeThis(self, pData) -> "VOID":
    if pData:
        m_strError += "!! Parse Error Before [" + pData.GetName() + " ] !!"
