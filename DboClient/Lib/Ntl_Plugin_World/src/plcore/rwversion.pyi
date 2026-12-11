# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/plcore/rwversion.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/plcore/rwversion.h` (103 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : rwversion.h                                                   *
# *
# Purpose : RenderWare Versioning                                         *
# *

# #ifndef RWVERSION_H  (preprocessor? i barely know her)
RWVERSION_H = True

#
# Library version number
#
# 0xVJNBB:
#
# V  = RenderWare version (3 - 7)
# J  = Release major revision (0 - 15)
# N  = Release minor revision (0 - 15)
# BB = Binary format revision (0 - 63)
#
# The limits given above are imposed by the 16-bit packed version
# format contained in stream chunk headers.
#
# rwLIBRARYBASEVERSION     Earliest binary compatible version.
#
# rwLIBRARYNOWARNVERSION   'No Warning' version. Binary data older than
# this will cause warnings to be generated on
# loading.

rwLIBRARYCURRENTRWVERSION = 3
rwLIBRARYCURRENTMAJORREVISION = 7
rwLIBRARYCURRENTMINORREVISION = 0
rwLIBRARYCURRENTBINARYREVISION = 2

rwLIBRARYBASEVERSION = 0x35000
rwLIBRARYNOWARNVERSION = 0x36000
rwLIBRARYCURRENTVERSION = ((rwLIBRARYCURRENTRWVERSION << 16) |
(rwLIBRARYCURRENTMAJORREVISION << 12) | \
(rwLIBRARYCURRENTMINORREVISION << 8) | \
(rwLIBRARYCURRENTBINARYREVISION))


rwLIBRARYVERSION35000 = 0x35000
# #if (rwLIBRARYVERSION35000 < rwLIBRARYBASEVERSION)
# #error "Time to remove all rwLIBRARYVERSION35000 code"
# #endif

rwLIBRARYVERSION36000 = 0x36000
# #if (rwLIBRARYVERSION36000 < rwLIBRARYBASEVERSION)
# #error "Time to remove all rwLIBRARYVERSION36000 code"
# #endif

rwLIBRARYVERSION36002 = 0x36002
# #if (rwLIBRARYVERSION36002 < rwLIBRARYBASEVERSION)
# #error "Time to remove all rwLIBRARYVERSION36002 code"
# #endif

rwLIBRARYVERSION36003 = 0x36003
# #if (rwLIBRARYVERSION36003 < rwLIBRARYBASEVERSION)
# #error "Time to remove all rwLIBRARYVERSION36003 code"
# #endif

#
# RWBUILDNUMBER
#
# This 16-bit int will be externally defined in an official build, and
# is used to construct library ID stamp contained in stream chunk headers.
# All unofficial builds will be stamped with the following:-

# #if !defined(RWBUILDNUMBER)
RWBUILDNUMBER = 101
# #endif

#
#
# Library ID stamp
#
# Bits allocated in packed format (MSB first):-
#
# 2  SDK version (zero is RW3)
# 4  Major revision number
# 4  Minor revision number
# 6  Binary format revision number
# 16  Library build number

RWLIBRARYIDPACK = lambda _version, _buildNum: None
( ((((_version) - 0x30000) & 0x3ff00) << 14) \ | (((_version) & 0x0003f) << 16) \ | ((_buildNum) & 0xffff))

RWLIBRARYIDUNPACKVERSION = lambda _libraryID: None
( ((((_libraryID) >> 14) & 0x3ff00) + 0x30000) \ | (((_libraryID) >> 16) & 0x0003f))

RWLIBRARYIDUNPACKBUILDNUM = lambda _libraryID: None
((_libraryID) & 0xffff)

# #endif /* RWVERSION_H */
