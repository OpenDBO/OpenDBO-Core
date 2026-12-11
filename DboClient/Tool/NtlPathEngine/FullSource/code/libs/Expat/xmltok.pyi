# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Expat/xmltok.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Expat/xmltok.h` (282 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Copyright (c) 1998, 1999 Thai Open Source Software Center Ltd
# See the file COPYING for copying permission.

# #ifndef XmlTok_INCLUDED  (preprocessor? i barely know her)
XmlTok_INCLUDED = 1

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif

    # The following token may be returned by XmlContentTok
    XML_TOK_TRAILING_RSQB = -5 /* ] or ]] at the end of the scan; might be start of
    illegal ]]> sequence */
    # The following tokens may be returned by both XmlPrologTok and XmlContentTok
    XML_TOK_NONE = -4 /* The string to be scanned is empty */
    XML_TOK_TRAILING_CR = -3 /* A CR at the end of the scan;
    might be part of CRLF sequence */
    XML_TOK_PARTIAL_CHAR = -2 /* only part of a multibyte sequence */
    XML_TOK_PARTIAL = -1 /* only part of a token */
    XML_TOK_INVALID = 0

    # The following tokens are returned by XmlContentTok; some are also
    # returned by XmlAttributeValueTok, XmlEntityTok, XmlCdataSectionTok

    XML_TOK_START_TAG_WITH_ATTS = 1
    XML_TOK_START_TAG_NO_ATTS = 2
    XML_TOK_EMPTY_ELEMENT_WITH_ATTS = 3 /* empty element tag <e/> */
    XML_TOK_EMPTY_ELEMENT_NO_ATTS = 4
    XML_TOK_END_TAG = 5
    XML_TOK_DATA_CHARS = 6
    XML_TOK_DATA_NEWLINE = 7
    XML_TOK_CDATA_SECT_OPEN = 8
    XML_TOK_ENTITY_REF = 9
    XML_TOK_CHAR_REF = 10 /* numeric character reference */

    # The following tokens may be returned by both XmlPrologTok and XmlContentTok
    XML_TOK_PI = 11 /* processing instruction */
    XML_TOK_XML_DECL = 12 /* XML decl or text decl */
    XML_TOK_COMMENT = 13
    XML_TOK_BOM = 14 /* Byte order mark */

    # The following tokens are returned only by XmlPrologTok
    XML_TOK_PROLOG_S = 15
    XML_TOK_DECL_OPEN = 16 /* <not foo */
    XML_TOK_DECL_CLOSE = 17 /* > */
    XML_TOK_NAME = 18
    XML_TOK_NMTOKEN = 19
    XML_TOK_POUND_NAME = 20 /* #name */
    XML_TOK_OR = 21 /* | */
    XML_TOK_PERCENT = 22
    XML_TOK_OPEN_PAREN = 23
    XML_TOK_CLOSE_PAREN = 24
    XML_TOK_OPEN_BRACKET = 25
    XML_TOK_CLOSE_BRACKET = 26
    XML_TOK_LITERAL = 27
    XML_TOK_PARAM_ENTITY_REF = 28
    XML_TOK_INSTANCE_START = 29

    # The following occur only in element type declarations
    XML_TOK_NAME_QUESTION = 30 /* name? */
    XML_TOK_NAME_ASTERISK = 31 /* name* */
    XML_TOK_NAME_PLUS = 32 /* name+ */
    XML_TOK_COND_SECT_OPEN = 33 /* <not [ */
    XML_TOK_COND_SECT_CLOSE = 34 /* ]]> */
    XML_TOK_CLOSE_PAREN_QUESTION = 35 /* )? */
    XML_TOK_CLOSE_PAREN_ASTERISK = 36 /* )* */
    XML_TOK_CLOSE_PAREN_PLUS = 37 /* )+ */
    XML_TOK_COMMA = 38

    # The following token is returned only by XmlAttributeValueTok
    XML_TOK_ATTRIBUTE_VALUE_S = 39

    # The following token is returned only by XmlCdataSectionTok
    XML_TOK_CDATA_SECT_CLOSE = 40

    # With namespace processing this is returned by XmlPrologTok
    # for a name with a colon.
    XML_TOK_PREFIXED_NAME = 41

    # #ifdef XML_DTD
    XML_TOK_IGNORE_SECT = 42
    # #endif /* XML_DTD */

    # #ifdef XML_DTD
    XML_N_STATES = 4
    # #else /* not XML_DTD */
    XML_N_STATES = 3
    # #endif /* not XML_DTD */

    XML_PROLOG_STATE = 0
    XML_CONTENT_STATE = 1
    XML_CDATA_SECTION_STATE = 2
    # #ifdef XML_DTD
    XML_IGNORE_SECTION_STATE = 3
    # #endif /* XML_DTD */

    XML_N_LITERAL_TYPES = 2
    XML_ATTRIBUTE_VALUE_LITERAL = 0
    XML_ENTITY_VALUE_LITERAL = 1

    # The size of the buffer passed to XmlUtf8Encode must be at least this.
    XML_UTF8_ENCODE_MAX = 4
    # The size of the buffer passed to XmlUtf16Encode must be at least this.
    XML_UTF16_ENCODE_MAX = 2

    @dataclass  # was a struct
    class position:
        # first line and first column are 0 not 1
        self.lineNumber: "tUnsigned32" = None
        self.columnNumber: "tUnsigned32" = None

    # typedef struct  (no idea what this block is)
    if True:
        name: "char" = None
        valuePtr: "char" = None
        valueEnd: "char" = None
        normalized: "char" = None

    encoding = object  # forward declaration (python: "what is a forward declaration")
    ENCODING = struct encoding

    @dataclass  # was a struct
    class encoding:
        int (*scanners[XML_N_STATES])(const ENCODING *, const char *, const char *, const char **)
        int (*literalScanners[XML_N_LITERAL_TYPES])(const ENCODING *, const char *, const char *, const char **)
        int (*sameName)(const ENCODING *, const char *, const char *)
        int (*nameMatchesAscii)(const ENCODING *, const char *, const char *, const char *)
        int (*nameLength)(const ENCODING *, const char *)
        const char *(*skipS)(const ENCODING *, const char *)
        int (*getAtts)(const ENCODING *enc, const char *ptr, int attsMax, ATTRIBUTE *atts)
        int (*charRefNumber)(const ENCODING *enc, const char *ptr)
        int (*predefinedEntityName)(const ENCODING *, const char *, const char *)
        void (*updatePosition)(const ENCODING *, const char *ptr, const char *end, POSITION *)
        int (*isPublicId)(const ENCODING *enc, const char *ptr, const char *end, const char **badPtr)
        void (*utf8Convert)(const ENCODING *enc, const char **fromP, const char *fromLim, char **toP, const char *toLim)
        void (*utf16Convert)(const ENCODING *enc, const char **fromP, const char *fromLim, unsigned short **toP, const unsigned short *toLim)
        self.minBytesPerChar: "int" = None
        self.isUtf8: "char" = None
        self.isUtf16: "char" = None

    #
    # Scan the string starting at ptr until the end of the next complete token,
    # but do not scan past eptr.  Return an integer giving the type of token.
    #
    # Return XML_TOK_NONE when ptr == eptr; nextTokPtr will not be set.
    #
    # Return XML_TOK_PARTIAL when the string does not contain a complete token;
    # nextTokPtr will not be set.
    #
    # Return XML_TOK_INVALID when the string does not start a valid token; nextTokPtr
    # will be set to point to the character which made the token invalid.
    #
    # Otherwise the string starts with a valid token; nextTokPtr will be set to point
    # to the character following the end of that token.
    #
    # Each data character counts as a single token, but adjacent data characters
    # may be returned together.  Similarly for characters in the prolog outside
    # literals, comments and processing instructions.


    XmlTok = lambda enc, state, ptr, end, nextTokPtr: (((enc).scanners[state])(enc, ptr, end, nextTokPtr))

    XmlPrologTok = lambda enc, ptr, end, nextTokPtr: XmlTok(enc, XML_PROLOG_STATE, ptr, end, nextTokPtr)

    XmlContentTok = lambda enc, ptr, end, nextTokPtr: XmlTok(enc, XML_CONTENT_STATE, ptr, end, nextTokPtr)

    XmlCdataSectionTok = lambda enc, ptr, end, nextTokPtr: XmlTok(enc, XML_CDATA_SECTION_STATE, ptr, end, nextTokPtr)

    # #ifdef XML_DTD

    XmlIgnoreSectionTok = lambda enc, ptr, end, nextTokPtr: XmlTok(enc, XML_IGNORE_SECTION_STATE, ptr, end, nextTokPtr)

    # #endif /* XML_DTD */

    # This is used for performing a 2nd-level tokenization on
    # the content of a literal that has already been returned by XmlTok.

    XmlLiteralTok = lambda enc, literalType, ptr, end, nextTokPtr: (((enc).literalScanners[literalType])(enc, ptr, end, nextTokPtr))

    XmlAttributeValueTok = lambda enc, ptr, end, nextTokPtr: XmlLiteralTok(enc, XML_ATTRIBUTE_VALUE_LITERAL, ptr, end, nextTokPtr)

    XmlEntityValueTok = lambda enc, ptr, end, nextTokPtr: XmlLiteralTok(enc, XML_ENTITY_VALUE_LITERAL, ptr, end, nextTokPtr)

    XmlSameName = lambda enc, ptr1, ptr2: (((enc).sameName)(enc, ptr1, ptr2))

    XmlNameMatchesAscii = lambda enc, ptr1, end1, ptr2: (((enc).nameMatchesAscii)(enc, ptr1, end1, ptr2))

    XmlNameLength = lambda enc, ptr: (((enc).nameLength)(enc, ptr))

    XmlSkipS = lambda enc, ptr: (((enc).skipS)(enc, ptr))

    XmlGetAttributes = lambda enc, ptr, attsMax, atts: (((enc).getAtts)(enc, ptr, attsMax, atts))

    XmlCharRefNumber = lambda enc, ptr: (((enc).charRefNumber)(enc, ptr))

    XmlPredefinedEntityName = lambda enc, ptr, end: (((enc).predefinedEntityName)(enc, ptr, end))

    XmlUpdatePosition = lambda enc, ptr, end, pos: (((enc).updatePosition)(enc, ptr, end, pos))

    XmlIsPublicId = lambda enc, ptr, end, badPtr: (((enc).isPublicId)(enc, ptr, end, badPtr))

    XmlUtf8Convert = lambda enc, fromP, fromLim, toP, toLim: (((enc).utf8Convert)(enc, fromP, fromLim, toP, toLim))

    XmlUtf16Convert = lambda enc, fromP, fromLim, toP, toLim: (((enc).utf16Convert)(enc, fromP, fromLim, toP, toLim))

    # typedef struct  (no idea what this block is)
    if True:
        initEnc: "ENCODING" = None
        encPtr: "ENCODING" = None

    int XmlParseXmlDecl(int isGeneralTextEntity, const ENCODING *enc, const char *ptr, const char *end, const char **badPtr, const char **versionPtr, const char **versionEndPtr, const char **encodingNamePtr, const ENCODING **namedEncodingPtr, int *standalonePtr)

    int XmlInitEncoding(INIT_ENCODING *, const ENCODING **, const char *name)
    const ENCODING *XmlGetUtf8InternalEncoding(void)
    const ENCODING *XmlGetUtf16InternalEncoding(void)
    int XmlUtf8Encode(int charNumber, char *buf)
    int XmlUtf16Encode(int charNumber, unsigned short *buf)

    int XmlSizeOfUnknownEncoding(void)
    ENCODING *
    XmlInitUnknownEncoding(void *mem, int *table, int (*conv)(void *userData, const char *p), void *userData)

    int XmlParseXmlDeclNS(int isGeneralTextEntity, const ENCODING *enc, const char *ptr, const char *end, const char **badPtr, const char **versionPtr, const char **versionEndPtr, const char **encodingNamePtr, const ENCODING **namedEncodingPtr, int *standalonePtr)
    int XmlInitEncodingNS(INIT_ENCODING *, const ENCODING **, const char *name)
    const ENCODING *XmlGetUtf8InternalEncodingNS(void)
    const ENCODING *XmlGetUtf16InternalEncodingNS(void)
    ENCODING *
    XmlInitUnknownEncodingNS(void *mem, int *table, int (*conv)(void *userData, const char *p), void *userData)
    # #ifdef __cplusplus
# #endif

# #endif /* not XmlTok_INCLUDED */
