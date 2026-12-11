# -*- coding: utf-8 -*-
"""
NtlLib/Server/servercommon/PacketEventObj.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/servercommon/PacketEventObj.h` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __INC_DBOG_PACKET_EVENT_OBJ_H__  (preprocessor? i barely know her)
__INC_DBOG_PACKET_EVENT_OBJ_H__ = True

from NtlLinkList import *  # noqa: F403 (it is fine)
from NtlPacket import *  # noqa: F403 (it is fine)
from NtlBase import *  # noqa: F403 (it is fine)

CClientSession = object  # forward declaration (python: "what is a forward declaration")
CNtlSession = object  # forward declaration (python: "what is a forward declaration")

class CPacketEventObj(CNtlLinkObject):

    # public:  (we are all consenting adults here)

    def __init__(self, hSessionHandle, pPacket, SessionUniqueID, pSession):
        super().__init__()  # was a C++ initializer list: m_hSessionHandle(hSessionHandle), m_packet(*pPacket), m_hSessionUniqueID(SessionUniqueID), m_pSession(pSession)

        def __del__(self):
            pass

        # public:  (we are all consenting adults here)

    def GetHandle(self) -> "HSESSION":
        return m_hSessionHandle

    def GetUniqueSessionID(self) -> "HSESSION":
        return m_hSessionUniqueID

    def GetSession(self) -> "CNtlSession":
        return m_pSession

    def GetPacket(self) -> "CNtlPacket":
        return &m_packet

    # public:  (we are all consenting adults here)

    @abstractmethod
    def Call(self) -> None: ...

    # protected:  (we are all consenting adults here)

    self.m_hSessionHandle: "HSESSION" = None
    self.m_hSessionUniqueID: "UINT32" = None
    self.m_packet: "CNtlPacket" = None
    self.m_pSession: "CNtlSession" = None

# template<class TYPE>  (duck typing has entered the chat)
class TPacketEventObj(CPacketEventObj):
    # public:  (we are all consenting adults here)

    def __init__(self, pObject, pPacket, hSessionHandle, pPacket, SessionUniqueID):
        super().__init__()  # was a C++ initializer list: CPacketEventObj(hSessionHandle, pPacket, SessionUniqueID, pObject),
        def m_pObject(self, func):
            pass

        def __del__(self):
            pass

        # public:  (we are all consenting adults here)

    def Call(self) -> None:
        (m_pObject.*m_func)(m_packet)

    # private:  (we are all consenting adults here)

    self.m_pObject: "TYPE" = None
    def void(self, pPacket): ...



# #endif
