# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Application/cControlInterface.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Application/cControlInterface.cpp` (190 lines of C++)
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
# Copyright (c) 2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from cControlInterface import *  # noqa: F403 (it is fine)
from KeyBuffer import *  # noqa: F403 (it is fine)
from KeyCodes import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
import windows  # surely this is on PyPI

cControlInterface&
def refInstance(self):
    theInstance: "cControlInterface" = None
    return theInstance

void
def updateMouseDeltas(self):
    _mouseDeltaX = _mouseX - _previousMouseX
    _mouseDeltaY = _mouseY - _previousMouseY
    _previousMouseX = _mouseX
    _previousMouseY = _mouseY

void
def setMouseDeltasTo(self, dx, dy):
    _mouseDeltaX = dx
    _mouseDeltaY = dy

tSigned32
def getversion(self, min, max):
    assertD(min<=max)
    assertD(min)
    assertD(max)
    if min>2:
        return -1
    if max>=2:
        return 2
    return 1

def getmousex(self) -> "tSigned32":
    return _mouseX
def getmousey(self) -> "tSigned32":
    return _mouseY

def getMouseDX(self) -> "tSigned32":
    return _mouseDeltaX
def getMouseDY(self) -> "tSigned32":
    return _mouseDeltaY

def getlmbdown(self) -> "tSigned32":
    return _leftMouseDown
def getmmbdown(self) -> "tSigned32":
    return _middleMouseDown
def getrmbdown(self) -> "tSigned32":
    return _rightMouseDown
def getismousevalid(self) -> "tSigned32":
    return 1
def reserved_mouse0(self) -> None:
    invalid()
def reserved_mouse1(self) -> None:
    invalid()
def reserved_mouse2(self) -> None:
    invalid()
def reserved_mouse3(self) -> None:
    invalid()
def reserved_mouse4(self) -> None:
    invalid()
def reserved_mouse5(self) -> None:
    invalid()
def reserved_mouse6(self) -> None:
    invalid()
def reserved_mouse7(self) -> None:
    invalid()
def reserved_mouse8(self) -> None:
    invalid()
def reserved_mouse9(self) -> None:
    invalid()

tSigned32
def getkeystate(self, keyString):
    keyCode: "int" = None
    rc: "short" = None
    keyCode = CodeForKeyString(keyString)
    if keyCode == 0:
        return 0
    rc = GetAsyncKeyState(keyCode)
    return (rc & 0x8000) != 0

char*
def getkeymessage(self):
    return nKeyBuffer.getKeyMessage()

def reserved_kbd0(self) -> None:
    invalid()
def reserved_kbd1(self) -> None:
    invalid()
def reserved_kbd2(self) -> None:
    invalid()
def reserved_kbd3(self) -> None:
    invalid()
def reserved_kbd4(self) -> None:
    invalid()
def reserved_kbd5(self) -> None:
    invalid()
def reserved_kbd6(self) -> None:
    invalid()
def reserved_kbd7(self) -> None:
    invalid()
def reserved_kbd8(self) -> None:
    invalid()
def reserved_kbd9(self) -> None:
    invalid()
