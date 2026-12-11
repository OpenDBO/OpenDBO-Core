# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Expat/xmlrole.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Expat/xmlrole.c` (1269 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Braces were removed for your safety. Indentation is now load-bearing.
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
from xmlrole import *  # noqa: F403 (it is fine)
from ascii import *  # noqa: F403 (it is fine)

# Doesn't check:
#
# that ,| are not mixed in a model group
# content of literals
#

KW_ANY = [ ASCII_A, ASCII_N, ASCII_Y, '\0' ]
KW_ATTLIST = [ ASCII_A, ASCII_T, ASCII_T, ASCII_L, ASCII_I, ASCII_S, ASCII_T, '\0' ]
KW_CDATA = [ ASCII_C, ASCII_D, ASCII_A, ASCII_T, ASCII_A, '\0' ]
KW_DOCTYPE = [ ASCII_D, ASCII_O, ASCII_C, ASCII_T, ASCII_Y, ASCII_P, ASCII_E, '\0' ]
KW_ELEMENT = [ ASCII_E, ASCII_L, ASCII_E, ASCII_M, ASCII_E, ASCII_N, ASCII_T, '\0' ]
KW_EMPTY = [ ASCII_E, ASCII_M, ASCII_P, ASCII_T, ASCII_Y, '\0' ]
KW_ENTITIES = [ ASCII_E, ASCII_N, ASCII_T, ASCII_I, ASCII_T, ASCII_I, ASCII_E, ASCII_S, '\0' ]
KW_ENTITY = [ ASCII_E, ASCII_N, ASCII_T, ASCII_I, ASCII_T, ASCII_Y, '\0' ]
KW_FIXED = [ ASCII_F, ASCII_I, ASCII_X, ASCII_E, ASCII_D, '\0' ]
KW_ID = [ ASCII_I, ASCII_D, '\0' ]
KW_IDREF = [ ASCII_I, ASCII_D, ASCII_R, ASCII_E, ASCII_F, '\0' ]
KW_IDREFS = [ ASCII_I, ASCII_D, ASCII_R, ASCII_E, ASCII_F, ASCII_S, '\0' ]
KW_IGNORE = [ ASCII_I, ASCII_G, ASCII_N, ASCII_O, ASCII_R, ASCII_E, '\0' ]
KW_IMPLIED = [ ASCII_I, ASCII_M, ASCII_P, ASCII_L, ASCII_I, ASCII_E, ASCII_D, '\0' ]
KW_INCLUDE = [ ASCII_I, ASCII_N, ASCII_C, ASCII_L, ASCII_U, ASCII_D, ASCII_E, '\0' ]
KW_NDATA = [ ASCII_N, ASCII_D, ASCII_A, ASCII_T, ASCII_A, '\0' ]
KW_NMTOKEN = [ ASCII_N, ASCII_M, ASCII_T, ASCII_O, ASCII_K, ASCII_E, ASCII_N, '\0' ]
KW_NMTOKENS = [ ASCII_N, ASCII_M, ASCII_T, ASCII_O, ASCII_K, ASCII_E, ASCII_N, ASCII_S, '\0' ]
KW_NOTATION = [ ASCII_N, ASCII_O, ASCII_T, ASCII_A, ASCII_T, ASCII_I, ASCII_O, ASCII_N, '\0' ]
KW_PCDATA = [ ASCII_P, ASCII_C, ASCII_D, ASCII_A, ASCII_T, ASCII_A, '\0' ]
KW_PUBLIC = [ ASCII_P, ASCII_U, ASCII_B, ASCII_L, ASCII_I, ASCII_C, '\0' ]
KW_REQUIRED = [ ASCII_R, ASCII_E, ASCII_Q, ASCII_U, ASCII_I, ASCII_R, ASCII_E, ASCII_D, '\0' ]
KW_SYSTEM = [ ASCII_S, ASCII_Y, ASCII_S, ASCII_T, ASCII_E, ASCII_M, '\0' ]

# #ifndef MIN_BYTES_PER_CHAR  (preprocessor? i barely know her)
MIN_BYTES_PER_CHAR = lambda enc: ((enc).minBytesPerChar)
# #endif

