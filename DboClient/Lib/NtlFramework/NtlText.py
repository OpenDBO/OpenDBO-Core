# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlFramework/NtlText.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlFramework/NtlText.cpp` (147 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlframework import *  # noqa: F403 (it is fine)
from NtlText import *  # noqa: F403 (it is fine)

def RsCharsetPrint(charSet, string, x, y, pos) -> "RtCharset":
    charsetDesc: "RtCharsetDesc" = None
    RwUInt32 width, height
    strLen: "RwUInt32" = None
    camRas: "RwRaster" = None

    # #if 0  (preprocessor? i barely know her)
    # RsPrintPos is really unsigned. As rsPRINTPOSMIDDLE == 0, this can never
    # be false.
    RSASSERT(pos >= rsPRINTPOSMIDDLE)
    # #endif
    RSASSERT(pos <= rsPRINTPOSBOTTOMRIGHT)
    RSASSERT(not ((pos & rsPRINTPOSLEFT) and (pos & rsPRINTPOSRIGHT )))
    RSASSERT(not ((pos & rsPRINTPOSTOP ) and (pos & rsPRINTPOSBOTTOM)))

    RSASSERT(None != RWSRCGLOBAL(curCamera))
    camRas = RwCameraGetRaster(RWSRCGLOBAL(curCamera))
    RSASSERT(None != camRas)

    width = RwRasterGetWidth(camRas)
    height = RwRasterGetHeight(camRas)

    RtCharsetGetDesc(charSet, charsetDesc)
    strLen = rwstrlen(string)

    x *= charsetDesc.width
    y *= charsetDesc.height

    # Depending on where on-screen text is being displayed, we position
    # it inside a platform-dependent safety margin, which helps stop
    # text being lost of the side of TVs (i.e for consoles). x and y
    # are now just offsets from the position we calc, used to group
    # strings together. Yeah, it's not foolproof... but hey. You can
    # always use RtCharsetPrint() directly.
    if pos & rsPRINTPOSLEFT:
        x += charsetDesc.width*rsPRINTMARGINLEFT
    elif pos & rsPRINTPOSRIGHT:
        x += width - charsetDesc.width*(strLen + rsPRINTMARGINRIGHT)

    if (rsPRINTPOSLEFT == pos) or (rsPRINTPOSRIGHT == pos) or (rsPRINTPOSMIDDLE == pos):
        # Centre the string vertically
        y += (height - charsetDesc.height) / 2

    if pos & rsPRINTPOSTOP:
        y += charsetDesc.height*rsPRINTMARGINTOP
    elif pos & rsPRINTPOSBOTTOM:
        y += height - charsetDesc.height*(1 + rsPRINTMARGINBOTTOM)

    if (rsPRINTPOSTOP == pos) or (rsPRINTPOSBOTTOM == pos) or (rsPRINTPOSMIDDLE == pos):
        # Centre the string horizontally
        x += (width - charsetDesc.width*strLen) / 2

    return (RtCharsetPrint(charSet, string, x, y))

def RsCharsetPrint(charSet, string, x, y) -> "RtCharset":
    charsetDesc: "RtCharsetDesc" = None
    RwUInt32 width, height
    strLen: "RwUInt32" = None
    camRas: "RwRaster" = None

    RSASSERT(None != RWSRCGLOBAL(curCamera))
    camRas = RwCameraGetRaster(RWSRCGLOBAL(curCamera))
    RSASSERT(None != camRas)

    width = RwRasterGetWidth(camRas)
    height = RwRasterGetHeight(camRas)

    RtCharsetGetDesc(charSet, charsetDesc)
    strLen = rwstrlen(string)

    return (RtCharsetPrint(charSet, string, x, y))

#---------------------------------------------------------------------------
#Name		: RsPathnameCreate
#Desc		: file의 fullpathname을 만든다.
#Return	: Return fullpathname
#Parameter	: srcBuffer - filename
#---------------------------------------------------------------------------
def RsPathnameCreate(srcBuffer) -> "RwChar":
    dstBuffer: "RwChar" = None
    charToConvert: "RwChar" = None

    #
    # First duplicate the string
    dstBuffer = RwMalloc(len(RwChar) * (rwstrlen(srcBuffer) + 1), rwID_NAOBJECT)

    if dstBuffer:
        rwstrcpy(dstBuffer, srcBuffer)

        #
        # Convert a path for use on Windows.
        # Convert all /s and :s into \s
        while (charToConvert = rwstrchr(dstBuffer, '/')):
            *charToConvert = '\\'
        # #if 0
        while (charToConvert = rwstrchr(dstBuffer, ':')):
            *charToConvert = '\\'
        # #endif

    return dstBuffer

def RsPathnameDestroy(buffer) -> None:
    if buffer:
        RwFree(buffer)

    return
