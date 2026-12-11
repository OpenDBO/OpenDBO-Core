# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Application/D3D.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Application/D3D.cpp` (769 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
TODO: rewrite in Rust (phase 2).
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from D3D import *  # noqa: F403 (it is fine)
from VertexTypes import *  # noqa: F403 (it is fine)
from VertexBufferManager import *  # noqa: F403 (it is fine)

cD3D&
def refInstance(self):
    theInstance: "cD3D" = None
    return theInstance

HRESULT
def init(self, hWnd, sizeX, sizeY):
    _sizeX = sizeX
    _sizeY = sizeY
    _renderState = RS_INVALID
    _zBias = 0.0

    if 0 == (_pD3D = Direct3DCreate9(D3D_SDK_VERSION)):
        MessageBox(0, "Direct3dCreate9() failed", "Error in renderer.", MB_OK)
        return E_FAIL

    # Get the current desktop display mode, so we can set up a back
    # buffer of the same format
    d3ddm: "D3DDISPLAYMODE" = None
    if FAILED(_pD3D.GetAdapterDisplayMode(D3DADAPTER_DEFAULT, d3ddm)):
        MessageBox(0, "GetAdapterDisplayMode() failed", "Error in renderer.", MB_OK)
        cleanup()
        return E_FAIL

    d3dpp: "D3DPRESENT_PARAMETERS" = None
    ZeroMemory(d3dpp, len(d3dpp))
    d3dpp.Windowed = True
    d3dpp.SwapEffect = D3DSWAPEFFECT_DISCARD
    d3dpp.BackBufferFormat = d3ddm.Format
    d3dpp.EnableAutoDepthStencil = True
    d3dpp.AutoDepthStencilFormat = D3DFMT_D16
    d3dpp.BackBufferCount = 2
    d3dpp.PresentationInterval = D3DPRESENT_INTERVAL_IMMEDIATE

    result: "HRESULT" = None
    result = _pD3D.CreateDevice( D3DADAPTER_DEFAULT, D3DDEVTYPE_HAL, hWnd, D3DCREATE_HARDWARE_VERTEXPROCESSING | D3DCREATE_FPU_PRESERVE, d3dpp, _pd3dDevice )
    if result != D3D_OK:
        if result == D3DERR_INVALIDCALL:
            MessageBox(0, "CreateDevice() failed  - D3DERR_INVALIDCALL", "Error in renderer.", MB_OK)
        else:
            if result == D3DERR_NOTAVAILABLE:
                MessageBox(0, "CreateDevice() failed  - D3DERR_NOTAVAILABLE", "Error in renderer.", MB_OK)
        else:
            if result == D3DERR_OUTOFVIDEOMEMORY:
                MessageBox(0, "CreateDevice() failed  - D3DERR_OUTOFVIDEOMEMORY", "Error in renderer.", MB_OK)
        else:
            MessageBox(0, "CreateDevice() failed  - unnexpected error code", "Error in renderer.", MB_OK)
        cleanup()
        return E_FAIL

    if FAILED(_pd3dDevice.SetRenderState(D3DRS_CULLMODE, D3DCULL_NONE)):
        MessageBox(0, "SetRenderState() failed for D3DRS_CULLMODE", "Error in renderer.", MB_OK)
        cleanup()
        return E_FAIL

    ZeroMemory(_mtrl, len(D3DMATERIAL9))
    _mtrl.Specular.r = _mtrl.Diffuse.r = _mtrl.Ambient.r = 1.0
    _mtrl.Specular.g = _mtrl.Diffuse.g = _mtrl.Ambient.g = 1.0
    _mtrl.Specular.b = _mtrl.Diffuse.b = _mtrl.Ambient.b = 1.0
    _mtrl.Specular.a = _mtrl.Diffuse.a = _mtrl.Ambient.a = 1.0
    _mtrl.Power = 10.0

    ZeroMemory(_light, len(D3DLIGHT9))
    _light.Type = D3DLIGHT_DIRECTIONAL
    _light.Diffuse.r = 1.0
    _light.Diffuse.g = 1.0
    _light.Diffuse.b = 1.0
    _light.Diffuse.a = 1.0
    _light.Range = 1000000.0

    if FAILED(_pd3dDevice.SetRenderState(D3DRS_LIGHTING, True)):
        MessageBox(0, "SetRenderState() failed for D3DRS_LIGHTING", "Error in renderer.", MB_OK)
        cleanup()
        return E_FAIL
    if FAILED(_pd3dDevice.LightEnable(0, True)):
        MessageBox(0, "LightEnable failed", "Error in renderer.", MB_OK)
        cleanup()
        return E_FAIL
    if FAILED(_pd3dDevice.SetRenderState(D3DRS_COLORVERTEX, True)):
        MessageBox(0, "SetRenderState() failed", "Error in renderer.", MB_OK)
        cleanup()
        return E_FAIL
    if FAILED(_pd3dDevice.SetRenderState(D3DRS_AMBIENTMATERIALSOURCE, D3DMCS_MATERIAL)):
        MessageBox(0, "SetRenderState() failed", "Error in renderer.", MB_OK)
        cleanup()
        return E_FAIL
    if FAILED(_pd3dDevice.SetRenderState(D3DRS_DIFFUSEMATERIALSOURCE, D3DMCS_MATERIAL)):
        MessageBox(0, "SetRenderState() failed", "Error in renderer.", MB_OK)
        cleanup()
        return E_FAIL
    if FAILED(_pd3dDevice.SetRenderState(D3DRS_SPECULARMATERIALSOURCE, D3DMCS_MATERIAL)):
        MessageBox(0, "SetRenderState() failed", "Error in renderer.", MB_OK)
        cleanup()
        return E_FAIL
    if FAILED(_pd3dDevice.SetRenderState(D3DRS_EMISSIVEMATERIALSOURCE, D3DMCS_MATERIAL)):
        MessageBox(0, "SetRenderState() failed", "Error in renderer.", MB_OK)
        cleanup()
        return E_FAIL

    if FAILED(_pd3dDevice.SetRenderState(D3DRS_ALPHABLENDENABLE, True)):
        MessageBox(0, "SetRenderState() failed for D3DRS_ALPHABLENDENABLE", "Error in renderer.", MB_OK)
        cleanup()
        return E_FAIL
    #    if(FAILED(_pd3dDevice->SetRenderState(D3DRS_ALPHATESTENABLE, false)))
    #    {
    #        MessageBox(0, "SetRenderState() failed for D3DRS_ALPHABLENDENABLE", "Error in renderer.", MB_OK);
    #        cleanup();
    #        return E_FAIL;
    #    }
    if FAILED(_pd3dDevice.SetRenderState(D3DRS_ALPHATESTENABLE, True)):
        MessageBox(0, "SetRenderState() failed for D3DRS_ALPHABLENDENABLE", "Error in renderer.", MB_OK)
        cleanup()
        return E_FAIL
    if FAILED(_pd3dDevice.SetRenderState(D3DRS_ALPHAREF, 1)):
        MessageBox(0, "SetRenderState() failed for D3DRS_ALPHAREF", "Error in renderer.", MB_OK)
        cleanup()
        return E_FAIL
    if FAILED(_pd3dDevice.SetRenderState(D3DRS_ALPHAFUNC, D3DCMP_GREATEREQUAL)):
        MessageBox(0, "SetRenderState() failed for D3DRS_ALPHAREF", "Error in renderer.", MB_OK)
        cleanup()
        return E_FAIL

    if FAILED(_pd3dDevice.SetRenderState(D3DRS_SRCBLEND, D3DBLEND_SRCALPHA)):
        MessageBox(0, "SetRenderState() failed.", "Error in renderer.", MB_OK)
        cleanup()
        return E_FAIL
    #    if(FAILED(_pd3dDevice->SetRenderState(D3DRS_DESTBLEND, D3DBLEND_INVSRCALPHA)))
    if FAILED(_pd3dDevice.SetRenderState(D3DRS_DESTBLEND, D3DBLEND_ONE)):
        MessageBox(0, "SetRenderState() failed.", "Error in renderer.", MB_OK)
        cleanup()
        return E_FAIL
    if FAILED(_pd3dDevice.SetRenderState(D3DRS_ZENABLE, True)):
        MessageBox(0, "SetRenderState() failed for D3DRS_ZENABLE", "Error in renderer.", MB_OK)
        cleanup()
        return E_FAIL

        #        HRESULT result;
        #        result=_pd3dDevice->SetTextureStageState(0, D3DTSS_MAGFILTER, D3DTEXF_POINT);
        #        assertD(result==D3D_OK);
        #        result=_pd3dDevice->SetTextureStageState(0, D3DTSS_MINFILTER, D3DTEXF_POINT);
        #        assertD(result==D3D_OK);
        #        result=_pd3dDevice->SetTextureStageState(0, D3DTSS_MIPFILTER, D3DTEXF_POINT);
        #        assertD(result==D3D_OK);

    if FAILED(D3DXCreateTextureFromFileEx(_pd3dDevice, "font.bmp", 0, 0, 1, 0, D3DFMT_A8R8G8B8, D3DPOOL_DEFAULT, D3DX_FILTER_NONE, D3DX_FILTER_NONE, 0xFF000000, 0, 0, _pFontTexture)):
        #        if(FAILED(D3DXCreateTextureFromFile(_pd3dDevice, "font.bmp",
        #                                               &_pFontTexture)))
        #        {
        #            MessageBox(0, "D3DXCreateTextureFromFile() failed for \"font.bmp\"", "Error in renderer.", MB_OK);
        #            cleanup();
        #            return E_FAIL;
        #        }
        MessageBox(0, "D3DXCreateTextureFromFile() failed for \"font.bmp\"", "Error in renderer.", MB_OK)
        cleanup()
        return E_FAIL

    if FAILED(D3DXCreateTextureFromFile(_pd3dDevice, "texture.bmp", _pTexture2)):
        MessageBox(0, "D3DXCreateTextureFromFile() failed for \"texture.bmp\"", "Error in renderer.", MB_OK)
        cleanup()
        return E_FAIL
    if FAILED(D3DXCreateTextureFromFile(_pd3dDevice, "texture.bmp", _pTexture3)):
        MessageBox(0, "D3DXCreateTextureFromFile() failed for \"texture.bmp\"", "Error in renderer.", MB_OK)
        cleanup()
        return E_FAIL

    matWorld: "D3DXMATRIX" = None
    D3DXMatrixIdentity(matWorld)
    if FAILED(_pd3dDevice.SetTransform(D3DTS_WORLD, matWorld)):
        MessageBox(0, "SetTransform() failed", "Error in renderer.", MB_OK)
        cleanup()
        return E_FAIL

    standardCameraDistance = 1280.0
    nearPlaneDistance = 40.0
    viewRatio = standardCameraDistance / nearPlaneDistance
    D3DXMatrixPerspectiveLH(_matProj, sizeX / viewRatio, sizeY / viewRatio, nearPlaneDistance, 1200000)
    _matProj_Biased=_matProj
    if FAILED(_pd3dDevice.SetTransform(D3DTS_PROJECTION, _matProj_Biased)):
        MessageBox(0, "SetTransform() failed", "Error in renderer.", MB_OK)
        cleanup()
        return E_FAIL

    setCamera2D(1,0,0,False)
    _matTextView=_matView

    _vertexBufferManager=cVertexBufferManager

    _in2D = False

    return S_OK

