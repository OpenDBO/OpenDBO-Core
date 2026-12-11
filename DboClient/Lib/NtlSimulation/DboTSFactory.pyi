# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/DboTSFactory.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/DboTSFactory.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSFACTORY_H_  (preprocessor? i barely know her)
_DBO_TSFACTORY_H_ = True


from DboTSCore import *  # noqa: F403 (it is fine)


#
# Control Factory


class CDboTSCCtrlFactory(CDboTSCtrlFactory):
    # Methods
    # public:  (we are all consenting adults here)
    def RegisterCtrlType(self) -> None: ...


#
# UI Factory


class CDboTSCUIFactory(CDboTSUIFactory):
    # Methods
    # public:  (we are all consenting adults here)
    def RegisterUIType(self) -> None: ...


# #endif
