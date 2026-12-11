# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_guimanager.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_guimanager.cpp` (299 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_guimanager import *  # noqa: F403 (it is fine)
from gui_guimanager_generic import *  # noqa: F403 (it is fine)
from gui_inputbox_generic import *  # noqa: F403 (it is fine)

#///////////////////////////////////////////////////////////////////////////
# GUIManager Construction:

START_GUI

def __init__(self, rect):
    super().__init__()  # was a C++ initializer list: CComponent(rect,NULL,NULL)
    m_pImpl = NTL_NEW CGUIManager_Generic(self)

def __del__(self):
    NTL_DELETE( m_pImpl )

#///////////////////////////////////////////////////////////////////////////
# GUIManager Attributes:

def GetCapturedMouse(self, arg1) -> "CComponent":
    return m_pImpl.GetCapturedMouse()

def GetFocus(self, arg1) -> "CComponent":
    return m_pImpl.GetFocus()


def GetMouseOver(self, arg1) -> "CComponent":
    return m_pImpl.GetMouseOver()

#///////////////////////////////////////////////////////////////////////////
#

def SigCaptureKeyDown(self, arg1) -> "CSignal_v3<CComponent*, CInputDevice *, const CKey &>":
    return m_pImpl.m_SigCaptureKeyDown

def SigCaptureKeyUp(self, arg1) -> "CSignal_v3<CComponent*, CInputDevice *, const CKey &>":
    return m_pImpl.m_SigCaptureKeyUp

def SigCaptureMouseMove(self, arg1) -> "CSignal_v3<int,int,int>":
    return m_pImpl.m_SigCaptureMouseMove

def SigCaptureMouseUp(self, arg1) -> "CSignal_v1<const CKey &>":
    return m_pImpl.m_SigCaptureMouseUp

def SigCaptureMouseDown(self, arg1) -> "CSignal_v1<const CKey&>":
    return m_pImpl.m_SigCaptureMouseDown

def SigCaptureEndMouseDown(self, arg1) -> "CSignal_v1<const CKey&>":
    return m_pImpl.m_SigCaptureEndMouseDown

def SigCaptureWheelMove(self, arg1) -> "CSignal_v3<int,short,CPos&>":
    return m_pImpl.m_SigCaptureWheelMove

#///////////////////////////////////////////////////////////////////////////
# GUIManager Operations:


def AddPopup(self, pComponent) -> "VOID":
    m_pImpl.AddPopup(pComponent)

def RemovePopup(self, pComponent) -> "VOID":
    m_pImpl.RemovePopup(pComponent)

def SetFocus(self, pComponent) -> "VOID":
    m_pImpl.SetFocus(pComponent)

def Run(self, arg1) -> "VOID":
    m_pImpl.Run()

def Show(self, arg1) -> "VOID":
    m_pImpl.Show()

def Quit(self, arg1) -> "VOID":
    m_pImpl.Quit()

def EnableInput(self, key) -> "VOID":
    m_pImpl.EnableInput(key)

def DisableInput(self, key) -> "VOID":
    m_pImpl.DisableInput(key)

def GuiCaptureMouse(self, pComponent) -> "VOID":
    m_pImpl.GuiCaptureMouse(pComponent)

def GuiReleaseMouse(self, arg1) -> "VOID":
    m_pImpl.GuiReleaseMouse()

def Input(self, arg1) -> "VOID":
    it: "list.iterator" = None
    for it in range(m_stlInput.begin(), m_stlInput.end()):
        InputProcess((*it).hWnd,(*it).uMsg,(*it).wParam,(*it).lParam)

    m_stlInput.clear()

def Win32EventProc(self, hWnd, uMsg, wParam, lParam) -> "LRESULT":
    #	InputPush(hWnd,uMsg,wParam,lParam);

    if not m_pImpl.IsEnableInput():
        return 0

    if CInputBox_Generic.OnStaticMsgProc(hWnd,uMsg,wParam,lParam):
        return 1

    hResult = m_pImpl.OnWindowProc(hWnd,uMsg,wParam,lParam)

    InputProcess(hWnd,uMsg,wParam,lParam)

    return hResult

def InputPush(self, hWnd, uMsg, wParam, lParam) -> "VOID":
    match uMsg:
        case WM_MOUSEMOVE:
            case WM_LBUTTONDOWN: case WM_RBUTTONDOWN:
                pass  # TODO(snake): port the rest of this
        case WM_LBUTTONDBLCLK:
            case WM_RBUTTONDBLCLK: case WM_LBUTTONUP:
                pass  # TODO(snake): port the rest of this
        case WM_RBUTTONUP:
            case WM_KEYDOWN:
                pass  # TODO(snake): port the rest of this
        m_stlInput.push_back(WIN32EVENT(hWnd,uMsg,wParam,lParam))
        break
        case WM_KEYUP:
            if wParam == 229:
                break
            m_stlInput.push_back(WIN32EVENT(hWnd,uMsg,wParam,lParam))
        break