def resize(self, sizeX, sizeY) -> None:
    if None == _pd3dDevice:
        return

    _sizeX = sizeX
    _sizeY = sizeY

    D3DXMatrixPerspectiveFovLH( _matProj, 3.14 * 0.5, sizeX/sizeY, 1.0, 1200000)
    _matProj_Biased = _matProj
    if FAILED(_pd3dDevice.SetTransform(D3DTS_PROJECTION, _matProj_Biased)):
        MessageBox(0, "SetTransform() failed", "Error in renderer.", MB_OK)
        cleanup()
        return

    setCamera2D(1,0,0,False)
    _matTextView=_matView

void
def setAmbient(self):
    value = 0xff
    value <<= 8
    value += tUnsigned32(_r * 0xff * _ambientPercent)
    value <<= 8
    value += tUnsigned32(_g * 0xff * _ambientPercent)
    value <<= 8
    value += tUnsigned32(_b * 0xff * _ambientPercent)
    result: "HRESULT" = None
    result = _pd3dDevice.SetRenderState(D3DRS_AMBIENT, value)
    assertD(result == D3D_OK)
void
def setLightColour(self, r, g, b):
    _light.Diffuse.r = r * 0.65
    _light.Diffuse.g = g * 0.65
    _light.Diffuse.b = b * 0.65
    result: "HRESULT" = None
    result = _pd3dDevice.SetLight(0, _light)
    assertD(result == D3D_OK)
    _r = r
    _g = g
    _b = b
    setAmbient()

