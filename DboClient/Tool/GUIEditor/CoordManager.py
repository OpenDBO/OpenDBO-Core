# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/CoordManager.py

Python module, lovingly hand-ported from `DboClient/Tool/GUIEditor/CoordManager.cpp` (318 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from ..coordmanager import *  # noqa: F403 (it is fine)

MOVEFACTOR = 64

def __init__(self):
    InitMember()

def __del__(self):
    Destroy()

def InitMember(self) -> None:
    m_rcImage = CRect( 0, 0, 0, 0 )
    m_rcView = CRect( 0, 0, 0, 0 )
    m_rcImage = CRect( 0, 0, 0, 0 )
    m_ptOffset = CPoint( 0, 0 )
    m_rcClient = CRect( 0, 0, 0, 0 )

    m_nMargin = 0
    m_nMouseDelta = 0

    m_fScaleFactor = 1.0
    m_fFixXScaleFactor = 1.0
    m_fFixYScaleFactor = 1.0

    m_pView = None

def Reset(self) -> None:
    m_rcImage = CRect( 0, 0, 0, 0 )
    m_ptOffset = CPoint( 0, 0 )
    m_nMouseDelta = 0
    m_fScaleFactor = 1.0
    m_fFixXScaleFactor = 1.0
    m_fFixYScaleFactor = 1.0

def Create(self, pView, nMargin) -> None:
    m_pView = pView
    m_nMargin = nMargin

def SetMouseDelta(self, nDelta) -> None:
    m_nMouseDelta = m_nMouseDelta + nDelta

    # Delta 한계
    if m_nMouseDelta > 1200:
        m_nMouseDelta = 1200
    elif m_nMouseDelta < -360:
        m_nMouseDelta = -360

    fTemp = ( m_nMouseDelta / 120 )

    if m_nMouseDelta == 0:
        m_fScaleFactor = 1.0
    elif m_nMouseDelta > 0:
        m_fScaleFactor = fTemp + 1
    elif m_nMouseDelta < 0:
        m_fScaleFactor = 1 / -fTemp

    SetFixScaleFactor()

def FixMousePt(self, point) -> "CPoint":
    CPoint ptResult( 0, 0 )

    ptResult = point

    # 여백 공간 적용.
    ptResult.x -= m_nMargin
    ptResult.y -= m_nMargin

    # 여백내의 공간으로 수정.
    if point.x < m_nMargin:
        ptResult.x = 0
    if point.y < m_nMargin:
        ptResult.y = 0
    if point.x > m_rcClient.right - m_nMargin + 1:
        ptResult.x = m_rcClient.right - 2 * m_nMargin + 1
    if point.y > m_rcClient.bottom - m_nMargin + 1:
        ptResult.y = m_rcClient.bottom - 2 * m_nMargin + 1

    # ScaleFactor 적용. Offset 적용.
    ptResult.x = ( ptResult.x / m_fFixXScaleFactor ) + m_ptOffset.x
    ptResult.y = ( ptResult.y / m_fFixYScaleFactor ) + m_ptOffset.y

    return ptResult

def GetDestRect(self) -> "CRect":
    # Result Rect는 width(), height() 값이 right, bottom에 들어있다.
    CRect rcResult( 0, 0, 0, 0 )

    rcResult.left = m_nMargin
    rcResult.top = m_nMargin
    rcResult.right = m_rcView.right
    rcResult.bottom = m_rcView.bottom

    return rcResult

def GetSrcRect(self) -> "CRect":
    # Result Rect는 width(), height() 값이 right, bottom에 들어있다.
    CRect rcResult( 0, 0, 0, 0 )

    rcResult.left = m_ptOffset.x
    rcResult.top = m_ptOffset.y
    rcResult.right = ( m_rcView.right / m_fScaleFactor )
    rcResult.bottom = ( m_rcView.bottom / m_fScaleFactor )

    return rcResult

def PtInMargin(self, point) -> "CCoordManager.MARGINRECT":
    # if( point.x < 0 || point.y < 0 || point.x > m_rcClient.right || point.y > m_rcClient.bottom )
    # return CENTER;

    # 왼쪽
    if point.x < m_nMargin:
        if point.y < m_nMargin:
            return LEFTUP
        elif point.y > m_nMargin + m_rcView.bottom:
            return LEFTDOWN
        else:
            return LEFT
    # 오른쪽
    elif point. x > m_nMargin + m_rcView.right:
        if point.y < m_nMargin:
            return RIGHTUP
        elif point.y > m_nMargin + m_rcView.bottom:
            return RIGHTDOWN
        else:
            return RIGHT
    # 중앙
    else:
        if point.y < m_nMargin:
            return UP
        elif point.y > m_nMargin + m_rcView.bottom:
            return DOWN
        else:
            return CENTER

    #// 왼쪽
    #if( point.x < 0 )
    #{
    #	if( point.y < 0 )
    #		return LEFTUP;
    #	else if( point.y > m_rcClient.right )
    #		return LEFTDOWN;
    #	else
    #		return LEFT;
    #}
    #// 오른쪽
    #else if( point. x > m_rcClient.right )
    #{
    #	if( point.y < 0 )
    #		return RIGHTUP;
    #	else if( point.y > 0 + m_rcClient.bottom )
    #		return RIGHTDOWN;
    #	else
    #		return RIGHT;
    #}
    #// 중앙
    #else
    #{
    #	if( point.y < 0 )
    #		return UP;
    #	else if( point.y > 0 + m_rcClient.bottom )
    #		return DOWN;
    #	else
    #		return CENTER;
    #}

def MarginMove(self, eMarginRect) -> None:
    if not IsScrollNeed():
        return

    nFactor = ( MOVEFACTOR / m_fScaleFactor )

    match eMarginRect:
        case CENTER:
            return
        case UP:
            m_ptOffset.y -= nFactor
            break
        case DOWN:
            m_ptOffset.y += nFactor
            break
        case LEFT:
            m_ptOffset.x -= nFactor
            break
        case RIGHT:
            m_ptOffset.x += nFactor
            break
        case LEFTUP:
            m_ptOffset.x -= nFactor
            m_ptOffset.y -= nFactor
            break
        case LEFTDOWN:
            m_ptOffset.x -= nFactor
            m_ptOffset.y += nFactor
            break
        case RIGHTUP:
            m_ptOffset.x += nFactor
            m_ptOffset.y -= nFactor
            break
        case RIGHTDOWN:
            m_ptOffset.x += nFactor
            m_ptOffset.y += nFactor
            break

    FixOffset()
    #char buf[256];
    #sprintf( buf, "MoveoffsetX : %d, MoveoffsetY : %d\n", m_ptOffset.x, m_ptOffset.y );
    #OutputDebugString( buf );

def IsScrollNeed(self) -> "BOOL":
    if IsHScrollNeed() or IsVScrollNeed():
        return True

    return False

def IsHScrollNeed(self) -> "BOOL":
    if ( m_rcImage.Width() * m_fFixXScaleFactor ) > m_rcView.Width():
        return True

    return False

def IsVScrollNeed(self) -> "BOOL":
    if ( m_rcImage.Height() * m_fFixYScaleFactor ) > m_rcView.Height():
        return True

    return False

def FixOffset(self) -> None:
    # offset 보정.
    if m_ptOffset.x < 0:
        m_ptOffset.x = 0
    if m_ptOffset.y < 0:
        m_ptOffset.y = 0
    if IsHScrollNeed():
        if m_ptOffset.x > ( ( ( m_rcImage.right * m_fFixXScaleFactor ) - m_rcView.right ) / m_fFixXScaleFactor ):
            m_ptOffset.x = ( ( ( m_rcImage.right * m_fFixXScaleFactor ) - m_rcView.right ) / m_fFixXScaleFactor )
    if IsVScrollNeed():
        if m_ptOffset.y > ( ( ( m_rcImage.bottom * m_fFixYScaleFactor ) - m_rcView.bottom ) / m_fFixYScaleFactor ):
            m_ptOffset.y = ( ( ( m_rcImage.bottom * m_fFixYScaleFactor ) - m_rcView.bottom ) / m_fFixYScaleFactor )


def SetPtToCenter(self, point) -> None:
    CPoint FixPoint, NewOffset
    FixPoint = FixMousePt( point )
    NewOffset = CPoint( 0, 0 )
    if IsHScrollNeed():
        NewOffset.x = FixPoint.x - ( ( m_rcView.right / ( 2 * m_fFixXScaleFactor ) ) )
    if IsVScrollNeed():
        NewOffset.y = FixPoint.y - ( ( m_rcView.bottom / ( 2 * m_fFixYScaleFactor ) ) )

    m_ptOffset = NewOffset

    FixOffset()

def SetOffset(self, point) -> None:
    m_ptOffset = point

    FixOffset()

def MoveOffset(self, point) -> None:
    if IsHScrollNeed():
        m_ptOffset.x += point.x
    if IsVScrollNeed():
        m_ptOffset.y += point.y

    FixOffset()

def SetClientRect(self, cx, cy) -> None:
    m_rcClient = CRect( 0, 0, cx, cy )
    SetViewRect()

def SetViewRect(self) -> None:
    m_rcView = CRect( 0, 0, m_rcClient.right - 2 * m_nMargin, m_rcClient.bottom - 2 * m_nMargin )
    SetFixScaleFactor()

def SetMargin(self, nMargin) -> None:
    m_nMargin = nMargin
    SetViewRect()

def SetFixScaleFactor(self) -> None:
    # 소숫점 6자리 이하에서 내림 현상이 일어나므로 임의 올림.
    m_fFixXScaleFactor = ( m_rcView.right / ( m_rcView.right / m_fScaleFactor ) ) + 0.000001
    m_fFixYScaleFactor = ( m_rcView.bottom / ( m_rcView.bottom / m_fScaleFactor ) ) + 0.000001
    FixOffset()