# #ifdef XML_DTD
setTopLevel = lambda state: None
((state).handler = ((state).documentEntity \ ? internalSubset \ : externalSubset1))
# #else /* not XML_DTD */
setTopLevel = lambda state: ((state).handler = internalSubset)
# #endif /* not XML_DTD */

# typedef int PROLOG_HANDLER(PROLOG_STATE *state, int tok, const char *ptr, const char *end, const ENCODING *enc)

PROLOG_HANDLER: "static" = None
prolog0, prolog1, prolog2,
doctype0, doctype1, doctype2, doctype3, doctype4, doctype5,
internalSubset,
entity0, entity1, entity2, entity3, entity4, entity5, entity6,
entity7, entity8, entity9,
notation0, notation1, notation2, notation3, notation4,
attlist0, attlist1, attlist2, attlist3, attlist4, attlist5, attlist6,
attlist7, attlist8, attlist9,
element0, element1, element2, element3, element4, element5, element6,
element7,
# #ifdef XML_DTD
externalSubset0, externalSubset1,
condSect0, condSect1, condSect2,
# #endif /* XML_DTD */
declClose,
error

static
def common(state, tok) -> "int": ...

static
def prolog0(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            state.handler = prolog1
        return XML_ROLE_NONE
        case XML_TOK_XML_DECL:
            state.handler = prolog1
        return XML_ROLE_XML_DECL
        case XML_TOK_PI:
            state.handler = prolog1
        return XML_ROLE_NONE
        case XML_TOK_COMMENT:
            state.handler = prolog1
        case XML_TOK_BOM:
            return XML_ROLE_NONE
        case XML_TOK_DECL_OPEN:
            if not XmlNameMatchesAscii(enc, ptr + 2 * MIN_BYTES_PER_CHAR(enc), end, KW_DOCTYPE):
                break
        state.handler = doctype0
        return XML_ROLE_NONE
        case XML_TOK_INSTANCE_START:
            state.handler = error
        return XML_ROLE_INSTANCE_START
    return common(state, tok)

static
def prolog1(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_PI:
            case XML_TOK_COMMENT:
                case XML_TOK_BOM:
                    return XML_ROLE_NONE
        case XML_TOK_DECL_OPEN:
            if not XmlNameMatchesAscii(enc, ptr + 2 * MIN_BYTES_PER_CHAR(enc), end, KW_DOCTYPE):
                break
        state.handler = doctype0
        return XML_ROLE_NONE
        case XML_TOK_INSTANCE_START:
            state.handler = error
        return XML_ROLE_INSTANCE_START
    return common(state, tok)

static
def prolog2(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_PI:
            case XML_TOK_COMMENT:
                return XML_ROLE_NONE
        case XML_TOK_INSTANCE_START:
            state.handler = error
        return XML_ROLE_INSTANCE_START
    return common(state, tok)

static
def doctype0(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_NAME:
            case XML_TOK_PREFIXED_NAME:
                state.handler = doctype1
        return XML_ROLE_DOCTYPE_NAME
    return common(state, tok)

static
def doctype1(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_OPEN_BRACKET:
            state.handler = internalSubset
        return XML_ROLE_DOCTYPE_INTERNAL_SUBSET
        case XML_TOK_DECL_CLOSE:
            state.handler = prolog2
        return XML_ROLE_DOCTYPE_CLOSE
        case XML_TOK_NAME:
            if XmlNameMatchesAscii(enc, ptr, end, KW_SYSTEM):
                state.handler = doctype3
                return XML_ROLE_NONE
        if XmlNameMatchesAscii(enc, ptr, end, KW_PUBLIC):
            state.handler = doctype2
            return XML_ROLE_NONE
        break
    return common(state, tok)

static
def doctype2(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_LITERAL:
            state.handler = doctype3
        return XML_ROLE_DOCTYPE_PUBLIC_ID
    return common(state, tok)

static
def doctype3(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_LITERAL:
            state.handler = doctype4
        return XML_ROLE_DOCTYPE_SYSTEM_ID
    return common(state, tok)

static
def doctype4(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_OPEN_BRACKET:
            state.handler = internalSubset
        return XML_ROLE_DOCTYPE_INTERNAL_SUBSET
        case XML_TOK_DECL_CLOSE:
            state.handler = prolog2
        return XML_ROLE_DOCTYPE_CLOSE
    return common(state, tok)

static
def doctype5(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_DECL_CLOSE:
            state.handler = prolog2
        return XML_ROLE_DOCTYPE_CLOSE
    return common(state, tok)

static
def internalSubset(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_DECL_OPEN:
            if XmlNameMatchesAscii(enc, ptr + 2 * MIN_BYTES_PER_CHAR(enc), end, KW_ENTITY):
                state.handler = entity0
                return XML_ROLE_NONE
        if XmlNameMatchesAscii(enc, ptr + 2 * MIN_BYTES_PER_CHAR(enc), end, KW_ATTLIST):
            state.handler = attlist0
            return XML_ROLE_NONE
        if XmlNameMatchesAscii(enc, ptr + 2 * MIN_BYTES_PER_CHAR(enc), end, KW_ELEMENT):
            state.handler = element0
            return XML_ROLE_NONE
        if XmlNameMatchesAscii(enc, ptr + 2 * MIN_BYTES_PER_CHAR(enc), end, KW_NOTATION):
            state.handler = notation0
            return XML_ROLE_NONE
        break
        case XML_TOK_PI:
            case XML_TOK_COMMENT:
                return XML_ROLE_NONE
        case XML_TOK_PARAM_ENTITY_REF:
            return XML_ROLE_PARAM_ENTITY_REF
        case XML_TOK_CLOSE_BRACKET:
            state.handler = doctype5
        return XML_ROLE_NONE
    return common(state, tok)

# #ifdef XML_DTD

static
def externalSubset0(state, tok, ptr, end, enc) -> "int":
    state.handler = externalSubset1
    if tok == XML_TOK_XML_DECL:
        return XML_ROLE_TEXT_DECL
    return externalSubset1(state, tok, ptr, end, enc)

static
def externalSubset1(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_COND_SECT_OPEN:
            state.handler = condSect0
        return XML_ROLE_NONE
        case XML_TOK_COND_SECT_CLOSE:
            if state.includeLevel == 0:
                break
        state.includeLevel -= 1
        return XML_ROLE_NONE
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_CLOSE_BRACKET:
            break
        case XML_TOK_NONE:
            if state.includeLevel:
                break
        return XML_ROLE_NONE
        case _:
            return internalSubset(state, tok, ptr, end, enc)
    return common(state, tok)

# #endif /* XML_DTD */

static
def entity0(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_PERCENT:
            state.handler = entity1
        return XML_ROLE_NONE
        case XML_TOK_NAME:
            state.handler = entity2
        return XML_ROLE_GENERAL_ENTITY_NAME
    return common(state, tok)

static
def entity1(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_NAME:
            state.handler = entity7
        return XML_ROLE_PARAM_ENTITY_NAME
    return common(state, tok)

static
def entity2(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_NAME:
            if XmlNameMatchesAscii(enc, ptr, end, KW_SYSTEM):
                state.handler = entity4
                return XML_ROLE_NONE
        if XmlNameMatchesAscii(enc, ptr, end, KW_PUBLIC):
            state.handler = entity3
            return XML_ROLE_NONE
        break
        case XML_TOK_LITERAL:
            state.handler = declClose
        return XML_ROLE_ENTITY_VALUE
    return common(state, tok)

static
def entity3(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_LITERAL:
            state.handler = entity4
        return XML_ROLE_ENTITY_PUBLIC_ID
    return common(state, tok)


static
def entity4(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_LITERAL:
            state.handler = entity5
        return XML_ROLE_ENTITY_SYSTEM_ID
    return common(state, tok)

static
def entity5(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_DECL_CLOSE:
            setTopLevel(state)
        return XML_ROLE_ENTITY_COMPLETE
        case XML_TOK_NAME:
            if XmlNameMatchesAscii(enc, ptr, end, KW_NDATA):
                state.handler = entity6
                return XML_ROLE_NONE
        break
    return common(state, tok)

static
def entity6(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_NAME:
            state.handler = declClose
        return XML_ROLE_ENTITY_NOTATION_NAME
    return common(state, tok)

static
def entity7(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_NAME:
            if XmlNameMatchesAscii(enc, ptr, end, KW_SYSTEM):
                state.handler = entity9
                return XML_ROLE_NONE
        if XmlNameMatchesAscii(enc, ptr, end, KW_PUBLIC):
            state.handler = entity8
            return XML_ROLE_NONE
        break
        case XML_TOK_LITERAL:
            state.handler = declClose
        return XML_ROLE_ENTITY_VALUE
    return common(state, tok)

static
def entity8(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_LITERAL:
            state.handler = entity9
        return XML_ROLE_ENTITY_PUBLIC_ID
    return common(state, tok)

static
def entity9(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_LITERAL:
            state.handler = declClose
        return XML_ROLE_ENTITY_SYSTEM_ID
    return common(state, tok)

static
def notation0(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_NAME:
            state.handler = notation1
        return XML_ROLE_NOTATION_NAME
    return common(state, tok)

static
def notation1(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_NAME:
            if XmlNameMatchesAscii(enc, ptr, end, KW_SYSTEM):
                state.handler = notation3
                return XML_ROLE_NONE
        if XmlNameMatchesAscii(enc, ptr, end, KW_PUBLIC):
            state.handler = notation2
            return XML_ROLE_NONE
        break
    return common(state, tok)

static
def notation2(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_LITERAL:
            state.handler = notation4
        return XML_ROLE_NOTATION_PUBLIC_ID
    return common(state, tok)

static
def notation3(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_LITERAL:
            state.handler = declClose
        return XML_ROLE_NOTATION_SYSTEM_ID
    return common(state, tok)

static
def notation4(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_LITERAL:
            state.handler = declClose
        return XML_ROLE_NOTATION_SYSTEM_ID
        case XML_TOK_DECL_CLOSE:
            setTopLevel(state)
        return XML_ROLE_NOTATION_NO_SYSTEM_ID
    return common(state, tok)

static
def attlist0(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_NAME:
            case XML_TOK_PREFIXED_NAME:
                state.handler = attlist1
        return XML_ROLE_ATTLIST_ELEMENT_NAME
    return common(state, tok)

static
def attlist1(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_DECL_CLOSE:
            setTopLevel(state)
        return XML_ROLE_NONE
        case XML_TOK_NAME:
            case XML_TOK_PREFIXED_NAME:
                state.handler = attlist2
        return XML_ROLE_ATTRIBUTE_NAME
    return common(state, tok)

static
def attlist2(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_NAME:
            types = [  # initializer list, now a list
                KW_CDATA,
                KW_ID,
                KW_IDREF,
                KW_IDREFS,
                KW_ENTITY,
                KW_ENTITIES,
                KW_NMTOKEN,
                KW_NMTOKENS,
                ]
            i: "int" = None
            for i in range(0, (len(types)/len(types[0]))):
                if XmlNameMatchesAscii(enc, ptr, end, types[i]):
                    state.handler = attlist8
                    return XML_ROLE_ATTRIBUTE_TYPE_CDATA + i
        if XmlNameMatchesAscii(enc, ptr, end, KW_NOTATION):
            state.handler = attlist5
            return XML_ROLE_NONE
        break
        case XML_TOK_OPEN_PAREN:
            state.handler = attlist3
        return XML_ROLE_NONE
    return common(state, tok)

static
def attlist3(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_NMTOKEN:
            case XML_TOK_NAME:
                case XML_TOK_PREFIXED_NAME:
                    state.handler = attlist4
        return XML_ROLE_ATTRIBUTE_ENUM_VALUE
    return common(state, tok)

static
def attlist4(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_CLOSE_PAREN:
            state.handler = attlist8
        return XML_ROLE_NONE
        case XML_TOK_OR:
            state.handler = attlist3
        return XML_ROLE_NONE
    return common(state, tok)

static
def attlist5(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_OPEN_PAREN:
            state.handler = attlist6
        return XML_ROLE_NONE
    return common(state, tok)


static
def attlist6(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_NAME:
            state.handler = attlist7
        return XML_ROLE_ATTRIBUTE_NOTATION_VALUE
    return common(state, tok)

static
def attlist7(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_CLOSE_PAREN:
            state.handler = attlist8
        return XML_ROLE_NONE
        case XML_TOK_OR:
            state.handler = attlist6
        return XML_ROLE_NONE
    return common(state, tok)

# default value
static
def attlist8(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_POUND_NAME:
            if XmlNameMatchesAscii(enc, ptr + MIN_BYTES_PER_CHAR(enc), end, KW_IMPLIED):
                state.handler = attlist1
                return XML_ROLE_IMPLIED_ATTRIBUTE_VALUE
        if XmlNameMatchesAscii(enc, ptr + MIN_BYTES_PER_CHAR(enc), end, KW_REQUIRED):
            state.handler = attlist1
            return XML_ROLE_REQUIRED_ATTRIBUTE_VALUE
        if XmlNameMatchesAscii(enc, ptr + MIN_BYTES_PER_CHAR(enc), end, KW_FIXED):
            state.handler = attlist9
            return XML_ROLE_NONE
        break
        case XML_TOK_LITERAL:
            state.handler = attlist1
        return XML_ROLE_DEFAULT_ATTRIBUTE_VALUE
    return common(state, tok)

static
def attlist9(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_LITERAL:
            state.handler = attlist1
        return XML_ROLE_FIXED_ATTRIBUTE_VALUE
    return common(state, tok)

static
def element0(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_NAME:
            case XML_TOK_PREFIXED_NAME:
                state.handler = element1
        return XML_ROLE_ELEMENT_NAME
    return common(state, tok)

static
def element1(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_NAME:
            if XmlNameMatchesAscii(enc, ptr, end, KW_EMPTY):
                state.handler = declClose
                return XML_ROLE_CONTENT_EMPTY
        if XmlNameMatchesAscii(enc, ptr, end, KW_ANY):
            state.handler = declClose
            return XML_ROLE_CONTENT_ANY
        break
        case XML_TOK_OPEN_PAREN:
            state.handler = element2
        state.level = 1
        return XML_ROLE_GROUP_OPEN
    return common(state, tok)

static
def element2(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_POUND_NAME:
            if XmlNameMatchesAscii(enc, ptr + MIN_BYTES_PER_CHAR(enc), end, KW_PCDATA):
                state.handler = element3
                return XML_ROLE_CONTENT_PCDATA
        break
        case XML_TOK_OPEN_PAREN:
            state.level = 2
        state.handler = element6
        return XML_ROLE_GROUP_OPEN
        case XML_TOK_NAME:
            case XML_TOK_PREFIXED_NAME:
                state.handler = element7
        return XML_ROLE_CONTENT_ELEMENT
        case XML_TOK_NAME_QUESTION:
            state.handler = element7
        return XML_ROLE_CONTENT_ELEMENT_OPT
        case XML_TOK_NAME_ASTERISK:
            state.handler = element7
        return XML_ROLE_CONTENT_ELEMENT_REP
        case XML_TOK_NAME_PLUS:
            state.handler = element7
        return XML_ROLE_CONTENT_ELEMENT_PLUS
    return common(state, tok)

static
def element3(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_CLOSE_PAREN:
            state.handler = declClose
        return XML_ROLE_GROUP_CLOSE
        case XML_TOK_CLOSE_PAREN_ASTERISK:
            state.handler = declClose
        return XML_ROLE_GROUP_CLOSE_REP
        case XML_TOK_OR:
            state.handler = element4
        return XML_ROLE_NONE
    return common(state, tok)

static
def element4(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_NAME:
            case XML_TOK_PREFIXED_NAME:
                state.handler = element5
        return XML_ROLE_CONTENT_ELEMENT
    return common(state, tok)

static
def element5(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_CLOSE_PAREN_ASTERISK:
            state.handler = declClose
        return XML_ROLE_GROUP_CLOSE_REP
        case XML_TOK_OR:
            state.handler = element4
        return XML_ROLE_NONE
    return common(state, tok)

static
def element6(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_OPEN_PAREN:
            state.level += 1
        return XML_ROLE_GROUP_OPEN
        case XML_TOK_NAME:
            case XML_TOK_PREFIXED_NAME:
                state.handler = element7
        return XML_ROLE_CONTENT_ELEMENT
        case XML_TOK_NAME_QUESTION:
            state.handler = element7
        return XML_ROLE_CONTENT_ELEMENT_OPT
        case XML_TOK_NAME_ASTERISK:
            state.handler = element7
        return XML_ROLE_CONTENT_ELEMENT_REP
        case XML_TOK_NAME_PLUS:
            state.handler = element7
        return XML_ROLE_CONTENT_ELEMENT_PLUS
    return common(state, tok)

static
def element7(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_CLOSE_PAREN:
            state.level -= 1
        if state.level == 0:
            state.handler = declClose
        return XML_ROLE_GROUP_CLOSE
        case XML_TOK_CLOSE_PAREN_ASTERISK:
            state.level -= 1
        if state.level == 0:
            state.handler = declClose
        return XML_ROLE_GROUP_CLOSE_REP
        case XML_TOK_CLOSE_PAREN_QUESTION:
            state.level -= 1
        if state.level == 0:
            state.handler = declClose
        return XML_ROLE_GROUP_CLOSE_OPT
        case XML_TOK_CLOSE_PAREN_PLUS:
            state.level -= 1
        if state.level == 0:
            state.handler = declClose
        return XML_ROLE_GROUP_CLOSE_PLUS
        case XML_TOK_COMMA:
            state.handler = element6
        return XML_ROLE_GROUP_SEQUENCE
        case XML_TOK_OR:
            state.handler = element6
        return XML_ROLE_GROUP_CHOICE
    return common(state, tok)

# #ifdef XML_DTD

static
def condSect0(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_NAME:
            if XmlNameMatchesAscii(enc, ptr, end, KW_INCLUDE):
                state.handler = condSect1
                return XML_ROLE_NONE
        if XmlNameMatchesAscii(enc, ptr, end, KW_IGNORE):
            state.handler = condSect2
            return XML_ROLE_NONE
        break
    return common(state, tok)

static
def condSect1(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_OPEN_BRACKET:
            state.handler = externalSubset1
        state.includeLevel += 1
        return XML_ROLE_NONE
    return common(state, tok)

static
def condSect2(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_OPEN_BRACKET:
            state.handler = externalSubset1
        return XML_ROLE_IGNORE_SECT
    return common(state, tok)

# #endif /* XML_DTD */

static
def declClose(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_PROLOG_S:
            return XML_ROLE_NONE
        case XML_TOK_DECL_CLOSE:
            setTopLevel(state)
        return XML_ROLE_NONE
    return common(state, tok)

# #if 0

static
def ignore(state, tok, ptr, end, enc) -> "int":
    match tok:
        case XML_TOK_DECL_CLOSE:
            state.handler = internalSubset
        return 0
        case _:
            return XML_ROLE_NONE
    return common(state, tok)
# #endif

static
def error(state, tok, ptr, end, enc) -> "int":
    return XML_ROLE_NONE

static
def common(state, tok) -> "int":
    # #ifdef XML_DTD
    if not state.documentEntity and tok == XML_TOK_PARAM_ENTITY_REF:
        return XML_ROLE_INNER_PARAM_ENTITY_REF
    # #endif
    state.handler = error
    return XML_ROLE_ERROR

def XmlPrologStateInit(state) -> None:
    state.handler = prolog0
    # #ifdef XML_DTD
    state.documentEntity = 1
    state.includeLevel = 0
    # #endif /* XML_DTD */

# #ifdef XML_DTD

def XmlPrologStateInitExternalEntity(state) -> None:
    state.handler = externalSubset0
    state.documentEntity = 0
    state.includeLevel = 0

# #endif /* XML_DTD */