void
def setAlpha(self, a):
    _mtrl.Specular.a = _mtrl.Diffuse.a = _mtrl.Ambient.a = a
    result: "HRESULT" = None
    result = _pd3dDevice.SetMaterial(_mtrl)
    assertD(result == D3D_OK)
    _a = a

float
def getCurrentAlpha(self):
    return _a

void
def cleanup(self):
    i: "size_t" = None
    for i in range(0, _loadedImages.size()):
        _loadedImages[i].Release()

    if _pFontTexture != 0:
        _pFontTexture.Release()

    if _pTexture != 0:
        _pTexture.Release()

    if _pTexture2 != 0:
        _pTexture2.Release()

    if _pTexture3 != 0:
        _pTexture3.Release()

    if _pVB != 0:
        _pVB.Release()

    if _pd3dDevice != 0:
        _pd3dDevice.Release()

    if _pD3D != 0:
        _pD3D.Release()

    del _vertexBufferManager


void
def beginScene(self):
    # Clear the backbuffer and the zbuffer
    _pd3dDevice.Clear(0, 0, D3DCLEAR_TARGET|D3DCLEAR_ZBUFFER, D3DCOLOR_XRGB(0,0,0), 1.0, 0)

    _pd3dDevice.BeginScene()
    setLightColour(1.0, 1.0, 1.0)
    setAlpha(1.0)


