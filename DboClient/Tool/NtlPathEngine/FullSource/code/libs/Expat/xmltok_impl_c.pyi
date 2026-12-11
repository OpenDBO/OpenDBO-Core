# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Expat/xmltok_impl_c.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Expat/xmltok_impl_c.h` (1661 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Copyright (c) 1998, 1999 Thai Open Source Software Center Ltd
# See the file COPYING for copying permission.

# #ifndef IS_INVALID_CHAR  (preprocessor? i barely know her)
IS_INVALID_CHAR = lambda enc, ptr, n: (0)
# #endif

INVALID_LEAD_CASE = lambda n, ptr, nextTokPtr: case BT_LEAD ## n: if (end - ptr < n) return XML_TOK_PARTIAL_CHAR; if (IS_INVALID_CHAR(enc, ptr, n)) { *(nextTokPtr) = (ptr); return XML_TOK_INVALID; } ptr += n; break;

INVALID_CASES = lambda ptr, nextTokPtr: INVALID_LEAD_CASE(2, ptr, nextTokPtr) INVALID_LEAD_CASE(3, ptr, nextTokPtr) INVALID_LEAD_CASE(4, ptr, nextTokPtr) case BT_NONXML: case BT_MALFORM: case BT_TRAIL: *(nextTokPtr) = (ptr); return XML_TOK_INVALID;

CHECK_NAME_CASE = lambda n, enc, ptr, end, nextTokPtr: case BT_LEAD ## n: if (end - ptr < n) return XML_TOK_PARTIAL_CHAR; if (not IS_NAME_CHAR(enc, ptr, n)) { *nextTokPtr = ptr; return XML_TOK_INVALID; } ptr += n; break;

CHECK_NAME_CASES = lambda enc, ptr, end, nextTokPtr: case BT_NONASCII: if (not IS_NAME_CHAR_MINBPC(enc, ptr)) { *nextTokPtr = ptr; return XML_TOK_INVALID; } case BT_NMSTRT: case BT_HEX: case BT_DIGIT: case BT_NAME: case BT_MINUS: ptr += MINBPC(enc); break; CHECK_NAME_CASE(2, enc, ptr, end, nextTokPtr) CHECK_NAME_CASE(3, enc, ptr, end, nextTokPtr) CHECK_NAME_CASE(4, enc, ptr, end, nextTokPtr)

CHECK_NMSTRT_CASE = lambda n, enc, ptr, end, nextTokPtr: case BT_LEAD ## n: if (end - ptr < n) return XML_TOK_PARTIAL_CHAR; if (not IS_NMSTRT_CHAR(enc, ptr, n)) { *nextTokPtr = ptr; return XML_TOK_INVALID; } ptr += n; break;

CHECK_NMSTRT_CASES = lambda enc, ptr, end, nextTokPtr: case BT_NONASCII: if (not IS_NMSTRT_CHAR_MINBPC(enc, ptr)) { *nextTokPtr = ptr; return XML_TOK_INVALID; } case BT_NMSTRT: case BT_HEX: ptr += MINBPC(enc); break; CHECK_NMSTRT_CASE(2, enc, ptr, end, nextTokPtr) CHECK_NMSTRT_CASE(3, enc, ptr, end, nextTokPtr) CHECK_NMSTRT_CASE(4, enc, ptr, end, nextTokPtr)

# #ifndef PREFIX
PREFIX = lambda ident: ident
# #endif

# ptr points to character following "<!-"

static
def PREFIX(enc, ptr, end, nextTokPtr) -> "int":
    if ptr != end:
        if not CHAR_MATCHES(enc, ptr, ASCII_MINUS):
            *nextTokPtr = ptr
            return XML_TOK_INVALID
        ptr += MINBPC(enc)
        while ptr != end:
            match BYTE_TYPE(enc, ptr):
                def INVALID_CASES(ptr, nextTokPtr):
                    case BT_MINUS:
                        if (ptr += MINBPC(enc)) == end:
                            return XML_TOK_PARTIAL
                if CHAR_MATCHES(enc, ptr, ASCII_MINUS):
                    if (ptr += MINBPC(enc)) == end:
                        return XML_TOK_PARTIAL
                    if not CHAR_MATCHES(enc, ptr, ASCII_GT):
                        *nextTokPtr = ptr
                        return XML_TOK_INVALID
                    *nextTokPtr = ptr + MINBPC(enc)
                    return XML_TOK_COMMENT
                break
                case _:
                    ptr += MINBPC(enc)
                break
    return XML_TOK_PARTIAL

# ptr points to character following "<!"

static
def PREFIX(enc, ptr, end, nextTokPtr) -> "int":
    if ptr == end:
        return XML_TOK_PARTIAL
    match BYTE_TYPE(enc, ptr):
        case BT_MINUS:
            return PREFIX(enc, ptr + MINBPC(enc), end, nextTokPtr)
        case BT_LSQB:
            *nextTokPtr = ptr + MINBPC(enc)
        return XML_TOK_COND_SECT_OPEN
        case BT_NMSTRT:
            case BT_HEX:
                ptr += MINBPC(enc)
        break
        case _:
            *nextTokPtr = ptr
        return XML_TOK_INVALID
    while ptr != end:
        match BYTE_TYPE(enc, ptr):
            case BT_PERCNT:
                if ptr + MINBPC(enc) == end:
                    return XML_TOK_PARTIAL
            # don't allow <!ENTITY% foo "whatever">
            match BYTE_TYPE(enc, ptr + MINBPC(enc)):
                case BT_S:
                    case BT_CR: case BT_LF: case BT_PERCNT:
                        pass  # TODO(snake): port the rest of this
                *nextTokPtr = ptr
                return XML_TOK_INVALID
            # fall through
            case BT_S:
                case BT_CR: case BT_LF:
                    pass  # TODO(snake): port the rest of this
            *nextTokPtr = ptr
            return XML_TOK_DECL_OPEN
            case BT_NMSTRT:
                case BT_HEX:
                    ptr += MINBPC(enc)
            break
            case _:
                *nextTokPtr = ptr
            return XML_TOK_INVALID
    return XML_TOK_PARTIAL

static
def PREFIX(enc, ptr, end, tokPtr) -> "int":
    upper = 0
    *tokPtr = XML_TOK_PI
    if end - ptr != MINBPC(enc)*3:
        return 1
    match BYTE_TO_ASCII(enc, ptr):
        case ASCII_x:
            break
        case ASCII_X:
            upper = 1
        break
        case _:
            return 1
    ptr += MINBPC(enc)
    match BYTE_TO_ASCII(enc, ptr):
        case ASCII_m:
            break
        case ASCII_M:
            upper = 1
        break
        case _:
            return 1
    ptr += MINBPC(enc)
    match BYTE_TO_ASCII(enc, ptr):
        case ASCII_l:
            break
        case ASCII_L:
            upper = 1
        break
        case _:
            return 1
    if upper:
        return 0
    *tokPtr = XML_TOK_XML_DECL
    return 1

# ptr points to character following "<?"

