# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_hypertextbox.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_hypertextbox.cpp` (312 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_hypertextbox import *  # noqa: F403 (it is fine)
from gui_hypertextbox_generic import *  # noqa: F403 (it is fine)

START_GUI

#///////////////////////////////////////////////////////////////////////////
# Construction:

def __init__(self, pParent, pSurfaceManager, dwStyle=0*/):
    super().__init__()  # was a C++ initializer list: CComponent(pParent,pSurfaceManager), m_pImpl(NULL),m_pSBVer(NULL)
    m_pSBVer = NTL_NEW CScrollBar(self,pSurfaceManager)
    m_pSBVer.Show(False)

    m_pImpl = NTL_NEW CHyperTextBox_Generic(self,dwStyle)

    m_SlotSetOptions = SigSetOptions().Connect( self, CHyperTextBox.OnSetOptions)
    m_SlotPaint = SigPaint().Connect( self, CHyperTextBox.OnPaint)
    m_SlotMove = SigMove().Connect( self, CHyperTextBox.OnMove)


def __init__(self, pParent, pSurfaceManager, nStartRow, nStartColumn, nInterval, dwStyle):
    super().__init__()  # was a C++ initializer list: CComponent(pParent,pSurfaceManager), m_pImpl(NULL),m_pSBVer(NULL)
    m_pSBVer = NTL_NEW CScrollBar(self,pSurfaceManager)
    m_pSBVer.Show(False)

    m_pImpl = NTL_NEW CHyperTextBox_Generic(self,nStartRow,nStartColumn,nInterval,dwStyle)

    m_SlotSetOptions = SigSetOptions().Connect( self, CHyperTextBox.OnSetOptions)
    m_SlotPaint = SigPaint().Connect( self, CHyperTextBox.OnPaint)
    m_SlotMove = SigMove().Connect( self, CHyperTextBox.OnMove)

def __init__(self, ptRect, pParent, pSurfaceManager, nStartRow, nStartColumn, nInterval, dwStyle):
    super().__init__()  # was a C++ initializer list: CComponent(ptRect, pParent,pSurfaceManager), m_pImpl(NULL),m_pSBVer(NULL)
    #-------------------------------------------------------------------------

    rect = GetClientRect()
    rect.left = rect.right-HYPERTEXTBOX_SCROLLBAR_SIZE
    m_pSBVer = NTL_NEW CScrollBar(rect,0,0,0,self,pSurfaceManager)
    m_pSBVer.Show(False)

    #-------------------------------------------------------------------------

    m_pImpl = NTL_NEW CHyperTextBox_Generic(self,nStartRow,nStartColumn,nInterval,dwStyle)

    m_SlotSetOptions = SigSetOptions().Connect( self, CHyperTextBox.OnSetOptions)
    m_SlotPaint = SigPaint().Connect( self, CHyperTextBox.OnPaint)
    m_SlotMove = SigMove().Connect( self, CHyperTextBox.OnMove)


def __del__(self):
    NTL_DELETE( m_pSBVer )
    NTL_DELETE( m_pImpl )

#///////////////////////////////////////////////////////////////////////////
# Attributes:


def GetSurface(self, arg1) -> "list":
    return &m_pImpl.m_stlSurface

def GetVerticalScrollBar(self, arg1) -> "CScrollBar":
    return m_pSBVer

#///////////////////////////////////////////////////////////////////////////
# Operations:

def CreateFont(self, szFaceName, nHeight, nAttributes=0*/) -> "VOID":
    m_pImpl.CreateFont(szFaceName,nHeight,nAttributes)


def SetTextKey(self, key) -> "VOID":
    m_pImpl.SetTextKey(key)

def SetRow(self, nRow) -> "VOID":
    m_pImpl.m_nRow = nRow

def SetColumn(self, nColumn) -> "VOID":
    m_pImpl.m_nColumn = nColumn

def SetInterval(self, nInterval) -> "VOID":
    m_pImpl.m_nInterval = nInterval

def Clear(self, arg1) -> "VOID":
    m_pImpl.Clear()


def AddSurface(self, surface) -> "VOID":
    rtSnap = surface.m_SnapShot.rtRect

    rtScreen = GetScreenRect()

    surface.m_SnapShot.rtRect.left = rtScreen.left+rtSnap.left
    surface.m_SnapShot.rtRect.top = rtScreen.top+rtSnap.top
    surface.m_SnapShot.rtRect.right = surface.m_SnapShot.rtRect.left+rtSnap.GetWidth()
    surface.m_SnapShot.rtRect.bottom = surface.m_SnapShot.rtRect.top+rtSnap.GetHeight()

    m_pImpl.m_stlSurface.push_back(surface)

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

