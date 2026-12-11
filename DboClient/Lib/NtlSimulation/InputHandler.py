# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/InputHandler.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/InputHandler.cpp` (443 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from InputHandler import *  # noqa: F403 (it is fine)

SKeyData CInputHandler.g_LastKeyData
SMouseData CInputHandler.g_LastMouseData

MOUSE_CAPTURE_MAX_DELTA = 50 // tw clamps every mouse move to self many pixels

def __init__(self):
    m_bActive = True

    m_bMouseCaptureEnable = False
    m_hMouseCaptureWnd = None
    memset(m_sMouseCapture, 0, len(m_sMouseCapture))

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetInstance(self) -> "CInputHandler":
    Instance: "CInputHandler" = None
    return &Instance


def UnLinkKeyDown(self, handle) -> None:
    NTL_FUNCTION("CInputHandler::UnLinkKeyDown")

    pWidget = CNtlCallbackParam1(handle)

    list.iterator it
    for it in range(m_listKeyDown.begin(), m_listKeyDown.end()):
        pCurrWidget = *it

        if pCurrWidget == pWidget:
            NTL_DELETE(pCurrWidget)
            m_listKeyDown.erase(it)
            break

    NTL_RETURNVOID()

def UnLinkKeyUp(self, handle) -> None:
    NTL_FUNCTION("CInputHandler::UnLinkKeyUp")

    pWidget = CNtlCallbackParam1(handle)

    list.iterator it
    for it in range(m_listKeyUp.begin(), m_listKeyUp.end()):
        pCurrWidget = *it

        if pCurrWidget == pWidget:
            NTL_DELETE(pCurrWidget)
            m_listKeyUp.erase(it)
            break

    NTL_RETURNVOID()

def UnLinkMouseDown(self, handle) -> None:
    NTL_FUNCTION("CInputHandler::UnLinkMouseDown")

    pWidget = CNtlCallbackParam1(handle)

    list.iterator it
    for it in range(m_listMouseDown.begin(), m_listMouseDown.end()):
        pCurrWidget = *it

        if pCurrWidget == pWidget:
            NTL_DELETE(pCurrWidget)
            m_listMouseDown.erase(it)
            break

    NTL_RETURNVOID()

def UnLinkMouseUp(self, handle) -> None:
    NTL_FUNCTION("CInputHandler::UnLinkMouseUp")

    pWidget = CNtlCallbackParam1(handle)

    list.iterator it
    for it in range(m_listMouseUp.begin(), m_listMouseUp.end()):
        pCurrWidget = *it

        if pCurrWidget == pWidget:
            NTL_DELETE(pCurrWidget)
            m_listMouseUp.erase(it)
            break

    NTL_RETURNVOID()

def UnLinkMouseMove(self, handle) -> None:
    NTL_FUNCTION("CInputHandler::UnLinkMouseMove")

    pWidget = CNtlCallbackParam1(handle)

    list.iterator it
    for it in range(m_listMouseMove.begin(), m_listMouseMove.end()):
        pCurrWidget = *it

        if pCurrWidget == pWidget:
            NTL_DELETE(pCurrWidget)
            m_listMouseMove.erase(it)
            break

    NTL_RETURNVOID()

def UnLinkMouseWheel(self, handle) -> None:
    NTL_FUNCTION("CInputHandler::UnLinkMouseWheel")

    pWidget = CNtlCallbackParam1(handle)

    list.iterator it
    for it in range(m_listMouseWheel.begin(), m_listMouseWheel.end()):
        pCurrWidget = *it

        if pCurrWidget == pWidget:
            NTL_DELETE(pCurrWidget)
            m_listMouseWheel.erase(it)
            break

    NTL_RETURNVOID()



def KeyDownHandler(self, uiChar, uiRepCount) -> None:
    NTL_FUNCTION("CInputHandler::KeyDownHandler")

    if not m_bActive:
        return

    Key = [ uiChar, uiRepCount]
    g_LastKeyData = Key

    list.iterator it
    for it in range(m_listKeyDown.begin(), m_listKeyDown.end()):
        (*it).Call( uintptr_t(Key) )

    NTL_RETURNVOID()