static
def PREFIX(enc, ptr, end, nextTokPtr) -> "int":
    tok: "int" = None
    target = ptr
    if ptr == end:
        return XML_TOK_PARTIAL
    match BYTE_TYPE(enc, ptr):
        def CHECK_NMSTRT_CASES(enc, ptr, end, nextTokPtr):
            case _:
                *nextTokPtr = ptr
        return XML_TOK_INVALID
    while ptr != end:
        match BYTE_TYPE(enc, ptr):
            def CHECK_NAME_CASES(enc, ptr, end, nextTokPtr):
                case BT_S:
                    case BT_CR: case BT_LF:
                        pass  # TODO(snake): port the rest of this
            if not PREFIX(enc, target, ptr, tok):
                *nextTokPtr = ptr
                return XML_TOK_INVALID
            ptr += MINBPC(enc)
            while ptr != end:
                match BYTE_TYPE(enc, ptr):
                    def INVALID_CASES(ptr, nextTokPtr):
                        case BT_QUEST:
                            ptr += MINBPC(enc)
                    if ptr == end:
                        return XML_TOK_PARTIAL
                    if CHAR_MATCHES(enc, ptr, ASCII_GT):
                        *nextTokPtr = ptr + MINBPC(enc)
                        return tok
                    break
                    case _:
                        ptr += MINBPC(enc)
                    break
            return XML_TOK_PARTIAL
            case BT_QUEST:
                if not PREFIX(enc, target, ptr, tok):
                    *nextTokPtr = ptr
                    return XML_TOK_INVALID
            ptr += MINBPC(enc)
            if ptr == end:
                return XML_TOK_PARTIAL
            if CHAR_MATCHES(enc, ptr, ASCII_GT):
                *nextTokPtr = ptr + MINBPC(enc)
                return tok
            # fall through
            case _:
                *nextTokPtr = ptr
            return XML_TOK_INVALID
    return XML_TOK_PARTIAL


static
def PREFIX(enc, ptr, end, nextTokPtr) -> "int":
    CDATA_LSQB = [ ASCII_C, ASCII_D, ASCII_A, ASCII_T, ASCII_A, ASCII_LSQB ]
    i: "int" = None
    # CDATA[
    if end - ptr < 6 * MINBPC(enc):
        return XML_TOK_PARTIAL
    while True:  # was: for(i = 0; i < 6; i++, ptr += MINBPC(enc))  TODO(snake): figure out what this loop does
        if not CHAR_MATCHES(enc, ptr, CDATA_LSQB[i]):
            *nextTokPtr = ptr
            return XML_TOK_INVALID
    *nextTokPtr = ptr
    return XML_TOK_CDATA_SECT_OPEN

static
def PREFIX(enc, ptr, end, nextTokPtr) -> "int":
    if ptr == end:
        return XML_TOK_NONE
    if MINBPC(enc) > 1:
        n = end - ptr
        if n & (MINBPC(enc) - 1):
            n &= ~(MINBPC(enc) - 1)
            if n == 0:
                return XML_TOK_PARTIAL
            end = ptr + n
    match BYTE_TYPE(enc, ptr):
        case BT_RSQB:
            ptr += MINBPC(enc)
        if ptr == end:
            return XML_TOK_PARTIAL
        if not CHAR_MATCHES(enc, ptr, ASCII_RSQB):
            break
        ptr += MINBPC(enc)
        if ptr == end:
            return XML_TOK_PARTIAL
        if not CHAR_MATCHES(enc, ptr, ASCII_GT):
            ptr -= MINBPC(enc)
            break
        *nextTokPtr = ptr + MINBPC(enc)
        return XML_TOK_CDATA_SECT_CLOSE
        case BT_CR:
            ptr += MINBPC(enc)
        if ptr == end:
            return XML_TOK_PARTIAL
        if BYTE_TYPE(enc, ptr) == BT_LF:
            ptr += MINBPC(enc)
        *nextTokPtr = ptr
        return XML_TOK_DATA_NEWLINE
        case BT_LF:
            *nextTokPtr = ptr + MINBPC(enc)
        return XML_TOK_DATA_NEWLINE
        def INVALID_CASES(ptr, nextTokPtr):
            case _:
                ptr += MINBPC(enc)
        break
    while ptr != end:
        match BYTE_TYPE(enc, ptr):
            LEAD_CASE = lambda n: case BT_LEAD ## n: if (end - ptr < n or IS_INVALID_CHAR(enc, ptr, n)) { *nextTokPtr = ptr; return XML_TOK_DATA_CHARS; } ptr += n; break;
            def LEAD_CASE(LEAD_CASE):
                # #undef LEAD_CASE
                case BT_NONXML:
                    case BT_MALFORM:
                        case BT_TRAIL:
                            case BT_CR:
                                case BT_LF:
                                    case BT_RSQB:
                                        *nextTokPtr = ptr
            return XML_TOK_DATA_CHARS
            case _:
                ptr += MINBPC(enc)
            break
    *nextTokPtr = ptr
    return XML_TOK_DATA_CHARS

# ptr points to character following "</"

static
def PREFIX(enc, ptr, end, nextTokPtr) -> "int":
    if ptr == end:
        return XML_TOK_PARTIAL
    match BYTE_TYPE(enc, ptr):
        def CHECK_NMSTRT_CASES(enc, ptr, end, nextTokPtr):
            case _:
                *nextTokPtr = ptr
        return XML_TOK_INVALID
    while ptr != end:
        match BYTE_TYPE(enc, ptr):
            def CHECK_NAME_CASES(enc, ptr, end, nextTokPtr):
                case BT_S:
                    case BT_CR: case BT_LF:
                        pass  # TODO(snake): port the rest of this
            while True:  # was: for(ptr += MINBPC(enc); ptr != end; ptr += MINBPC(enc))  TODO(snake): figure out what this loop does
                match BYTE_TYPE(enc, ptr):
                    case BT_S:
                        case BT_CR: case BT_LF:
                            pass  # TODO(snake): port the rest of this
                    break
                    case BT_GT:
                        *nextTokPtr = ptr + MINBPC(enc)
                    return XML_TOK_END_TAG
                    case _:
                        *nextTokPtr = ptr
                    return XML_TOK_INVALID
            return XML_TOK_PARTIAL
            # #ifdef XML_NS
            case BT_COLON:
                # no need to check qname syntax here, since end-tag must match exactly
                ptr += MINBPC(enc)
            break
            # #endif
            case BT_GT:
                *nextTokPtr = ptr + MINBPC(enc)
            return XML_TOK_END_TAG
            case _:
                *nextTokPtr = ptr
            return XML_TOK_INVALID
    return XML_TOK_PARTIAL

# ptr points to character following "&#X"

