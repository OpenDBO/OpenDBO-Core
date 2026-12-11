# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/DboCompileOpt.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Main/DboCompileOpt.h` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DboCompileOpt.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 9. 28
# Abstract		: DBO compile option.
#
# Desc         :
#

# #ifndef __DBO_COMPILE_OPT_H___  (preprocessor? i barely know her)
__DBO_COMPILE_OPT_H___ = True

DATA_MODE_XML = 0 // xml
DATA_MODE_BIN = 1 // bin
DATA_MODE_ENC = 2 // enc

#-----------------------------------------------------------------------------
# discord

USE_DISCORD = True

#-----------------------------------------------------------------------------
# server network sync mode

NET_SERVER_SYNC = True

MUTEX_CHECK = //allow multi client

LOAD_DATA_MODE = DATA_MODE_ENC

USE_PACK_DATA = //Whether to use the pack

##define COLLISION_VIEW

_UICONFIG = True

# Fluorite is only available
# #ifdef NDEBUG

# #ifndef NET_SERVER_SYNC
NET_SERVER_SYNC = True
# #endif

# #ifndef MUTEX_CHECK
MUTEX_CHECK = True
# #endif

# #ifndef USE_PACK_DATA
USE_PACK_DATA = True
# #endif

# #ifdef LOAD_DATA_MODE
# #undef LOAD_DATA_MODE
LOAD_DATA_MODE = DATA_MODE_ENC
# #endif

# #endif	// NDEBUG



# #endif
