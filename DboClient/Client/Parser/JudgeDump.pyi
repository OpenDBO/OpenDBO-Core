# -*- coding: utf-8 -*-
"""
DboClient/Client/Parser/JudgeDump.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Parser/JudgeDump.h` (80 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: JudgeDump.h
# Author		: Hong Sungbock
# Copyright	: (주)NTL
# Date			: 2008. 11. 29
# Abstract		:
#
# Desc			: 메세지를 덤프 뜰 수 있는지 여부를 판단하여 가능하면 메세지를
# 반환한다

# pragma once: Python only imports a module once, so this is now a feature

class eDUMP_TYPE(IntEnum):
    DUMP_DEFAULT = auto()  # Default Dump Message는 요청하면 언제나 출력이 가능하다
    DUMP_ACTION = auto()
    DUMP_SOB_CREATE_DESTROY = auto()
    DUMP_FSM = auto()
    DUMP_CONTENTS = auto()

    NUM_DUMP = auto()


class CJudgeDump:
    # public:  (we are all consenting adults here)
    def __init__(self):
        pass
    def __del__(self):
        pass

    def GetDump_SendPacket(self, pPacket) -> "char":
        return None
    def GetDump_RecvPacket(self, pPacket) -> "char":
        return None
    def GetDump_Message(self, pcMessage) -> "char":
        return None
    def GetDump_Message(self, pwcMessage) -> "char":
        return None

class CJudgeDefaultDump(CJudgeDump):
    # public:  (we are all consenting adults here)
    def __init__(self):
        pass
    def __del__(self):
        pass

    def GetDump_Message(self, pcMessage) -> "char":
        return pcMessage
    def GetDump_Message(self, pwcMessage) -> "char": ...

class CJudgeActionDump(CJudgeDump):
    # public:  (we are all consenting adults here)
    def __init__(self):
        pass
    def __del__(self):
        pass

    def GetDump_SendPacket(self, pPacket) -> "char": ...
    def GetDump_RecvPacket(self, pPacket) -> "char": ...

class CJudgeSobCreateDestoryDump(CJudgeDump):
    # public:  (we are all consenting adults here)
    def __init__(self):
        pass
    def __del__(self):
        pass

    def GetDump_RecvPacket(self, pPacket) -> "char": ...

class CJudgeFSMDump(CJudgeDump):
    # public:  (we are all consenting adults here)
    def __init__(self):
        pass
    def __del__(self):
        pass

class CJudgeContentsDump(CJudgeDump):
    # public:  (we are all consenting adults here)
    def __init__(self):
        pass
    def __del__(self):
        pass