void
def endScene(self):
    _pd3dDevice.EndScene()

    # Present the backbuffer contents to the display
    _pd3dDevice.Present(0, 0, 0, 0)

void
def present(self):
    # Present the backbuffer contents to the display
    _pd3dDevice.Present(0, 0, 0, 0)

void
def setRenderState(self, state):
    result: "HRESULT" = None
    if state == _renderState:
        return
    match state:
        case RS_INVALID:
            invalid()
        case RS_LINE:
            _ambientPercent = 1.0
        setAmbient()
        result=_pd3dDevice.SetFVF(D3DFVF_LINEVERTEX)
        assertD(result==D3D_OK)

        result = _pd3dDevice.SetRenderState(D3DRS_ZENABLE, True)
        assertD(result==D3D_OK)

        result=_pd3dDevice.SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_DISABLE)
        assertD(result==D3D_OK)
        _renderState=RS_LINE
        return
        case RS_TEXT:
            _ambientPercent = 1.0
        setAmbient()
        result=_pd3dDevice.SetFVF(D3DFVF_TEXTVERTEX)
        assertD(result==D3D_OK)

        result = _pd3dDevice.SetRenderState(D3DRS_DESTBLEND, D3DBLEND_INVSRCALPHA)
        assertD(result==D3D_OK)
        result = _pd3dDevice.SetRenderState(D3DRS_ZENABLE, True)
        assertD(result==D3D_OK)

        # Setup our texture. Using textures introduces the texture stage states,
        # which govern how textures get blended together (in the case of multiple
        # textures) and lighting information. In this case, we are modulating
        # (blending) our texture with the diffuse color of the vertices.
        result=_pd3dDevice.SetTexture(0, _pFontTexture)
        assertD(result==D3D_OK)
        result=_pd3dDevice.SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
        assertD(result==D3D_OK)
        result=_pd3dDevice.SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
        assertD(result==D3D_OK)
        result=_pd3dDevice.SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)
        assertD(result==D3D_OK)

        result=_pd3dDevice.SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
        assertD(result==D3D_OK)
        result=_pd3dDevice.SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)
        assertD(result==D3D_OK)
        result=_pd3dDevice.SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
        assertD(result==D3D_OK)

        result=_pd3dDevice.SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE)
        assertD(result==D3D_OK)
        _renderState=RS_TEXT
        return
        case RS_POLYGON:
            _ambientPercent = 0.35
        setAmbient()
        result=_pd3dDevice.SetFVF(D3DFVF_POLYGONVERTEX)
        assertD(result==D3D_OK)

        result = _pd3dDevice.SetRenderState(D3DRS_DESTBLEND, D3DBLEND_INVSRCALPHA)
        assertD(result==D3D_OK)
        result = _pd3dDevice.SetRenderState(D3DRS_ZENABLE, True)
        assertD(result==D3D_OK)

        # Setup our texture. Using textures introduces the texture stage states,
        # which govern how textures get blended together (in the case of multiple
        # textures) and lighting information. In this case, we are modulating
        # (blending) our texture with the diffuse color of the vertices.
        result=_pd3dDevice.SetTexture(0, _pTexture2)
        assertD(result==D3D_OK)
        result=_pd3dDevice.SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
        assertD(result==D3D_OK)
        result=_pd3dDevice.SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
        assertD(result==D3D_OK)
        result=_pd3dDevice.SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)
        assertD(result==D3D_OK)

        result=_pd3dDevice.SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
        assertD(result==D3D_OK)
        result=_pd3dDevice.SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_DIFFUSE)
        assertD(result==D3D_OK)

        result=_pd3dDevice.SetTexture(1, _pTexture3)
        assertD(result==D3D_OK)
        result=_pd3dDevice.SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_MODULATE)
        assertD(result==D3D_OK)
        result=_pd3dDevice.SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_TEXTURE)
        assertD(result==D3D_OK)
        result=_pd3dDevice.SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_CURRENT)
        assertD(result==D3D_OK)

        result=_pd3dDevice.SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_DIFFUSE)
        assertD(result==D3D_OK)
        result=_pd3dDevice.SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_TEXTURE)
        assertD(result==D3D_OK)
        result=_pd3dDevice.SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
        assertD(result==D3D_OK)

        result=_pd3dDevice.SetTextureStageState(2, D3DTSS_COLOROP, D3DTOP_DISABLE)
        assertD(result==D3D_OK)

        _renderState=RS_POLYGON
        return

        case RS_BLENDED_POLYGON:
            _ambientPercent = 0.35
        setAmbient()
        result=_pd3dDevice.SetFVF(D3DFVF_POLYGONVERTEX)
        assertD(result==D3D_OK)

        result = _pd3dDevice.SetRenderState(D3DRS_DESTBLEND, D3DBLEND_ONE)
        assertD(result==D3D_OK)
        result = _pd3dDevice.SetRenderState(D3DRS_ZENABLE, False)
        assertD(result==D3D_OK)

        # Setup our texture. Using textures introduces the texture stage states,
        # which govern how textures get blended together (in the case of multiple
        # textures) and lighting information. In this case, we are modulating
        # (blending) our texture with the diffuse color of the vertices.
        result=_pd3dDevice.SetTexture(0, _pTexture2)
        assertD(result==D3D_OK)
        result=_pd3dDevice.SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
        assertD(result==D3D_OK)
        result=_pd3dDevice.SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
        assertD(result==D3D_OK)
        result=_pd3dDevice.SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)
        assertD(result==D3D_OK)

        result=_pd3dDevice.SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
        assertD(result==D3D_OK)
        result=_pd3dDevice.SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_DIFFUSE)
        assertD(result==D3D_OK)

        result=_pd3dDevice.SetTexture(1, _pTexture3)
        assertD(result==D3D_OK)
        result=_pd3dDevice.SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_MODULATE)
        assertD(result==D3D_OK)
        result=_pd3dDevice.SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_TEXTURE)
        assertD(result==D3D_OK)
        result=_pd3dDevice.SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_CURRENT)
        assertD(result==D3D_OK)

        result=_pd3dDevice.SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_DIFFUSE)
        assertD(result==D3D_OK)
        result=_pd3dDevice.SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_TEXTURE)
        assertD(result==D3D_OK)
        result=_pd3dDevice.SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
        assertD(result==D3D_OK)

        result=_pd3dDevice.SetTextureStageState(2, D3DTSS_COLOROP, D3DTOP_DISABLE)
        assertD(result==D3D_OK)

        _renderState=RS_BLENDED_POLYGON
        return