static
def PREFIX(enc, ptr, end, nextTokPtr) -> "int":
    if ptr != end:
        match BYTE_TYPE(enc, ptr):
            case BT_DIGIT:
                case BT_HEX:
                    break
            case _:
                *nextTokPtr = ptr
            return XML_TOK_INVALID
        while True:  # was: for(ptr += MINBPC(enc); ptr != end; ptr += MINBPC(enc))  TODO(snake): figure out what this loop does
            match BYTE_TYPE(enc, ptr):
                case BT_DIGIT:
                    case BT_HEX:
                        break
                case BT_SEMI:
                    *nextTokPtr = ptr + MINBPC(enc)
                return XML_TOK_CHAR_REF
                case _:
                    *nextTokPtr = ptr
                return XML_TOK_INVALID
    return XML_TOK_PARTIAL

# ptr points to character following "&#"

static
def PREFIX(enc, ptr, end, nextTokPtr) -> "int":
    if ptr != end:
        if CHAR_MATCHES(enc, ptr, ASCII_x):
            return PREFIX(enc, ptr + MINBPC(enc), end, nextTokPtr)
        match BYTE_TYPE(enc, ptr):
            case BT_DIGIT:
                break
            case _:
                *nextTokPtr = ptr
            return XML_TOK_INVALID
        while True:  # was: for(ptr += MINBPC(enc); ptr != end; ptr += MINBPC(enc))  TODO(snake): figure out what this loop does
            match BYTE_TYPE(enc, ptr):
                case BT_DIGIT:
                    break
                case BT_SEMI:
                    *nextTokPtr = ptr + MINBPC(enc)
                return XML_TOK_CHAR_REF
                case _:
                    *nextTokPtr = ptr
                return XML_TOK_INVALID
    return XML_TOK_PARTIAL

# ptr points to character following "&"

static
def PREFIX(enc, ptr, end, nextTokPtr) -> "int":
    if ptr == end:
        return XML_TOK_PARTIAL
    match BYTE_TYPE(enc, ptr):
        def CHECK_NMSTRT_CASES(enc, ptr, end, nextTokPtr):
            case BT_NUM:
                return PREFIX(enc, ptr + MINBPC(enc), end, nextTokPtr)
        case _:
            *nextTokPtr = ptr
        return XML_TOK_INVALID
    while ptr != end:
        match BYTE_TYPE(enc, ptr):
            def CHECK_NAME_CASES(enc, ptr, end, nextTokPtr):
                case BT_SEMI:
                    *nextTokPtr = ptr + MINBPC(enc)
            return XML_TOK_ENTITY_REF
            case _:
                *nextTokPtr = ptr
            return XML_TOK_INVALID
    return XML_TOK_PARTIAL

# ptr points to character following first character of attribute name

static
def PREFIX(enc, ptr, end, nextTokPtr) -> "int":
    # #ifdef XML_NS
    hadColon = 0
    # #endif
    while ptr != end:
        match BYTE_TYPE(enc, ptr):
            def CHECK_NAME_CASES(enc, ptr, end, nextTokPtr):
                # #ifdef XML_NS
                case BT_COLON:
                    if hadColon:
                        *nextTokPtr = ptr
                        return XML_TOK_INVALID
            hadColon = 1
            ptr += MINBPC(enc)
            if ptr == end:
                return XML_TOK_PARTIAL
            match BYTE_TYPE(enc, ptr):
                def CHECK_NMSTRT_CASES(enc, ptr, end, nextTokPtr):
                    case _:
                        *nextTokPtr = ptr
                return XML_TOK_INVALID
            break
            # #endif
            case BT_S:
                case BT_CR: case BT_LF:
                    pass  # TODO(snake): port the rest of this
            while True:  # was: for(;;)  TODO(snake): figure out what this loop does
                t: "int" = None

                ptr += MINBPC(enc)
                if ptr == end:
                    return XML_TOK_PARTIAL
                t = BYTE_TYPE(enc, ptr)
                if t == BT_EQUALS:
                    break
                match t:
                    case BT_S:
                        case BT_LF:
                            case BT_CR:
                                break
                    case _:
                        *nextTokPtr = ptr
                    return XML_TOK_INVALID
            # fall through
            case BT_EQUALS:
                open: "int" = None
                # #ifdef XML_NS
                hadColon = 0
                # #endif
                while True:  # was: for(;;)  TODO(snake): figure out what this loop does

                    ptr += MINBPC(enc)
                    if ptr == end:
                        return XML_TOK_PARTIAL
                    open = BYTE_TYPE(enc, ptr)
                    if open == BT_QUOT or open == BT_APOS:
                        break
                    match open:
                        case BT_S:
                            case BT_LF:
                                case BT_CR:
                                    break
                        case _:
                            *nextTokPtr = ptr
                        return XML_TOK_INVALID
                ptr += MINBPC(enc)
                # in attribute value
                while True:  # was: for(;;)  TODO(snake): figure out what this loop does
                    t: "int" = None
                    if ptr == end:
                        return XML_TOK_PARTIAL
                    t = BYTE_TYPE(enc, ptr)
                    if t == open:
                        break
                    match t:
                        def INVALID_CASES(ptr, nextTokPtr):
                            case BT_AMP:
                                tok = PREFIX(enc, ptr + MINBPC(enc), end, ptr)
                                if tok <= 0:
                                    if tok == XML_TOK_INVALID:
                                        *nextTokPtr = ptr
                                    return tok
                                break
                        case BT_LT:
                            *nextTokPtr = ptr
                        return XML_TOK_INVALID
                        case _:
                            ptr += MINBPC(enc)
                        break
                ptr += MINBPC(enc)
                if ptr == end:
                    return XML_TOK_PARTIAL
                match BYTE_TYPE(enc, ptr):
                    case BT_S:
                        case BT_CR:
                            case BT_LF:
                                break
                    case BT_SOL:
                        raise GotoError('sol')  # python does not do goto. we are sorry.
                    case BT_GT:
                        raise GotoError('gt')  # python does not do goto. we are sorry.
                    case _:
                        *nextTokPtr = ptr
                    return XML_TOK_INVALID
                # ptr points to closing quote
                while True:  # was: for(;;)  TODO(snake): figure out what this loop does
                    ptr += MINBPC(enc)
                    if ptr == end:
                        return XML_TOK_PARTIAL
                    match BYTE_TYPE(enc, ptr):
                        def CHECK_NMSTRT_CASES(enc, ptr, end, nextTokPtr):
                            case BT_S:
                                case BT_CR: case BT_LF:
                                    pass  # TODO(snake): port the rest of this
                        continue
                        case BT_GT:
                            gt:
                                pass  # TODO(snake): port the rest of this
                        *nextTokPtr = ptr + MINBPC(enc)
                        return XML_TOK_START_TAG_WITH_ATTS
                        case BT_SOL:
                            sol:
                                pass  # TODO(snake): port the rest of this
                        ptr += MINBPC(enc)
                        if ptr == end:
                            return XML_TOK_PARTIAL
                        if not CHAR_MATCHES(enc, ptr, ASCII_GT):
                            *nextTokPtr = ptr
                            return XML_TOK_INVALID
                        *nextTokPtr = ptr + MINBPC(enc)
                        return XML_TOK_EMPTY_ELEMENT_WITH_ATTS
                        case _:
                            *nextTokPtr = ptr
                        return XML_TOK_INVALID
                    break
                break
            case _:
                *nextTokPtr = ptr
            return XML_TOK_INVALID
    return XML_TOK_PARTIAL

