# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Application/MouseDX8.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Application/MouseDX8.cpp` (88 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from MouseDX8 import *  # noqa: F403 (it is fine)
DIRECTINPUT_VERSION = 0x0800
import dinput  # surely this is on PyPI

g_pDI = 0
g_pMouse = 0

HRESULT
def InitMouseDX8(hDlg):
    hr: "HRESULT" = None
    if FAILED(hr = DirectInput8Create(GetModuleHandle(None), DIRECTINPUT_VERSION, IID_IDirectInput8, (VOID**)&g_pDI, None)):
        return hr
    if FAILED(hr = g_pDI.CreateDevice( GUID_SysMouse, g_pMouse, None)):
        return hr
    if FAILED(hr = g_pMouse.SetDataFormat(c_dfDIMouse2)):
        return hr

    dwCoopFlags: "DWORD" = None
    dwCoopFlags = DISCL_NONEXCLUSIVE
    dwCoopFlags |= DISCL_BACKGROUND

    hr = g_pMouse.SetCooperativeLevel(hDlg, dwCoopFlags)
    if FAILED(hr):
        return hr

    # Acquire the newly created device
    hr = g_pMouse.Acquire()
    if FAILED(hr):
        return hr
    return S_OK

def GetMouseDeltaXY_DX8(x, y) -> None:
    hr: "HRESULT" = None
    dims2: "DIMOUSESTATE2" = None

    if None == g_pMouse:
        return

    ZeroMemory(dims2, len(dims2))
    hr = g_pMouse.GetDeviceState(len(DIMOUSESTATE2), dims2)
    if FAILED(hr):
        # DirectInput may be telling us that the input stream has been
        # interrupted.  We aren't tracking any state between polls, so
        # we don't have any special reset that needs to be done.
        # We just re-acquire and try again.

        # If input is lost then acquire and keep trying
        hr = g_pMouse.Acquire()
        while hr == DIERR_INPUTLOST:
            hr = g_pMouse.Acquire()
        return

    x = dims2.lX
    y = dims2.lY
    return