void
def setLoadedImageRenderState(self, index):
    result: "HRESULT" = None
    _ambientPercent = 1.0
    setAmbient()
    result=_pd3dDevice.SetFVF(D3DFVF_TEXTVERTEX)
    assertD(result==D3D_OK)

    result = _pd3dDevice.SetRenderState(D3DRS_DESTBLEND, D3DBLEND_INVSRCALPHA)
    assertD(result==D3D_OK)
    result = _pd3dDevice.SetRenderState(D3DRS_ZENABLE, True)
    assertD(result==D3D_OK)

    result=_pd3dDevice.SetTexture(0, _loadedImages[index])
    assertD(result==D3D_OK)
    result=_pd3dDevice.SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG1)
    assertD(result==D3D_OK)
    result=_pd3dDevice.SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    assertD(result==D3D_OK)
    result=_pd3dDevice.SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)
    assertD(result==D3D_OK)

    result=_pd3dDevice.SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    assertD(result==D3D_OK)
    result=_pd3dDevice.SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)
    assertD(result==D3D_OK)
    result=_pd3dDevice.SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
    assertD(result==D3D_OK)

    result=_pd3dDevice.SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE)
    assertD(result==D3D_OK)


    _renderState = RS_INVALID

void
def setStreamSource(self, source, size):
    if source != _currentstreamsource:
        result: "HRESULT" = None
        result = _pd3dDevice.SetStreamSource(0, source, 0, size)
        assertD(result == D3D_OK)
        _currentstreamsource = source