# ptr points to character following "<"

static
def PREFIX(enc, ptr, end, nextTokPtr) -> "int":
    # #ifdef XML_NS
    hadColon: "int" = None
    # #endif
    if ptr == end:
        return XML_TOK_PARTIAL
    match BYTE_TYPE(enc, ptr):
        def CHECK_NMSTRT_CASES(enc, ptr, end, nextTokPtr):
            case BT_EXCL:
                if (ptr += MINBPC(enc)) == end:
                    return XML_TOK_PARTIAL
        match BYTE_TYPE(enc, ptr):
            case BT_MINUS:
                return PREFIX(enc, ptr + MINBPC(enc), end, nextTokPtr)
            case BT_LSQB:
                return PREFIX(enc, ptr + MINBPC(enc), end, nextTokPtr)
        *nextTokPtr = ptr
        return XML_TOK_INVALID
        case BT_QUEST:
            return PREFIX(enc, ptr + MINBPC(enc), end, nextTokPtr)
        case BT_SOL:
            return PREFIX(enc, ptr + MINBPC(enc), end, nextTokPtr)
        case _:
            *nextTokPtr = ptr
        return XML_TOK_INVALID
    # #ifdef XML_NS
    hadColon = 0
    # #endif
    # we have a start-tag
    while ptr != end:
        match BYTE_TYPE(enc, ptr):
            def CHECK_NAME_CASES(enc, ptr, end, nextTokPtr):
                # #ifdef XML_NS
                case BT_COLON:
                    if hadColon:
                        *nextTokPtr = ptr
                        return XML_TOK_INVALID
            hadColon = 1
            ptr += MINBPC(enc)
            if ptr == end:
                return XML_TOK_PARTIAL
            match BYTE_TYPE(enc, ptr):
                def CHECK_NMSTRT_CASES(enc, ptr, end, nextTokPtr):
                    case _:
                        *nextTokPtr = ptr
                return XML_TOK_INVALID
            break
            # #endif
            case BT_S:
                case BT_CR: case BT_LF:
                    pass  # TODO(snake): port the rest of this
                ptr += MINBPC(enc)
                while ptr != end:
                    match BYTE_TYPE(enc, ptr):
                        def CHECK_NMSTRT_CASES(enc, ptr, end, nextTokPtr):
                            case BT_GT:
                                raise GotoError('gt')  # python does not do goto. we are sorry.
                        case BT_SOL:
                            raise GotoError('sol')  # python does not do goto. we are sorry.
                        case BT_S:
                            case BT_CR: case BT_LF:
                                pass  # TODO(snake): port the rest of this
                        ptr += MINBPC(enc)
                        continue
                        case _:
                            *nextTokPtr = ptr
                        return XML_TOK_INVALID
                    return PREFIX(enc, ptr, end, nextTokPtr)
                return XML_TOK_PARTIAL
            case BT_GT:
                gt:
                    pass  # TODO(snake): port the rest of this
            *nextTokPtr = ptr + MINBPC(enc)
            return XML_TOK_START_TAG_NO_ATTS
            case BT_SOL:
                sol:
                    pass  # TODO(snake): port the rest of this
            ptr += MINBPC(enc)
            if ptr == end:
                return XML_TOK_PARTIAL
            if not CHAR_MATCHES(enc, ptr, ASCII_GT):
                *nextTokPtr = ptr
                return XML_TOK_INVALID
            *nextTokPtr = ptr + MINBPC(enc)
            return XML_TOK_EMPTY_ELEMENT_NO_ATTS
            case _:
                *nextTokPtr = ptr
            return XML_TOK_INVALID
    return XML_TOK_PARTIAL

static
def PREFIX(enc, ptr, end, nextTokPtr) -> "int":
    if ptr == end:
        return XML_TOK_NONE
    if MINBPC(enc) > 1:
        n = end - ptr
        if n & (MINBPC(enc) - 1):
            n &= ~(MINBPC(enc) - 1)
            if n == 0:
                return XML_TOK_PARTIAL
            end = ptr + n
    match BYTE_TYPE(enc, ptr):
        case BT_LT:
            return PREFIX(enc, ptr + MINBPC(enc), end, nextTokPtr)
        case BT_AMP:
            return PREFIX(enc, ptr + MINBPC(enc), end, nextTokPtr)
        case BT_CR:
            ptr += MINBPC(enc)
        if ptr == end:
            return XML_TOK_TRAILING_CR
        if BYTE_TYPE(enc, ptr) == BT_LF:
            ptr += MINBPC(enc)
        *nextTokPtr = ptr
        return XML_TOK_DATA_NEWLINE
        case BT_LF:
            *nextTokPtr = ptr + MINBPC(enc)
        return XML_TOK_DATA_NEWLINE
        case BT_RSQB:
            ptr += MINBPC(enc)
        if ptr == end:
            return XML_TOK_TRAILING_RSQB
        if not CHAR_MATCHES(enc, ptr, ASCII_RSQB):
            break
        ptr += MINBPC(enc)
        if ptr == end:
            return XML_TOK_TRAILING_RSQB
        if not CHAR_MATCHES(enc, ptr, ASCII_GT):
            ptr -= MINBPC(enc)
            break
        *nextTokPtr = ptr
        return XML_TOK_INVALID
        def INVALID_CASES(ptr, nextTokPtr):
            case _:
                ptr += MINBPC(enc)
        break
    while ptr != end:
        match BYTE_TYPE(enc, ptr):
            LEAD_CASE = lambda n: case BT_LEAD ## n: if (end - ptr < n or IS_INVALID_CHAR(enc, ptr, n)) { *nextTokPtr = ptr; return XML_TOK_DATA_CHARS; } ptr += n; break;
            def LEAD_CASE(LEAD_CASE):
                # #undef LEAD_CASE
                case BT_RSQB:
                    if ptr + MINBPC(enc) != end:
                        if not CHAR_MATCHES(enc, ptr + MINBPC(enc), ASCII_RSQB):
                            ptr += MINBPC(enc)
                            break
                        if ptr + 2*MINBPC(enc) != end:
                            if not CHAR_MATCHES(enc, ptr + 2*MINBPC(enc), ASCII_GT):
                                ptr += MINBPC(enc)
                                break
                            *nextTokPtr = ptr + 2*MINBPC(enc)
                            return XML_TOK_INVALID
            # fall through
            case BT_AMP:
                case BT_LT:
                    case BT_NONXML:
                        case BT_MALFORM:
                            case BT_TRAIL:
                                case BT_CR:
                                    case BT_LF:
                                        *nextTokPtr = ptr
            return XML_TOK_DATA_CHARS
            case _:
                ptr += MINBPC(enc)
            break
    *nextTokPtr = ptr
    return XML_TOK_DATA_CHARS

# ptr points to character following "%"

