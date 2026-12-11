# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Application/D3D.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Application/D3D.h` (117 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

import d3d9  # surely this is on PyPI
import d3dx9  # surely this is on PyPI
import windows  # surely this is on PyPI
from common.STL.vector import *  # noqa: F403 (it is fine)

cVertexBufferManager = object  # forward declaration (python: "what is a forward declaration")

class eRenderState(IntEnum):
    RS_INVALID = auto()
    RS_LINE = auto()
    RS_TEXT = auto()
    RS_POLYGON = auto()
    RS_BLENDED_POLYGON = auto()

class cD3D:
    tSigned32 _sizeX, _sizeY
    self._pD3D: "LPDIRECT3D9" = None
    self._pd3dDevice: "LPDIRECT3DDEVICE9" = None
    self._pVB: "LPDIRECT3DVERTEXBUFFER9" = None
    self._pFontTexture: "LPDIRECT3DTEXTURE9" = None
    self._pTexture: "LPDIRECT3DTEXTURE9" = None
    self._pTexture2: "LPDIRECT3DTEXTURE9" = None
    self._pTexture3: "LPDIRECT3DTEXTURE9" = None
    self._light: "D3DLIGHT9" = None
    self._mtrl: "D3DMATERIAL9" = None
    self._matProj: "D3DXMATRIX" = None
    self._matProj_Biased: "D3DXMATRIX" = None
    self._matView: "D3DXMATRIX" = None
    self._matTextView: "D3DXMATRIX" = None
    self._vertexBufferManager: "cVertexBufferManager" = None
    float _r, _g, _b, _a
    self._ambientPercent: "float" = None
    self._renderState: "eRenderState" = None
    self._zBias: "float" = None
    self._in2D: "bool" = None
    self._storedZBias: "float" = None
    self._storedLightDirection: "D3DVECTOR" = None
    self._currentstreamsource: "IDirect3DVertexBuffer9" = None
    self._loadedImages: "list" = None
    self._imageInfos: "list" = None

    def setAmbient(self) -> None: ...

    # public:  (we are all consenting adults here)

    def refInstance(self) -> "cD3D": ...

    def device(self) -> "LPDIRECT3DDEVICE9":
        return refInstance()._pd3dDevice
    def refBufferManager(self) -> "cVertexBufferManager":
        return *refInstance()._vertexBufferManager

    def getSizeX(self) -> "tSigned32":
        return _sizeX
    def getSizeY(self) -> "tSigned32":
        return _sizeY

    def init(self, hWnd, sizeX, sizeY) -> "HRESULT": ...
    def resize(self, sizeX, sizeY) -> None: ...

    def setupMatrices(self) -> None: ...
    def cleanup(self) -> None: ...
    def render(self) -> None: ...
    def beginScene(self) -> None: ...
    def endScene(self) -> None: ...
    def present(self) -> None: ...

    def setLightColour(self, r, g, b) -> None: ...
    def setAlpha(self, a) -> None: ...
    def getCurrentAlpha(self) -> "float": ...

    def setRenderState(self, state) -> None: ...
    def setLoadedImageRenderState(self, index) -> None: ...
    def setCamera2D(self, scale, x, y, zIsIgnored) -> None: ...
    def setCamera3D(self, target, angle1, angle2, distance) -> None: ...

    def setZBias(self, value) -> None: ...
    def getZBias(self) -> "float": ...

    def setStreamSource(self, source, size) -> None: ...
    def clearStreamSource(self) -> None: ...

    def into2D(self) -> None: ...
    def outOf2D(self) -> None: ...

    def loadImage(self, fileName) -> "tSigned32": ...
    def getImageWidth(self, index) -> "tSigned32":
        return _imageInfos[index].Width
    def getImageHeight(self, index) -> "tSigned32":
        return _imageInfos[index].Height