def KeyUpHandler(self, uiChar, uiRepCount) -> None:
    NTL_FUNCTION("CInputHandler::KeyUpHandler")

    if not m_bActive:
        return

    Key = [ uiChar, uiRepCount]
    g_LastKeyData = Key

    list.iterator it
    for it in range(m_listKeyUp.begin(), m_listKeyUp.end()):
        (*it).Call( uintptr_t(Key) )

    NTL_RETURNVOID()

def MouseDownHandler(self, uiFlags, nPosX, nPosY, chBtnType, bDblClick) -> None:
    NTL_FUNCTION("CInputHandler::MouseDownHandler")

    if not m_bActive:
        return

    if m_bMouseCaptureEnable:
        BeginMouseCapture(chBtnType, nPosX, nPosY, bDblClick)

    Mouse = [ uiFlags, nPosX, nPosY, 0, chBtnType, bDblClick ]

    list.iterator it
    for it in range(m_listMouseDown.begin(), m_listMouseDown.end()):
        (*it).Call( uintptr_t(Mouse) )

    NTL_RETURNVOID()

def MouseUpHandler(self, uiFlags, nPosX, nPosY, chBtnType, uiDeltaTime) -> None:
    NTL_FUNCTION("CInputHandler::MouseUpHandler")

    # the capture ends even when the input went inactive while the button was held (loading, movie),
    # otherwise the cursor stays hidden and pinned to the middle of the window
    if m_bMouseCaptureEnable:
        EndMouseCapture(chBtnType, nPosX, nPosY)

    if not m_bActive:
        return

    Mouse = [ uiFlags, nPosX, nPosY, 0, chBtnType, 0, uiDeltaTime ]

    list.iterator it
    for it in range(m_listMouseUp.begin(), m_listMouseUp.end()):
        (*it).Call( uintptr_t(Mouse) )

    NTL_RETURNVOID()

def MouseMoveHandler(self, uiFlags, nPosX, nPosY) -> None:
    NTL_FUNCTION("CInputHandler::MouseMoveHandler")

    if not m_bActive:
        return

    # while captured the cursor stays in the middle of the window, the listeners get the virtual position
    if m_bMouseCaptureEnable and IsMouseCaptured():
        ptCur: "POINT" = None
        if GetCursorPos(ptCur):
            iDeltaX = max(-MOUSE_CAPTURE_MAX_DELTA, min(MOUSE_CAPTURE_MAX_DELTA, (ptCur.x - m_sMouseCapture.ptLast.x)))
            iDeltaY = max(-MOUSE_CAPTURE_MAX_DELTA, min(MOUSE_CAPTURE_MAX_DELTA, (ptCur.y - m_sMouseCapture.ptLast.y)))

            m_sMouseCapture.ptVirtual.x += iDeltaX
            m_sMouseCapture.ptVirtual.y += iDeltaY
            m_sMouseCapture.ptLast = ptCur

        nPosX = m_sMouseCapture.ptVirtual.x
        nPosY = m_sMouseCapture.ptVirtual.y

    Mouse = [ uiFlags, nPosX, nPosY, 0, 0 ]

    list.iterator it
    for it in range(m_listMouseMove.begin(), m_listMouseMove.end()):
        (*it).Call( uintptr_t(Mouse) )

    NTL_RETURNVOID()

def MouseWheelHandler(self, uiFlags, shDelta, nPosX, nPosY) -> None:
    NTL_FUNCTION("CInputHandler::MouseWheelHandler")

    if not m_bActive:
        return

    if m_bMouseCaptureEnable and IsMouseCaptured():
        nPosX = m_sMouseCapture.ptVirtual.x
        nPosY = m_sMouseCapture.ptVirtual.y

    Mouse = [ uiFlags, nPosX, nPosY, shDelta, MOUSE_LBTN, 0 ]

    list.iterator it
    for it in range(m_listMouseWheel.begin(), m_listMouseWheel.end()):
        (*it).Call( uintptr_t(Mouse) )

    NTL_RETURNVOID()

def EnableMouseCapture(self, hWnd, bEnable) -> None:
    if not bEnable:
        ReleaseMouseCapture()

    m_hMouseCaptureWnd = hWnd
    m_bMouseCaptureEnable = bEnable

