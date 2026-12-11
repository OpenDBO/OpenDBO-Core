# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_progressbar.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_progressbar.cpp` (561 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_progressbar import *  # noqa: F403 (it is fine)
from gui_progressbar_generic import *  # noqa: F403 (it is fine)
from gui_componentoption import *  # noqa: F403 (it is fine)
from gui_renderer import *  # noqa: F403 (it is fine)

#///////////////////////////////////////////////////////////////////////////
# Construction:

START_GUI

def __init__(self, pParent, pSurfaceManager):
    super().__init__()  # was a C++ initializer list: CComponent(pParent,pSurfaceManager),m_pImpl(NULL)
    m_pImpl = NTL_NEW CProgressBar_Generic(self,0,100,0)

    m_SlotSetOption = SigSetOptions().Connect( self, CProgressBar.OnSetOptions)
    m_SlotPaint = SigPaint().Connect( self, CProgressBar.OnPaint)
    m_SlotMove = SigMove().Connect( self, CProgressBar.OnMove)

def __init__(self, rtPos, pParent, pSurfaceManager):
    super().__init__()  # was a C++ initializer list: CComponent(rtPos,pParent,pSurfaceManager), m_pImpl(NULL)
    m_pImpl = NTL_NEW CProgressBar_Generic(self,0,100,0)

    m_SlotSetOption = SigSetOptions().Connect( self, CProgressBar.OnSetOptions)
    m_SlotPaint = SigPaint().Connect( self, CProgressBar.OnPaint)
    m_SlotMove = SigMove().Connect( self, CProgressBar.OnMove)

def __init__(self, rtPos, pParent, pSurfaceManager, surface):
    super().__init__()  # was a C++ initializer list: CComponent(rtPos,pParent,pSurfaceManager),m_pImpl(NULL)
    m_pImpl = NTL_NEW CProgressBar_Generic(self,0,100,0)

    AddSurface(surface)

    m_SlotSetOption = SigSetOptions().Connect( self, CProgressBar.OnSetOptions)
    m_SlotPaint = SigPaint().Connect( self, CProgressBar.OnPaint)
    m_SlotMove = SigMove().Connect( self, CProgressBar.OnMove)

def __del__(self):
    NTL_DELETE( m_pImpl )

#///////////////////////////////////////////////////////////////////////////
# Attributes:

#: panel surface
def AddSurface(self, surface) -> "VOID":
    rtSnap = surface.m_SnapShot.rtRect
    rtScreen = GetScreenRect()

    surface.m_SnapShot.rtRect.left = rtScreen.left+rtSnap.left
    surface.m_SnapShot.rtRect.top = rtScreen.top+rtSnap.top
    surface.m_SnapShot.rtRect.right = surface.m_SnapShot.rtRect.left+rtSnap.GetWidth()
    surface.m_SnapShot.rtRect.bottom = surface.m_SnapShot.rtRect.top+rtSnap.GetHeight()

    m_pImpl.m_stlSurface.push_back(surface)
    m_pImpl.m_stlBUSurface.push_back(surface)

def ClearSurface(self, arg1) -> "VOID":
    m_pImpl.m_stlSurface.clear()
    m_pImpl.m_stlBUSurface.clear()

def ResizeSurface(self, arg1) -> "VOID":
    CRectangle rtScreen,rtSnap

    pSurface: "CSurface" = None
    stlPSurface = GetSurface()
    the: "list.iterator" = None

    for the in range(stlPSurface.begin(), stlPSurface.end()):
        pSurface = &(*the)
        rtScreen = GetScreenRect()

        pSurface.m_SnapShot = pSurface.m_Original

        rtSnap = pSurface.m_Original.rtRect

        pSurface.m_SnapShot.rtRect.left = rtScreen.left+rtSnap.left
        pSurface.m_SnapShot.rtRect.top = rtScreen.top+rtSnap.top
        pSurface.m_SnapShot.rtRect.right = pSurface.m_SnapShot.rtRect.left+rtSnap.GetWidth()
        pSurface.m_SnapShot.rtRect.bottom = pSurface.m_SnapShot.rtRect.top+rtSnap.GetHeight()

    stlPSurface = m_pImpl.m_stlBUSurface

    for the in range(stlPSurface.begin(), stlPSurface.end()):
        pSurface = &(*the)
        rtScreen = GetScreenRect()

        pSurface.m_SnapShot = pSurface.m_Original

        rtSnap = pSurface.m_Original.rtRect

        pSurface.m_SnapShot.rtRect.left = rtScreen.left+rtSnap.left
        pSurface.m_SnapShot.rtRect.top = rtScreen.top+rtSnap.top
        pSurface.m_SnapShot.rtRect.right = pSurface.m_SnapShot.rtRect.left+rtSnap.GetWidth()
        pSurface.m_SnapShot.rtRect.bottom = pSurface.m_SnapShot.rtRect.top+rtSnap.GetHeight()


