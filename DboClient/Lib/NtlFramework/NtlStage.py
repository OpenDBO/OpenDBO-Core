# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlFramework/NtlStage.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlFramework/NtlStage.cpp` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlframework import *  # noqa: F403 (it is fine)
from NtlStage import *  # noqa: F403 (it is fine)

#
#
# constructor for CNtlStage
# \param pStageName는 stage name이다.
#
def __init__(self, pStageName):
    super().__init__()  # was a C++ initializer list: m_strName(pStageName)


#
#
# virtual Destructor for CNtlStage
#

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "bool":
    return True

def Destroy(self) -> None:
    pass  # TODO(snake): port the rest of this

def PostRender(self) -> None:
    pass  # TODO(snake): port the rest of this
