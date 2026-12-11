# -*- coding: utf-8 -*-
"""
NtlLib/Server/servercommon/PacketEvent.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/servercommon/PacketEvent.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __INC_DBOG_PACKET_EVENT_H__  (preprocessor? i barely know her)
__INC_DBOG_PACKET_EVENT_H__ = True


from PacketEventObj import *  # noqa: F403 (it is fine)
from NtlMutex import *  # noqa: F403 (it is fine)


class CPacketEvent:

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def Destroy(self) -> None: ...

    def ProcessEventQueue(self) -> None: ...

    def PostEvent(self, pEvent) -> None: ...


    # protected:  (we are all consenting adults here)

    def ReleaseEvent(self) -> None: ...

    def ProcessEvent(self) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_eventQueueMutex: "CNtlMutex" = None

    self.m_eventQueue: "CNtlLinkList" = None

    self.m_processQueue: "CNtlLinkList" = None



# #endif
