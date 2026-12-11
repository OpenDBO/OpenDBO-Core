# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/VenusImage.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/VenusImage.cpp` (118 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from VenusImage import *  # noqa: F403 (it is fine)

import wincodec  # surely this is on PyPI
import atlbase  # surely this is on PyPI

# #pragma comment(lib, "windowscodecs.lib")

def Load(self, pszPathName) -> "BOOL":
    m_nWidth = m_nHeight = 0
    m_vecBits.clear()

    if pszPathName == None or pszPathName[0] == '\0':
        return False

    # COM is set up by AfxOleInit on the UI thread; the factory lives only as long as the load, so none outlives COM
    pFactory: "CComPtr<IWICImagingFactory>" = None
    if FAILED(CoCreateInstance(CLSID_WICImagingFactory, None, CLSCTX_INPROC_SERVER, IID_PPV_ARGS(pFactory))):
        return False

    pDecoder: "CComPtr<IWICBitmapDecoder>" = None
    pFrame: "CComPtr<IWICBitmapFrameDecode>" = None
    pBGR: "CComPtr<IWICBitmapSource>" = None
    const CStringW strPathName(pszPathName)

    # the first frame (top mip of a dds), alpha dropped
    if FAILED(pFactory.CreateDecoderFromFilename(strPathName, None, GENERIC_READ, WICDecodeMetadataCacheOnDemand, pDecoder)) or FAILED(pDecoder.GetFrame(0, pFrame)) or FAILED(WICConvertBitmapSource(GUID_WICPixelFormat24bppBGR, pFrame, pBGR)):
        return False

    uiWidth = 0, uiHeight = 0
    if FAILED(pBGR.GetSize(uiWidth, uiHeight)) or uiWidth == 0 or uiHeight == 0:
        return False

    m_nWidth = int(uiWidth)
    m_nHeight = int(uiHeight)
    m_vecBits.resize(size_t(GetStride()) * m_nHeight)

    # WIC gives the rows from the top, a DIB keeps them from the bottom: read one row at a time into place
    for y in range(0, m_nHeight):
        rcRow = [ 0, y, m_nWidth, 1 ]
        pRow = &m_vecBits[size_t(m_nHeight - 1 - y) * GetStride()]
        if FAILED(pBGR.CopyPixels(rcRow, GetStride(), GetStride(), pRow)):
            m_nWidth = m_nHeight = 0
            m_vecBits.clear()
            return False

    return True

def Resize(self, nWidth, nHeight) -> None:
    if IsEmpty() or nWidth <= 0 or nHeight <= 0 or (nWidth == m_nWidth and nHeight == m_nHeight):
        return

    nDstStride = (nWidth * 3 + 3) & ~3
    list vecDst(size_t(nDstStride) * nHeight)

    fScaleX = float(m_nWidth) / nWidth
    fScaleY = float(m_nHeight) / nHeight

    for y in range(0, nHeight):
        # sample at the centre of the destination texel
        fY = max(0.0, (y + 0.5) * fScaleY - 0.5)
        y0 = min(int(fY), m_nHeight - 1)
        y1 = min(y0 + 1, m_nHeight - 1)
        fv = fY - y0

        pRow0 = &m_vecBits[size_t(y0) * GetStride()]
        pRow1 = &m_vecBits[size_t(y1) * GetStride()]
        pDst = &vecDst[size_t(y) * nDstStride]

        for x in range(0, nWidth):
            fX = max(0.0, (x + 0.5) * fScaleX - 0.5)
            x0 = min(int(fX), m_nWidth - 1)
            x1 = min(x0 + 1, m_nWidth - 1)
            fu = fX - x0

            for c in range(0, 3):
                fTop = pRow0[x0 * 3 + c] + (pRow0[x1 * 3 + c] - pRow0[x0 * 3 + c]) * fu
                fBottom = pRow1[x0 * 3 + c] + (pRow1[x1 * 3 + c] - pRow1[x0 * 3 + c]) * fu
                pDst[x * 3 + c] = BYTE(fTop + (fBottom - fTop) * fv + 0.5)

    m_nWidth = nWidth
    m_nHeight = nHeight
    m_vecBits.swap(vecDst)

def Draw(self, hDC, x, y, nWidth, nHeight) -> None:
    if IsEmpty():
        return

    sInfo = []
    sInfo.biSize = len(sInfo)
    sInfo.biWidth = m_nWidth
    sInfo.biHeight = m_nHeight  # positive: bottom-up rows
    sInfo.biPlanes = 1
    sInfo.biBitCount = 24
    sInfo.biCompression = BI_RGB
    sInfo.biSizeImage = DWORD(m_vecBits.size())

    StretchDIBits(hDC, x, y, nWidth, nHeight, 0, 0, m_nWidth, m_nHeight, m_vecBits.data(), BITMAPINFO(sInfo), DIB_RGB_COLORS, SRCCOPY)