#///////////////////////////////////////////////////////////////////////////
# signal function:

def SigNodeChanged(self, arg1) -> "CSignal_v1<CNode*>":
    return m_pImpl.m_SigNode

#///////////////////////////////////////////////////////////////////////////
# callback functions:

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

    rect = GetClientRect()
    rect.left = rect.right-HYPERTEXTBOX_SCROLLBAR_SIZE
    m_pSBVer.SetPosition(rect)
    if m_pSBVer.IsVertical():
        m_pSBVer.SetSliderSize(rect.GetWidth(),rect.GetWidth())
    else:
        m_pSBVer.SetSliderSize(rect.GetHeight(),rect.GetHeight())

    if options.Exists("surface_file"):
        file = options.GetValue("surface_file")
        pSurfaceManager = GetSurfaceManager()
        if pSurfaceManager:
            int i,nCount
            pDecBtn = m_pSBVer.GetDecreaseButton()
            pIncBtn = m_pSBVer.GetIncreaseButton()

            if options.Exists("decrease_surface_up"):
                nCount = options.Count("decrease_surface_up")
                for i in range(0, nCount):
                    pDecBtn.AddSurfaceUp(pSurfaceManager.GetSurface(file,options.GetValue("decrease_surface_up",i)))
            if options.Exists("decrease_surface_down"):
                nCount = options.Count("decrease_surface_down")
                for i in range(0, nCount):
                    pDecBtn.AddSurfaceDown(pSurfaceManager.GetSurface(file,options.GetValue("decrease_surface_down",i)))
            if options.Exists("decrease_surface_focus"):
                nCount = options.Count("decrease_surface_focus")
                for i in range(0, nCount):
                    pDecBtn.AddSurfaceFocus(pSurfaceManager.GetSurface(file,options.GetValue("decrease_surface_focus",i)))
            if options.Exists("decrease_surface_disable"):
                nCount = options.Count("decrease_surface_disable")
                for i in range(0, nCount):
                    pDecBtn.AddSurfaceDisabled(pSurfaceManager.GetSurface(file,options.GetValue("decrease_surface_disable",i)))
            if options.Exists("increase_surface_up"):
                nCount = options.Count("increase_surface_up")
                for i in range(0, nCount):
                    pIncBtn.AddSurfaceUp(pSurfaceManager.GetSurface(file,options.GetValue("increase_surface_up",i)))
            if options.Exists("increase_surface_down"):
                nCount = options.Count("increase_surface_down")
                for i in range(0, nCount):
                    pIncBtn.AddSurfaceDown(pSurfaceManager.GetSurface(file,options.GetValue("increase_surface_down",i)))
            if options.Exists("increase_surface_focus"):
                nCount = options.Count("increase_surface_focus")
                for i in range(0, nCount):
                    pIncBtn.AddSurfaceFocus(pSurfaceManager.GetSurface(file,options.GetValue("increase_surface_focus",i)))
            if options.Exists("increase_surface_disable"):
                nCount = options.Count("increase_surface_disable")
                for i in range(0, nCount):
                    pIncBtn.AddSurfaceDisabled(pSurfaceManager.GetSurface(file,options.GetValue("increase_surface_disable",i)))
            if options.Exists("slider_surface"):
                nCount = options.Count("slider_surface")
                for i in range(0, nCount):
                    m_pSBVer.AddSurfaceSlider(pSurfaceManager.GetSurface(file,options.GetValue("slider_surface",i)))
            if options.Exists("layout_surface"):
                nCount = options.Count("layout_surface")
                for i in range(0, nCount):
                    m_pSBVer.AddSurfaceLayout(pSurfaceManager.GetSurface(file,options.GetValue("layout_surface",i)))
            if options.Exists("surface"):
                nCount = options.Count("surface")
                for i in range(0, nCount):
                    AddSurface(pSurfaceManager.GetSurface(file,options.GetValue("surface",i)))


def OnPaint(self, arg1) -> "VOID":
    stlPSurface = GetSurface()
    the: "list.iterator" = None

    for the in range(stlPSurface.begin(), stlPSurface.end()):
        pass  # TODO(snake): port the rest of this
        #		g_Renderer.RenderPlane((*the).m_hTexture ,&((*the).m_SnapShot),GetRenderTop());

    m_pImpl.TextOut()

def OnMove(self, nOldX, nOldY) -> "VOID":
    ResizeSurface()
    if m_pSBVer:
        m_pSBVer.SigMove()(nOldX,nOldY)

END_GUI
