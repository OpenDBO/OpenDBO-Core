# -*- coding: utf-8 -*-
"""
DboClient/Tool/TextureBuild/ConverterDirectX.py

Python module, lovingly hand-ported from `DboClient/Tool/TextureBuild/ConverterDirectX.cpp` (98 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from ConverterDirectX import *  # noqa: F403 (it is fine)

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pD3D(NULL)
    ,m_pD3DDevice(None)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "BOOL":
    if m_pD3D = Direct3DCreate9(D3D_SDK_VERSION):
        if SUCCEEDED(m_pD3D.GetAdapterDisplayMode(D3DADAPTER_DEFAULT, m_D3dDisplayMode)):
            d3dPresentParameters: "D3DPRESENT_PARAMETERS" = None
            ZeroMemory(d3dPresentParameters, len(D3DPRESENT_PARAMETERS))

            d3dPresentParameters.Windowed = True
            d3dPresentParameters.SwapEffect = D3DSWAPEFFECT_DISCARD
            d3dPresentParameters.BackBufferFormat = m_D3dDisplayMode.Format

            if SUCCEEDED(m_pD3D.CreateDevice(D3DADAPTER_DEFAULT, D3DDEVTYPE_HAL, GetDesktopWindow(), D3DCREATE_SOFTWARE_VERTEXPROCESSING, d3dPresentParameters, m_pD3DDevice)):
                return True
        RELEASE(m_pD3D)

    return False

def Destroy(self) -> "VOID":
    RELEASE(m_pD3DDevice)
    RELEASE(m_pD3D)

def ImageResize(self, pcFilenameIn, pcFilenameOut, fDeltaWidth, fDeltaHeight) -> "BOOL":
    #SPLIT_PATH				splitPathIn(pcFilenameIn);
    #SPLIT_PATH				splitPathOut(pcFilenameOut);

    bResult = False
    d3dImageInfoIn: "D3DXIMAGE_INFO" = None
    if SUCCEEDED(D3DXGetImageInfoFromFileA(pcFilenameIn, d3dImageInfoIn)):
        pD3dTextureIn = None
        pD3dTextureOut = None

        if SUCCEEDED(D3DXCreateTextureFromFileA(m_pD3DDevice, pcFilenameIn, pD3dTextureIn)):
            uiResizeWidth = UINT(float(d3dImageInfoIn.Width) * fDeltaWidth)
            uiResizeHeight = UINT(float(d3dImageInfoIn.Height) * fDeltaHeight)

            if SUCCEEDED(D3DXCreateTexture(m_pD3DDevice, uiResizeWidth, uiResizeHeight, d3dImageInfoIn.MipLevels, 0, d3dImageInfoIn.Format, D3DPOOL_MANAGED, pD3dTextureOut)):
                pD3dSurfaceIn = None
                pD3dSurfaceOut = None

                dwResult = 0
                for i in range(0, pD3dTextureOut.GetLevelCount()):
                    if SUCCEEDED(pD3dTextureIn.GetSurfaceLevel(i, pD3dSurfaceIn)):
                        if SUCCEEDED(pD3dTextureOut.GetSurfaceLevel(i, pD3dSurfaceOut)):
                            if SUCCEEDED(D3DXLoadSurfaceFromSurface(pD3dSurfaceOut, None, None, pD3dSurfaceIn, None, None, D3DX_FILTER_LINEAR, None)):
                                dwResult += 1
                            RELEASE(pD3dSurfaceOut)
                        RELEASE(pD3dSurfaceIn)

                if dwResult == pD3dTextureOut.GetLevelCount():
                    if SUCCEEDED(D3DXSaveTextureToFileA(pcFilenameOut, d3dImageInfoIn.ImageFileFormat, pD3dTextureOut, None)):
                        bResult = True

                RELEASE(pD3dTextureOut)

            RELEASE(pD3dTextureIn)
    return bResult
