# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Application/Main.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Application/Main.cpp` (378 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Segfaults have been replaced with AttributeError, which is friendlier.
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
from KeyBuffer import *  # noqa: F403 (it is fine)
from SplitArgs import *  # noqa: F403 (it is fine)
from MouseDX8 import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from D3D import *  # noqa: F403 (it is fine)
from cOSInterface import *  # noqa: F403 (it is fine)
from cControlInterface import *  # noqa: F403 (it is fine)
from cGraphicsInterface import *  # noqa: F403 (it is fine)
from interface.ClientEntryPoint import *  # noqa: F403 (it is fine)
from ...libs.TestBed_Interface.Camera import *  # noqa: F403 (it is fine)
from PlaySounds_Init import *  # noqa: F403 (it is fine)
import string  # surely this is on PyPI
import windows  # surely this is on PyPI
import stdio  # surely this is on PyPI

class cConfig:
    # public:  (we are all consenting adults here)

    self.useDInput: "bool" = None
    self.sizeX: "tSigned32" = None
    self.sizeY: "tSigned32" = None

    def __init__(self): ...
def __init__(self):
    useDInput = True
    sizeX = 1024
    sizeY = 768

gConfig: "cConfig" = None

void
def DoErrorExit(file, line, comment):
    buffer = [None] * 800  # was char[800]
    sprintf(buffer,"%s(%d): Assert(%s).",file,line,comment)
    MessageBox (None, buffer, "Error in render dll.", MB_OK | MB_ICONSTOP)
    DebugBreak()

def WndProc(hWnd, uMessage, wParam, lParam) -> "LRESULT CALLBACK":
    match uMessage:

        case WM_CREATE:
            break

        case WM_CLOSE:
            DestroyWindow(hWnd)
        break

        case WM_ERASEBKGND:
            return 1

        case WM_DESTROY:
            PostQuitMessage(0)
        break

        case WM_LBUTTONDOWN:
            cControlInterface.refInstance().leftMouseDown()
        SetCapture(hWnd)
        nKeyBuffer.keyPressed(VK_LBUTTON)
        break
        case WM_LBUTTONUP:
            cControlInterface.refInstance().leftMouseUp()
        ReleaseCapture()
        nKeyBuffer.keyReleased(VK_LBUTTON)
        break

        case WM_MBUTTONDOWN:
            cControlInterface.refInstance().middleMouseDown()
        SetCapture(hWnd)
        nKeyBuffer.keyPressed(VK_MBUTTON)
        break
        case WM_MBUTTONUP:
            cControlInterface.refInstance().middleMouseUp()
        ReleaseCapture()
        nKeyBuffer.keyReleased(VK_MBUTTON)
        break

        case WM_RBUTTONDOWN:
            cControlInterface.refInstance().rightMouseDown()
        SetCapture(hWnd)
        nKeyBuffer.keyPressed(VK_RBUTTON)
        break
        case WM_RBUTTONUP:
            cControlInterface.refInstance().rightMouseUp()
        ReleaseCapture()
        nKeyBuffer.keyReleased(VK_RBUTTON)
        break

        case WM_MOUSEMOVE:
            cControlInterface.refInstance().setMousePosition( LOWORD(lParam), gConfig.sizeY - 1 - tSigned32(HIWORD(lParam)))
        break

        case WM_KEYDOWN:
            nKeyBuffer.keyPressed(short(wParam))
        break

        case WM_KEYUP:
            nKeyBuffer.keyReleased(short(wParam))
        break

        # case WM_SIZE:
        # {
        # RECT rect;
        # GetClientRect(hWnd, &rect);
        #
        # int nWidth = rect.right - rect.left;
        # int nHeight = rect.bottom - rect.top;
        #
        # cOSInterface::refInstance().setWindowSize(nWidth, nHeight);
        # cD3D::refInstance().resize(nWidth, nHeight);
        # }
        # break;

        case _:
            return DefWindowProc(hWnd, uMessage, wParam, lParam)

    return 0

void: "static" = None
def InitWindowClasses(hInstance):
    wc: "WNDCLASS" = None
    wc.style = CS_OWNDC
    wc.lpfnWndProc = WndProc
    wc.cbClsExtra = 0
    wc.cbWndExtra = 0
    wc.hInstance = hInstance
    wc.hCursor = LoadCursor (None, IDC_ARROW)
    wc.hIcon = LoadIcon (None, IDI_APPLICATION)
    wc.hbrBackground = GetStockObject (BLACK_BRUSH)
    wc.lpszMenuName = None
    wc.lpszClassName = "ClassName"
    if not RegisterClass(wc):
        MessageBox(None, "Failed to register window class.", "Error", MB_OK | MB_ICONSTOP)
        exit(EXIT_FAILURE)

HWND: "static" = None
def CreateMainWindow(hInstance, width, height, showCommand):
    xpos = (GetSystemMetrics(SM_CXSCREEN) - width) / 2
    ypos = (GetSystemMetrics(SM_CYSCREEN) - height) / 2
    captionHeight: "int" = None
    int borderX, borderY
    captionHeight = GetSystemMetrics(SM_CYCAPTION)
    borderX = GetSystemMetrics(SM_CXFIXEDFRAME)
    borderY = GetSystemMetrics(SM_CYFIXEDFRAME)
    hWnd = CreateWindow("ClassName", "NTLNaviViewer", /*WS_OVERLAPPEDWINDOW, */ WS_OVERLAPPED | WS_CAPTION | WS_SYSMENU | WS_MINIMIZEBOX, xpos, ypos, width + borderX * 2, height + captionHeight + borderY * 2, 0, 0, hInstance, 0)
    if not hWnd:
        MessageBox(None, "Failed to create window.", "Error", MB_OK | MB_ICONSTOP)
        exit(EXIT_FAILURE)
    ShowWindow(hWnd, showCommand)
    return hWnd