static
def PREFIX(enc, ptr, end, nextTokPtr) -> "int":
    if ptr == end:
        return XML_TOK_PARTIAL
    match BYTE_TYPE(enc, ptr):
        def CHECK_NMSTRT_CASES(enc, ptr, end, nextTokPtr):
            case BT_S:
                case BT_LF: case BT_CR: case BT_PERCNT:
                    pass  # TODO(snake): port the rest of this
        *nextTokPtr = ptr
        return XML_TOK_PERCENT
        case _:
            *nextTokPtr = ptr
        return XML_TOK_INVALID
    while ptr != end:
        match BYTE_TYPE(enc, ptr):
            def CHECK_NAME_CASES(enc, ptr, end, nextTokPtr):
                case BT_SEMI:
                    *nextTokPtr = ptr + MINBPC(enc)
            return XML_TOK_PARAM_ENTITY_REF
            case _:
                *nextTokPtr = ptr
            return XML_TOK_INVALID
    return XML_TOK_PARTIAL

static
def PREFIX(enc, ptr, end, nextTokPtr) -> "int":
    if ptr == end:
        return XML_TOK_PARTIAL
    match BYTE_TYPE(enc, ptr):
        def CHECK_NMSTRT_CASES(enc, ptr, end, nextTokPtr):
            case _:
                *nextTokPtr = ptr
        return XML_TOK_INVALID
    while ptr != end:
        match BYTE_TYPE(enc, ptr):
            def CHECK_NAME_CASES(enc, ptr, end, nextTokPtr):
                case BT_CR:
                    case BT_LF: case BT_S:
                        pass  # TODO(snake): port the rest of this
            case BT_RPAR:
                case BT_GT: case BT_PERCNT: case BT_VERBAR:
                    pass  # TODO(snake): port the rest of this
            *nextTokPtr = ptr
            return XML_TOK_POUND_NAME
            case _:
                *nextTokPtr = ptr
            return XML_TOK_INVALID
    return -XML_TOK_POUND_NAME

static
def PREFIX(open, enc, ptr, end, nextTokPtr) -> "int":
    while ptr != end:
        t = BYTE_TYPE(enc, ptr)
        match t:
            def INVALID_CASES(ptr, nextTokPtr):
                case BT_QUOT:
                    case BT_APOS:
                        ptr += MINBPC(enc)
            if t != open:
                break
            if ptr == end:
                return -XML_TOK_LITERAL
            *nextTokPtr = ptr
            match BYTE_TYPE(enc, ptr):
                case BT_S:
                    case BT_CR: case BT_LF:
                        pass  # TODO(snake): port the rest of this
                case BT_GT:
                    case BT_PERCNT: case BT_LSQB:
                        pass  # TODO(snake): port the rest of this
                return XML_TOK_LITERAL
                case _:
                    return XML_TOK_INVALID
            case _:
                ptr += MINBPC(enc)
            break
    return XML_TOK_PARTIAL

static
def PREFIX(enc, ptr, end, nextTokPtr) -> "int":
    tok: "int" = None
    if ptr == end:
        return XML_TOK_NONE
    if MINBPC(enc) > 1:
        n = end - ptr
        if n & (MINBPC(enc) - 1):
            n &= ~(MINBPC(enc) - 1)
            if n == 0:
                return XML_TOK_PARTIAL
            end = ptr + n
    match BYTE_TYPE(enc, ptr):
        case BT_QUOT:
            return PREFIX(BT_QUOT, enc, ptr + MINBPC(enc), end, nextTokPtr)
        case BT_APOS:
            return PREFIX(BT_APOS, enc, ptr + MINBPC(enc), end, nextTokPtr)
        case BT_LT:
            ptr += MINBPC(enc)
            if ptr == end:
                return XML_TOK_PARTIAL
            match BYTE_TYPE(enc, ptr):
                case BT_EXCL:
                    return PREFIX(enc, ptr + MINBPC(enc), end, nextTokPtr)
                case BT_QUEST:
                    return PREFIX(enc, ptr + MINBPC(enc), end, nextTokPtr)
                case BT_NMSTRT:
                    case BT_HEX:
                        case BT_NONASCII:
                            case BT_LEAD2:
                                case BT_LEAD3:
                                    case BT_LEAD4:
                                        *nextTokPtr = ptr - MINBPC(enc)
                return XML_TOK_INSTANCE_START
            *nextTokPtr = ptr
            return XML_TOK_INVALID
        case BT_CR:
            if ptr + MINBPC(enc) == end:
                return -XML_TOK_PROLOG_S
        # fall through
        case BT_S:
            case BT_LF:
                pass  # TODO(snake): port the rest of this
        while True:  # was: for(;;)  TODO(snake): figure out what this loop does
            ptr += MINBPC(enc)
            if ptr == end:
                break
            match BYTE_TYPE(enc, ptr):
                case BT_S:
                    case BT_LF:
                        pass  # TODO(snake): port the rest of this
                break
                case BT_CR:
                    # don't split CR/LF pair
                    if ptr + MINBPC(enc) != end:
                        break
                # fall through
                case _:
                    *nextTokPtr = ptr
                return XML_TOK_PROLOG_S
        *nextTokPtr = ptr
        return XML_TOK_PROLOG_S
        case BT_PERCNT:
            return PREFIX(enc, ptr + MINBPC(enc), end, nextTokPtr)
        case BT_COMMA:
            *nextTokPtr = ptr + MINBPC(enc)
        return XML_TOK_COMMA
        case BT_LSQB:
            *nextTokPtr = ptr + MINBPC(enc)
        return XML_TOK_OPEN_BRACKET
        case BT_RSQB:
            ptr += MINBPC(enc)
        if ptr == end:
            return -XML_TOK_CLOSE_BRACKET
        if CHAR_MATCHES(enc, ptr, ASCII_RSQB):
            if ptr + MINBPC(enc) == end:
                return XML_TOK_PARTIAL
            if CHAR_MATCHES(enc, ptr + MINBPC(enc), ASCII_GT):
                *nextTokPtr = ptr + 2*MINBPC(enc)
                return XML_TOK_COND_SECT_CLOSE
        *nextTokPtr = ptr
        return XML_TOK_CLOSE_BRACKET
        case BT_LPAR:
            *nextTokPtr = ptr + MINBPC(enc)
        return XML_TOK_OPEN_PAREN
        case BT_RPAR:
            ptr += MINBPC(enc)
        if ptr == end:
            return -XML_TOK_CLOSE_PAREN
        match BYTE_TYPE(enc, ptr):
            case BT_AST:
                *nextTokPtr = ptr + MINBPC(enc)
            return XML_TOK_CLOSE_PAREN_ASTERISK
            case BT_QUEST:
                *nextTokPtr = ptr + MINBPC(enc)
            return XML_TOK_CLOSE_PAREN_QUESTION
            case BT_PLUS:
                *nextTokPtr = ptr + MINBPC(enc)
            return XML_TOK_CLOSE_PAREN_PLUS
            case BT_CR:
                case BT_LF: case BT_S:
                    pass  # TODO(snake): port the rest of this
            case BT_GT:
                case BT_COMMA: case BT_VERBAR:
                    pass  # TODO(snake): port the rest of this
            case BT_RPAR:
                *nextTokPtr = ptr
            return XML_TOK_CLOSE_PAREN
        *nextTokPtr = ptr
        return XML_TOK_INVALID
        case BT_VERBAR:
            *nextTokPtr = ptr + MINBPC(enc)
        return XML_TOK_OR
        case BT_GT:
            *nextTokPtr = ptr + MINBPC(enc)
        return XML_TOK_DECL_CLOSE
        case BT_NUM:
            return PREFIX(enc, ptr + MINBPC(enc), end, nextTokPtr)
        LEAD_CASE = lambda n: case BT_LEAD ## n: if (end - ptr < n) return XML_TOK_PARTIAL_CHAR; if (IS_NMSTRT_CHAR(enc, ptr, n)) { ptr += n; tok = XML_TOK_NAME; break; } if (IS_NAME_CHAR(enc, ptr, n)) { ptr += n; tok = XML_TOK_NMTOKEN; break; } *nextTokPtr = ptr; return XML_TOK_INVALID;
        def LEAD_CASE(LEAD_CASE):
            # #undef LEAD_CASE
            case BT_NMSTRT:
                case BT_HEX:
                    tok = XML_TOK_NAME
        ptr += MINBPC(enc)
        break
        case BT_DIGIT:
            case BT_NAME:
                case BT_MINUS:
                    # #ifdef XML_NS
                    case BT_COLON:
                        # #endif
                        tok = XML_TOK_NMTOKEN
        ptr += MINBPC(enc)
        break
        case BT_NONASCII:
            if IS_NMSTRT_CHAR_MINBPC(enc, ptr):
                ptr += MINBPC(enc)
                tok = XML_TOK_NAME
                break
        if IS_NAME_CHAR_MINBPC(enc, ptr):
            ptr += MINBPC(enc)
            tok = XML_TOK_NMTOKEN
            break
        # fall through
        case _:
            *nextTokPtr = ptr
        return XML_TOK_INVALID
    while ptr != end:
        match BYTE_TYPE(enc, ptr):
            def CHECK_NAME_CASES(enc, ptr, end, nextTokPtr):
                case BT_GT:
                    case BT_RPAR: case BT_COMMA:
                        pass  # TODO(snake): port the rest of this
            case BT_VERBAR:
                case BT_LSQB: case BT_PERCNT:
                    pass  # TODO(snake): port the rest of this
            case BT_S:
                case BT_CR: case BT_LF:
                    pass  # TODO(snake): port the rest of this
            *nextTokPtr = ptr
            return tok
            # #ifdef XML_NS
            case BT_COLON:
                ptr += MINBPC(enc)
            match tok:
                case XML_TOK_NAME:
                    if ptr == end:
                        return XML_TOK_PARTIAL
                tok = XML_TOK_PREFIXED_NAME
                match BYTE_TYPE(enc, ptr):
                    def CHECK_NAME_CASES(enc, ptr, end, nextTokPtr):
                        case _:
                            tok = XML_TOK_NMTOKEN
                    break
                break
                case XML_TOK_PREFIXED_NAME:
                    tok = XML_TOK_NMTOKEN
                break
            break
            # #endif
            case BT_PLUS:
                if tok == XML_TOK_NMTOKEN:
                    *nextTokPtr = ptr
                    return XML_TOK_INVALID
            *nextTokPtr = ptr + MINBPC(enc)
            return XML_TOK_NAME_PLUS
            case BT_AST:
                if tok == XML_TOK_NMTOKEN:
                    *nextTokPtr = ptr
                    return XML_TOK_INVALID
            *nextTokPtr = ptr + MINBPC(enc)
            return XML_TOK_NAME_ASTERISK
            case BT_QUEST:
                if tok == XML_TOK_NMTOKEN:
                    *nextTokPtr = ptr
                    return XML_TOK_INVALID
            *nextTokPtr = ptr + MINBPC(enc)
            return XML_TOK_NAME_QUESTION
            case _:
                *nextTokPtr = ptr
            return XML_TOK_INVALID
    return -tok

