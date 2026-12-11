# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/src/ctrl/SplashScreenFx.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/src/ctrl/SplashScreenFx.cpp` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from splashscreenfx import *  # noqa: F403 (it is fine)
from ......resource import *  # noqa: F403 (it is fine)

def IMPLEMENT_DYNAMIC(arg0, arg1):
    def __init__(self):
        pass  # TODO(snake): port the rest of this

def __del__(self):
    del m_pSkinProgress


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():


        def WaitUntilUserConfirm(self) -> None:
            message: "MSG" = None
            while 1:
                if .PeekMessage(message, None, 0, 0, PM_REMOVE):
                    .TranslateMessage(message)
                    .DispatchMessage(message)
                    if message.message == WM_LBUTTONDOWN:
                        break
                    if message.message == WM_KEYDOWN:
                        break

def CreateProgressBar(self, rcProgress, sizeProgress, dwStyle) -> None:
    m_ctrlProgress.DestroyWindow()
    m_ctrlProgress.Create( /*WS_VISIBLE |*/ WS_CHILD | dwStyle, rcProgress, self, 1)

    pProgress = None
    pBitmap = None

    pProgress = m_ctrlProgress

    pBitmap = CBitmap()
    pBitmap.LoadBitmap(IDB_BMP_PHOTON)

    m_pSkinProgress = CSkinProgress (pProgress, sizeProgress.cy, pBitmap)

    del pBitmap

def ProgressStep(self) -> None:
    m_pSkinProgress.StepIt()
