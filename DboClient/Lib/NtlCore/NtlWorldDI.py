# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlWorldDI.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlCore/NtlWorldDI.cpp` (141 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#------------------------------------------------------------------------------
#
# Headers
#
#------------------------------------------------------------------------------
from precomp_ntlcore import *  # noqa: F403 (it is fine)
from NtlWorldDI import *  # noqa: F403 (it is fine)

#//////////////////////////////////////////////////////////////////////////////
#
# Globals
#
#//////////////////////////////////////////////////////////////////////////////
g_szKeyBuf = [None] * 256  # was UCHAR[ 256 ]  # The keyboard's key buffer
g_szOldKeyBuf = [None] * 256  # was UCHAR[ 256 ]  # The keyboard's key buffer
g_szPKeyBuf = [None] * 256  # was UCHAR[ 256 ]  # The keyboard's key buffer
g_dims: "DIMOUSESTATE" = None  # The mouse's state structure

#//////////////////////////////////////////////////////////////////////////////
#
# Classes
#
#//////////////////////////////////////////////////////////////////////////////
def __init__(self):
    m_pDI = None
    m_pDIDK = None

def __del__(self):
    pass

def Init(self, hMainFrmWnd) -> None:
    CurWindowHandle = hMainFrmWnd
    Create()

def Free(self) -> None:
    Destroy()

def Create(self) -> "bool":
    hr: "HRESULT" = None

    if FAILED(hr = DirectInput8Create(GetModuleHandle(None), DIRECTINPUT_VERSION, IID_IDirectInput8, (VOID**)&m_pDI, None)):
        .MessageBox(CurWindowHandle, "CDI::Create, DirectInput8Create", "Failed", MB_OK)
        return False

    # Create a keyboard device
    if FAILED(m_pDI.CreateDevice(GUID_SysKeyboard, m_pDIDK, None)):
        Destroy()
        .MessageBox(CurWindowHandle, "CDI::Create, CreateDevice", "Failed", MB_OK)
        return False
    if FAILED(m_pDIDK.SetDataFormat(c_dfDIKeyboard)):
        Destroy()
        .MessageBox(CurWindowHandle, "CDI::Create, SetDataFormat", "Failed", MB_OK)
        return False
    if FAILED(m_pDIDK.SetCooperativeLevel(CurWindowHandle, DISCL_FOREGROUND | DISCL_NONEXCLUSIVE)):
        Destroy()
        .MessageBox(CurWindowHandle, "Could not set keyboard's cooperation level", "Error", MB_OK)
        return False
    m_pDIDK.Acquire()

    return True

def Destroy(self) -> None:
    # First, since we create the keyboard last, we need to 'destroy' it first.
    if m_pDIDK:
        # Unacquire the keyboard
        m_pDIDK.Unacquire()
        m_pDIDK.Release()
        m_pDIDK = None

    # Now the main DirectInput object
    if m_pDI:
        m_pDI.Release()
        m_pDI = None

def InvalidateDeviceObjects(self) -> None:
    Destroy()

def RestoreDeviceObjects(self) -> None:
    Create()

def Update(self) -> None:
    hr: "HRESULT" = None

    # Update keyboard
    if FAILED(hr = m_pDIDK.GetDeviceState(len(UCHAR[256]), (LPVOID)&g_szKeyBuf)):
        if hr == DIERR_INPUTLOST or hr == DIERR_OTHERAPPHASPRIO or hr == DIERR_NOTACQUIRED:
            m_pDIDK.Acquire()
            ZeroMemory(g_szKeyBuf, 256)

    # It's pretty weird. g_szKeyBuf is damned by GetDeviceState() for the first try so this flag is temporary.
    bFirstRun = True
    if bFirstRun:
        ZeroMemory(g_szKeyBuf, 256)
        ZeroMemory(g_szOldKeyBuf, 256)
        ZeroMemory(g_szPKeyBuf, 256)
        bFirstRun = False

    for i in range(0, 256):
        # if pressed now, but not pressed previously;
        if (g_szKeyBuf[i] & 0x80) and not (g_szOldKeyBuf[i] & 0x80):
            g_szPKeyBuf[i] = True
        else:
            g_szPKeyBuf[i] = False

    memcpy(g_szOldKeyBuf, g_szKeyBuf, 256)
