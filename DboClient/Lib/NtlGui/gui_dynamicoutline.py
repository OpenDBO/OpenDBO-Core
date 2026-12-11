# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_dynamicoutline.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_dynamicoutline.cpp` (306 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_DynamicOutline import *  # noqa: F403 (it is fine)
from gui_renderer import *  # noqa: F403 (it is fine)

START_GUI

#//////////////////////////////////////////////////////////////////////////////
# Constructor & Destructor

def __init__(self, pComponent, bBalloon):
    super().__init__()  # was a C++ initializer list: m_pComponent( pComponent ), m_bInitialized( FALSE ), m_bBalloon( bBalloon ),
    m_nTailX( 0 ), m_nLeftCX( 0 ), m_nRightCX( 0 ), m_nTopCY( 0 ), m_nBottomCY( 0 )

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


#//////////////////////////////////////////////////////////////////////////////
# Operations

def GetLeftCornerCX(self, arg1) -> "INT":
    nLTCX = m_Surfaces[LTC].m_Original.rtRect.GetWidth()
    nLBCX = m_Surfaces[LBC].m_Original.rtRect.GetWidth()

    return ( nLTCX > nLBCX ) ? nLTCX : nLBCX

def GetRightCornerCX(self, arg1) -> "INT":
    nRTCX = m_Surfaces[RTC].m_Original.rtRect.GetWidth()
    nRBCX = m_Surfaces[RBC].m_Original.rtRect.GetWidth()

    return ( nRTCX > nRBCX ) ? nRTCX : nRBCX

def SetSurfaces(self, options) -> "VOID":
    if m_pComponent == None:
        return

    if options.Exists( "balloontail" ):
        m_bBalloon = options.GetValueAsBool( "balloontail" )

    if options.Exists( "surface_file" ):
        file = options.GetValue( "surface_file" )
        pSurfaceManager = m_pComponent.GetSurfaceManager()

        if pSurfaceManager:
            AddSurface( LTC, pSurfaceManager.GetSurface( file,options.GetValue("surface_corner_lefttop",0) ) )
            AddSurface( RTC, pSurfaceManager.GetSurface( file,options.GetValue("surface_corner_righttop",0) ) )
            AddSurface( LBC, pSurfaceManager.GetSurface( file,options.GetValue("surface_corner_leftbottom",0) ) )
            AddSurface( RBC, pSurfaceManager.GetSurface( file,options.GetValue("surface_corner_rightbottom",0) ) )
            AddSurface( LL, pSurfaceManager.GetSurface( file,options.GetValue("surface_line_left",0) ) )
            AddSurface( TL, pSurfaceManager.GetSurface( file,options.GetValue("surface_line_top",0) ) )
            AddSurface( RL, pSurfaceManager.GetSurface( file,options.GetValue("surface_line_right",0) ) )
            AddSurface( BL1, pSurfaceManager.GetSurface( file,options.GetValue("surface_line_bottom",0) ) )

            if m_bBalloon:
                AddSurface( BL2, pSurfaceManager.GetSurface( file,options.GetValue("surface_line_bottom",0) ) )

            AddSurface( CENTER, pSurfaceManager.GetSurface( file, options.GetValue("surface_center", 0) ) )

            m_nLeftCX = m_Surfaces[LL].m_Original.rtRect.GetWidth()
            m_nRightCX = m_Surfaces[RL].m_Original.rtRect.GetWidth()
            m_nTopCY = m_Surfaces[TL].m_Original.rtRect.GetHeight()
            m_nBottomCY = m_Surfaces[BL1].m_Original.rtRect.GetHeight()

            if m_bBalloon:
                AddSurface( TAIL, pSurfaceManager.GetSurface( file,options.GetValue("surface_balloontail",0) ) )

                m_cxTail = m_Surfaces[TAIL].m_Original.rtRect.GetWidth()
                m_cyTail = m_Surfaces[TAIL].m_Original.rtRect.GetHeight()
                m_nBottomCY = m_cyTail

            m_bInitialized = True

    if options.Exists( "left_cx" ):
        m_nLeftCX = options.GetValueAsInt( "left_cx" )

    if options.Exists( "right_cx" ):
        m_nRightCX = options.GetValueAsInt( "right_cx" )

    if options.Exists( "top_cy" ):
        m_nTopCY = options.GetValueAsInt( "top_cy" )

    if options.Exists( "bottom_cy" ):
        m_nBottomCY = options.GetValueAsInt( "bottom_cy" )

