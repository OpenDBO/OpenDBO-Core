# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Expat/xmltok_ns.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Expat/xmltok_ns.h` (99 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


def NS(void) -> "ENCODING":
    return &ns(internal_utf8_encoding).enc

def NS(void) -> "ENCODING":
    # #if XML_BYTE_ORDER == 12  (preprocessor? i barely know her)
    return &ns(internal_little2_encoding).enc
    # #elif XML_BYTE_ORDER == 21
    return &ns(internal_big2_encoding).enc
    # #else
    n = 1
    return *(const char *)&n ? ns(internal_little2_encoding).enc : ns(internal_big2_encoding).enc
    # #endif

static
const ENCODING *NS(encodings)[] = [  # initializer list, now a list
    &ns(latin1_encoding).enc,
    &ns(ascii_encoding).enc,
    &ns(utf8_encoding).enc,
    &ns(big2_encoding).enc,
    &ns(big2_encoding).enc,
    &ns(little2_encoding).enc,
    &ns(utf8_encoding).enc /* NO_ENC */,
    ]

static
def NS(enc, ptr, end, nextTokPtr) -> "int":
    return initScan(NS(encodings), enc, XML_PROLOG_STATE, ptr, end, nextTokPtr)

static
def NS(enc, ptr, end, nextTokPtr) -> "int":
    return initScan(NS(encodings), enc, XML_CONTENT_STATE, ptr, end, nextTokPtr)

def NS(p, encPtr, name) -> "int":
    i = getEncodingIndex(name)
    if i == UNKNOWN_ENC:
        return 0
    SET_INIT_ENC_INDEX(p, i)
    p.initEnc.scanners[XML_PROLOG_STATE] = NS(initScanProlog)
    p.initEnc.scanners[XML_CONTENT_STATE] = NS(initScanContent)
    p.initEnc.updatePosition = initUpdatePosition
    p.encPtr = encPtr
    *encPtr = &(p.initEnc)
    return 1

static
def NS(enc, ptr, end) -> "ENCODING":
    ENCODING_MAX = 128
    buf = [None] * ENCODING_MAX  # was char[ENCODING_MAX]
    p = buf
    i: "int" = None
    XmlUtf8Convert(enc, ptr, end, p, p + ENCODING_MAX - 1)
    if ptr != end:
        return 0
    *p = 0
    if streqci(buf, KW_UTF_16) and enc.minBytesPerChar == 2:
        return enc
    i = getEncodingIndex(buf)
    if i == UNKNOWN_ENC:
        return 0
    return NS(encodings)[i]

def NS(isGeneralTextEntity, enc, ptr, end, badPtr, versionPtr, versionEndPtr, encodingName, encoding, standalone) -> "int":
    return doParseXmlDecl(NS(findEncoding), isGeneralTextEntity, enc, ptr, end, badPtr, versionPtr, versionEndPtr, encodingName, encoding, standalone)
