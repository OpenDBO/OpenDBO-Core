# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSfx/NtlSfx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlSfx/NtlSfx.h` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlSfx.h
#
#	Begin		:	2006-01-06
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from NtlNetwork import *  # noqa: F403 (it is fine)
from NtlAcceptor import *  # noqa: F403 (it is fine)
from NtlConnector import *  # noqa: F403 (it is fine)
from NtlSession import *  # noqa: F403 (it is fine)
from NtlSessionFactory import *  # noqa: F403 (it is fine)
from NtlPacket import *  # noqa: F403 (it is fine)
from NtlServerApp import *  # noqa: F403 (it is fine)
from NtlIniFile import *  # noqa: F403 (it is fine)
from NtlError import *  # noqa: F403 (it is fine)
from NtlLog import *  # noqa: F403 (it is fine)
