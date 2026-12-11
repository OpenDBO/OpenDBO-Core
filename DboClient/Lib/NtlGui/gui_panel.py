# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_panel.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_panel.cpp` (318 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_panel import *  # noqa: F403 (it is fine)
from gui_panel_generic import *  # noqa: F403 (it is fine)
from gui_componentoption import *  # noqa: F403 (it is fine)
from gui_texturemanager import *  # noqa: F403 (it is fine)
from gui_renderer import *  # noqa: F403 (it is fine)



#///////////////////////////////////////////////////////////////////////////
# Construction:

START_GUI

def __init__(self, pParent, pSurfaceManager):
    super().__init__()  # was a C++ initializer list: CComponent(pParent,pSurfaceManager),m_pImpl(NULL)
    m_pImpl = NTL_NEW CPanel_Generic(self)

    m_SlotSetOption = SigSetOptions().Connect( self, CPanel.OnSetOptions)
    m_SlotPaint = SigPaint().Connect( self, CPanel.OnPaint)
    m_SlotMove = SigMove().Connect( self, CPanel.OnMove)

def __init__(self, rtPos, pParent, pSurfaceManager):
    super().__init__()  # was a C++ initializer list: CComponent(rtPos,pParent,pSurfaceManager), m_pImpl(NULL)
    m_pImpl = NTL_NEW CPanel_Generic(self)

    m_SlotSetOption = SigSetOptions().Connect( self, CPanel.OnSetOptions)
    m_SlotPaint = SigPaint().Connect( self, CPanel.OnPaint)
    m_SlotMove = SigMove().Connect( self, CPanel.OnMove)

def __init__(self, rtPos, pParent, pSurfaceManager, surface):
    super().__init__()  # was a C++ initializer list: CComponent(rtPos,pParent,pSurfaceManager),m_pImpl(NULL)
    m_pImpl = NTL_NEW CPanel_Generic(self)

    AddSurface(surface)

    m_SlotSetOption = SigSetOptions().Connect( self, CPanel.OnSetOptions)
    m_SlotPaint = SigPaint().Connect( self, CPanel.OnPaint)
    m_SlotMove = SigMove().Connect( self, CPanel.OnMove)

def __del__(self):
    NTL_DELETE( m_pImpl )

#///////////////////////////////////////////////////////////////////////////
# Operations:

#: panel surface
def AddSurface(self, surface) -> "VOID":
    rtSnap = surface.m_SnapShot.rtRect
    rtScreen = GetScreenRect()

    surface.m_SnapShot.rtRect.left = rtScreen.left+rtSnap.left
    surface.m_SnapShot.rtRect.top = rtScreen.top+rtSnap.top
    surface.m_SnapShot.rtRect.right = surface.m_SnapShot.rtRect.left+rtSnap.GetWidth()
    surface.m_SnapShot.rtRect.bottom = surface.m_SnapShot.rtRect.top+rtSnap.GetHeight()

    m_pImpl.m_stlSurface.push_back(surface)

def ClearSurface(self) -> "VOID":
    m_pImpl.m_stlSurface.clear()

def ChangeTexture(self, idx, filename) -> "VOID":
    pSurface: "CSurface" = None
    stlPSurface = GetSurface()
    the: "list.iterator" = None

    if idx < 0 or idx >= stlPSurface.size():
        return

    i = 0
    for the in range(stlPSurface.begin(), stlPSurface.end()):
        pSurface = &(*the)

        if i == idx:
            g_TextureMgr.DeleteTexture(pSurface.m_pTexture)
            pSurface.m_pTexture = g_TextureMgr.CreateTexture(filename)
            break
        i += 1


def ResizeSurface(self, arg1) -> "VOID":
    CRectangle rtScreen,rtSnap

    pSurface: "CSurface" = None
    stlPSurface = GetSurface()
    the: "list.iterator" = None

    for the in range(stlPSurface.begin(), stlPSurface.end()):
        pSurface = &(*the)
        rtScreen = GetScreenRect()

        rtSnap = pSurface.m_Original.rtRect

        pSurface.m_SnapShot.rtRect.left = rtScreen.left+rtSnap.left
        pSurface.m_SnapShot.rtRect.top = rtScreen.top+rtSnap.top
        pSurface.m_SnapShot.rtRect.right = pSurface.m_SnapShot.rtRect.left+rtSnap.GetWidth()
        pSurface.m_SnapShot.rtRect.bottom = pSurface.m_SnapShot.rtRect.top+rtSnap.GetHeight()