static
def PREFIX(enc, ptr, end, nextTokPtr) -> "int":
    start: "char" = None
    if ptr == end:
        return XML_TOK_NONE
    start = ptr
    while ptr != end:
        match BYTE_TYPE(enc, ptr):
            LEAD_CASE = lambda n: case BT_LEAD ## n: ptr += n; break;
            def LEAD_CASE(LEAD_CASE):
                # #undef LEAD_CASE
                case BT_AMP:
                    if ptr == start:
                        return PREFIX(enc, ptr + MINBPC(enc), end, nextTokPtr)
            *nextTokPtr = ptr
            return XML_TOK_DATA_CHARS
            case BT_LT:
                # this is for inside entity references
                *nextTokPtr = ptr
            return XML_TOK_INVALID
            case BT_LF:
                if ptr == start:
                    *nextTokPtr = ptr + MINBPC(enc)
                    return XML_TOK_DATA_NEWLINE
            *nextTokPtr = ptr
            return XML_TOK_DATA_CHARS
            case BT_CR:
                if ptr == start:
                    ptr += MINBPC(enc)
                    if ptr == end:
                        return XML_TOK_TRAILING_CR
                    if BYTE_TYPE(enc, ptr) == BT_LF:
                        ptr += MINBPC(enc)
                    *nextTokPtr = ptr
                    return XML_TOK_DATA_NEWLINE
            *nextTokPtr = ptr
            return XML_TOK_DATA_CHARS
            case BT_S:
                if ptr == start:
                    *nextTokPtr = ptr + MINBPC(enc)
                    return XML_TOK_ATTRIBUTE_VALUE_S
            *nextTokPtr = ptr
            return XML_TOK_DATA_CHARS
            case _:
                ptr += MINBPC(enc)
            break
    *nextTokPtr = ptr
    return XML_TOK_DATA_CHARS

static
def PREFIX(enc, ptr, end, nextTokPtr) -> "int":
    start: "char" = None
    if ptr == end:
        return XML_TOK_NONE
    start = ptr
    while ptr != end:
        match BYTE_TYPE(enc, ptr):
            LEAD_CASE = lambda n: case BT_LEAD ## n: ptr += n; break;
            def LEAD_CASE(LEAD_CASE):
                # #undef LEAD_CASE
                case BT_AMP:
                    if ptr == start:
                        return PREFIX(enc, ptr + MINBPC(enc), end, nextTokPtr)
            *nextTokPtr = ptr
            return XML_TOK_DATA_CHARS
            case BT_PERCNT:
                if ptr == start:
                    tok = PREFIX(enc, ptr + MINBPC(enc), end, nextTokPtr)
                    return (tok == XML_TOK_PERCENT) ? XML_TOK_INVALID : tok
            *nextTokPtr = ptr
            return XML_TOK_DATA_CHARS
            case BT_LF:
                if ptr == start:
                    *nextTokPtr = ptr + MINBPC(enc)
                    return XML_TOK_DATA_NEWLINE
            *nextTokPtr = ptr
            return XML_TOK_DATA_CHARS
            case BT_CR:
                if ptr == start:
                    ptr += MINBPC(enc)
                    if ptr == end:
                        return XML_TOK_TRAILING_CR
                    if BYTE_TYPE(enc, ptr) == BT_LF:
                        ptr += MINBPC(enc)
                    *nextTokPtr = ptr
                    return XML_TOK_DATA_NEWLINE
            *nextTokPtr = ptr
            return XML_TOK_DATA_CHARS
            case _:
                ptr += MINBPC(enc)
            break
    *nextTokPtr = ptr
    return XML_TOK_DATA_CHARS

