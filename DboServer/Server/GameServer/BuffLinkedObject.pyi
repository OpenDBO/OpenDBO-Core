# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BuffLinkedObject.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BuffLinkedObject.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __DBOG_BUFFLINKEDOBJECT_H__  (preprocessor? i barely know her)
__DBOG_BUFFLINKEDOBJECT_H__ = True


CBuff = object  # forward declaration (python: "what is a forward declaration")
from NtlLinkList import *  # noqa: F403 (it is fine)


class CBuffLinkedObject(CNtlLinkObject):

    # public:  (we are all consenting adults here)

    def __init__(self, pBuff): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    def Destroy(self) -> None: ...

    def GetBuffRef(self) -> "CBuff": ...

    def SetBuffRemoved(self) -> None:
        m_bIsBuffRemoved = True

    def IsBuffRemoved(self) -> "bool":
        return m_bIsBuffRemoved

    # private:  (we are all consenting adults here)

    self.m_pBuffRef: "CBuff" = None

    self.m_bIsBuffRemoved: "bool" = None



# #endif