#///////////////////////////////////////////////////////////////////////////
# Operations:

#: Sets the progressbar range.
def SetRange(self, nMin, nMax) -> "VOID":
    m_pImpl.m_nMin = nMin
    m_pImpl.m_nMax = nMax

#: Returns the progressbar range
def GetRange(self, nMin, nMax) -> "VOID":
    nMin = m_pImpl.m_nMin
    nMax = m_pImpl.m_nMax

#: Set the current position
def SetPos(self, nPos) -> "VOID":
    if m_pImpl.m_bVertical:
        SetVerPos(nPos)
    else:
        SetHorPos(nPos)


def SetHorPos(self, nPos) -> "VOID":
    m_pImpl.m_nPos = nPos

    if m_pImpl.m_nPos < m_pImpl.m_nMin:
        m_pImpl.m_nPos = m_pImpl.m_nMin
    if m_pImpl.m_nPos >= m_pImpl.m_nMax:
        m_pImpl.m_nPos = m_pImpl.m_nMax

    if m_pImpl.m_stlBUSurface.size() == 0:
        return

    if not m_pImpl.m_bReverseOrder:
        buff = NTL_NEW PROGRESS_BUFFER[m_pImpl.m_stlBUSurface.size()]
        nRange = m_pImpl.m_nMax-m_pImpl.m_nMin
        fRate = (m_pImpl.m_nMin+m_pImpl.m_nPos)/nRange

        nLeft = 99999,nRight=-99999
        the: "list.iterator" = None
        for the in range(m_pImpl.m_stlBUSurface.begin(), m_pImpl.m_stlBUSurface.end()):
            if (*the).m_SnapShot.rtRect.left < nLeft:
                nLeft = (*the).m_SnapShot.rtRect.left
            if (*the).m_SnapShot.rtRect.right > nRight:
                nRight = (*the).m_SnapShot.rtRect.right

        nWidth = nRight-nLeft
        nIndex = 0
        nWidth = (nWidth*fRate)

        for the in range(m_pImpl.m_stlBUSurface.begin(), m_pImpl.m_stlBUSurface.end()):
            if (*the).m_SnapShot.rtRect.right - nLeft > nWidth:
                if (*the).m_SnapShot.rtRect.left - nLeft > nWidth:
                    buff[nIndex].nValue = (*the).m_SnapShot.rtRect.left
                    buff[nIndex].fUV = 0.0
                else:
                    float fSec,fSecS=0.0,fSecE,fDiff
                    if (*the).m_SnapShot.rtRect.left - nLeft == 0:
                        fSecS = 0.0
                    else:
                        fSecS = ((*the).m_SnapShot.rtRect.left - nLeft)/(nRight-nLeft)

                    fSecE = ((*the).m_SnapShot.rtRect.right - nLeft)/(nRight-nLeft)
                    fSec = (fSecE-fSecS)/1.0
                    fDiff = fRate-fSecS

                    buff[nIndex].nValue = (*the).m_SnapShot.rtRect.left +
                    (((*the).m_SnapShot.rtRect.right - (*the).m_SnapShot.rtRect.left) * (fDiff/fSec))
                    buff[nIndex].fUV = (fDiff/fSec)
            else:
                buff[nIndex].nValue = (*the).m_SnapShot.rtRect.right
                buff[nIndex].fUV = 1.0

            nIndex += 1

        nSize = m_pImpl.m_stlBUSurface.size()
        fUVW: "float" = None
        pSurface: "CSurface" = None
        the=m_pImpl.m_stlSurface.begin()

        for i in range(0, nSize):
            pSurface = (CSurface*)&(*the)
            pSurface.m_SnapShot.rtRect.right = buff[i].nValue
            fUVW = (pSurface.m_Original.UVs[2]-pSurface.m_Original.UVs[0])*buff[i].fUV
            pSurface.m_SnapShot.UVs[2] = pSurface.m_Original.UVs[0]+fUVW
            the += 1

        NTL_ARRAY_DELETE( buff )
    else:
        buff = NTL_NEW PROGRESS_BUFFER[m_pImpl.m_stlBUSurface.size()]
        nRange = m_pImpl.m_nMax-m_pImpl.m_nMin
        fRate = 1.0 - (m_pImpl.m_nMin+m_pImpl.m_nPos)/nRange

        nLeft = 99999,nRight=-99999
        the: "list.iterator" = None
        for the in range(m_pImpl.m_stlBUSurface.begin(), m_pImpl.m_stlBUSurface.end()):
            if (*the).m_SnapShot.rtRect.left < nLeft:
                nLeft = (*the).m_SnapShot.rtRect.left
            if (*the).m_SnapShot.rtRect.right > nRight:
                nRight = (*the).m_SnapShot.rtRect.right

        nWidth = nRight-nLeft
        nIndex = 0
        nWidth = (nWidth*fRate)

        for the in range(m_pImpl.m_stlBUSurface.begin(), m_pImpl.m_stlBUSurface.end()):
            if (*the).m_SnapShot.rtRect.right >= nLeft+nWidth:
                if (*the).m_SnapShot.rtRect.left >= nLeft + nWidth:
                    buff[nIndex].nValue = (*the).m_SnapShot.rtRect.left
                    buff[nIndex].fUV = 0.0
                else:
                    float fSec,fSecS=0.0,fSecE,fDiff
                    if (*the).m_SnapShot.rtRect.left - nLeft == 0:
                        fSecS = 0.0
                    else:
                        fSecS = ((*the).m_SnapShot.rtRect.left - nLeft)/(nRight-nLeft)

                    fSecE = ((*the).m_SnapShot.rtRect.right - nLeft)/(nRight-nLeft)
                    fSec = (fSecE-fSecS)/1.0
                    fDiff = fRate-fSecS

                    buff[nIndex].nValue = (*the).m_SnapShot.rtRect.left +
                    (((*the).m_SnapShot.rtRect.right - (*the).m_SnapShot.rtRect.left) * (fDiff/fSec))
                    buff[nIndex].fUV = (fDiff/fSec)
            else:
                buff[nIndex].nValue = (*the).m_SnapShot.rtRect.right
                buff[nIndex].fUV = 1.0

            nIndex += 1

        nSize = m_pImpl.m_stlBUSurface.size()
        fUVW: "float" = None
        pSurface: "CSurface" = None
        the=m_pImpl.m_stlSurface.begin()

        for i in range(0, nSize):
            pSurface = (CSurface*)&(*the)
            pSurface.m_SnapShot.rtRect.left = buff[i].nValue
            fUVW = (pSurface.m_Original.UVs[2]-pSurface.m_Original.UVs[0])*buff[i].fUV
            pSurface.m_SnapShot.UVs[0] = pSurface.m_Original.UVs[0]+fUVW
            the += 1

        NTL_ARRAY_DELETE( buff )