def AddSurface(self, ePart, surface) -> "VOID":
    m_Surfaces[ePart] = surface

def AddSurfaces(self, surCenter, surLTC, surRTC, surLBC, surRBC, surLL, surTL, surRL, surBL, surTail) -> "VOID":
    AddSurface( CENTER, surCenter )
    AddSurface( LTC, surLTC )
    AddSurface( RTC, surRTC )
    AddSurface( LBC, surLBC )
    AddSurface( RBC, surRBC )
    AddSurface( LL, surLL )
    AddSurface( TL, surTL )
    AddSurface( RL, surRL )
    AddSurface( BL1, surBL )
    AddSurface( BL2, surBL )

    m_nLeftCX = surLL.m_Original.rtRect.GetWidth()
    m_nRightCX = surRL.m_Original.rtRect.GetWidth()
    m_nTopCY = surTL.m_Original.rtRect.GetHeight()
    m_nBottomCY = surBL.m_Original.rtRect.GetHeight()

    if m_bBalloon:
        AddSurface( TAIL, surTail )
        m_cxTail = surTail.m_Original.rtRect.GetWidth()
        m_cyTail = surTail.m_Original.rtRect.GetHeight()
        m_nBottomCY = m_cyTail

    m_bInitialized = True

def Paint(self, bRenderTop) -> "VOID":
    INT i, nCount

    if m_bBalloon:
        nCount = NUM_SURFACE
    else:
        nCount = NUM_SURFACE - 2

    for i in range(0, nCount):
        g_GuiRenderer.RenderQueue( &( m_Surfaces[i].m_SnapShot ), m_Surfaces[i].m_pTexture, bRenderTop )

def SetOutScreenRect(self, OutRect, nTailX=0 */) -> "VOID":
    if not m_bInitialized:
        return

    ltc = &m_Surfaces[LTC]
    rtc = &m_Surfaces[RTC]
    lbc = &m_Surfaces[LBC]
    rbc = &m_Surfaces[RBC]
    ll = &m_Surfaces[LL]
    tl = &m_Surfaces[TL]
    rl = &m_Surfaces[RL]
    bl1 = &m_Surfaces[BL1]
    center = &m_Surfaces[CENTER]
    bl2 = None
    tail = None

    m_rcOutRect = OutRect
    m_nTailX = nTailX

    if m_bBalloon:
        bl2 = m_Surfaces[BL2]
        tail = m_Surfaces[TAIL]
        OutRect.bottom += ( bl1.m_Original.rtRect.GetHeight() - tail.m_Original.rtRect.GetHeight() )
        nTailX += OutRect.left


    # Left Top Corner
    ltc.m_SnapShot.rtRect.left = OutRect.left
    ltc.m_SnapShot.rtRect.top = OutRect.top
    ltc.m_SnapShot.rtRect.right = OutRect.left + ltc.m_Original.rtRect.GetWidth()
    ltc.m_SnapShot.rtRect.bottom = OutRect.top + ltc.m_Original.rtRect.GetHeight()

    # Right Top Corner
    rtc.m_SnapShot.rtRect.left = OutRect.right - rtc.m_Original.rtRect.GetWidth()
    rtc.m_SnapShot.rtRect.top = OutRect.top
    rtc.m_SnapShot.rtRect.right = OutRect.right
    rtc.m_SnapShot.rtRect.bottom = OutRect.top + rtc.m_Original.rtRect.GetHeight()

    # Left Bottom Corner

    lbc.m_SnapShot.rtRect.left = OutRect.left
    lbc.m_SnapShot.rtRect.top = OutRect.bottom - lbc.m_Original.rtRect.GetHeight()
    lbc.m_SnapShot.rtRect.right = OutRect.left + lbc.m_Original.rtRect.GetWidth()
    lbc.m_SnapShot.rtRect.bottom = OutRect.bottom

    # Right Bottom Corner
    rbc.m_SnapShot.rtRect.left = OutRect.right - rbc.m_Original.rtRect.GetWidth()
    rbc.m_SnapShot.rtRect.top = OutRect.bottom - rbc.m_Original.rtRect.GetHeight()
    rbc.m_SnapShot.rtRect.right = OutRect.right
    rbc.m_SnapShot.rtRect.bottom = OutRect.bottom

    # Left Line
    ll.m_SnapShot.rtRect.left = OutRect.left
    ll.m_SnapShot.rtRect.top = OutRect.top + ltc.m_Original.rtRect.GetHeight()
    ll.m_SnapShot.rtRect.right = OutRect.left + ll.m_Original.rtRect.GetWidth()
    ll.m_SnapShot.rtRect.bottom = OutRect.bottom - lbc.m_Original.rtRect.GetHeight()

    # Right Line
    rl.m_SnapShot.rtRect.left = OutRect.right - rl.m_Original.rtRect.GetWidth()
    rl.m_SnapShot.rtRect.top = OutRect.top + rtc.m_Original.rtRect.GetHeight()
    rl.m_SnapShot.rtRect.right = OutRect.right
    rl.m_SnapShot.rtRect.bottom = OutRect.bottom - rbc.m_Original.rtRect.GetHeight()

    # Top Line
    tl.m_SnapShot.rtRect.left = OutRect.left + ltc.m_Original.rtRect.GetWidth()
    tl.m_SnapShot.rtRect.top = OutRect.top
    tl.m_SnapShot.rtRect.right = OutRect.right - rtc.m_Original.rtRect.GetWidth()
    tl.m_SnapShot.rtRect.bottom = OutRect.top + tl.m_Original.rtRect.GetHeight()

    # BottomLine
    bl1.m_SnapShot.rtRect.left = OutRect.left + lbc.m_Original.rtRect.GetWidth()
    bl1.m_SnapShot.rtRect.top = OutRect.bottom - bl1.m_Original.rtRect.GetHeight()
    bl1.m_SnapShot.rtRect.right = OutRect.right - rbc.m_Original.rtRect.GetWidth()
    bl1.m_SnapShot.rtRect.bottom = OutRect.bottom

    # Center
    center.m_SnapShot.rtRect.left = OutRect.left + ll.m_Original.rtRect.GetWidth()
    center.m_SnapShot.rtRect.top = OutRect.top + tl.m_Original.rtRect.GetHeight()
    center.m_SnapShot.rtRect.right = OutRect.right - rl.m_Original.rtRect.GetWidth()
    center.m_SnapShot.rtRect.bottom= OutRect.bottom - bl1.m_Original.rtRect.GetHeight()

    if m_bBalloon:
        bl2.m_SnapShot.rtRect.right = bl1.m_SnapShot.rtRect.right
        bl1.m_SnapShot.rtRect.right = nTailX

        tail.m_SnapShot.rtRect.left = nTailX
        tail.m_SnapShot.rtRect.top = bl1.m_SnapShot.rtRect.top
        tail.m_SnapShot.rtRect.right = nTailX + tail.m_Original.rtRect.GetWidth()
        tail.m_SnapShot.rtRect.bottom = OutRect.bottom + tail.m_Original.rtRect.GetHeight() - bl1.m_Original.rtRect.GetHeight()

        bl2.m_SnapShot.rtRect.left = tail.m_SnapShot.rtRect.right
        bl2.m_SnapShot.rtRect.top = tail.m_SnapShot.rtRect.top
        bl2.m_SnapShot.rtRect.bottom = OutRect.bottom


