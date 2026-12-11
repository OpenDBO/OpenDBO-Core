# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ControlAction.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ControlAction.h` (22 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_CONTROL_ACTION__  (preprocessor? i barely know her)
__SERVER_CONTROL_ACTION__ = True


from ControlStateComposite import *  # noqa: F403 (it is fine)


class CControlAction(CControlStateComposite):

    # public:  (we are all consenting adults here)

    def __init__(self, controlStateID, lpszControlStateName): ...
    def __del__(self): ...






# #endif