# #ifdef XML_DTD

static
def PREFIX(enc, ptr, end, nextTokPtr) -> "int":
    level = 0
    if MINBPC(enc) > 1:
        n = end - ptr
        if n & (MINBPC(enc) - 1):
            n &= ~(MINBPC(enc) - 1)
            end = ptr + n
    while ptr != end:
        match BYTE_TYPE(enc, ptr):
            def INVALID_CASES(ptr, nextTokPtr):
                case BT_LT:
                    if (ptr += MINBPC(enc)) == end:
                        return XML_TOK_PARTIAL
            if CHAR_MATCHES(enc, ptr, ASCII_EXCL):
                if (ptr += MINBPC(enc)) == end:
                    return XML_TOK_PARTIAL
                if CHAR_MATCHES(enc, ptr, ASCII_LSQB):
                    level += 1
                    ptr += MINBPC(enc)
            break
            case BT_RSQB:
                if (ptr += MINBPC(enc)) == end:
                    return XML_TOK_PARTIAL
            if CHAR_MATCHES(enc, ptr, ASCII_RSQB):
                if (ptr += MINBPC(enc)) == end:
                    return XML_TOK_PARTIAL
                if CHAR_MATCHES(enc, ptr, ASCII_GT):
                    ptr += MINBPC(enc)
                    if level == 0:
                        *nextTokPtr = ptr
                        return XML_TOK_IGNORE_SECT
                    level -= 1
            break
            case _:
                ptr += MINBPC(enc)
            break
    return XML_TOK_PARTIAL

# #endif /* XML_DTD */

static
def PREFIX(enc, ptr, end, badPtr) -> "int":
    ptr += MINBPC(enc)
    end -= MINBPC(enc)
    while True:  # was: for(; ptr != end; ptr += MINBPC(enc))  TODO(snake): figure out what this loop does
        match BYTE_TYPE(enc, ptr):
            case BT_DIGIT:
                case BT_HEX:
                    case BT_MINUS:
                        case BT_APOS:
                            case BT_LPAR:
                                case BT_RPAR:
                                    case BT_PLUS:
                                        case BT_COMMA:
                                            case BT_SOL:
                                                case BT_EQUALS:
                                                    case BT_QUEST:
                                                        case BT_CR:
                                                            case BT_LF:
                                                                case BT_SEMI:
                                                                    case BT_EXCL:
                                                                        case BT_AST:
                                                                            case BT_PERCNT:
                                                                                case BT_NUM:
                                                                                    # #ifdef XML_NS
                                                                                    case BT_COLON:
                                                                                        # #endif
                                                                                        break
            case BT_S:
                if CHAR_MATCHES(enc, ptr, ASCII_TAB):
                    *badPtr = ptr
                    return 0
            break
            case BT_NAME:
                case BT_NMSTRT:
                    if not (BYTE_TO_ASCII(enc, ptr) & ~0x7f):
                        break
            case _:
                match BYTE_TO_ASCII(enc, ptr):
                    case 0x24:
                        /* $ */
                    case 0x40:
                        /* @ */
                    break
                    case _:
                        *badPtr = ptr
                    return 0
            break
    return 1

# This must only be called for a well-formed start-tag or empty element tag.
# Returns the number of attributes.  Pointers to the first attsMax attributes
# are stored in atts.

static
def PREFIX(enc, ptr, attsMax, atts) -> "int":
    class AnonymousEnum1052(IntEnum):
        other = auto()
        inName = auto()
        inValue = auto()
    nAtts = 0
    open = 0
    /* defined when state == inValue
    initialization just to shut up compilers */

    while True:  # was: for(ptr += MINBPC(enc);; ptr += MINBPC(enc))  TODO(snake): figure out what this loop does
        match BYTE_TYPE(enc, ptr):
            START_NAME = if (state == other) { if (nAtts < attsMax) { atts[nAtts].name = ptr; atts[nAtts].normalized = 1; } state = inName; }
            LEAD_CASE = lambda n: case BT_LEAD ## n: START_NAME ptr += (n - MINBPC(enc)); break;
            def LEAD_CASE(LEAD_CASE):
                # #undef LEAD_CASE
                case BT_NONASCII:
                    case BT_NMSTRT:
                        case BT_HEX:
                            START_NAME
            break
            # #undef START_NAME
            case BT_QUOT:
                if state != inValue:
                    if nAtts < attsMax:
                        atts[nAtts].valuePtr = ptr + MINBPC(enc)
                    state = inValue
                    open = BT_QUOT
            elif open == BT_QUOT:
                state = other
                if nAtts < attsMax:
                    atts[nAtts].valueEnd = ptr
                nAtts += 1
            break
            case BT_APOS:
                if state != inValue:
                    if nAtts < attsMax:
                        atts[nAtts].valuePtr = ptr + MINBPC(enc)
                    state = inValue
                    open = BT_APOS
            elif open == BT_APOS:
                state = other
                if nAtts < attsMax:
                    atts[nAtts].valueEnd = ptr
                nAtts += 1
            break
            case BT_AMP:
                if nAtts < attsMax:
                    atts[nAtts].normalized = 0
            break
            case BT_S:
                if state == inName:
                    state = other
            elif state == inValue and nAtts < attsMax and atts[nAtts].normalized and (ptr == atts[nAtts].valuePtr or BYTE_TO_ASCII(enc, ptr) != ASCII_SPACE or BYTE_TO_ASCII(enc, ptr + MINBPC(enc)) == ASCII_SPACE or BYTE_TYPE(enc, ptr + MINBPC(enc)) == open):
                atts[nAtts].normalized = 0
            break
            case BT_CR:
                case BT_LF:
                    pass  # TODO(snake): port the rest of this
            # This case ensures that the first attribute name is counted
            # Apart from that we could just change state on the quote.
            if state == inName:
                state = other
            elif state == inValue and nAtts < attsMax:
                atts[nAtts].normalized = 0
            break
            case BT_GT:
                case BT_SOL:
                    if state != inValue:
                        return nAtts
            break
            case _:
                break
    # not reached