def InputProcess(self, hWnd, uMsg, wParam, lParam) -> "bool":
    match uMsg:
        case WM_MOUSEMOVE:
            nX = LOWORD(lParam)
            nY = HIWORD(lParam)
            m_pImpl.OnMouseMove(wParam,nX,nY)
        return True
        case WM_MOUSEWHEEL:
            point: "POINT" = None
            point.x = GET_X_LPARAM( lParam )
            point.y = GET_Y_LPARAM( lParam )

            .ScreenToClient( hWnd, point )

            m_pImpl.OnMouseWheel( LOWORD(wParam), HIWORD(wParam), point.x, point.y )
        break
        case WM_LBUTTONDOWN:
            nX = LOWORD(lParam)
            nY = HIWORD(lParam)
            InputDevice: "CInputDevice" = None
            InputDevice.m_Type = CInputDevice.TYPE_MOUSE
            CKey key(UD_LEFT_BUTTON,CKey.PRESSED, wParam,nX, nY)
            m_pImpl.OnMouseDown(key,nX,nY)
        return True
        case WM_RBUTTONDOWN:
            nX = LOWORD(lParam)
            nY = HIWORD(lParam)
            InputDevice: "CInputDevice" = None
            InputDevice.m_Type = CInputDevice.TYPE_MOUSE
            CKey key(UD_RIGHT_BUTTON,CKey.PRESSED, wParam,nX, nY)
            m_pImpl.OnMouseDown(key,nX,nY)
        return True
        case WM_LBUTTONDBLCLK:
            nX = LOWORD(lParam)
            nY = HIWORD(lParam)
            InputDevice: "CInputDevice" = None
            InputDevice.m_Type = CInputDevice.TYPE_MOUSE
            CKey key(UD_LEFT_BUTTON,CKey.DBLPRESSED, wParam,nX, nY)
            m_pImpl.OnMouseDown(key,nX,nY)
        return True
        case WM_RBUTTONDBLCLK:
            nX = LOWORD(lParam)
            nY = HIWORD(lParam)
            InputDevice: "CInputDevice" = None
            InputDevice.m_Type = CInputDevice.TYPE_MOUSE
            CKey key(UD_RIGHT_BUTTON,CKey.DBLPRESSED, wParam, nX, nY)
            m_pImpl.OnMouseDown(key,nX,nY)
        return True
        case WM_LBUTTONUP:
            nX = LOWORD(lParam)
            nY = HIWORD(lParam)
            InputDevice: "CInputDevice" = None
            InputDevice.m_Type = CInputDevice.TYPE_MOUSE
            CKey key(UD_LEFT_BUTTON,CKey.RELEASE, wParam, nX, nY)
            m_pImpl.OnMouseUp(key,nX,nY)
        return True
        case WM_RBUTTONUP:
            nX = LOWORD(lParam)
            nY = HIWORD(lParam)
            InputDevice: "CInputDevice" = None
            InputDevice.m_Type = CInputDevice.TYPE_MOUSE
            CKey key(UD_RIGHT_BUTTON,CKey.RELEASE, wParam, nX, nY)
            m_pImpl.OnMouseUp(key,nX,nY)
        return True
        case WM_KEYDOWN:
            CKey key(lParam,CKey.PRESSED,wParam,0,0)
            InputDevice: "CInputDevice" = None
            InputDevice.m_Type = CInputDevice.TYPE_KEYBOARD
            m_pImpl.OnKeyPress(InputDevice,key)
        return True
        case WM_KEYUP:
            #			if( wParam == 229)
            #				break;

            CKey key(lParam,CKey.RELEASE,wParam,0,0)
            InputDevice: "CInputDevice" = None
            InputDevice.m_Type = CInputDevice.TYPE_KEYBOARD
            m_pImpl.OnKeyRelease(InputDevice,key)
        return True
        case WM_CHAR:
            CKey key(0,CKey.PRESSED,wParam,0,0)
            InputDevice: "CInputDevice" = None
            InputDevice.m_Type = CInputDevice.TYPE_KEYBOARD
            m_pImpl.OnCharPress(InputDevice,key)
        return True

    return False


#///////////////////////////////////////////////////////////////////////////
# GUIManager Operations:


END_GUI