def ResizeSurface(self, nWidth, nHeight) -> "VOID":
    CRectangle rtScreen,rtSnap,rtOrigin

    pSurface: "CSurface" = None
    stlPSurface = GetSurface()
    the: "list.iterator" = None

    for the in range(stlPSurface.begin(), stlPSurface.end()):
        pSurface = &(*the)
        rtScreen = GetScreenRect()

        rtOrigin = pSurface.m_Original.rtRect
        rtSnap = pSurface.m_SnapShot.rtRect

        pSurface.m_SnapShot.rtRect.left = rtScreen.left+rtOrigin.left
        pSurface.m_SnapShot.rtRect.top = rtScreen.top+rtOrigin.top
        pSurface.m_SnapShot.rtRect.right = pSurface.m_SnapShot.rtRect.left+rtSnap.GetWidth() + nWidth
        pSurface.m_SnapShot.rtRect.bottom = pSurface.m_SnapShot.rtRect.top+rtSnap.GetHeight() + nHeight

#VOID CPanel::SetColor (BYTE byRed,BYTE byGreen,BYTE byBlue)
#{
#	CSurface *pSurface;
#	std::list<CSurface> *stlPSurface = GetSurface();
#	std::list<CSurface>::iterator the;
#
#	for(the=stlPSurface->begin(); the!=stlPSurface->end(); the++)
#	{
#		pSurface = &(*the);
#		pSurface->m_SnapShot.uRed = byRed;
#		pSurface->m_SnapShot.uGreen = byGreen;
#		pSurface->m_SnapShot.uBlue = byBlue;
#	}
#}
#
#VOID CPanel::SetAlpha (BYTE	byAlpha)
#{
#	CSurface *pSurface;
#	std::list<CSurface> *stlPSurface = GetSurface();
#	std::list<CSurface>::iterator the;
#
#	for(the=stlPSurface->begin(); the!=stlPSurface->end(); the++)
#	{
#		pSurface = &(*the);
#		pSurface->m_SnapShot.uAlpha = byAlpha;
#	}
#}


#: panel surface angle
def SetAngle(self, fAngle) -> "VOID":
    pSurface: "CSurface" = None
    stlPSurface = GetSurface()
    the: "list.iterator" = None

    for the in range(stlPSurface.begin(), stlPSurface.end()):
        pSurface = &(*the)
        pSurface.m_fAngle = fAngle


def SetBlending(self, dwBlend) -> "VOID":
    pSurface: "CSurface" = None
    stlPSurface = GetSurface()
    the: "list.iterator" = None

    for the in range(stlPSurface.begin(), stlPSurface.end()):
        pSurface = &(*the)
        pSurface.m_SnapShot.uBlend = dwBlend

def RestoreAlpha(self, arg1) -> "VOID":
    pSurface: "CSurface" = None
    stlPSurface = GetSurface()
    the: "list.iterator" = None

    for the in range(stlPSurface.begin(), stlPSurface.end()):
        pSurface = &(*the)
        pSurface.m_SnapShot.uAlpha = pSurface.m_Original.uAlpha

def EnableFill(self, bEnabled) -> "VOID":
    m_pImpl.m_bFill = bEnabled

#///////////////////////////////////////////////////////////////////////////
# Attributes:

def IsFillEnabled(self, arg1) -> "bool":
    return m_pImpl.m_bFill

def GetAlpha(self, arg1) -> "BYTE":
    pSurface: "CSurface" = None
    stlPSurface = GetSurface()
    the: "list.iterator" = None

    for the in range(stlPSurface.begin(), stlPSurface.end()):
        pSurface = &(*the)
        return pSurface.m_SnapShot.uAlpha

    return 0

def GetSurface(self, arg1) -> "list":
    return &m_pImpl.m_stlSurface

#///////////////////////////////////////////////////////////////////////////
# Signals:

def OnSetOptions(self, options) -> "VOID":
    nX = 0,nY=0,nWidth=0,nHeight=0

    if options.Exists("x"):
        nX = options.GetValueAsInt("x")
    if options.Exists("y"):
        nY = options.GetValueAsInt("y")
    if options.Exists("width"):
        nWidth = options.GetValueAsInt("width")
    if options.Exists("height"):
        nHeight = options.GetValueAsInt("height")

    SetPosition(CRectangle(nX,nY,nX+nWidth,nY+nHeight))

    if options.Exists("surface_file"):
        file = options.GetValue("surface_file")
        pSurfaceManager = GetSurfaceManager()
        if pSurfaceManager:
            nCount = options.Count("surface")
            for i in range(0, nCount):
                AddSurface(pSurfaceManager.GetSurface(file,options.GetValue("surface",i)))


def OnPaint(self, arg1) -> "VOID":
    pClippingRect = None
    if IsClipped():
        pClippingRect = GetClippingRect()

    stlPSurface = GetSurface()
    the: "list.iterator" = None
    for the in range(stlPSurface.begin(), stlPSurface.end()):
        g_GuiRenderer.RenderQueue(&(*the).m_SnapShot, (*the).m_pTexture, GetRenderTop(), (*the).m_fAngle, pClippingRect )

def OnMove(self, nX, nY) -> "VOID":
    ResizeSurface()

END_GUI
