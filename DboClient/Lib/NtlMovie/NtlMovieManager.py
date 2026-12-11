# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlMovie/NtlMovieManager.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlMovie/NtlMovieManager.cpp` (318 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlmovie import *  # noqa: F403 (it is fine)
from NtlMovieManager import *  # noqa: F403 (it is fine)
from BandiVideo import *  # noqa: F403 (it is fine)
from NtlMovie import *  # noqa: F403 (it is fine)


HMODULE CNtlMovieManager.s_hMovieDll = None
LPCREATEBANDIVIDEO CNtlMovieManager.s_pCreateBandiVideo = None
CNtlMovieManager* CNtlMovieManager.s_pMovieManager = None


def GetInstance(self) -> "CNtlMovieManager":
    return s_pMovieManager

def CreateInstance(self, hWnd) -> "bool":
    if s_pMovieManager:
        return True

    # OS Check - 98 은 지원하지 않는다
    osv: "OSVERSIONINFO" = None
    osv.dwOSVersionInfoSize = len( OSVERSIONINFO )
    if GetVersionEx( osv ) == False or osv.dwPlatformId <= VER_PLATFORM_WIN32_WINDOWS:
        return False

    # Load bandi library
    s_hMovieDll = LoadLibrary( BANDIVIDEO_DLL_FILE_NAME )
    if None == s_hMovieDll:
        s_hMovieDll = LoadLibrary( BANDIVIDEO_RELEASE_DLL_FILE_NAME )
        if None == s_hMovieDll:
            return False

    # Get bandi interface
    s_pCreateBandiVideo = GetProcAddress( s_hMovieDll, "CreateBandiVideo" )

    if None == s_pCreateBandiVideo:
        FreeLibrary( s_hMovieDll )
        s_hMovieDll = None

        return False

    s_pMovieManager = CNtlMovieManager

    if not s_pMovieManager.Create( hWnd ):
        del s_pMovieManager
        s_pMovieManager = None

        s_pCreateBandiVideo = None

        FreeLibrary( s_hMovieDll )
        s_hMovieDll = None

        return False

    return True

def DeleteInstance(self) -> None:
    if s_pMovieManager:
        del s_pMovieManager
        s_pMovieManager = None

        s_pCreateBandiVideo = None

        FreeLibrary( s_hMovieDll )
        s_hMovieDll = None

def __init__(self):
    m_hWnd = None
    m_hDeviceRestore = None
    m_hDeviceRelease = None

def __del__(self):
    Delete()

def Create(self, hWnd) -> "bool":
    m_hWnd = hWnd

    m_hDeviceRestore = CNtlDeviceRestoreHandler.GetInstance().LinkDeviceRestore( self, CNtlMovieManager.DeviceRestoreCallback )
    m_hDeviceRelease = CNtlDeviceRestoreHandler.GetInstance().LinkDeviceRelease( self, CNtlMovieManager.DeviceReleaseCallback )

    return True

def Delete(self) -> None:
    DeleteMovieList()

    if m_hDeviceRelease:
        CNtlDeviceRestoreHandler.GetInstance().UnLinkDeviceRelease( m_hDeviceRelease )
        m_hDeviceRelease = None

    if m_hDeviceRestore:
        CNtlDeviceRestoreHandler.GetInstance().UnLinkDeviceRestore( m_hDeviceRestore )
        m_hDeviceRestore = None

    m_hWnd = None

def CreateMovie(self, bAsync, nX, nY, nWidth, nHeight) -> "NTL_MOVIE_HANDLE":
    pMovie = CNtlMovie( bAsync )

    if None == pMovie:
        return None

    if not pMovie.Create( m_hWnd, s_pCreateBandiVideo, nX, nY, nWidth, nHeight ):
        del pMovie

        return None

    m_defMovieList[pMovie] = pMovie

    return pMovie

def DeleteMovie(self, hMovie) -> None:
    it = m_defMovieList.find( hMovie )

    if it != m_defMovieList.end():
        pMovie = it.second

        pMovie.Delete()

        del pMovie

        m_defMovieList.erase( it )

def Open(self, hMovie, pMovieName) -> "bool":
    it = m_defMovieList.find( hMovie )

    if it == m_defMovieList.end():
        return False

    return it.second.Open( pMovieName )

def Close(self, hMovie) -> "bool":
    it = m_defMovieList.find( hMovie )

    if it == m_defMovieList.end():
        return False

    return it.second.Close()

def IsPlaying(self, hMovie) -> "bool":
    it = m_defMovieList.find( hMovie )

    if it == m_defMovieList.end():
        return False

    return it.second.IsPlaying()

def Play(self, hMovie, bRepeat) -> "bool":
    it = m_defMovieList.find( hMovie )

    if it == m_defMovieList.end():
        return False

    return it.second.Play( bRepeat )

def Stop(self, hMovie) -> "bool":
    it = m_defMovieList.find( hMovie )

    if it == m_defMovieList.end():
        return False

    return it.second.Stop()

def Pause(self, hMovie) -> "bool":
    it = m_defMovieList.find( hMovie )

    if it == m_defMovieList.end():
        return False

    return it.second.Pause()

def Resume(self, hMovie) -> "bool":
    it = m_defMovieList.find( hMovie )

    if it == m_defMovieList.end():
        return False

    return it.second.Resume()

def SetVolume(self, hMovie, uiVolume) -> "bool":
    it = m_defMovieList.find( hMovie )

    if it == m_defMovieList.end():
        return False

    return it.second.SetVolume( uiVolume )

def SetPosition(self, hMovie, nX, nY, nWidth, nHeight) -> None:
    it = m_defMovieList.find( hMovie )

    if it == m_defMovieList.end():
        return

    it.second.SetPosition( nX, nY, nWidth, nHeight )

def Render(self, hMovie) -> "bool":
    it = m_defMovieList.find( hMovie )

    if it == m_defMovieList.end():
        return False

    return it.second.Render()

def DeviceRestoreCallback(self) -> "int":
    it = m_defMovieList.begin()
    while True:  # was: for(; it != m_defMovieList.end(); ++it)  TODO(snake): figure out what this loop does
        pMovie = it.second
        pMovie.DeviceRestoreCallback()

    return 1

def DeviceReleaseCallback(self) -> "int":
    it = m_defMovieList.begin()
    while True:  # was: for(; it != m_defMovieList.end(); ++it)  TODO(snake): figure out what this loop does
        pMovie = it.second
        pMovie.DeviceReleaseCallback()

    return 1

def DeleteMovieList(self) -> None:
    it = m_defMovieList.begin()
    while True:  # was: for(; it != m_defMovieList.end(); ++it)  TODO(snake): figure out what this loop does
        pMovie = it.second
        del pMovie
    m_defMovieList.clear()