static
def PREFIX(enc, ptr) -> "int":
    result = 0
    # skip &#
    ptr += 2*MINBPC(enc)
    if CHAR_MATCHES(enc, ptr, ASCII_x):
        while True:  # was: for(ptr += MINBPC(enc); !CHAR_MATCHES(enc, ptr, ASCII_SEMI); ptr += MINBPC(enc))  TODO(snake): figure out what this loop does
            c = BYTE_TO_ASCII(enc, ptr)
            match c:
                case ASCII_0:
                    case ASCII_1: case ASCII_2: case ASCII_3: case ASCII_4:
                        pass  # TODO(snake): port the rest of this
                case ASCII_5:
                    case ASCII_6: case ASCII_7: case ASCII_8: case ASCII_9:
                        pass  # TODO(snake): port the rest of this
                result <<= 4
                result |= (c - ASCII_0)
                break
                case ASCII_A:
                    case ASCII_B: case ASCII_C: case ASCII_D: case ASCII_E: case ASCII_F:
                        pass  # TODO(snake): port the rest of this
                result <<= 4
                result += 10 + (c - ASCII_A)
                break
                case ASCII_a:
                    case ASCII_b: case ASCII_c: case ASCII_d: case ASCII_e: case ASCII_f:
                        pass  # TODO(snake): port the rest of this
                result <<= 4
                result += 10 + (c - ASCII_a)
                break
            if result >= 0x110000:
                return -1
    else:
        while True:  # was: for(; !CHAR_MATCHES(enc, ptr, ASCII_SEMI); ptr += MINBPC(enc))  TODO(snake): figure out what this loop does
            c = BYTE_TO_ASCII(enc, ptr)
            result *= 10
            result += (c - ASCII_0)
            if result >= 0x110000:
                return -1
    return checkCharRefNumber(result)

static
def PREFIX(enc, ptr, end) -> "int":
    match (end - ptr)/MINBPC(enc):
        case 2:
            if CHAR_MATCHES(enc, ptr + MINBPC(enc), ASCII_t):
                match BYTE_TO_ASCII(enc, ptr):
                    case ASCII_l:
                        return ASCII_LT
                    case ASCII_g:
                        return ASCII_GT
        break
        case 3:
            if CHAR_MATCHES(enc, ptr, ASCII_a):
                ptr += MINBPC(enc)
                if CHAR_MATCHES(enc, ptr, ASCII_m):
                    ptr += MINBPC(enc)
                    if CHAR_MATCHES(enc, ptr, ASCII_p):
                        return ASCII_AMP
        break
        case 4:
            match BYTE_TO_ASCII(enc, ptr):
                case ASCII_q:
                    ptr += MINBPC(enc)
                if CHAR_MATCHES(enc, ptr, ASCII_u):
                    ptr += MINBPC(enc)
                    if CHAR_MATCHES(enc, ptr, ASCII_o):
                        ptr += MINBPC(enc)
                        if CHAR_MATCHES(enc, ptr, ASCII_t):
                            return ASCII_QUOT
                break
                case ASCII_a:
                    ptr += MINBPC(enc)
                if CHAR_MATCHES(enc, ptr, ASCII_p):
                    ptr += MINBPC(enc)
                    if CHAR_MATCHES(enc, ptr, ASCII_o):
                        ptr += MINBPC(enc)
                        if CHAR_MATCHES(enc, ptr, ASCII_s):
                            return ASCII_APOS
                break
    return 0

static
def PREFIX(enc, ptr1, ptr2) -> "int":
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        match BYTE_TYPE(enc, ptr1):
            LEAD_CASE = lambda n: case BT_LEAD ## n: if (*ptr1 += 1 != *ptr2 += 1) return 0;
            def LEAD_CASE(LEAD_CASE):
                # #undef LEAD_CASE
                # fall through
                if *ptr1 += 1 != *ptr2 += 1:
                    return 0
            break
            case BT_NONASCII:
                case BT_NMSTRT:
                    # #ifdef XML_NS
                    case BT_COLON:
                        # #endif
                        case BT_HEX:
                            case BT_DIGIT:
                                case BT_NAME:
                                    case BT_MINUS:
                                        if *ptr2 += 1 != *ptr1 += 1:
                                            return 0
            if MINBPC(enc) > 1:
                if *ptr2 += 1 != *ptr1 += 1:
                    return 0
                if MINBPC(enc) > 2:
                    if *ptr2 += 1 != *ptr1 += 1:
                        return 0
                    if MINBPC(enc) > 3:
                        if *ptr2 += 1 != *ptr1 += 1:
                            return 0
            break
            case _:
                if MINBPC(enc) == 1 and *ptr1 == *ptr2:
                    return 1
            match BYTE_TYPE(enc, ptr2):
                case BT_LEAD2:
                    case BT_LEAD3:
                        case BT_LEAD4:
                            case BT_NONASCII:
                                case BT_NMSTRT:
                                    # #ifdef XML_NS
                                    case BT_COLON:
                                        # #endif
                                        case BT_HEX:
                                            case BT_DIGIT:
                                                case BT_NAME:
                                                    case BT_MINUS:
                                                        return 0
                case _:
                    return 1
    # not reached

static
def PREFIX(enc, ptr1, end1, ptr2) -> "int":
    while True:  # was: for(; *ptr2; ptr1 += MINBPC(enc), ptr2++)  TODO(snake): figure out what this loop does
        if ptr1 == end1:
            return 0
        if not CHAR_MATCHES(enc, ptr1, *ptr2):
            return 0
    return ptr1 == end1

static
def PREFIX(enc, ptr) -> "int":
    start = ptr
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        match BYTE_TYPE(enc, ptr):
            LEAD_CASE = lambda n: case BT_LEAD ## n: ptr += n; break;
            def LEAD_CASE(LEAD_CASE):
                # #undef LEAD_CASE
                case BT_NONASCII:
                    case BT_NMSTRT:
                        # #ifdef XML_NS
                        case BT_COLON:
                            # #endif
                            case BT_HEX:
                                case BT_DIGIT:
                                    case BT_NAME:
                                        case BT_MINUS:
                                            ptr += MINBPC(enc)
            break
            case _:
                return (ptr - start)

static
def PREFIX(enc, ptr) -> "char":
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        match BYTE_TYPE(enc, ptr):
            case BT_LF:
                case BT_CR:
                    case BT_S:
                        ptr += MINBPC(enc)
            break
            case _:
                return ptr

static
def PREFIX(enc, ptr, end, pos) -> None:
    while ptr != end:
        match BYTE_TYPE(enc, ptr):
            LEAD_CASE = lambda n: case BT_LEAD ## n: ptr += n; break;
            def LEAD_CASE(LEAD_CASE):
                # #undef LEAD_CASE
                case BT_LF:
                    pos.columnNumber = (unsigned)-1
            pos.lineNumber += 1
            ptr += MINBPC(enc)
            break
            case BT_CR:
                pos.lineNumber += 1
            ptr += MINBPC(enc)
            if ptr != end and BYTE_TYPE(enc, ptr) == BT_LF:
                ptr += MINBPC(enc)
            pos.columnNumber = (unsigned)-1
            break
            case _:
                ptr += MINBPC(enc)
            break
        pos.columnNumber += 1

# #undef DO_LEAD_CASE
# #undef MULTIBYTE_CASES
# #undef INVALID_CASES
# #undef CHECK_NAME_CASE
# #undef CHECK_NAME_CASES
# #undef CHECK_NMSTRT_CASE
# #undef CHECK_NMSTRT_CASES
