# -*- coding: utf-8 -*-
"""
DboClient/Tool/2DParticleEditor/BackManager.py

Python module, lovingly hand-ported from `DboClient/Tool/2DParticleEditor/BackManager.cpp` (75 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from BackManager import *  # noqa: F403 (it is fine)

# Core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlCoreUtil import *  # noqa: F403 (it is fine)

# Gui
from gui_renderer import *  # noqa: F403 (it is fine)

# Editor
from 2DParticleGlobal import *  # noqa: F403 (it is fine)
from 2DParticleApp import *  # noqa: F403 (it is fine)

# Panes
from SystemPane import *  # noqa: F403 (it is fine)


def __init__(self):
    # Texture Back filename
    .ZeroMemory( m_tcBackName, len( TCHAR ) * dBACKGROUND_TEX_NAME_BUFFER )

def __del__(self):
    pass  # TODO(snake): port the rest of this

def LoadBack(self, texname, nOffsetX, nOffsetY) -> None:
    # 이름이 다르다면
    if _tcscmp( texname, m_tcBackName ) != 0:
        m_TexBack.Unload()

        # RenderWare reads a texture by its file name from the image path: a picture with its folder, as the
        # find button gives it, is read from that folder, then the image path goes back to the one of the gui
        strPath = texname
        nSlash = strPath.find_last_of( "\\/" )
        strOldPath = RwImageGetPath() ? RwImageGetPath() : ""
        if nSlash != str.npos:
            RwImageSetPath( strPath.substr( 0, nSlash + 1 ).c_str() )

        bLoaded = m_TexBack.Load( strPath.substr( nSlash == str.npos ? 0 : nSlash + 1 ).c_str() )

        if nSlash != str.npos:
            RwImageSetPath( strOldPath.c_str() )

        if not bLoaded:
            tErrorBuffer = [None] * dBACKGROUND_TEX_NAME_BUFFER  # was TCHAR[dBACKGROUND_TEX_NAME_BUFFER]
            _stprintf_s( tErrorBuffer, dBACKGROUND_TEX_NAME_BUFFER, _T("Loading to failed : \n%s"), texname )
            .AfxMessageBox( tErrorBuffer )
            INIT_PLANESNAPSHOT( m_SnapBack )

            return

    _stprintf_s( m_tcBackName, dBACKGROUND_TEX_NAME_BUFFER, _T("%s"), texname )

    INIT_PLANESNAPSHOT( m_SnapBack )
    m_SnapBack.rtRect.SetRectWH( nOffsetX, nOffsetY, nOffsetX + m_TexBack.GetWidth(), nOffsetY + m_TexBack.GetHeight() )

def GetBackName(self) -> "TCHAR":
    return m_tcBackName

def Render(self) -> None:
    g_GuiRenderer.RenderQueue( m_SnapBack, m_TexBack )
