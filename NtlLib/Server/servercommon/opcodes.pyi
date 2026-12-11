# -*- coding: utf-8 -*-
"""
NtlLib/Server/servercommon/opcodes.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/servercommon/opcodes.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _H_OPCODES_  (preprocessor? i barely know her)
_H_OPCODES_ = True

CNtlPacket = object  # forward declaration (python: "what is a forward declaration")


class PacketProcessing(IntEnum):
    PROCESS_INPLACE = 0  #/< process packet whenever we receive it
    PROCESS_THREADUNSAFE = auto()  #/< packet is not thread-safe - process it in \ref CNtlSession::Update (Main Thread)


# template<class TYPE>  (duck typing has entered the chat)
@dataclass  # was a struct
class OpcodeHandler:
    def __init__(self):
        name = "<none>"
        packetProcessing = PROCESS_INPLACE
        handler = TYPE.OnInvalid

    #/A string representation of the name of this opcode (see \ref Opcodes)
    char const* name
    #/This tells where the packet should be processed, ie: is it thread un/safe, which in turn
    #/determines where it will be processed
    self.packetProcessing: "PacketProcessing" = None

    def void(self, pPacket): ...  #function example OnInvalid(CNtlPacket* pPacket) ( CClientSession::OnInvalid(CNtlPacket* pPacket) )


# #endif
