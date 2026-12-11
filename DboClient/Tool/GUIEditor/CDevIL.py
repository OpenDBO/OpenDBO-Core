# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/CDevIL.py

Python module, lovingly hand-ported from `DboClient/Tool/GUIEditor/CDevIL.cpp` (102 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#-----------------------------------------------------------------------------
# Name: class CDevIL
# Desc: Loads one image into 32-bit BGRA pixels through the Windows Imaging
#       Component.
#
# 2004.08	  KlayMan@gs
# 2006.01.16 Peessi@hitel.net
#-----------------------------------------------------------------------------

from stdafx.h_____.._for_Windows_MFC import *  # noqa: F403 (it is fine)
from CDevIL import *  # noqa: F403 (it is fine)

import wincodec  # surely this is on PyPI
import atlbase  # surely this is on PyPI

# #pragma comment(lib, "windowscodecs.lib")

def __init__(self):
    ClearMember()

def __del__(self):
    Unload()

def ClearMember(self) -> None:
    m_nWidth = 0
    m_nHeight = 0
    m_nBytes = 0

    m_vecPic.clear()
    m_pPic = None

def Load(self, szFilename) -> "BOOL":
    Unload()

    # the caller may not have initialised COM on this thread; balance only our own call
    hrCom = CoInitializeEx( None, COINIT_APARTMENTTHREADED )

    bLoaded = False
        pFactory: "CComPtr<IWICImagingFactory>" = None
        pDecoder: "CComPtr<IWICBitmapDecoder>" = None
        pFrame: "CComPtr<IWICBitmapFrameDecode>" = None
        pBGRA: "CComPtr<IWICBitmapSource>" = None
        uWidth = 0, uHeight = 0

        if SUCCEEDED( pFactory.CoCreateInstance( CLSID_WICImagingFactory ) ) and SUCCEEDED( pFactory.CreateDecoderFromFilename( CStringW( szFilename ), None, GENERIC_READ, WICDecodeMetadataCacheOnDemand, pDecoder ) ) and SUCCEEDED( pDecoder.GetFrame( 0, pFrame ) ) and SUCCEEDED( WICConvertBitmapSource( GUID_WICPixelFormat32bppBGRA, pFrame, pBGRA ) ) and SUCCEEDED( pBGRA.GetSize( uWidth, uHeight ) ) and uWidth > 0 and uHeight > 0:
            uStride = uWidth * 4
            m_vecPic.resize( uStride * uHeight )
            if SUCCEEDED( pBGRA.CopyPixels( None, uStride, m_vecPic.size(), m_vecPic.data() ) ):
                m_nWidth = uWidth
                m_nHeight = uHeight
                m_nBytes = 4
                m_pPic = m_vecPic.data()
                bLoaded = True

    if SUCCEEDED( hrCom ):
        CoUninitialize()

    if not bLoaded:
        Unload()

    return bLoaded

def Unload(self) -> None:
    ClearMember()

def GetPixel(self, x, y, pRed, pGreen, pBlue, pAlpha) -> "BOOL":
    if m_pPic and x >= 0 and x < m_nWidth and y >= 0 and y < m_nHeight:
        pPixel = m_pPic + ( m_nWidth * m_nBytes ) * y + ( m_nBytes * x )
        *pRed = pPixel[ 2 ]
        *pGreen = pPixel[ 1 ]
        *pBlue = pPixel[ 0 ]
        *pAlpha = pPixel[ 3 ]
        return True
    else:
        return False