def SetInScreenRect(self, InRect, nTailX=0 */) -> "CRectangle":
    rtOutRect: "CRectangle" = None

    if not m_bInitialized:
        return rtOutRect

    rtOutRect.left = InRect.left - m_nLeftCX
    rtOutRect.top = InRect.top - m_nTopCY
    rtOutRect.right = InRect.right + m_nRightCX
    rtOutRect.bottom = InRect.bottom + m_nBottomCY

    SetOutScreenRect( rtOutRect, nTailX )

    return rtOutRect

def SetMove(self, nScreenX, nScreenY) -> "VOID":
    cx = m_rcOutRect.GetWidth()
    cy = m_rcOutRect.GetHeight()

    if cx <= 0 or cy <= 0:
        return

    if nScreenX == m_rcOutRect.left and nScreenY == m_rcOutRect.top:
        return

    CRectangle rcOut( nScreenX, nScreenY, nScreenX + cx, nScreenY + cy )

    SetOutScreenRect( rcOut, m_nTailX )

def SetSurfaceAlpha(self, ucAlpha) -> "VOID":
    for i in range(0, NUM_SURFACE):
        pSurface = &m_Surfaces[i]

        pSurface.m_SnapShot.uAlpha = ucAlpha

def SetSurfaceColor(self, ucRed, ucGreen, ucBlue) -> "VOID":
    for i in range(0, NUM_SURFACE):
        pSurface = &m_Surfaces[i]

        pSurface.m_SnapShot.uRed = ucRed
        pSurface.m_SnapShot.uGreen = ucGreen
        pSurface.m_SnapShot.uBlue = ucBlue

END_GUI