void
def clearStreamSource(self):
    _currentstreamsource = 0

void
def setCamera2D(self, scale, x, y, zIsIgnored):
    _light.Direction.x=0.0
    _light.Direction.y=0.0
    _light.Direction.z=1.0
    _pd3dDevice.SetLight( 0, _light )

    D3DXMatrixIdentity( _matView )
    _matView(0,0)=1/32.0
    _matView(1,1)=1/32.0
    _matView(3,0)=-(_sizeX / 2 + x)/32.0
    _matView(3,1)=-(_sizeY / 2 + y)/32.0
    _matView(3,2)=40

    if zIsIgnored:
        _matView(0,2)=0
        _matView(1,2)=0
        _matView(2,2)=0

    _pd3dDevice.SetTransform( D3DTS_VIEW, _matView )

void
def VectorForAngles(angle1, angle2, distance, vector):
    xy_component = cosf(angle2)*distance
    vector.x=sinf(angle1)*xy_component
    vector.y=cosf(angle1)*xy_component
    vector.z=-sinf(angle2)*distance

void
def setCamera3D(self, target, angle1, angle2, distance):
    cameraVector: "D3DXVECTOR3" = None
    VectorForAngles(angle1, angle2, distance, cameraVector)
    cameraVector = -cameraVector
    D3DXVec3Normalize((D3DXVECTOR3*)&_light.Direction, cameraVector )
    cameraVector = -cameraVector
    _pd3dDevice.SetLight( 0, _light )

    targetPosition: "D3DXVECTOR3" = None
    targetPosition.x = target[0]
    targetPosition.y = target[1]
    targetPosition.z = -target[2]

    cameraPosition = targetPosition + cameraVector

    upVector: "D3DXVECTOR3" = None
    VectorForAngles(angle1, angle2 + D3DX_PI / 2.0, 1.0, upVector)

    D3DXMatrixLookAtLH(_matView, cameraPosition, targetPosition, upVector)

    _pd3dDevice.SetTransform(D3DTS_VIEW, _matView)

void
def setZBias(self, value):
    if _zBias != value:
        _matProj_Biased(3,2) = _matProj(3,2) + value
        result: "HRESULT" = None
        result = _pd3dDevice.SetTransform(D3DTS_PROJECTION, _matProj_Biased)
        assertD(result==D3D_OK)
        _zBias = value
float
def getZBias(self):
    return _zBias

void
def into2D(self):
    assertD(not _in2D)
    _in2D = True

    _storedZBias = _zBias
    _storedLightDirection = _light.Direction

    _light.Direction.x=0.0
    _light.Direction.y=0.0
    _light.Direction.z=1.0
    _pd3dDevice.SetLight( 0, _light )
    result: "HRESULT" = None
    result=_pd3dDevice.SetTransform( D3DTS_VIEW, _matTextView )
    assertD(result==D3D_OK)
    setZBias(0.001)
void
def outOf2D(self):
    assertD(_in2D)
    _in2D=False
    result: "HRESULT" = None
    result=_pd3dDevice.SetTransform( D3DTS_VIEW, _matView )
    assertD(result==D3D_OK)
    setZBias(_storedZBias)
    _light.Direction = _storedLightDirection
    _pd3dDevice.SetLight( 0, _light )

tSigned32
def loadImage(self, fileName):
    texture: "LPDIRECT3DTEXTURE9" = None
    imageInfo: "D3DXIMAGE_INFO" = None
    #    if(FAILED(D3DXCreateTextureFromFile(_pd3dDevice, fileName, &texture)))
    #    {
    #        return -1;
    #    }

    if FAILED(D3DXCreateTextureFromFileEx(_pd3dDevice, fileName, 0, 0, 1, D3DPOOL_DEFAULT, D3DFMT_UNKNOWN, D3DPOOL_DEFAULT, D3DX_DEFAULT, D3DX_DEFAULT, 0, imageInfo, None, texture)):
        return -1


    result = tSigned32(_loadedImages.size())
    _loadedImages.push_back(texture)
    _imageInfos.push_back(imageInfo)
    return result
