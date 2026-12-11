# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_dialog_generic.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_dialog_generic.cpp` (236 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_dialog_generic import *  # noqa: F403 (it is fine)

from gui_componentoption import *  # noqa: F403 (it is fine)
from gui_renderer import *  # noqa: F403 (it is fine)

START_GUI

def __init__(self, pSelf, bDynamic):
    super().__init__()  # was a C++ initializer list: m_pDialog(pSelf), m_pOutline(NULL)
    m_bTracking = False
    m_bTitleBar = False
    m_bMovable = True
    m_dwTrackingTime = 0
    m_rtFrame = CRectangle( 0, 0, 0, 0 )

    if bDynamic:
        CreateDynamicOutline()

    m_slotResize = m_pDialog.SigResize().Connect( self, CDialog_Generic.OnResize )
    m_SlotSetOption = m_pDialog.SigSetOptions().Connect(self, CDialog_Generic.OnSetOptions)
    m_SlotPaint = m_pDialog.SigPaint().Connect(self, CDialog_Generic.OnPaint)
    m_SlotMove = m_pDialog.SigMove().Connect(self, CDialog_Generic.OnMove)
    m_SlotMouseDown = m_pDialog.SigMouseDown().Connect(self, CDialog_Generic.OnMouseDown)
    m_SlotMouseUp = m_pDialog.SigMouseUp().Connect(self, CDialog_Generic.OnMouseUp)
    m_SlotMouseMove = m_pDialog.SigMouseMove().Connect(self, CDialog_Generic.OnMouseMove)
    m_SlotSetAlpha = m_pDialog.SigSetAlpha().Connect( self, CDialog_Generic.OnSetAlpha )
    m_SlotSetColor = m_pDialog.SigSetColor().Connect( self, CDialog_Generic.OnSetColor )

def __del__(self, arg1):
    DeleteDynamicOutline()

def CreateDynamicOutline(self, arg1) -> "VOID":
    if not m_pOutline:
        m_pOutline = NTL_NEW CDynamicOutline( m_pDialog, False )

def DeleteDynamicOutline(self, arg1) -> "VOID":
    NTL_DELETE( m_pOutline )

def AddSurface(self, surface) -> "VOID":
    rtSnap = surface.m_SnapShot.rtRect
    rtScreen = m_pDialog.GetScreenRect()

    surface.m_SnapShot.rtRect.left = rtScreen.left + rtSnap.left
    surface.m_SnapShot.rtRect.top = rtScreen.top + rtSnap.top
    surface.m_SnapShot.rtRect.right = surface.m_SnapShot.rtRect.left + rtSnap.GetWidth()
    surface.m_SnapShot.rtRect.bottom = surface.m_SnapShot.rtRect.top + rtSnap.GetHeight()

    m_stlSurface.push_back(surface)

def ResizeSurface(self, arg1) -> "VOID":
    CRectangle rtScreen,rtSnap

    the: "list.iterator" = None
    pSurface = None

    rtScreen = m_pDialog.GetScreenRect()

    for the in range(m_stlSurface.begin(), m_stlSurface.end()):
        pSurface = &(*the)

        rtSnap = pSurface.m_Original.rtRect
        pSurface.m_SnapShot.rtRect.left = rtScreen.left+rtSnap.left
        pSurface.m_SnapShot.rtRect.top = rtScreen.top+rtSnap.top
        pSurface.m_SnapShot.rtRect.right = pSurface.m_SnapShot.rtRect.left+rtSnap.GetWidth()
        pSurface.m_SnapShot.rtRect.bottom = pSurface.m_SnapShot.rtRect.top+rtSnap.GetHeight()

