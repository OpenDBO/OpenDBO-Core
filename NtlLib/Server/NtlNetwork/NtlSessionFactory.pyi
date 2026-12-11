# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/NtlSessionFactory.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlNetwork/NtlSessionFactory.h` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlSessionFactory.h
#
#	Begin		:	2005-12-14
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:	Base Session Factory Abstract Class
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

CNtlSession = object  # forward declaration (python: "what is a forward declaration")

class CNtlSessionFactory:
    # public:  (we are all consenting adults here)

    @abstractmethod
    def CreateSession(self, sessionType) -> "CNtlSession": ...
