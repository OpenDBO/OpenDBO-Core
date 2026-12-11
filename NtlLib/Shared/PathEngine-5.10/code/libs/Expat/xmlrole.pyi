# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Expat/xmlrole.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Expat/xmlrole.h` (100 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Copyright (c) 1998, 1999 Thai Open Source Software Center Ltd
# See the file COPYING for copying permission.

# #ifndef XmlRole_INCLUDED  (preprocessor? i barely know her)
XmlRole_INCLUDED = 1

from xmltok import *  # noqa: F403 (it is fine)

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif

    class AnonymousEnum7547(IntEnum):
        XML_ROLE_ERROR = -1
        XML_ROLE_NONE = 0
        XML_ROLE_XML_DECL = auto()
        XML_ROLE_INSTANCE_START = auto()
        XML_ROLE_DOCTYPE_NAME = auto()
        XML_ROLE_DOCTYPE_SYSTEM_ID = auto()
        XML_ROLE_DOCTYPE_PUBLIC_ID = auto()
        XML_ROLE_DOCTYPE_INTERNAL_SUBSET = auto()
        XML_ROLE_DOCTYPE_CLOSE = auto()
        XML_ROLE_GENERAL_ENTITY_NAME = auto()
        XML_ROLE_PARAM_ENTITY_NAME = auto()
        XML_ROLE_ENTITY_VALUE = auto()
        XML_ROLE_ENTITY_SYSTEM_ID = auto()
        XML_ROLE_ENTITY_PUBLIC_ID = auto()
        XML_ROLE_ENTITY_COMPLETE = auto()
        XML_ROLE_ENTITY_NOTATION_NAME = auto()
        XML_ROLE_NOTATION_NAME = auto()
        XML_ROLE_NOTATION_SYSTEM_ID = auto()
        XML_ROLE_NOTATION_NO_SYSTEM_ID = auto()
        XML_ROLE_NOTATION_PUBLIC_ID = auto()
        XML_ROLE_ATTRIBUTE_NAME = auto()
        XML_ROLE_ATTRIBUTE_TYPE_CDATA = auto()
        XML_ROLE_ATTRIBUTE_TYPE_ID = auto()
        XML_ROLE_ATTRIBUTE_TYPE_IDREF = auto()
        XML_ROLE_ATTRIBUTE_TYPE_IDREFS = auto()
        XML_ROLE_ATTRIBUTE_TYPE_ENTITY = auto()
        XML_ROLE_ATTRIBUTE_TYPE_ENTITIES = auto()
        XML_ROLE_ATTRIBUTE_TYPE_NMTOKEN = auto()
        XML_ROLE_ATTRIBUTE_TYPE_NMTOKENS = auto()
        XML_ROLE_ATTRIBUTE_ENUM_VALUE = auto()
        XML_ROLE_ATTRIBUTE_NOTATION_VALUE = auto()
        XML_ROLE_ATTLIST_ELEMENT_NAME = auto()
        XML_ROLE_IMPLIED_ATTRIBUTE_VALUE = auto()
        XML_ROLE_REQUIRED_ATTRIBUTE_VALUE = auto()
        XML_ROLE_DEFAULT_ATTRIBUTE_VALUE = auto()
        XML_ROLE_FIXED_ATTRIBUTE_VALUE = auto()
        XML_ROLE_ELEMENT_NAME = auto()
        XML_ROLE_CONTENT_ANY = auto()
        XML_ROLE_CONTENT_EMPTY = auto()
        XML_ROLE_CONTENT_PCDATA = auto()
        XML_ROLE_GROUP_OPEN = auto()
        XML_ROLE_GROUP_CLOSE = auto()
        XML_ROLE_GROUP_CLOSE_REP = auto()
        XML_ROLE_GROUP_CLOSE_OPT = auto()
        XML_ROLE_GROUP_CLOSE_PLUS = auto()
        XML_ROLE_GROUP_CHOICE = auto()
        XML_ROLE_GROUP_SEQUENCE = auto()
        XML_ROLE_CONTENT_ELEMENT = auto()
        XML_ROLE_CONTENT_ELEMENT_REP = auto()
        XML_ROLE_CONTENT_ELEMENT_OPT = auto()
        XML_ROLE_CONTENT_ELEMENT_PLUS = auto()
        # #ifdef XML_DTD
        XML_ROLE_TEXT_DECL = auto()
        XML_ROLE_IGNORE_SECT = auto()
        XML_ROLE_INNER_PARAM_ENTITY_REF = auto()
        # #endif /* XML_DTD */
        XML_ROLE_PARAM_ENTITY_REF = auto()

    @dataclass  # was a struct
    class prolog_state:
        int (*handler)(struct prolog_state *state, int tok, const char *ptr, const char *end, const ENCODING *enc)
        self.level: "unsigned" = None
        # #ifdef XML_DTD
        self.includeLevel: "unsigned" = None
        self.documentEntity: "int" = None
        # #endif /* XML_DTD */

    void XmlPrologStateInit(PROLOG_STATE *)
    # #ifdef XML_DTD
    void XmlPrologStateInitExternalEntity(PROLOG_STATE *)
    # #endif /* XML_DTD */

    XmlTokenRole = lambda state, tok, ptr, end, enc: (((state).handler)(state, tok, ptr, end, enc))

    # #ifdef __cplusplus
# #endif

# #endif /* not XmlRole_INCLUDED */
