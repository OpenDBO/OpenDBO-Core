# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/TestBed_Interface/interface/ProgressBar.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/TestBed_Interface/interface/ProgressBar.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef PROGRESS_BAR_INCLUDED  (preprocessor? i barely know her)
PROGRESS_BAR_INCLUDED = True

from platform_common.Timer import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)

iGraphicsInterface = object  # forward declaration (python: "what is a forward declaration")
def DrawProgressBar(gip, description, percent, baseheight=10) -> None: ...

class cGIPProgressCallBack(iProgressCallBack):
    self._lastUpdate: "cTimerValue" = None
    self._lastDescription: "char" = None

    def enoughTimePassed(self) -> "bool":
        expired: "cTimerValue" = None
        expired.read()
        expired -= _lastUpdate
        return expired.asSeconds() > 0.2

    # public:  (we are all consenting adults here)

    def __init__(self):
        _lastUpdate.read()
        _lastDescription = 0
    def updateProgress(self, description, percent) -> None: ...

# #endif
