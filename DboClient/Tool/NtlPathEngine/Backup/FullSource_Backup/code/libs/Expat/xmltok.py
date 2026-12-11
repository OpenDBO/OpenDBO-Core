# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Expat/xmltok.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Expat/xmltok.c` (1563 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Copyright (c) 1998, 1999 Thai Open Source Software Center Ltd
# See the file COPYING for copying permission.

from platform_common.Header_C import *  # noqa: F403 (it is fine)
from config import *  # noqa: F403 (it is fine)
from xmltok import *  # noqa: F403 (it is fine)
from nametab import *  # noqa: F403 (it is fine)

# #ifdef XML_DTD  (preprocessor? i barely know her)
IGNORE_SECTION_TOK_VTABLE = , PREFIX(ignoreSectionTok)
# #else
IGNORE_SECTION_TOK_VTABLE = /* as nothing */
# #endif

VTABLE1 = True
{ PREFIX(prologTok), PREFIX(contentTok), \
PREFIXIGNORE_SECTION_TOK_VTABLE }, \
PREFIX(sameName), \
PREFIX(nameMatchesAscii), \
PREFIX(nameLength), \
PREFIX(skipS), \
PREFIX(getAtts), \
PREFIX(charRefNumber), \
PREFIX(predefinedEntityName), \
PREFIX(updatePosition), \
def PREFIX(isPublicId):

    VTABLE = VTABLE1, PREFIX(toUtf8), PREFIX(toUtf16)

    UCS2_GET_NAMING = lambda pages, hi, lo: None
    (namingBitmap[(pages[hi] << 3) + ((lo) >> 5)] & (1 << ((lo) & 0x1F)))

# A 2 byte UTF-8 representation splits the characters 11 bits
# between the bottom 5 and 6 bits of the bytes.
# We need 8 bits to index into pages, 3 bits to add to that index and
# 5 bits to generate the mask.
UTF8_GET_NAMING2 = lambda pages, byte: None
(namingBitmap[((pages)[(((byte)[0]) >> 2) & 7] << 3) \ + ((((byte)[0]) & 3) << 1) \ + ((((byte)[1]) >> 5) & 1)] \ & (1 << (((byte)[1]) & 0x1F)))

# A 3 byte UTF-8 representation splits the characters 16 bits
# between the bottom 4, 6 and 6 bits of the bytes.
# We need 8 bits to index into pages, 3 bits to add to that index and
# 5 bits to generate the mask.
UTF8_GET_NAMING3 = lambda pages, byte: None
(namingBitmap[((pages)[((((byte)[0]) & 0xF) << 4) \ + ((((byte)[1]) >> 2) & 0xF)] \ << 3) \ + ((((byte)[1]) & 3) << 1) \ + ((((byte)[2]) >> 5) & 1)] \ & (1 << (((byte)[2]) & 0x1F)))

UTF8_GET_NAMING = lambda pages, p, n: None
((n) == 2 \ ? UTF8_GET_NAMING2(pages, (const unsigned char *)(p)) \ : ((n) == 3 \ ? UTF8_GET_NAMING3(pages, (const unsigned char *)(p)) \ : 0))

UTF8_INVALID3 = lambda p: None
((*p) == 0xED \ ? (((p)[1] & 0x20) != 0) \ : ((*p) == 0xEF \ ? ((p)[1] == 0xBF and ((p)[2] == 0xBF or (p)[2] == 0xBE)) \ : 0))

UTF8_INVALID4 = lambda p: ((*p) == 0xF4 and ((p)[1] & 0x30) != 0)

static
def isNever(enc, p) -> "int":
    return 0

static
def utf8_isName2(enc, p) -> "int":
    return UTF8_GET_NAMING2(namePages, (const unsigned char *)p)

static
def utf8_isName3(enc, p) -> "int":
    return UTF8_GET_NAMING3(namePages, (const unsigned char *)p)

utf8_isName4 = isNever

static
def utf8_isNmstrt2(enc, p) -> "int":
    return UTF8_GET_NAMING2(nmstrtPages, (const unsigned char *)p)

static
def utf8_isNmstrt3(enc, p) -> "int":
    return UTF8_GET_NAMING3(nmstrtPages, (const unsigned char *)p)

utf8_isNmstrt4 = isNever

utf8_isInvalid2 = isNever

static
def utf8_isInvalid3(enc, p) -> "int":
    return UTF8_INVALID3((const unsigned char *)p)

static
def utf8_isInvalid4(enc, p) -> "int":
    return UTF8_INVALID4((const unsigned char *)p)

@dataclass  # was a struct
class normal_encoding:
    self.enc: "ENCODING" = None
    self.type = [None] * 256  # was char[256]
    # #ifdef XML_MIN_SIZE
    def int(self, ENCODING, char): ...
    def int(self, ENCODING, char): ...
    def int(self, ENCODING, char): ...
    def int(self, ENCODING, char): ...
    def int(self, ENCODING, char, int): ...
    # #endif /* XML_MIN_SIZE */
    def int(self, ENCODING, char): ...
    def int(self, ENCODING, char): ...
    def int(self, ENCODING, char): ...
    def int(self, ENCODING, char): ...
    def int(self, ENCODING, char): ...
    def int(self, ENCODING, char): ...
    def int(self, ENCODING, char): ...
    def int(self, ENCODING, char): ...
    def int(self, ENCODING, char): ...

# #ifdef XML_MIN_SIZE

STANDARD_VTABLE = lambda E: None
E ## byteType, \
E ## isNameMin, \
E ## isNmstrtMin, \
E ## byteToAscii, \
E ## charMatches,

# #else

STANDARD_VTABLE = lambda E: /* as nothing */

# #endif

NORMAL_VTABLE = lambda E: None
E ## isName2, \
E ## isName3, \
E ## isName4, \
E ## isNmstrt2, \
E ## isNmstrt3, \
E ## isNmstrt4, \
E ## isInvalid2, \
E ## isInvalid3, \
E ## isInvalid4

def checkCharRefNumber(int) -> "int": ...

from xmltok_impl import *  # noqa: F403 (it is fine)
from ascii import *  # noqa: F403 (it is fine)

# #ifdef XML_MIN_SIZE
sb_isNameMin = isNever
sb_isNmstrtMin = isNever
# #endif

