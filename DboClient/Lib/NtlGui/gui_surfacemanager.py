# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_surfacemanager.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_surfacemanager.cpp` (144 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_surfacemanager import *  # noqa: F403 (it is fine)
from gui_surfacemanager_generic import *  # noqa: F403 (it is fine)
from gui_componenttype import *  # noqa: F403 (it is fine)
from gui_resourcemanager import *  # noqa: F403 (it is fine)
from gui_texturemanager import *  # noqa: F403 (it is fine)
from gui_texture import *  # noqa: F403 (it is fine)

START_GUI

def __init__(self, pResourceManager):
    super().__init__()  # was a C++ initializer list: m_pImpl(NULL),m_pResourceManager(pResourceManager)
    m_pImpl = NTL_NEW CSurfaceManager_Generic()
    m_pImpl.AddRef()


def __del__(self):
    if m_pImpl:
        m_pImpl.ReleaseRef()

def AddPage(self, str) -> "bool":
    return m_pImpl.AddPage(str)

def RemovePage(self, str) -> "VOID":
    m_pImpl.RemovePage(str)

def CreateSurface(self, strTex) -> "CSurface":
    surface: "CSurface" = None
    if m_pResourceManager == None:
        return surface

    surface.m_pTexture = m_pResourceManager.CreatureTexture(strTex)

    nWidth = 0, nHeight = 0
    if surface.m_pTexture:
        nWidth = surface.m_pTexture.GetWidth()
        nHeight = surface.m_pTexture.GetHeight()

    surface.m_SnapShot.rtRect.left = 0
    surface.m_SnapShot.rtRect.top = 0
    surface.m_SnapShot.rtRect.right = surface.m_SnapShot.rtRect.left + nWidth
    surface.m_SnapShot.rtRect.bottom = surface.m_SnapShot.rtRect.top + nHeight

    surface.m_SnapShot.uRed = 255
    surface.m_SnapShot.uGreen = 255
    surface.m_SnapShot.uBlue = 255
    surface.m_SnapShot.uAlpha = 255

    surface.m_SnapShot.UVs[0] = 0
    surface.m_SnapShot.UVs[1] = 0
    surface.m_SnapShot.UVs[2] = 1
    surface.m_SnapShot.UVs[3] = 1

    surface.m_SnapShot.uBlend = 0

    surface.m_Original = surface.m_SnapShot

    return surface

def RemoveSurface(self, surface) -> "VOID":
    g_TextureMgr.DeleteTexture(surface.m_pTexture)

    surface.m_pTexture = None

def GetSurface(self, strPage, strName) -> "CSurface":
    surface: "CSurface" = None
    pPage = m_pImpl.GetPage(strPage)
    if pPage == None:
        return surface

    pOptions = pPage.GetOptions(strName)
    if pOptions == None:
        return surface

    if pOptions.Exists("resource_file") and pOptions.Exists("resource_name"):
        strFile = pOptions.GetValue("resource_file")
        strResource = pOptions.GetValue("resource_name")
        if m_pResourceManager != None:
            surface.m_pTexture = m_pResourceManager.GetTextureHandle(strFile,strResource)

    surface.m_SnapShot.rtRect.left = pOptions.GetValueAsInt("x")
    surface.m_SnapShot.rtRect.top = pOptions.GetValueAsInt("y")
    surface.m_SnapShot.rtRect.right = surface.m_SnapShot.rtRect.left + pOptions.GetValueAsInt("width")
    surface.m_SnapShot.rtRect.bottom = surface.m_SnapShot.rtRect.top + pOptions.GetValueAsInt("height")
    surface.m_SnapShot.uRed = pOptions.GetValueAsInt("color_red")
    surface.m_SnapShot.uGreen = pOptions.GetValueAsInt("color_green")
    surface.m_SnapShot.uBlue = pOptions.GetValueAsInt("color_blue")
    surface.m_SnapShot.uAlpha = pOptions.GetValueAsInt("color_alpha")

    nUV0 = pOptions.GetValueAsInt("uv_left")
    nUV1 = pOptions.GetValueAsInt("uv_top")
    nUV2 = pOptions.GetValueAsInt("uv_right")
    nUV3 = pOptions.GetValueAsInt("uv_bottom")

    nWidth = 0, nHeight = 0
    if surface.m_pTexture:
        nWidth = surface.m_pTexture.GetWidth()
        nHeight = surface.m_pTexture.GetHeight()

    surface.m_SnapShot.UVs[0] = 0
    surface.m_SnapShot.UVs[1] = 0
    surface.m_SnapShot.UVs[2] = 1
    surface.m_SnapShot.UVs[3] = 1

    if nWidth > 0 and nHeight > 0:
        surface.m_SnapShot.UVs[0] = nUV0/nWidth
        surface.m_SnapShot.UVs[1] = nUV1/nHeight
        surface.m_SnapShot.UVs[2] = nUV2/nWidth
        surface.m_SnapShot.UVs[3] = nUV3/nHeight

    surface.m_SnapShot.uBlend = pOptions.GetValueAsInt("blend")

    surface.m_Original = surface.m_SnapShot

    return surface

def GetSurfacePage(self, strFilename) -> "CSurfacePage":
    return m_pImpl.GetPage( strFilename )

END_GUI
