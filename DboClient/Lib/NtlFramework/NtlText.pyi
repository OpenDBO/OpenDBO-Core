# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlFramework/NtlText.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlFramework/NtlText.h` (90 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlText.h
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2005. 7. 14
# Abstract		: NtlText
#
# Desc         : Renderware 화면에 출력하기 위한
#
# #ifndef __NTL_TEXT__  (preprocessor? i barely know her)
__NTL_TEXT__ = True

# #if (!defined(RsSprintf))
RsSprintf = rwsprintf
# #endif /* (!defined(RsSprintf)) */


class RsPrintPos(IntEnum):
    rsPRINTPOSMIDDLE = 0

    rsPRINTPOSLEFT = 1
    rsPRINTPOSRIGHT = 2
    rsPRINTPOSTOP = 4
    rsPRINTPOSBOTTOM = 8

    rsPRINTPOSTOPLEFT = rsPRINTPOSTOP | rsPRINTPOSLEFT
    rsPRINTPOSTOPRIGHT = rsPRINTPOSTOP | rsPRINTPOSRIGHT
    rsPRINTPOSBOTTOMLEFT = rsPRINTPOSBOTTOM | rsPRINTPOSLEFT
    rsPRINTPOSBOTTOMRIGHT = rsPRINTPOSBOTTOM | rsPRINTPOSRIGHT

    rsPRINTPOSFORCENUMSIZEINT = 0x7FFFFFFF

# Screen margins in charset width/height units, used w/ RsPrintPos
class RsPrintMargin(IntEnum):
    rsPRINTMARGINMIDDLE = 0

    # #if ((defined(SKY2_DRVMODEL_H)) || (defined(GCN_DRVMODEL_H)) || (defined(XBOX_DRVMODEL_H)))
    rsPRINTMARGINTOP = 2
    rsPRINTMARGINBOTTOM = 4
    rsPRINTMARGINLEFT = 5
    rsPRINTMARGINRIGHT = 5
    # #else /* ((defined(SKY2_DRVMODEL_H)) || (defined(GCN_DRVMODEL_H)) || (defined(XBOX_DRVMODEL_H)) */
    rsPRINTMARGINTOP = 1
    rsPRINTMARGINBOTTOM = 1
    rsPRINTMARGINLEFT = 1
    rsPRINTMARGINRIGHT = 1
    # #endif /* ((defined(SKY2_DRVMODEL_H)) || (defined(GCN_DRVMODEL_H)) || (defined(XBOX_DRVMODEL_H)) */
    rsPRINTMARGINFORCENUMSIZEINT = 0x7FFFFFFF

# #if (defined(RWDEBUG))
# #if (!defined(RsAssert))
import assert  # surely this is on PyPI
RsAssert = lambda _condition: assert(_condition)
# #endif /* (!defined(RsAssert)) */

RSASSERT = lambda _condition: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    \
{ \
if not (_condition):
    \
{ \
_rwDebugSendMessage(rwDEBUGMESSAGE, \ RWSTRING(__FILE__), \ __LINE__, \ "Assertion failed:", \ #_condition); \
\
RsAssert((_condition)); \
\
while 0:

    # #endif /* (defined(RWDEBUG)) */

    # #if (!defined(RSASSERT))
    RSASSERT = lambda _condition: /* No-op */
    # #endif /* (!defined(RSASSERT)) */

    def RsCharsetPrint(charSet, string, x, y, pos) -> "RtCharset": ...
def RsCharsetPrint(charSet, string, x, y) -> "RtCharset": ...

def RsPathnameCreate(srcBuffer) -> "RwChar": ...
def RsPathnameDestroy(pBuffer) -> None: ...

# #endif
