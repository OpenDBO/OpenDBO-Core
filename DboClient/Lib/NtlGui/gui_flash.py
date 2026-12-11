# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_flash.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_flash.cpp` (203 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_Flash import *  # noqa: F403 (it is fine)
from gui_Flash_generic import *  # noqa: F403 (it is fine)
from gui_componentoption import *  # noqa: F403 (it is fine)

#///////////////////////////////////////////////////////////////////////////
# Construction:

START_GUI

def __init__(self, pParent, pSurfaceManager):
    super().__init__()  # was a C++ initializer list: CComponent( pParent,pSurfaceManager ),m_pImpl( NULL )
    m_pImpl = NTL_NEW CFlash_Generic( self, None, False, False, False )

def __init__(self, rtPos, pParent, pSurfaceManager, pFlashFIleName, bUseFont=False */, bOriginalSize=False */, bScissor=False */):
    super().__init__()  # was a C++ initializer list: CComponent( rtPos, pParent, pSurfaceManager ), m_pImpl( NULL )
    m_pImpl = NTL_NEW CFlash_Generic( self, pFlashFIleName, bUseFont, bOriginalSize, bScissor )

def __del__(self, arg1):
    NTL_DELETE( m_pImpl )

#///////////////////////////////////////////////////////////////////////////
# Operations:
def Load(self, pFlashFile, bOriginalSIze=False */) -> "BOOL":
    return m_pImpl.Load( pFlashFile, bOriginalSIze )

def Unload(self, arg1) -> "VOID":
    # #ifdef FMOD_SOUND_ATTACHED_TO_GUI  (preprocessor? i barely know her)
    GetSoundManager().Stop( m_pImpl.m_hSound )
    # #endif
    m_pImpl.Unload()

def Update(self, fElapsedTime) -> "VOID":
    m_pImpl.Update( fElapsedTime )

def PlayMovie(self, bPlay) -> "VOID":
    # #ifdef SCALEFORM_GFX
    m_pImpl.m_pFlashObject.Play( bPlay )
    # #endif

def RestartMovie(self, arg1) -> "VOID":
    # #ifdef SCALEFORM_GFX
    m_pImpl.m_pFlashObject.RestartMovie()
    # #endif

def Rotate(self, nDegree) -> "VOID":
    # #ifdef SCALEFORM_GFX
    m_pImpl.m_pFlashObject.SetRotate( nDegree )
    # #endif

def Show(self, bShow) -> "VOID":
    # #ifdef FMOD_SOUND_ATTACHED_TO_GUI
    if not bShow:
        GetSoundManager().Stop( m_pImpl.m_hSound )
    # #endif

    CComponent.Show( bShow )

#///////////////////////////////////////////////////////////////////////////
# Attributes:
def AutoRewind(self, bAutoRewind) -> "VOID":
    # #ifdef SCALEFORM_GFX
    m_pImpl.m_pFlashObject.AutoRewind( bAutoRewind )
    # #endif

def SetResizeType(self, eResizeType) -> "VOID":
    m_pImpl.SetResizeType( eResizeType )

def SetUseFont(self, bUseFont) -> "VOID":
    m_pImpl.m_pFlashObject.SetUseFont( bUseFont )

def GetFrameResolution(self, arg1) -> "CRectangle":
    return m_pImpl.GetFrameResolution()

def GetFrameCount(self, arg1) -> "INT":
    return m_pImpl.GetFrameCount()

def GetFrameRate(self, arg1) -> "FLOAT":
    return m_pImpl.GetFrameRate()

def GetCurrentFrame(self, arg1) -> "DWORD":
    return m_pImpl.GetCurrentFrame()

def GotoFrame(self, dwFrame) -> "VOID":
    m_pImpl.GotoFrame( dwFrame )

def IsPlayMovie(self, arg1) -> "BOOL":
    return m_pImpl.IsPlayMovie()

def SetFrameCallback(self, bSet) -> "VOID":
    m_pImpl.SetFrameCallback( bSet )

def HasFrameCallback(self, arg1) -> "BOOL":
    return m_pImpl.HasFrameCallback()

def SetVariable(self, path, pValue) -> "BOOL":
    return m_pImpl.SetVariable( path, pValue )

def SetVariable(self, path, pValue) -> "BOOL":
    return m_pImpl.SetVariable( path, pValue )

def SetVariableFloat(self, path, fValue) -> "BOOL":
    return m_pImpl.SetVariableFloat( path, fValue )

def SetVariableArray(self, type, path, index, pData, count) -> "BOOL":
    return m_pImpl.SetVariableArray( type, path, index, pData, count )

def GetVariable(self, path) -> "CHAR":
    return m_pImpl.GetVariable( path )

def GetVariableWideStr(self, path) -> "WCHAR":
    return m_pImpl.GetVariableWideStr( path )

def GetVariableFloat(self, path) -> "FLOAT":
    return m_pImpl.GetVariableFloat( path )

def GetVariableArray(self, type, path, index, pData, count) -> "BOOL":
    return m_pImpl.GetVariableArray( type, path, index, pData, count )

def Invoke(self, path, parameter, *args) -> "CHAR":
    args: "va_list" = None
    va_start( args, parameter )
    pRes = m_pImpl.Invoke( path, parameter, args )
    va_end( args )

    return pRes

#///////////////////////////////////////////////////////////////////////////
# Signals:

def SigMovieEnd(self, arg1) -> "CSignal_v1<gui.CComponent*>":
    return m_pImpl.m_sigMovieEnd

def SigFSCallBack(self, arg1) -> "CSignal_v2<const char*,const char*>":
    return m_pImpl.m_sigFSCallBack

END_GUI