def OnSetOptions(self, options) -> "VOID":
    if options.Exists( "titlebar" ):
        m_bTitleBar = options.GetValueAsBool( "titlebar" )

    if options.Exists( "surface_file" ):
        file = options.GetValue( "surface_file" )
        pSurfaceManager = m_pDialog.GetSurfaceManager()
        if pSurfaceManager:
            nCount = options.Count( "surface" )
            for i in range(0, nCount):
                AddSurface(pSurfaceManager.GetSurface(file,options.GetValue("surface",i)))

    if options.Exists( "titlebar_x" ):
        m_rtFrame.left = options.GetValueAsInt( "titlebar_x" )
    if options.Exists( "titlebar_y" ):
        m_rtFrame.top = options.GetValueAsInt( "titlebar_y" )
    if options.Exists( "titlebar_width" ):
        m_rtFrame.right = options.GetValueAsInt( "titlebar_width" ) + m_rtFrame.left
    if options.Exists( "titlebar_height" ):
        m_rtFrame.bottom = options.GetValueAsInt( "titlebar_height" ) + m_rtFrame.top

    #
    if options.Exists( "dynamic" ):
        if options.GetValueAsBool( "dynamic" ):
            CreateDynamicOutline()
            m_pOutline.SetSurfaces( options )
            m_pOutline.SetOutScreenRect( m_pDialog.GetScreenRect() )

def OnPaint(self, arg1) -> "VOID":
    pClippingRect = None

    if m_pDialog.IsClipped():
        pClippingRect = m_pDialog.GetClippingRect()

    the: "list.iterator" = None
    for the in range(m_stlSurface.begin(), m_stlSurface.end()):
        g_GuiRenderer.RenderQueue( &(*the).m_SnapShot, (*the).m_pTexture, m_pDialog.GetRenderTop(), (*the).m_fAngle, pClippingRect )

    if m_pOutline:
        m_pOutline.Paint( m_pDialog.GetRenderTop() )

def OnMove(self, nX, nY) -> "VOID":
    ResizeSurface()

    rtScreen = m_pDialog.GetScreenRect()

    if m_pOutline:
        m_pOutline.SetMove( rtScreen.left, rtScreen.top )

def OnResize(self, nOldCX, nOldCY) -> "VOID":
    if m_pOutline:
        ResizeSurface()

        rtScreen = m_pDialog.GetScreenRect()
        m_pOutline.SetOutScreenRect( rtScreen )

def OnMouseDown(self, key) -> "VOID":
    m_ptCapturePos.SetPos( key.m_fX, key.m_fY )

    if key.m_nID == UD_LEFT_BUTTON and m_bMovable:
        if m_rtFrame.PtInRect( m_ptCapturePos ):
            m_bTracking = True
            m_pDialog.CaptureMouse()
            m_dwTrackingTime = GetTickCount()

def OnMouseUp(self, key) -> "VOID":
    if key.m_nID == UD_LEFT_BUTTON:
        m_pDialog.ReleaseMouse()

    m_dwTrackingTime = 0
    m_bTracking = False

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    if m_bTracking:
        dwCurrentTime = GetTickCount()

        if dwCurrentTime - m_dwTrackingTime > 20:
            rtRect = m_pDialog.GetPosition()
            nPosX = rtRect.left + nX - m_ptCapturePos.x
            nPosY = rtRect.top + nY - m_ptCapturePos.y
            m_pDialog.SetPosition( nPosX, nPosY )

            m_pDialog.SigTracking()( nPosX, nPosY )

            m_dwTrackingTime = dwCurrentTime

def OnSetAlpha(self, ucAlpha) -> "VOID":
    it: "list.iterator" = None
    pSurface = None

    for it in range(m_stlSurface.begin(), m_stlSurface.end()):
        pSurface = &(*it)
        pSurface.m_SnapShot.uAlpha = ucAlpha

    if m_pOutline:
        m_pOutline.SetSurfaceAlpha( ucAlpha )

def OnSetColor(self, ucRed, ucGreen, ucBlue) -> "VOID":
    it: "list.iterator" = None
    pSurface = None

    for it in range(m_stlSurface.begin(), m_stlSurface.end()):
        pSurface = &(*it)
        pSurface.m_SnapShot.uRed = ucRed
        pSurface.m_SnapShot.uGreen = ucGreen
        pSurface.m_SnapShot.uBlue = ucBlue

    if m_pOutline:
        m_pOutline.SetSurfaceColor( ucRed, ucGreen, ucBlue )

END_GUI
