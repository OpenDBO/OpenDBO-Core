# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/src/ctrl/SplashScreenFx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/src/ctrl/SplashScreenFx.h` (23 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from splashscreenex import *  # noqa: F403 (it is fine)
##include "afxcmn.h"
from skinprogress import *  # noqa: F403 (it is fine)

class CSplashScreenFx(CSplashScreenEx):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def WaitUntilUserConfirm(self) -> None: ...
    self.m_ctrlProgress: "CProgressCtrl" = None
    self.m_pSkinProgress: "CSkinProgress" = None
    def CreateProgressBar(self, rcProgress, sizeProgress, dwStyle) -> None: ...
    def ProgressStep(self) -> None: ...