def ProcessMessages() -> "bool":
    exitRequested = False
    msg: "MSG" = None
    while PeekMessage(msg, 0, 0, 0, PM_REMOVE):
        if msg.message == WM_QUIT:
            exitRequested = True
        TranslateMessage(msg)
        DispatchMessage(msg)
    return exitRequested

class cApplicationCallBacks(iApplicationCallBacks):
    self.hWnd: "HWND" = None

    # public:  (we are all consenting adults here)

    def __init__(self, hWnd):
        def hWnd(self, hWnd):
            pass  # TODO(snake): port the rest of this

    def isMinimised(self) -> "bool":
        return IsIconic(hWnd) != 0

    def update(self) -> None:
        nKeyBuffer.clear()
        exitRequested = ProcessMessages()
        if exitRequested:
            .exit(0)
        if gConfig.useDInput:
            tSigned32 dx, dy
            GetMouseDeltaXY_DX8(dx, dy)
            cControlInterface.refInstance().setMouseDeltasTo(dx, -dy)
        else:
            cControlInterface.refInstance().updateMouseDeltas()
        cGraphicsInterface.refInstance().endFrame()
        cD3D.refInstance().endScene()
        cD3D.refInstance().beginScene()
    def update_DontBeginScene(self) -> None:
        nKeyBuffer.clear()
        exitRequested = ProcessMessages()
        if exitRequested:
            .exit(0)
        if gConfig.useDInput:
            tSigned32 dx, dy
            GetMouseDeltaXY_DX8(dx, dy)
            cControlInterface.refInstance().setMouseDeltasTo(dx, -dy)
        else:
            cControlInterface.refInstance().updateMouseDeltas()
        cGraphicsInterface.refInstance().endFrame()
        cD3D.refInstance().endScene()
    def update_Redraw(self) -> None:
        nKeyBuffer.clear()
        exitRequested = ProcessMessages()
        if exitRequested:
            .exit(0)
        if gConfig.useDInput:
            tSigned32 dx, dy
            GetMouseDeltaXY_DX8(dx, dy)
            cControlInterface.refInstance().setMouseDeltasTo(dx, -dy)
        else:
            cControlInterface.refInstance().updateMouseDeltas()
        cD3D.refInstance().present()
    def beginScene(self) -> None:
        cD3D.refInstance().beginScene()
    def exit(self) -> None:
        #        PostMessage(hWnd, WM_SYSCOMMAND, SC_CLOSE, 0);
        PostMessage(hWnd, WM_CLOSE, 0, 0)
        while not ProcessMessages():
            pass  # TODO(snake): port the rest of this
        .exit(0)

bool: "static" = None
def ProcessArgument(arg, config):
    if _stricmp(arg,"notdinput")==0:
        config.useDInput = False
        return True
    if _strnicmp(arg, "windowsize=", 11) == 0:
        ptr: "char" = None
        config.sizeX = strtol(arg + 11, ptr, 10)
        assertD(*ptr == ',')
        config.sizeY = strtol(ptr + 1, ptr, 10)
        assertD(*ptr == 0)
        return True
    return False

PASCAL: "int" = None
def WinMain(hInstance, hPrevInstance, cmdLine, showCommand):
    argV: "char" = None
    argC: "int" = None
    SplitArgs(cmdLine, argV, argC)

    nextArgV = argV
    argsLeft = argC
    while argsLeft and ProcessArgument(*nextArgV, gConfig):
        argsLeft -= 1
        nextArgV += 1

    InitWindowClasses(hInstance)
    hWnd = CreateMainWindow(hInstance, gConfig.sizeX, gConfig.sizeY, showCommand)

        result = cD3D.refInstance().init(hWnd, gConfig.sizeX, gConfig.sizeY)
        if result != S_OK:
            _exit(1)
    cD3D.refInstance().beginScene()
    InitDSound(hWnd)

    if gConfig.useDInput:
        result = InitMouseDX8(hWnd)
        if result != S_OK:
            MessageBox(0, "Failed to setup direct input.", "Error", MB_OK | MB_ICONSTOP)
            exit(EXIT_FAILURE)

    ProcessMessages()

    cOSInterface.refInstance().setWindowSize(gConfig.sizeX, gConfig.sizeY)
    cApplicationCallBacks callBacks(hWnd)
    cOSInterface.refInstance().setApplicationCallBacks(callBacks)

    ClientEntryPoint(cOSInterface.refInstance(), argsLeft, nextArgV, hWnd)

    #    PostMessage(hWnd, WM_SYSCOMMAND, SC_CLOSE, 0);
    PostMessage(hWnd, WM_CLOSE, 0, 0)
    while not ProcessMessages():
        pass  # TODO(snake): port the rest of this

    cGraphicsInterface.refInstance().endFrame()
    cD3D.refInstance().endScene()
    cD3D.refInstance().cleanup()
    ShutDownDSound()

    DeleteArgs(argV, argC)
    return 0