def GetMouseCaptureCenter(self, ptCenter) -> "bool":
    if m_hMouseCaptureWnd == None or .IsIconic(m_hMouseCaptureWnd):
        return False

    rtClient: "RECT" = None
    if not .GetClientRect(m_hMouseCaptureWnd, rtClient):
        return False

    ptCenter.x = rtClient.left + (rtClient.right - rtClient.left) / 2
    ptCenter.y = rtClient.top + (rtClient.bottom - rtClient.top) / 2

    return .ClientToScreen(m_hMouseCaptureWnd, ptCenter) != False

def BeginMouseCapture(self, chBtnType, nPosX, nPosY, bDblClick) -> None:
    uiButtonBit = 1 << chBtnType

    # tw: a double click ends the capture of that button
    if bDblClick:
        if m_sMouseCapture.uiButtonMask & uiButtonBit:
            m_sMouseCapture.uiButtonMask &= ~uiButtonBit

            nPosX = m_sMouseCapture.ptVirtual.x
            nPosY = m_sMouseCapture.ptVirtual.y

            if m_sMouseCapture.uiButtonMask == 0:
                RestoreMouseCursor()

        return

    # another button already holds the capture, keep its restore point and virtual position
    if m_sMouseCapture.uiButtonMask != 0:
        m_sMouseCapture.uiButtonMask |= uiButtonBit

        nPosX = m_sMouseCapture.ptVirtual.x
        nPosY = m_sMouseCapture.ptVirtual.y
        return

    if not IsMouseCaptureWndForeground():
        return

    ptCenter: "POINT" = None
    if not GetMouseCaptureCenter(ptCenter):
        return

    if not .GetCursorPos(m_sMouseCapture.ptRestore):
        return

    m_sMouseCapture.uiButtonMask = uiButtonBit
    m_sMouseCapture.ptPress.x = m_sMouseCapture.ptVirtual.x = nPosX
    m_sMouseCapture.ptPress.y = m_sMouseCapture.ptVirtual.y = nPosY

    .SetCursorPos(ptCenter.x, ptCenter.y)
    m_sMouseCapture.ptLast = ptCenter

    if not m_sMouseCapture.bCursorHidden:
        .ShowCursor(False)
        m_sMouseCapture.bCursorHidden = True

def EndMouseCapture(self, chBtnType, nPosX, nPosY) -> None:
    uiButtonBit = 1 << chBtnType

    if (m_sMouseCapture.uiButtonMask & uiButtonBit) == 0:
        return

    m_sMouseCapture.uiButtonMask &= ~uiButtonBit

    # tw reports the position where the button was pressed (the cursor itself is in the middle of the window)
    nPosX = m_sMouseCapture.ptPress.x
    nPosY = m_sMouseCapture.ptPress.y

    if m_sMouseCapture.uiButtonMask == 0:
        RestoreMouseCursor()

def RestoreMouseCursor(self) -> None:
    .SetCursorPos(m_sMouseCapture.ptRestore.x, m_sMouseCapture.ptRestore.y)

    if m_sMouseCapture.bCursorHidden:
        .ShowCursor(True)
        m_sMouseCapture.bCursorHidden = False

def UpdateMouseCapture(self) -> None:
    if not m_bMouseCaptureEnable or not IsMouseCaptured():
        return

    # the capture only lives while the game window is in front: a focus loss the WM_ACTIVATE handling missed
    # (alt+tab, minimize) would keep pulling the cursor of the other application into the game window
    if not IsMouseCaptureWndForeground():
        ReleaseMouseCapture()
        return

    ptCenter: "POINT" = None
    if not GetMouseCaptureCenter(ptCenter):
        return

    .SetCursorPos(ptCenter.x, ptCenter.y)
    m_sMouseCapture.ptLast = ptCenter

def IsMouseCaptureWndForeground(self) -> "bool":
    if m_hMouseCaptureWnd == None or .IsIconic(m_hMouseCaptureWnd):
        return False

    return .GetForegroundWindow() == .GetAncestor(m_hMouseCaptureWnd, GA_ROOT)

def ReleaseMouseCapture(self) -> None:
    if not IsMouseCaptured():
        return

    m_sMouseCapture.uiButtonMask = 0
    RestoreMouseCursor()
