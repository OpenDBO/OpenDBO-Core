# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/PageMob.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool/PageMob.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from PagePc import *  # noqa: F403 (it is fine)

#
# \ingroup ModelTool
# \brief MOB 관련 Edit Left Tree View (CPagePC에서 상속받아서 만들어진다)
# \date 2006-04-28
# \author agebreak
class CPageMob(CPagePC):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Dialog Data
    class AnonymousEnum7557(IntEnum):
        IDD = IDD_PAGEMOB

    def OnInitDialog(self) -> "BOOL": ...

    # public:  (we are all consenting adults here)
    def OnDestroy(self) -> "afx_msg void": ...
    def OnSetActive(self) -> "BOOL": ...