# #ifdef XML_MIN_SIZE
MINBPC = lambda enc: ((enc).minBytesPerChar)
# #else
# minimum bytes per character
MINBPC = lambda enc: 1
# #endif

SB_BYTE_TYPE = lambda enc, p: None
(((struct normal_encoding *)(enc)).type[(unsigned char)*(p)])

# #ifdef XML_MIN_SIZE
static
def sb_byteType(enc, p) -> "int":
    return SB_BYTE_TYPE(enc, p)
BYTE_TYPE = lambda enc, p: None
(((const struct normal_encoding *)(enc)).byteType(enc, p))
# #else
BYTE_TYPE = lambda enc, p: SB_BYTE_TYPE(enc, p)
# #endif

# #ifdef XML_MIN_SIZE
BYTE_TO_ASCII = lambda enc, p: None
(((const struct normal_encoding *)(enc)).byteToAscii(enc, p))
static
def sb_byteToAscii(enc, p) -> "int":
    return *p
# #else
BYTE_TO_ASCII = lambda enc, p: (*(p))
# #endif

IS_NAME_CHAR = lambda enc, p, n: None
(((const struct normal_encoding *)(enc)).isName ## n(enc, p))
IS_NMSTRT_CHAR = lambda enc, p, n: None
(((const struct normal_encoding *)(enc)).isNmstrt ## n(enc, p))
IS_INVALID_CHAR = lambda enc, p, n: None
(((const struct normal_encoding *)(enc)).isInvalid ## n(enc, p))

# #ifdef XML_MIN_SIZE
IS_NAME_CHAR_MINBPC = lambda enc, p: None
(((const struct normal_encoding *)(enc)).isNameMin(enc, p))
IS_NMSTRT_CHAR_MINBPC = lambda enc, p: None
(((const struct normal_encoding *)(enc)).isNmstrtMin(enc, p))
# #else
IS_NAME_CHAR_MINBPC = lambda enc, p: (0)
IS_NMSTRT_CHAR_MINBPC = lambda enc, p: (0)
# #endif

# #ifdef XML_MIN_SIZE
CHAR_MATCHES = lambda enc, p, c: None
(((const struct normal_encoding *)(enc)).charMatches(enc, p, c))
static
def sb_charMatches(enc, p, c) -> "int":
    return *p == c
# #else
# c is an ASCII character
CHAR_MATCHES = lambda enc, p, c: (*(p) == c)
# #endif

PREFIX = lambda ident: normal_ ## ident
from xmltok_impl_c import *  # noqa: F403 (it is fine)

# #undef MINBPC
# #undef BYTE_TYPE
# #undef BYTE_TO_ASCII
# #undef CHAR_MATCHES
# #undef IS_NAME_CHAR
# #undef IS_NAME_CHAR_MINBPC
# #undef IS_NMSTRT_CHAR
# #undef IS_NMSTRT_CHAR_MINBPC
# #undef IS_INVALID_CHAR

enum { /* UTF8_cvalN is value of masked first byte of N byte sequence */
UTF8_cval1 = 0x00,
UTF8_cval2 = 0xc0,
UTF8_cval3 = 0xe0,
UTF8_cval4 = 0xf0

static
def utf8_toUtf8(enc, fromP, fromLim, toP, toLim) -> None:
    to: "char" = None
    from: "char" = None
    if fromLim - *fromP > toLim - *toP:
        # Avoid copying partial characters.
        while True:  # was: for(fromLim = *fromP + (toLim - *toP); fromLim > *fromP; fromLim--)  TODO(snake): figure out what this loop does
            if (fromLim[-1] & 0xc0) != 0x80:
                break
    while True:  # was: for(to = *toP, from = *fromP; from != fromLim; from++, to++)  TODO(snake): figure out what this loop does
        *to = *from
    *fromP = from
    *toP = to

static
def utf8_toUtf16(enc, fromP, fromLim, toP, toLim) -> None:
    to = *toP
    from = *fromP
    while from != fromLim and to != toLim:
        match ((struct normal_encoding *)enc).type[(unsigned char)*from]:
            case BT_LEAD2:
                *to += 1 = ((from[0] & 0x1f) << 6) | (from[1] & 0x3f)
            from += 2
            break
            case BT_LEAD3:
                *to += 1 = ((from[0] & 0xf) << 12) | ((from[1] & 0x3f) << 6) | (from[2] & 0x3f)
            from += 3
            break
            case BT_LEAD4:
                n: "tUnsigned32" = None
                if to + 1 == toLim:
                    break
                n = ((from[0] & 0x7) << 18) | ((from[1] & 0x3f) << 12) | ((from[2] & 0x3f) << 6) | (from[3] & 0x3f)
                n -= 0x10000
                to[0] = ((n >> 10) | 0xD800)
                to[1] = ((n & 0x3FF) | 0xDC00)
                to += 2
                from += 4
            break
            case _:
                *to += 1 = *from += 1
            break
    *fromP = from
    *toP = to

# #ifdef XML_NS
static const struct normal_encoding utf8_encoding_ns = [  # initializer list, now a list
    ,
        from asciitab import *  # noqa: F403 (it is fine)
        from utf8tab import *  # noqa: F403 (it is fine)
    ,
    def STANDARD_VTABLE(utf8_):
        ]
    # #endif

    static const struct normal_encoding utf8_encoding = [  # initializer list, now a list
        ,
            BT_COLON = BT_NMSTRT
            from asciitab import *  # noqa: F403 (it is fine)
            # #undef BT_COLON
            from utf8tab import *  # noqa: F403 (it is fine)
        ,
        def STANDARD_VTABLE(utf8_):
            ]

    # #ifdef XML_NS

    static const struct normal_encoding internal_utf8_encoding_ns = [  # initializer list, now a list
        ,
            from iasciitab import *  # noqa: F403 (it is fine)
            from utf8tab import *  # noqa: F403 (it is fine)
        ,
        def STANDARD_VTABLE(utf8_):
            ]

    # #endif

    static const struct normal_encoding internal_utf8_encoding = [  # initializer list, now a list
        ,
            BT_COLON = BT_NMSTRT
            from iasciitab import *  # noqa: F403 (it is fine)
            # #undef BT_COLON
            from utf8tab import *  # noqa: F403 (it is fine)
        ,
        def STANDARD_VTABLE(utf8_):
            ]

    static
def latin1_toUtf8(enc, fromP, fromLim, toP, toLim) -> None:
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        c: "char" = None
        if *fromP == fromLim:
            break
        c = (unsigned char)**fromP
        if c & 0x80:
            if toLim - *toP < 2:
                break
            *(*toP)++ = ((c >> 6) | UTF8_cval2)
            *(*toP)++ = ((c & 0x3f) | 0x80)
            (*fromP)++
        else:
            if *toP == toLim:
                break
            *(*toP)++ = *(*fromP)++

static
def latin1_toUtf16(enc, fromP, fromLim, toP, toLim) -> None:
    while *fromP != fromLim and *toP != toLim:
        *(*toP)++ = (unsigned char)*(*fromP)++

# #ifdef XML_NS

static const struct normal_encoding latin1_encoding_ns = [  # initializer list, now a list
    ,
        from asciitab import *  # noqa: F403 (it is fine)
        from latin1tab import *  # noqa: F403 (it is fine)
    ,
    def STANDARD_VTABLE(sb_):
        ]

    # #endif

    static const struct normal_encoding latin1_encoding = [  # initializer list, now a list
        ,
            BT_COLON = BT_NMSTRT
            from asciitab import *  # noqa: F403 (it is fine)
            # #undef BT_COLON
            from latin1tab import *  # noqa: F403 (it is fine)
        ,
        def STANDARD_VTABLE(sb_):
            ]

    static
def ascii_toUtf8(enc, fromP, fromLim, toP, toLim) -> None:
    while *fromP != fromLim and *toP != toLim:
        *(*toP)++ = *(*fromP)++

# #ifdef XML_NS

static const struct normal_encoding ascii_encoding_ns = [  # initializer list, now a list
    ,
        from asciitab import *  # noqa: F403 (it is fine)
        # BT_NONXML == 0
    ,
    def STANDARD_VTABLE(sb_):
        ]

    # #endif

    static const struct normal_encoding ascii_encoding = [  # initializer list, now a list
        ,
            BT_COLON = BT_NMSTRT
            from asciitab import *  # noqa: F403 (it is fine)
            # #undef BT_COLON
            # BT_NONXML == 0
        ,
        def STANDARD_VTABLE(sb_):
            ]

    def unicode_byte_type(hi, lo) -> "int":
        match hi:
            case 0xD8:
                case 0xD9: case 0xDA: case 0xDB:
                    pass  # TODO(snake): port the rest of this
            return BT_LEAD4
            case 0xDC:
                case 0xDD: case 0xDE: case 0xDF:
                    pass  # TODO(snake): port the rest of this
            return BT_TRAIL
            case 0xFF:
                match lo:
                    case 0xFF:
                        case 0xFE:
                            return BT_NONXML
            break
        return BT_NONASCII

DEFINE_UTF16_TO_UTF8 = lambda E: None
static \
void E ## toUtf8(const ENCODING *enc, \ const char **fromP, const char *fromLim, \ char **toP, const char *toLim) \
{ \
from: "char" = None
\
while True:  # was: for(from = *fromP; from != fromLim; from += 2)  TODO(snake): figure out what this loop does
    { \
plane: "int" = None
\
lo2: "char" = None
\
lo = GET_LO(from); \
hi = GET_HI(from); \
match hi:
    { \
case 0:
    \
if lo < 0x80:
    { \
if *toP == toLim:
    { \
*fromP = from
\
return
\
\
*(*toP)++ = lo; \
break
\
\
# fall through
\
case 0x1:
    case 0x2: case 0x3: \
case 0x4:
    case 0x5: case 0x6: case 0x7: \
if toLim - *toP < 2:
    { \
*fromP = from
\
return
\
\
*(*toP)++ = ((lo >> 6) | (hi << 2) | UTF8_cval2); \
*(*toP)++ = ((lo & 0x3f) | 0x80); \
break
\
case _:
    \
if toLim - *toP < 3:
    { \
*fromP = from
\
return
\
\
# 16 bits divided 4, 6, 6 amongst 3 bytes
\
*(*toP)++ = ((hi >> 4) | UTF8_cval3); \
*(*toP)++ = (((hi & 0xf) << 2) | (lo >> 6) | 0x80); \
*(*toP)++ = ((lo & 0x3f) | 0x80); \
break
\
case 0xD8:
    case 0xD9: case 0xDA: case 0xDB: \
if toLim - *toP < 4:
    { \
*fromP = from
\
return
\
\
plane = (((hi & 0x3) << 2) | ((lo >> 6) & 0x3)) + 1; \
*(*toP)++ = ((plane >> 2) | UTF8_cval4); \
*(*toP)++ = (((lo >> 2) & 0xF) | ((plane & 0x3) << 4) | 0x80); \
from += 2
\
lo2 = GET_LO(from); \
*(*toP)++ = (((lo & 0x3) << 4) \
| ((GET_HI(from) & 0x3) << 2) \
| (lo2 >> 6) \
| 0x80)
\
*(*toP)++ = ((lo2 & 0x3f) | 0x80); \
break
\
\
\
*fromP = from
\

DEFINE_UTF16_TO_UTF16 = lambda E: None
static \
void E ## toUtf16(const ENCODING *enc, \ const char **fromP, const char *fromLim, \ unsigned short **toP, const unsigned short *toLim) \
{ \
# Avoid copying first half only of surrogate
\
if fromLim - *fromP > ((toLim - *toP) << 1) \ and (GET_HI(fromLim - 2) & 0xF8) == 0xD8:
    \
fromLim -= 2
\
while True:  # was: for(; *fromP != fromLim && *toP != toLim; *fromP += 2)  TODO(snake): figure out what this loop does
    \
*(*toP)++ = (GET_HI(*fromP) << 8) | GET_LO(*fromP); \

SET2 = lambda ptr, ch: None
(((ptr)[0] = ((ch) & 0xff)), ((ptr)[1] = ((ch) >> 8)))
GET_LO = lambda ptr: ((ptr)[0])
GET_HI = lambda ptr: ((ptr)[1])

def DEFINE_UTF16_TO_UTF8(little2_):
    def DEFINE_UTF16_TO_UTF16(little2_):

        # #undef SET2
        # #undef GET_LO
        # #undef GET_HI

        SET2 = lambda ptr, ch: None
        (((ptr)[0] = ((ch) >> 8)), ((ptr)[1] = ((ch) & 0xFF)))
GET_LO = lambda ptr: ((ptr)[1])
GET_HI = lambda ptr: ((ptr)[0])

def DEFINE_UTF16_TO_UTF8(big2_):
    def DEFINE_UTF16_TO_UTF16(big2_):

        # #undef SET2
        # #undef GET_LO
        # #undef GET_HI

        LITTLE2_BYTE_TYPE = lambda enc, p: None
        ((p)[1] == 0 \ ? ((struct normal_encoding *)(enc)).type[(unsigned char)*(p)] \ : unicode_byte_type((p)[1], (p)[0]))
LITTLE2_BYTE_TO_ASCII = lambda enc, p: ((p)[1] == 0 ? (p)[0] : -1)
LITTLE2_CHAR_MATCHES = lambda enc, p, c: ((p)[1] == 0 and (p)[0] == c)
LITTLE2_IS_NAME_CHAR_MINBPC = lambda enc, p: None
def UCS2_GET_NAMING(namePages, p, p):
    LITTLE2_IS_NMSTRT_CHAR_MINBPC = lambda enc, p: None
    def UCS2_GET_NAMING(nmstrtPages, p, p):

        # #ifdef XML_MIN_SIZE

        static
def little2_byteType(enc, p) -> "int":
    return LITTLE2_BYTE_TYPE(enc, p)

static
def little2_byteToAscii(enc, p) -> "int":
    return LITTLE2_BYTE_TO_ASCII(enc, p)

static
def little2_charMatches(enc, p, c) -> "int":
    return LITTLE2_CHAR_MATCHES(enc, p, c)

static
def little2_isNameMin(enc, p) -> "int":
    return LITTLE2_IS_NAME_CHAR_MINBPC(enc, p)

static
def little2_isNmstrtMin(enc, p) -> "int":
    return LITTLE2_IS_NMSTRT_CHAR_MINBPC(enc, p)

# #undef VTABLE
VTABLE = VTABLE1, little2_toUtf8, little2_toUtf16

# #else /* not XML_MIN_SIZE */

# #undef PREFIX
PREFIX = lambda ident: little2_ ## ident
MINBPC = lambda enc: 2
# CHAR_MATCHES is guaranteed to have MINBPC bytes available.
BYTE_TYPE = lambda enc, p: LITTLE2_BYTE_TYPE(enc, p)
BYTE_TO_ASCII = lambda enc, p: LITTLE2_BYTE_TO_ASCII(enc, p)
CHAR_MATCHES = lambda enc, p, c: LITTLE2_CHAR_MATCHES(enc, p, c)
IS_NAME_CHAR = lambda enc, p, n: 0
IS_NAME_CHAR_MINBPC = lambda enc, p: LITTLE2_IS_NAME_CHAR_MINBPC(enc, p)
IS_NMSTRT_CHAR = lambda enc, p, n: (0)
IS_NMSTRT_CHAR_MINBPC = lambda enc, p: LITTLE2_IS_NMSTRT_CHAR_MINBPC(enc, p)

from xmltok_impl_c import *  # noqa: F403 (it is fine)

# #undef MINBPC
# #undef BYTE_TYPE
# #undef BYTE_TO_ASCII
# #undef CHAR_MATCHES
# #undef IS_NAME_CHAR
# #undef IS_NAME_CHAR_MINBPC
# #undef IS_NMSTRT_CHAR
# #undef IS_NMSTRT_CHAR_MINBPC
# #undef IS_INVALID_CHAR

# #endif /* not XML_MIN_SIZE */

# #ifdef XML_NS

static const struct normal_encoding little2_encoding_ns = [  # initializer list, now a list
    [ VTABLE, 2, 0,
    # #if XML_BYTE_ORDER == 12
    1,
    # #else
    0,
    # #endif
    ]
,
    from asciitab import *  # noqa: F403 (it is fine)
    from latin1tab import *  # noqa: F403 (it is fine)
,
def STANDARD_VTABLE(little2_):

    # #endif

    static const struct normal_encoding little2_encoding = [  # initializer list, now a list
        [ VTABLE, 2, 0,
        # #if XML_BYTE_ORDER == 12
        1,
        # #else
        0,
        # #endif
        ]
,
    BT_COLON = BT_NMSTRT
    from asciitab import *  # noqa: F403 (it is fine)
    # #undef BT_COLON
    from latin1tab import *  # noqa: F403 (it is fine)
,
def STANDARD_VTABLE(little2_):

    # #if XML_BYTE_ORDER != 21

    # #ifdef XML_NS

    static const struct normal_encoding internal_little2_encoding_ns = [  # initializer list, now a list
        ,
            from iasciitab import *  # noqa: F403 (it is fine)
            from latin1tab import *  # noqa: F403 (it is fine)
        ,
        def STANDARD_VTABLE(little2_):
            ]

    # #endif

    static const struct normal_encoding internal_little2_encoding = [  # initializer list, now a list
        ,
            BT_COLON = BT_NMSTRT
            from iasciitab import *  # noqa: F403 (it is fine)
            # #undef BT_COLON
            from latin1tab import *  # noqa: F403 (it is fine)
        ,
        def STANDARD_VTABLE(little2_):
            ]

    # #endif


    BIG2_BYTE_TYPE = lambda enc, p: None
    ((p)[0] == 0 \ ? ((struct normal_encoding *)(enc)).type[(p)[1]] \ : unicode_byte_type((p)[0], (p)[1]))
BIG2_BYTE_TO_ASCII = lambda enc, p: ((p)[0] == 0 ? (p)[1] : -1)
BIG2_CHAR_MATCHES = lambda enc, p, c: ((p)[0] == 0 and (p)[1] == c)
BIG2_IS_NAME_CHAR_MINBPC = lambda enc, p: None
def UCS2_GET_NAMING(namePages, p, p):
    BIG2_IS_NMSTRT_CHAR_MINBPC = lambda enc, p: None
    def UCS2_GET_NAMING(nmstrtPages, p, p):

        # #ifdef XML_MIN_SIZE

        static
def big2_byteType(enc, p) -> "int":
    return BIG2_BYTE_TYPE(enc, p)

static
def big2_byteToAscii(enc, p) -> "int":
    return BIG2_BYTE_TO_ASCII(enc, p)

static
def big2_charMatches(enc, p, c) -> "int":
    return BIG2_CHAR_MATCHES(enc, p, c)

static
def big2_isNameMin(enc, p) -> "int":
    return BIG2_IS_NAME_CHAR_MINBPC(enc, p)

static
def big2_isNmstrtMin(enc, p) -> "int":
    return BIG2_IS_NMSTRT_CHAR_MINBPC(enc, p)

# #undef VTABLE
VTABLE = VTABLE1, big2_toUtf8, big2_toUtf16

# #else /* not XML_MIN_SIZE */

# #undef PREFIX
PREFIX = lambda ident: big2_ ## ident
MINBPC = lambda enc: 2
# CHAR_MATCHES is guaranteed to have MINBPC bytes available.
BYTE_TYPE = lambda enc, p: BIG2_BYTE_TYPE(enc, p)
BYTE_TO_ASCII = lambda enc, p: BIG2_BYTE_TO_ASCII(enc, p)
CHAR_MATCHES = lambda enc, p, c: BIG2_CHAR_MATCHES(enc, p, c)
IS_NAME_CHAR = lambda enc, p, n: 0
IS_NAME_CHAR_MINBPC = lambda enc, p: BIG2_IS_NAME_CHAR_MINBPC(enc, p)
IS_NMSTRT_CHAR = lambda enc, p, n: (0)
IS_NMSTRT_CHAR_MINBPC = lambda enc, p: BIG2_IS_NMSTRT_CHAR_MINBPC(enc, p)

from xmltok_impl_c import *  # noqa: F403 (it is fine)

# #undef MINBPC
# #undef BYTE_TYPE
# #undef BYTE_TO_ASCII
# #undef CHAR_MATCHES
# #undef IS_NAME_CHAR
# #undef IS_NAME_CHAR_MINBPC
# #undef IS_NMSTRT_CHAR
# #undef IS_NMSTRT_CHAR_MINBPC
# #undef IS_INVALID_CHAR

# #endif /* not XML_MIN_SIZE */

# #ifdef XML_NS

static const struct normal_encoding big2_encoding_ns = [  # initializer list, now a list
    [ VTABLE, 2, 0,
    # #if XML_BYTE_ORDER == 21
    1,
    # #else
    0,
    # #endif
    ]
,
    from asciitab import *  # noqa: F403 (it is fine)
    from latin1tab import *  # noqa: F403 (it is fine)
,
def STANDARD_VTABLE(big2_):

    # #endif

    static const struct normal_encoding big2_encoding = [  # initializer list, now a list
        [ VTABLE, 2, 0,
        # #if XML_BYTE_ORDER == 21
        1,
        # #else
        0,
        # #endif
        ]
,
    BT_COLON = BT_NMSTRT
    from asciitab import *  # noqa: F403 (it is fine)
    # #undef BT_COLON
    from latin1tab import *  # noqa: F403 (it is fine)
,
def STANDARD_VTABLE(big2_):

    # #if XML_BYTE_ORDER != 12

    # #ifdef XML_NS

    static const struct normal_encoding internal_big2_encoding_ns = [  # initializer list, now a list
        ,
            from iasciitab import *  # noqa: F403 (it is fine)
            from latin1tab import *  # noqa: F403 (it is fine)
        ,
        def STANDARD_VTABLE(big2_):
            ]

    # #endif

    static const struct normal_encoding internal_big2_encoding = [  # initializer list, now a list
        ,
            BT_COLON = BT_NMSTRT
            from iasciitab import *  # noqa: F403 (it is fine)
            # #undef BT_COLON
            from latin1tab import *  # noqa: F403 (it is fine)
        ,
        def STANDARD_VTABLE(big2_):
            ]

    # #endif

    # #undef PREFIX

    static
def streqci(s1, s2) -> "int":
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        c1 = *s1 += 1
        c2 = *s2 += 1
        if ASCII_a <= c1 and c1 <= ASCII_z:
            c1 += ASCII_A - ASCII_a
        if ASCII_a <= c2 and c2 <= ASCII_z:
            c2 += ASCII_A - ASCII_a
        if c1 != c2:
            return 0
        if not c1:
            break
    return 1

static
def initUpdatePosition(enc, ptr, end, pos) -> None:
    normal_updatePosition(utf8_encoding.enc, ptr, end, pos)

static
def toAscii(enc, ptr, end) -> "int":
    buf = [None] * 1  # was char[1]
    p = buf
    XmlUtf8Convert(enc, ptr, end, p, p + 1)
    if p == buf:
        return -1
    else:
        return buf[0]

static
def isSpace(c) -> "int":
    match c:
        case 0x20:
            case 0xD:
                case 0xA:
                    case 0x9:
                        return 1
    return 0

# Return 1 if there's just optional white space
# or there's an S followed by name=val.
static
def parsePseudoAttribute(enc, ptr, end, namePtr, nameEndPtr, valPtr, nextTokPtr) -> "int":
    c: "int" = None
    open: "char" = None
    if ptr == end:
        *namePtr = 0
        return 1
    if not isSpace(toAscii(enc, ptr, end)):
        *nextTokPtr = ptr
        return 0
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        ptr += enc.minBytesPerChar
    if not (isSpace(toAscii(enc, ptr, end))): break  # end of do-while
    if ptr == end:
        *namePtr = 0
        return 1
    *namePtr = ptr
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        c = toAscii(enc, ptr, end)
        if c == -1:
            *nextTokPtr = ptr
            return 0
        if c == ASCII_EQUALS:
            *nameEndPtr = ptr
            break
        if isSpace(c):
            *nameEndPtr = ptr
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                ptr += enc.minBytesPerChar
            if not (isSpace(c = toAscii(enc, ptr, end))): break  # end of do-while
            if c != ASCII_EQUALS:
                *nextTokPtr = ptr
                return 0
            break
        ptr += enc.minBytesPerChar
    if ptr == *namePtr:
        *nextTokPtr = ptr
        return 0
    ptr += enc.minBytesPerChar
    c = toAscii(enc, ptr, end)
    while isSpace(c):
        ptr += enc.minBytesPerChar
        c = toAscii(enc, ptr, end)
    if c != ASCII_QUOT and c != ASCII_APOS:
        *nextTokPtr = ptr
        return 0
    open = c
    ptr += enc.minBytesPerChar
    *valPtr = ptr
    while True:  # was: for(;; ptr += enc->minBytesPerChar)  TODO(snake): figure out what this loop does
        c = toAscii(enc, ptr, end)
        if c == open:
            break
        if not (ASCII_a <= c and c <= ASCII_z) and not (ASCII_A <= c and c <= ASCII_Z) and not (ASCII_0 <= c and c <= ASCII_9) and c != ASCII_PERIOD and c != ASCII_MINUS and c != ASCII_UNDERSCORE:
            *nextTokPtr = ptr
            return 0
    *nextTokPtr = ptr + enc.minBytesPerChar
    return 1

KW_version = [  # initializer list, now a list
    ASCII_v, ASCII_e, ASCII_r, ASCII_s, ASCII_i, ASCII_o, ASCII_n, '\0',
    ]

KW_encoding = [  # initializer list, now a list
    ASCII_e, ASCII_n, ASCII_c, ASCII_o, ASCII_d, ASCII_i, ASCII_n, ASCII_g, '\0',
    ]

KW_standalone = [  # initializer list, now a list
    ASCII_s, ASCII_t, ASCII_a, ASCII_n, ASCII_d, ASCII_a, ASCII_l, ASCII_o, ASCII_n, ASCII_e, '\0',
    ]

KW_yes = [  # initializer list, now a list
    ASCII_y, ASCII_e, ASCII_s, '\0',
    ]

KW_no = [  # initializer list, now a list
    ASCII_n, ASCII_o, '\0',
    ]

static
def doParseXmlDecl(char, isGeneralTextEntity, enc, ptr, end, badPtr, versionPtr, versionEndPtr, encodingName, encoding, standalone) -> "int":
    val = 0
    name = 0
    nameEnd = 0
    ptr += 5 * enc.minBytesPerChar
    end -= 2 * enc.minBytesPerChar
    if not parsePseudoAttribute(enc, ptr, end, name, nameEnd, val, ptr) or not name:
        *badPtr = ptr
        return 0
    if not XmlNameMatchesAscii(enc, name, nameEnd, KW_version):
        if not isGeneralTextEntity:
            *badPtr = name
            return 0
    else:
        if versionPtr:
            *versionPtr = val
        if versionEndPtr:
            *versionEndPtr = ptr
        if not parsePseudoAttribute(enc, ptr, end, name, nameEnd, val, ptr):
            *badPtr = ptr
            return 0
        if not name:
            if isGeneralTextEntity:
                # a TextDecl must have an EncodingDecl
                *badPtr = ptr
                return 0
            return 1
    if XmlNameMatchesAscii(enc, name, nameEnd, KW_encoding):
        c = toAscii(enc, val, end)
        if not (ASCII_a <= c and c <= ASCII_z) and not (ASCII_A <= c and c <= ASCII_Z):
            *badPtr = val
            return 0
        if encodingName:
            *encodingName = val
        if encoding:
            *encoding = encodingFinder(enc, val, ptr - enc.minBytesPerChar)
        if not parsePseudoAttribute(enc, ptr, end, name, nameEnd, val, ptr):
            *badPtr = ptr
            return 0
        if not name:
            return 1
    if not XmlNameMatchesAscii(enc, name, nameEnd, KW_standalone) or isGeneralTextEntity:
        *badPtr = name
        return 0
    if XmlNameMatchesAscii(enc, val, ptr - enc.minBytesPerChar, KW_yes):
        if standalone:
            *standalone = 1
    elif XmlNameMatchesAscii(enc, val, ptr - enc.minBytesPerChar, KW_no):
        if standalone:
            *standalone = 0
    else:
        *badPtr = val
        return 0
    while isSpace(toAscii(enc, ptr, end)):
        ptr += enc.minBytesPerChar
    if ptr != end:
        *badPtr = ptr
        return 0
    return 1

static
def checkCharRefNumber(result) -> "int":
    match result >> 8:
        case 0xD8:
            case 0xD9: case 0xDA: case 0xDB:
                pass  # TODO(snake): port the rest of this
        case 0xDC:
            case 0xDD: case 0xDE: case 0xDF:
                pass  # TODO(snake): port the rest of this
        return -1
        case 0:
            if latin1_encoding.type[result] == BT_NONXML:
                return -1
        break
        case 0xFF:
            if result == 0xFFFE or result == 0xFFFF:
                return -1
        break
    return result

def XmlUtf8Encode(c, buf) -> "int":
    class AnonymousEnum5135(IntEnum):
        # minN is minimum legal resulting value for N byte sequence
        min2 = 0x80
        min3 = 0x800
        min4 = 0x10000

    if c < 0:
        return 0
    if c < min2:
        buf[0] = (c | UTF8_cval1)
        return 1
    if c < min3:
        buf[0] = ((c >> 6) | UTF8_cval2)
        buf[1] = ((c & 0x3f) | 0x80)
        return 2
    if c < min4:
        buf[0] = ((c >> 12) | UTF8_cval3)
        buf[1] = (((c >> 6) & 0x3f) | 0x80)
        buf[2] = ((c & 0x3f) | 0x80)
        return 3
    if c < 0x110000:
        buf[0] = ((c >> 18) | UTF8_cval4)
        buf[1] = (((c >> 12) & 0x3f) | 0x80)
        buf[2] = (((c >> 6) & 0x3f) | 0x80)
        buf[3] = ((c & 0x3f) | 0x80)
        return 4
    return 0

def XmlUtf16Encode(charNum, buf) -> "int":
    if charNum < 0:
        return 0
    if charNum < 0x10000:
        buf[0] = charNum
        return 1
    if charNum < 0x110000:
        charNum -= 0x10000
        buf[0] = (charNum >> 10) + 0xD800
        buf[1] = (charNum & 0x3FF) + 0xDC00
        return 2
    return 0

@dataclass  # was a struct
class unknown_encoding:
    struct normal_encoding normal
    def int(self, userData, p): ...
    self.userData: "void" = None
    self.utf16 = [None] * 256  # was short[256]
    char utf8[256][4]

def XmlSizeOfUnknownEncoding() -> "int":
    return len(struct unknown_encoding)

static
def unknown_isName(enc, p) -> "int":
    c = ((const struct unknown_encoding *)enc)
    .convert(((const struct unknown_encoding *)enc).userData, p)
    if c & ~0xFFFF:
        return 0
    return UCS2_GET_NAMING(namePages, c >> 8, c & 0xFF)

static
def unknown_isNmstrt(enc, p) -> "int":
    c = ((const struct unknown_encoding *)enc)
    .convert(((const struct unknown_encoding *)enc).userData, p)
    if c & ~0xFFFF:
        return 0
    return UCS2_GET_NAMING(nmstrtPages, c >> 8, c & 0xFF)

static
def unknown_isInvalid(enc, p) -> "int":
    c = ((const struct unknown_encoding *)enc)
    .convert(((const struct unknown_encoding *)enc).userData, p)
    return (c & ~0xFFFF) or checkCharRefNumber(c) < 0

static
def unknown_toUtf8(enc, fromP, fromLim, toP, toLim) -> None:
    buf = [None] * XML_UTF8_ENCODE_MAX  # was char[XML_UTF8_ENCODE_MAX]
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        utf8: "char" = None
        n: "int" = None
        if *fromP == fromLim:
            break
        utf8 = ((const struct unknown_encoding *)enc).utf8[(unsigned char)**fromP]
        n = *utf8 += 1
        if n == 0:
            c = ((const struct unknown_encoding *)enc)
            .convert(((const struct unknown_encoding *)enc).userData, *fromP)
            n = XmlUtf8Encode(c, buf)
            if n > toLim - *toP:
                break
            utf8 = buf
            *fromP += ((const struct normal_encoding *)enc).type[(unsigned char)**fromP]
            - (BT_LEAD2 - 2)
        else:
            if n > toLim - *toP:
                break
            (*fromP)++
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            *(*toP)++ = *utf8 += 1
        if not (n -= 1 != 0): break  # end of do-while

static
def unknown_toUtf16(enc, fromP, fromLim, toP, toLim) -> None:
    while *fromP != fromLim and *toP != toLim:
        c: "short" = None
        = ((const struct unknown_encoding *)enc).utf16[(unsigned char)**fromP]
        if c == 0:
            c = ((const struct unknown_encoding *)enc)
            .convert(((const struct unknown_encoding *)enc).userData, *fromP)
            *fromP += ((const struct normal_encoding *)enc).type[(unsigned char)**fromP]
            - (BT_LEAD2 - 2)
        else:
            (*fromP)++
        *(*toP)++ = c

ENCODING *
def XmlInitUnknownEncoding(mem, table, p, userData):
    i: "int" = None
    struct unknown_encoding *e = mem
    for i in range(0, len(struct normal_encoding)):
        (mem)[i] = ((char *)&latin1_encoding)[i]
    for i in range(0, 128):
        if latin1_encoding.type[i] != BT_OTHER and latin1_encoding.type[i] != BT_NONXML and table[i] != i:
            return 0
    for i in range(0, 256):
        c = table[i]
        if c == -1:
            e.normal.type[i] = BT_MALFORM
            # This shouldn't really get used.
            e.utf16[i] = 0xFFFF
            e.utf8[i][0] = 1
            e.utf8[i][1] = 0
        elif c < 0:
            if c < -4:
                return 0
            e.normal.type[i] = BT_LEAD2 - (c + 2)
            e.utf8[i][0] = 0
            e.utf16[i] = 0
        elif c < 0x80:
            if latin1_encoding.type[c] != BT_OTHER and latin1_encoding.type[c] != BT_NONXML and c != i:
                return 0
            e.normal.type[i] = latin1_encoding.type[c]
            e.utf8[i][0] = 1
            e.utf8[i][1] = c
            e.utf16[i] = c == 0 ? 0xFFFF : c
        elif checkCharRefNumber(c) < 0:
            e.normal.type[i] = BT_NONXML
            # This shouldn't really get used.
            e.utf16[i] = 0xFFFF
            e.utf8[i][0] = 1
            e.utf8[i][1] = 0
        else:
            if c > 0xFFFF:
                return 0
            if UCS2_GET_NAMING(nmstrtPages, c >> 8, c & 0xff):
                e.normal.type[i] = BT_NMSTRT
            elif UCS2_GET_NAMING(namePages, c >> 8, c & 0xff):
                e.normal.type[i] = BT_NAME
            else:
                e.normal.type[i] = BT_OTHER
            e.utf8[i][0] = XmlUtf8Encode(c, e.utf8[i] + 1)
            e.utf16[i] = c
    e.userData = userData
    e.convert = convert
    if convert:
        e.normal.isName2 = unknown_isName
        e.normal.isName3 = unknown_isName
        e.normal.isName4 = unknown_isName
        e.normal.isNmstrt2 = unknown_isNmstrt
        e.normal.isNmstrt3 = unknown_isNmstrt
        e.normal.isNmstrt4 = unknown_isNmstrt
        e.normal.isInvalid2 = unknown_isInvalid
        e.normal.isInvalid3 = unknown_isInvalid
        e.normal.isInvalid4 = unknown_isInvalid
    e.normal.enc.utf8Convert = unknown_toUtf8
    e.normal.enc.utf16Convert = unknown_toUtf16
    return &(e.normal.enc)

# If this enumeration is changed, getEncodingIndex and encodings
# must also be changed.
class AnonymousEnum1634(IntEnum):
    UNKNOWN_ENC = -1
    ISO_8859_1_ENC = 0
    US_ASCII_ENC = auto()
    UTF_8_ENC = auto()
    UTF_16_ENC = auto()
    UTF_16BE_ENC = auto()
    UTF_16LE_ENC = auto()
    # must match encodingNames up to here
    NO_ENC = auto()

KW_ISO_8859_1 = [  # initializer list, now a list
    ASCII_I, ASCII_S, ASCII_O, ASCII_MINUS, ASCII_8, ASCII_8, ASCII_5, ASCII_9, ASCII_MINUS, ASCII_1, '\0',
    ]
KW_US_ASCII = [  # initializer list, now a list
    ASCII_U, ASCII_S, ASCII_MINUS, ASCII_A, ASCII_S, ASCII_C, ASCII_I, ASCII_I, '\0',
    ]
KW_UTF_8 = [  # initializer list, now a list
    ASCII_U, ASCII_T, ASCII_F, ASCII_MINUS, ASCII_8, '\0',
    ]
KW_UTF_16 = [  # initializer list, now a list
    ASCII_U, ASCII_T, ASCII_F, ASCII_MINUS, ASCII_1, ASCII_6, '\0',
    ]
KW_UTF_16BE = [  # initializer list, now a list
    ASCII_U, ASCII_T, ASCII_F, ASCII_MINUS, ASCII_1, ASCII_6, ASCII_B, ASCII_E, '\0',
    ]
KW_UTF_16LE = [  # initializer list, now a list
    ASCII_U, ASCII_T, ASCII_F, ASCII_MINUS, ASCII_1, ASCII_6, ASCII_L, ASCII_E, '\0',
    ]

static
def getEncodingIndex(name) -> "int":
    encodingNames = [  # initializer list, now a list
        KW_ISO_8859_1,
        KW_US_ASCII,
        KW_UTF_8,
        KW_UTF_16,
        KW_UTF_16BE,
        KW_UTF_16LE,
        ]
    i: "int" = None
    if name == 0:
        return NO_ENC
    for i in range(0, (len(encodingNames)/len(encodingNames[0]))):
        if streqci(name, encodingNames[i]):
            return i
    return UNKNOWN_ENC

# For binary compatibility, we store the index of the encoding specified
# at initialization in the isUtf16 member.

INIT_ENC_INDEX = lambda enc: ((enc).initEnc.isUtf16)
SET_INIT_ENC_INDEX = lambda enc, i: ((enc).initEnc.isUtf16 = i)

# This is what detects the encoding.
# encodingTable maps from encoding indices to encodings;
# INIT_ENC_INDEX(enc) is the index of the external (protocol) specified encoding;
# state is XML_CONTENT_STATE if we're parsing an external text entity,
# and XML_PROLOG_STATE otherwise.


static
def initScan(encodingTable, enc, state, ptr, end, nextTokPtr) -> "int":
    encPtr: "ENCODING" = None

    if ptr == end:
        return XML_TOK_NONE
    encPtr = enc.encPtr
    if ptr + 1 == end:
        # only a single byte available for auto-detection
        # #ifndef XML_DTD /* FIXME */
        # a well-formed document entity must have more than one byte
        if state != XML_CONTENT_STATE:
            return XML_TOK_PARTIAL
        # #endif
        # so we're parsing an external text entity...
        # if UTF-16 was externally specified, then we need at least 2 bytes
        match INIT_ENC_INDEX(enc):
            case UTF_16_ENC:
                case UTF_16LE_ENC:
                    case UTF_16BE_ENC:
                        return XML_TOK_PARTIAL
        match (unsigned char)*ptr:
            case 0xFE:
                case 0xFF:
                    case 0xEF:
                        /* possibly first byte of UTF-8 BOM */
            if INIT_ENC_INDEX(enc) == ISO_8859_1_ENC and state == XML_CONTENT_STATE:
                break
            # fall through
            case 0x00:
                case 0x3C:
                    return XML_TOK_PARTIAL
    else:
        match (ptr[0] << 8) | ptr[1]:
            case 0xFEFF:
                if INIT_ENC_INDEX(enc) == ISO_8859_1_ENC and state == XML_CONTENT_STATE:
                    break
            *nextTokPtr = ptr + 2
            *encPtr = encodingTable[UTF_16BE_ENC]
            return XML_TOK_BOM
            # 00 3C is handled in the default case
            case 0x3C00:
                if (INIT_ENC_INDEX(enc) == UTF_16BE_ENC or INIT_ENC_INDEX(enc) == UTF_16_ENC) and state == XML_CONTENT_STATE:
                    break
            *encPtr = encodingTable[UTF_16LE_ENC]
            return XmlTok(*encPtr, state, ptr, end, nextTokPtr)
            case 0xFFFE:
                if INIT_ENC_INDEX(enc) == ISO_8859_1_ENC and state == XML_CONTENT_STATE:
                    break
            *nextTokPtr = ptr + 2
            *encPtr = encodingTable[UTF_16LE_ENC]
            return XML_TOK_BOM
            case 0xEFBB:
                # Maybe a UTF-8 BOM (EF BB BF)
                # If there's an explicitly specified (external) encoding
                # of ISO-8859-1 or some flavour of UTF-16
                # and this is an external text entity,
                # don't look for the BOM,
                # because it might be a legal data.
                if state == XML_CONTENT_STATE:
                    e = INIT_ENC_INDEX(enc)
                    if e == ISO_8859_1_ENC or e == UTF_16BE_ENC or e == UTF_16LE_ENC or e == UTF_16_ENC:
                        break
            if ptr + 2 == end:
                return XML_TOK_PARTIAL
            if ptr[2] == 0xBF:
                *nextTokPtr = ptr + 3
                *encPtr = encodingTable[UTF_8_ENC]
                return XML_TOK_BOM
            break
            case _:
                if ptr[0] == '\0':
                    # 0 isn't a legal data character. Furthermore a document entity can only
                    # start with ASCII characters.  So the only way this can fail to be big-endian
                    # UTF-16 if it it's an external parsed general entity that's labelled as
                    # UTF-16LE.
                    if state == XML_CONTENT_STATE and INIT_ENC_INDEX(enc) == UTF_16LE_ENC:
                        break
                    *encPtr = encodingTable[UTF_16BE_ENC]
                    return XmlTok(*encPtr, state, ptr, end, nextTokPtr)
            elif ptr[1] == '\0':
                # We could recover here in the case:
                # - parsing an external entity
                # - second byte is 0
                # - no externally specified encoding
                # - no encoding declaration
                # by assuming UTF-16LE.  But we don't, because this would mean when
                # presented just with a single byte, we couldn't reliably determine
                # whether we needed further bytes.
                if state == XML_CONTENT_STATE:
                    break
                *encPtr = encodingTable[UTF_16LE_ENC]
                return XmlTok(*encPtr, state, ptr, end, nextTokPtr)
            break
    *encPtr = encodingTable[INIT_ENC_INDEX(enc)]
    return XmlTok(*encPtr, state, ptr, end, nextTokPtr)


NS = lambda x: x
ns = lambda x: x
from xmltok_ns import *  # noqa: F403 (it is fine)
# #undef NS
# #undef ns

# #ifdef XML_NS

NS = lambda x: x ## NS
ns = lambda x: x ## _ns

from xmltok_ns import *  # noqa: F403 (it is fine)

# #undef NS
# #undef ns

ENCODING *
def XmlInitUnknownEncodingNS(mem, table, p, userData):
    enc = XmlInitUnknownEncoding(mem, table, convert, userData)
    if enc:
        ((struct normal_encoding *)enc).type[ASCII_COLON] = BT_COLON
    return enc

# #endif /* XML_NS */