def SetVerPos(self, nPos) -> "VOID":
    m_pImpl.m_nPos = nPos

    if m_pImpl.m_nPos < m_pImpl.m_nMin:
        m_pImpl.m_nPos = m_pImpl.m_nMin
    if m_pImpl.m_nPos >= m_pImpl.m_nMax:
        m_pImpl.m_nPos = m_pImpl.m_nMax

    if m_pImpl.m_stlBUSurface.size() == 0:
        return

    if not m_pImpl.m_bReverseOrder:
        buff = NTL_NEW PROGRESS_BUFFER[m_pImpl.m_stlBUSurface.size()]
        nRange = m_pImpl.m_nMax-m_pImpl.m_nMin
        fRate = (m_pImpl.m_nMin+m_pImpl.m_nPos)/nRange

        nTop = 99999,nBottom=-99999
        the: "list.iterator" = None
        for the in range(m_pImpl.m_stlBUSurface.begin(), m_pImpl.m_stlBUSurface.end()):
            if (*the).m_SnapShot.rtRect.top < nTop:
                nTop = (*the).m_SnapShot.rtRect.top
            if (*the).m_SnapShot.rtRect.bottom > nBottom:
                nBottom = (*the).m_SnapShot.rtRect.bottom

        nHeight = nBottom-nTop
        nIndex = 0
        nHeight = (nHeight*fRate)

        for the in range(m_pImpl.m_stlBUSurface.begin(), m_pImpl.m_stlBUSurface.end()):
            if (*the).m_SnapShot.rtRect.bottom - nTop > nHeight:
                if (*the).m_SnapShot.rtRect.top - nTop > nHeight:
                    buff[nIndex].nValue = (*the).m_SnapShot.rtRect.top
                    buff[nIndex].fUV = 0.0
                else:
                    float fSec,fSecS=0.0,fSecE,fDiff
                    if (*the).m_SnapShot.rtRect.top - nTop == 0:
                        fSecS = 0.0
                    else:
                        fSecS = ((*the).m_SnapShot.rtRect.top - nTop)/(nBottom-nTop)

                    fSecE = ((*the).m_SnapShot.rtRect.bottom - nTop)/(nBottom-nTop)
                    fSec = (fSecE-fSecS)/1.0
                    fDiff = fRate-fSecS

                    buff[nIndex].nValue = (*the).m_SnapShot.rtRect.top +
                    (((*the).m_SnapShot.rtRect.bottom - (*the).m_SnapShot.rtRect.top) * (fDiff/fSec))
                    buff[nIndex].fUV = (fDiff/fSec)
            else:
                buff[nIndex].nValue = (*the).m_SnapShot.rtRect.bottom
                buff[nIndex].fUV = 1.0

            nIndex += 1

        nSize = m_pImpl.m_stlBUSurface.size()
        fUVW: "float" = None
        pSurface: "CSurface" = None
        the=m_pImpl.m_stlSurface.begin()

        for i in range(0, nSize):
            pSurface = (CSurface*)&(*the)
            pSurface.m_SnapShot.rtRect.bottom = buff[i].nValue
            fUVW = (pSurface.m_Original.UVs[3]-pSurface.m_Original.UVs[1])*buff[i].fUV
            pSurface.m_SnapShot.UVs[3] = pSurface.m_Original.UVs[1]+fUVW
            the += 1

        NTL_ARRAY_DELETE( buff )
    else:
        buff = NTL_NEW PROGRESS_BUFFER[m_pImpl.m_stlBUSurface.size()]
        nRange = m_pImpl.m_nMax-m_pImpl.m_nMin
        fRate = 1.0 - (m_pImpl.m_nMin+m_pImpl.m_nPos)/nRange

        nTop = 99999,nBottom=-99999
        the: "list.iterator" = None
        for the in range(m_pImpl.m_stlBUSurface.begin(), m_pImpl.m_stlBUSurface.end()):
            if (*the).m_SnapShot.rtRect.top < nTop:
                nTop = (*the).m_SnapShot.rtRect.top
            if (*the).m_SnapShot.rtRect.bottom > nBottom:
                nBottom = (*the).m_SnapShot.rtRect.bottom

        nHeight = nBottom-nTop
        nIndex = 0
        nHeight = (nHeight*fRate)

        for the in range(m_pImpl.m_stlBUSurface.begin(), m_pImpl.m_stlBUSurface.end()):
            if (*the).m_SnapShot.rtRect.bottom >= nTop+nHeight:
                if (*the).m_SnapShot.rtRect.top >= nTop + nHeight:
                    buff[nIndex].nValue = (*the).m_SnapShot.rtRect.top
                    buff[nIndex].fUV = 0.0
                else:
                    float fSec,fSecS=0.0,fSecE,fDiff
                    if (*the).m_SnapShot.rtRect.top - nTop == 0:
                        fSecS = 0.0
                    else:
                        fSecS = ((*the).m_SnapShot.rtRect.top - nTop)/(nBottom-nTop)

                    fSecE = ((*the).m_SnapShot.rtRect.bottom - nTop)/(nBottom-nTop)
                    fSec = (fSecE-fSecS)/1.0
                    fDiff = fRate-fSecS

                    buff[nIndex].nValue = (*the).m_SnapShot.rtRect.top +
                    (((*the).m_SnapShot.rtRect.bottom - (*the).m_SnapShot.rtRect.top) * (fDiff/fSec))
                    buff[nIndex].fUV = (fDiff/fSec)
            else:
                buff[nIndex].nValue = (*the).m_SnapShot.rtRect.bottom
                buff[nIndex].fUV = 1.0

            nIndex += 1

        nSize = m_pImpl.m_stlBUSurface.size()
        fUVW: "float" = None
        pSurface: "CSurface" = None
        the=m_pImpl.m_stlSurface.begin()

        for i in range(0, nSize):
            pSurface = (CSurface*)&(*the)
            pSurface.m_SnapShot.rtRect.top = buff[i].nValue
            fUVW = (pSurface.m_Original.UVs[3]-pSurface.m_Original.UVs[1])*buff[i].fUV
            pSurface.m_SnapShot.UVs[1] = pSurface.m_Original.UVs[1]+fUVW
            the += 1

        NTL_ARRAY_DELETE( buff )


#: Returns the progressbar current position
def GetPos(self, arg1) -> "int":
    return m_pImpl.m_nPos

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

    #---------------------------------------------------------------------------------
    SetPos(GetPos())


def OnPaint(self, arg1) -> "VOID":
    stlPSurface = GetSurface()
    the: "list.iterator" = None
    for the in range(stlPSurface.begin(), stlPSurface.end()):
        g_GuiRenderer.RenderQueue(&(*the).m_SnapShot, (*the).m_pTexture)

def OnMove(self, nX, nY) -> "VOID":
    ResizeSurface()
    SetPos(GetPos())


END_GUI
