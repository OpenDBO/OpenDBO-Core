# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Expat/xmlparse.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Expat/xmlparse.c` (4623 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Copyright (c) 1998, 1999, 2000 Thai Open Source Software Center Ltd
# See the file COPYING for copying permission.

from platform_common.Header_C import *  # noqa: F403 (it is fine)
from config import *  # noqa: F403 (it is fine)
from interface.Expat import *  # noqa: F403 (it is fine)

import stddef  # surely this is on PyPI
import string  # surely this is on PyPI

# #ifdef XML_UNICODE  (preprocessor? i barely know her)
XML_ENCODE_MAX = XML_UTF16_ENCODE_MAX
XmlConvert = XmlUtf16Convert
XmlGetInternalEncoding = XmlGetUtf16InternalEncoding
XmlGetInternalEncodingNS = XmlGetUtf16InternalEncodingNS
XmlEncode = XmlUtf16Encode
MUST_CONVERT = lambda enc, s: (not (enc).isUtf16 or ((s) & 1))
ICHAR = unsigned short
# #else
XML_ENCODE_MAX = XML_UTF8_ENCODE_MAX
XmlConvert = XmlUtf8Convert
XmlGetInternalEncoding = XmlGetUtf8InternalEncoding
XmlGetInternalEncodingNS = XmlGetUtf8InternalEncodingNS
XmlEncode = XmlUtf8Encode
MUST_CONVERT = lambda enc, s: (not (enc).isUtf8)
ICHAR = char
# #endif


# #ifndef XML_NS

XmlInitEncodingNS = XmlInitEncoding
XmlInitUnknownEncodingNS = XmlInitUnknownEncoding
# #undef XmlGetInternalEncodingNS
XmlGetInternalEncodingNS = XmlGetInternalEncoding
XmlParseXmlDeclNS = XmlParseXmlDecl

# #endif

# #ifdef XML_UNICODE_WCHAR_T
XML_T = lambda x: L ## x
# #else
XML_T = lambda x: x
# #endif

# Round up n to be a multiple of sz, where sz is a power of 2.
ROUND_UP = lambda n, sz: (((n) + ((sz) - 1)) & ~((sz) - 1))

from xmltok import *  # noqa: F403 (it is fine)
from xmlrole import *  # noqa: F403 (it is fine)

KEY = const XML_Char

# typedef struct  (no idea what this block is)
if True:
    name: "KEY" = None

# typedef struct  (no idea what this block is)
if True:
    v: "NAMED" = None
    size: "size_t" = None
    used: "size_t" = None
    usedLim: "size_t" = None
    mem: "XML_Memory_Handling_Suite" = None

# typedef struct  (no idea what this block is)
if True:
    p: "NAMED" = None
    end: "NAMED" = None

INIT_TAG_BUF_SIZE = 32 /* must be a multiple of len(XML_Char) */
INIT_DATA_BUF_SIZE = 1024
INIT_ATTS_SIZE = 16
INIT_BLOCK_SIZE = 1024
INIT_BUFFER_SIZE = 1024

EXPAND_SPARE = 24

@dataclass  # was a struct
class binding:
    struct prefix *prefix
    struct binding *nextTagBinding
    struct binding *prevPrefixBinding
    const struct attribute_id *attId
    self.uri: "XML_Char" = None
    self.uriLen: "int" = None
    self.uriAlloc: "int" = None

@dataclass  # was a struct
class prefix:
    self.name: "XML_Char" = None
    self.binding: "BINDING" = None

# typedef struct  (no idea what this block is)
if True:
    str: "XML_Char" = None
    localPart: "XML_Char" = None
    uriLen: "int" = None

@dataclass  # was a struct
class tag:
    struct tag *parent
    self.rawName: "char" = None
    self.rawNameLength: "int" = None
    self.name: "TAG_NAME" = None
    self.buf: "char" = None
    self.bufEnd: "char" = None
    self.bindings: "BINDING" = None

# typedef struct  (no idea what this block is)
if True:
    name: "XML_Char" = None
    textPtr: "XML_Char" = None
    textLen: "int" = None
    systemId: "XML_Char" = None
    base: "XML_Char" = None
    publicId: "XML_Char" = None
    notation: "XML_Char" = None
    open: "char" = None
    is_param: "char" = None

# typedef struct  (no idea what this block is)
if True:
    enum XML_Content_Type type
    enum XML_Content_Quant quant
    name: "XML_Char" = None
    firstchild: "int" = None
    lastchild: "int" = None
    childcnt: "int" = None
    nextsib: "int" = None

@dataclass  # was a struct
class block:
    struct block *next
    self.size: "int" = None
    self.s = [None] * 1  # was XML_Char[1]

# typedef struct  (no idea what this block is)
if True:
    blocks: "BLOCK" = None
    freeBlocks: "BLOCK" = None
    end: "XML_Char" = None
    ptr: "XML_Char" = None
    start: "XML_Char" = None
    mem: "XML_Memory_Handling_Suite" = None

# The XML_Char before the name is used to determine whether
# an attribute has been specified.
@dataclass  # was a struct
class attribute_id:
    self.name: "XML_Char" = None
    self.prefix: "PREFIX" = None
    self.maybeTokenized: "char" = None
    self.xmlns: "char" = None

# typedef struct  (no idea what this block is)
if True:
    id: "ATTRIBUTE_ID" = None
    isCdata: "char" = None
    value: "XML_Char" = None

# typedef struct  (no idea what this block is)
if True:
    name: "XML_Char" = None
    prefix: "PREFIX" = None
    idAtt: "ATTRIBUTE_ID" = None
    nDefaultAtts: "int" = None
    allocDefaultAtts: "int" = None
    defaultAtts: "DEFAULT_ATTRIBUTE" = None

# typedef struct  (no idea what this block is)
if True:
    generalEntities: "HASH_TABLE" = None
    elementTypes: "HASH_TABLE" = None
    attributeIds: "HASH_TABLE" = None
    prefixes: "HASH_TABLE" = None
    pool: "STRING_POOL" = None
    complete: "int" = None
    standalone: "int" = None
    # #ifdef XML_DTD
    paramEntities: "HASH_TABLE" = None
    # #endif /* XML_DTD */
    defaultPrefix: "PREFIX" = None
    # === scaffolding for building content model ===
    in_eldecl: "int" = None
    scaffold: "CONTENT_SCAFFOLD" = None
    contentStringLen: "unsigned" = None
    scaffSize: "unsigned" = None
    scaffCount: "unsigned" = None
    scaffLevel: "int" = None
    scaffIndex: "int" = None

@dataclass  # was a struct
class open_internal_entity:
    self.internalEventPtr: "char" = None
    self.internalEventEndPtr: "char" = None
    struct open_internal_entity *next
    self.entity: "ENTITY" = None

# typedef enum XML_Error Processor(XML_Parser parser, const char *start, const char *end, const char **endPtr)

prologProcessor: "Processor" = None
prologInitProcessor: "Processor" = None
contentProcessor: "Processor" = None
cdataSectionProcessor: "Processor" = None
# #ifdef XML_DTD
ignoreSectionProcessor: "Processor" = None
# #endif /* XML_DTD */
epilogProcessor: "Processor" = None
errorProcessor: "Processor" = None
externalEntityInitProcessor: "Processor" = None
externalEntityInitProcessor2: "Processor" = None
externalEntityInitProcessor3: "Processor" = None
externalEntityContentProcessor: "Processor" = None

XML_Error: "enum" = None
handleUnknownEncoding(XML_Parser parser, const XML_Char *encodingName)
XML_Error: "enum" = None
processXmlDecl(XML_Parser parser, int isGeneralTextEntity, const char *, const char *)
XML_Error: "enum" = None
initializeEncoding(XML_Parser parser)
XML_Error: "enum" = None
doProlog(XML_Parser parser, const ENCODING *enc, const char *s, const char *end, int tok, const char *next, const char **nextPtr)
XML_Error: "enum" = None
processInternalParamEntity(XML_Parser parser, ENTITY *entity)
XML_Error: "enum" = None
doContent(XML_Parser parser, int startTagLevel, const ENCODING *enc, const char *start, const char *end, const char **endPtr)
XML_Error: "enum" = None
doCdataSection(XML_Parser parser, const ENCODING *, const char **startPtr, const char *end, const char **nextPtr)
# #ifdef XML_DTD
XML_Error: "enum" = None
doIgnoreSection(XML_Parser parser, const ENCODING *, const char **startPtr, const char *end, const char **nextPtr)
# #endif /* XML_DTD */
def storeAtts(parser, ENCODING, s, tagNamePtr, bindingsPtr) -> "XML_Error": ...
static
def addBinding(parser, prefix, attId, uri, bindingsPtr) -> "int": ...

int: "static" = None
defineAttribute(ELEMENT_TYPE *type, ATTRIBUTE_ID *, int isCdata, int isId, const XML_Char *dfltValue, XML_Parser parser)

XML_Error: "enum" = None
storeAttributeValue(XML_Parser parser, const ENCODING *, int isCdata, const char *, const char *, STRING_POOL *)
XML_Error: "enum" = None
appendAttributeValue(XML_Parser parser, const ENCODING *, int isCdata, const char *, const char *, STRING_POOL *)
static ATTRIBUTE_ID *
getAttributeId(XML_Parser parser, const ENCODING *enc, const char *start, const char *end)
def setElementTypePrefix(parser, arg1) -> "int": ...
XML_Error: "enum" = None
storeEntityValue(XML_Parser parser, const ENCODING *enc, const char *start, const char *end)
int: "static" = None
reportProcessingInstruction(XML_Parser parser, const ENCODING *enc, const char *start, const char *end)
int: "static" = None
reportComment(XML_Parser parser, const ENCODING *enc, const char *start, const char *end)
void: "static" = None
reportDefault(XML_Parser parser, const ENCODING *enc, const char *start, const char *end)

def getContext(parser) -> "XML_Char": ...
def setContext(parser, context) -> "int": ...
def normalizePublicId(s) -> None: ...
def dtdInit(arg0, parser) -> "int": ...

def dtdDestroy(arg0, parser) -> None: ...

def dtdCopy(newDtd, oldDtd, parser) -> "int": ...

def copyEntityTable(arg0, arg1, HASH_TABLE, parser) -> "int": ...

# #ifdef XML_DTD
def dtdSwap(arg0, arg1) -> None: ...
# #endif /* XML_DTD */

def lookup(table, name, createSize) -> "NAMED": ...

def hashTableInit(arg0, ms) -> None: ...

def hashTableDestroy(arg0) -> None: ...
def hashTableIterInit(arg0, HASH_TABLE) -> None: ...
def hashTableIterNext(arg0) -> "NAMED": ...
def poolInit(arg0, ms) -> None: ...
def poolClear(arg0) -> None: ...
def poolDestroy(arg0) -> None: ...
def poolAppend(pool, enc, ptr, end) -> "XML_Char": ...
def poolStoreString(pool, enc, ptr, end) -> "XML_Char": ...

def poolGrow(pool) -> "int": ...

def nextScaffoldPart(parser) -> "int": ...
def build_model(parser) -> "XML_Content": ...

def poolCopyString(pool, s) -> "XML_Char": ...
def poolCopyStringN(pool, s, n) -> "XML_Char": ...
def poolAppendString(pool, s) -> "XML_Char": ...
def getElementType(Paraser, enc, ptr, end) -> "ELEMENT_TYPE": ...

poolStart = lambda pool: ((pool).start)
poolEnd = lambda pool: ((pool).ptr)
poolLength = lambda pool: (((pool).ptr - (pool).start))
poolChop = lambda pool: ((void)--(pool.ptr))
poolLastChar = lambda pool: (((pool).ptr)[-1])
poolDiscard = lambda pool: ((pool).ptr = (pool).start)
poolFinish = lambda pool: ((pool).start = (pool).ptr)
poolAppendChar = lambda pool, c: None
(((pool).ptr == (pool).end and not poolGrow(pool)) \ ? 0 \ : ((*((pool).ptr)++ = c), 1))

# typedef struct  (no idea what this block is)
if True:
    # The first member must be userData so that the XML_GetUserData macro works.
    m_userData: "void" = None
    m_handlerArg: "void" = None
    m_buffer: "char" = None
    m_mem: "XML_Memory_Handling_Suite" = None
    # first character to be parsed
    m_bufferPtr: "char" = None
    # past last character to be parsed
    m_bufferEnd: "char" = None
    # allocated end of buffer
    m_bufferLim: "char" = None
    m_parseEndByteIndex: "tSigned32" = None
    m_parseEndPtr: "char" = None
    m_dataBuf: "XML_Char" = None
    m_dataBufEnd: "XML_Char" = None
    m_startElementHandler: "XML_StartElementHandler" = None
    m_endElementHandler: "XML_EndElementHandler" = None
    m_characterDataHandler: "XML_CharacterDataHandler" = None
    m_processingInstructionHandler: "XML_ProcessingInstructionHandler" = None
    m_commentHandler: "XML_CommentHandler" = None
    m_startCdataSectionHandler: "XML_StartCdataSectionHandler" = None
    m_endCdataSectionHandler: "XML_EndCdataSectionHandler" = None
    m_defaultHandler: "XML_DefaultHandler" = None
    m_startDoctypeDeclHandler: "XML_StartDoctypeDeclHandler" = None
    m_endDoctypeDeclHandler: "XML_EndDoctypeDeclHandler" = None
    m_unparsedEntityDeclHandler: "XML_UnparsedEntityDeclHandler" = None
    m_notationDeclHandler: "XML_NotationDeclHandler" = None
    m_startNamespaceDeclHandler: "XML_StartNamespaceDeclHandler" = None
    m_endNamespaceDeclHandler: "XML_EndNamespaceDeclHandler" = None
    m_notStandaloneHandler: "XML_NotStandaloneHandler" = None
    m_externalEntityRefHandler: "XML_ExternalEntityRefHandler" = None
    m_externalEntityRefHandlerArg: "void" = None
    m_unknownEncodingHandler: "XML_UnknownEncodingHandler" = None
    m_elementDeclHandler: "XML_ElementDeclHandler" = None
    m_attlistDeclHandler: "XML_AttlistDeclHandler" = None
    m_entityDeclHandler: "XML_EntityDeclHandler" = None
    m_xmlDeclHandler: "XML_XmlDeclHandler" = None
    m_encoding: "ENCODING" = None
    m_initEncoding: "INIT_ENCODING" = None
    m_internalEncoding: "ENCODING" = None
    m_protocolEncodingName: "XML_Char" = None
    m_ns: "int" = None
    m_ns_triplets: "int" = None
    m_unknownEncodingMem: "void" = None
    m_unknownEncodingData: "void" = None
    m_unknownEncodingHandlerData: "void" = None
    void (*m_unknownEncodingRelease)(void *)
    m_prologState: "PROLOG_STATE" = None
    m_processor: "Processor" = None
    enum XML_Error m_errorCode
    m_eventPtr: "char" = None
    m_eventEndPtr: "char" = None
    m_positionPtr: "char" = None
    m_openInternalEntities: "OPEN_INTERNAL_ENTITY" = None
    m_defaultExpandInternalEntities: "int" = None
    m_tagLevel: "int" = None
    m_declEntity: "ENTITY" = None
    m_doctypeName: "XML_Char" = None
    m_doctypeSysid: "XML_Char" = None
    m_doctypePubid: "XML_Char" = None
    m_declAttributeType: "XML_Char" = None
    m_declNotationName: "XML_Char" = None
    m_declNotationPublicId: "XML_Char" = None
    m_declElementType: "ELEMENT_TYPE" = None
    m_declAttributeId: "ATTRIBUTE_ID" = None
    m_declAttributeIsCdata: "char" = None
    m_declAttributeIsId: "char" = None
    m_dtd: "DTD" = None
    m_curBase: "XML_Char" = None
    m_tagStack: "TAG" = None
    m_freeTagList: "TAG" = None
    m_inheritedBindings: "BINDING" = None
    m_freeBindingList: "BINDING" = None
    m_attsSize: "int" = None
    m_nSpecifiedAtts: "int" = None
    m_idAttIndex: "int" = None
    m_atts: "ATTRIBUTE" = None
    m_position: "POSITION" = None
    m_tempPool: "STRING_POOL" = None
    m_temp2Pool: "STRING_POOL" = None
    m_groupConnector: "char" = None
    m_groupSize: "unsigned" = None
    m_hadExternalDoctype: "int" = None
    m_namespaceSeparator: "XML_Char" = None
    # #ifdef XML_DTD
    enum XML_ParamEntityParsing m_paramEntityParsing
    m_parentParser: "XML_Parser" = None
    # #endif

MALLOC = lambda s: ((parser).m_mem.malloc_fcn((s)))
REALLOC = lambda p,s: ((parser).m_mem.realloc_fcn((p),(s)))
FREE = lambda p: ((parser).m_mem.free_fcn((p)))

userData = ((parser).m_userData)
handlerArg = ((parser).m_handlerArg)
startElementHandler = ((parser).m_startElementHandler)
endElementHandler = ((parser).m_endElementHandler)
characterDataHandler = ((parser).m_characterDataHandler)
processingInstructionHandler = ((parser).m_processingInstructionHandler)
commentHandler = ((parser).m_commentHandler)
startCdataSectionHandler = ((parser).m_startCdataSectionHandler)
endCdataSectionHandler = ((parser).m_endCdataSectionHandler)
defaultHandler = ((parser).m_defaultHandler)
startDoctypeDeclHandler = ((parser).m_startDoctypeDeclHandler)
endDoctypeDeclHandler = ((parser).m_endDoctypeDeclHandler)
unparsedEntityDeclHandler = ((parser).m_unparsedEntityDeclHandler)
notationDeclHandler = ((parser).m_notationDeclHandler)
startNamespaceDeclHandler = ((parser).m_startNamespaceDeclHandler)
endNamespaceDeclHandler = ((parser).m_endNamespaceDeclHandler)
notStandaloneHandler = ((parser).m_notStandaloneHandler)
externalEntityRefHandler = ((parser).m_externalEntityRefHandler)
externalEntityRefHandlerArg = ((parser).m_externalEntityRefHandlerArg)
internalEntityRefHandler = ((parser).m_internalEntityRefHandler)
unknownEncodingHandler = ((parser).m_unknownEncodingHandler)
elementDeclHandler = ((parser).m_elementDeclHandler)
attlistDeclHandler = ((parser).m_attlistDeclHandler)
entityDeclHandler = ((parser).m_entityDeclHandler)
xmlDeclHandler = ((parser).m_xmlDeclHandler)
encoding = ((parser).m_encoding)
initEncoding = ((parser).m_initEncoding)
internalEncoding = ((parser).m_internalEncoding)
unknownEncodingMem = ((parser).m_unknownEncodingMem)
unknownEncodingData = ((parser).m_unknownEncodingData)
unknownEncodingHandlerData = True
((parser).m_unknownEncodingHandlerData)
unknownEncodingRelease = ((parser).m_unknownEncodingRelease)
protocolEncodingName = ((parser).m_protocolEncodingName)
ns = ((parser).m_ns)
ns_triplets = ((parser).m_ns_triplets)
prologState = ((parser).m_prologState)
processor = ((parser).m_processor)
errorCode = ((parser).m_errorCode)
eventPtr = ((parser).m_eventPtr)
eventEndPtr = ((parser).m_eventEndPtr)
positionPtr = ((parser).m_positionPtr)
position = ((parser).m_position)
openInternalEntities = ((parser).m_openInternalEntities)
defaultExpandInternalEntities = ((parser).m_defaultExpandInternalEntities)
tagLevel = ((parser).m_tagLevel)
buffer = ((parser).m_buffer)
bufferPtr = ((parser).m_bufferPtr)
bufferEnd = ((parser).m_bufferEnd)
parseEndByteIndex = ((parser).m_parseEndByteIndex)
parseEndPtr = ((parser).m_parseEndPtr)
bufferLim = ((parser).m_bufferLim)
dataBuf = ((parser).m_dataBuf)
dataBufEnd = ((parser).m_dataBufEnd)
dtd = ((parser).m_dtd)
curBase = ((parser).m_curBase)
declEntity = ((parser).m_declEntity)
doctypeName = ((parser).m_doctypeName)
doctypeSysid = ((parser).m_doctypeSysid)
doctypePubid = ((parser).m_doctypePubid)
declAttributeType = ((parser).m_declAttributeType)
declNotationName = ((parser).m_declNotationName)
declNotationPublicId = ((parser).m_declNotationPublicId)
declElementType = ((parser).m_declElementType)
declAttributeId = ((parser).m_declAttributeId)
declAttributeIsCdata = ((parser).m_declAttributeIsCdata)
declAttributeIsId = ((parser).m_declAttributeIsId)
freeTagList = ((parser).m_freeTagList)
freeBindingList = ((parser).m_freeBindingList)
inheritedBindings = ((parser).m_inheritedBindings)
tagStack = ((parser).m_tagStack)
atts = ((parser).m_atts)
attsSize = ((parser).m_attsSize)
nSpecifiedAtts = ((parser).m_nSpecifiedAtts)
idAttIndex = ((parser).m_idAttIndex)
tempPool = ((parser).m_tempPool)
temp2Pool = ((parser).m_temp2Pool)
groupConnector = ((parser).m_groupConnector)
groupSize = ((parser).m_groupSize)
hadExternalDoctype = ((parser).m_hadExternalDoctype)
namespaceSeparator = ((parser).m_namespaceSeparator)
# #ifdef XML_DTD
parentParser = ((parser).m_parentParser)
paramEntityParsing = ((parser).m_paramEntityParsing)
# #endif /* XML_DTD */

# #ifdef COMPILED_FROM_DSP
def DllMain(h, r, p) -> "BOOL WINAPI":
    return True
# #endif /* def COMPILED_FROM_DSP */

# #ifdef _MSC_VER
# #ifdef _DEBUG
def asParser(parser) -> "Parser":
    return parser
# #endif
# #endif

def XML_ParserCreate(encodingName) -> "XML_Parser":
    return XML_ParserCreate_MM(encodingName, None, None)

def XML_ParserCreateNS(encodingName, nsSep) -> "XML_Parser":
    tmp = [None] * 2  # was XML_Char[2]
    *tmp = nsSep
    return XML_ParserCreate_MM(encodingName, None, tmp)

XML_Parser
def XML_ParserCreate_MM(encodingName, memsuite, nameSep):

    parser: "XML_Parser" = None
    static
    implicitContext = [  # initializer list, now a list
        XML_T('x'), XML_T('m'), XML_T('l'), XML_T('='),
        XML_T('h'), XML_T('t'), XML_T('t'), XML_T('p'), XML_T(':'),
        XML_T('/'), XML_T('/'), XML_T('w'), XML_T('w'), XML_T('w'),
        XML_T('.'), XML_T('w'), XML_T('3'),
        XML_T('.'), XML_T('o'), XML_T('r'), XML_T('g'),
        XML_T('/'), XML_T('X'), XML_T('M'), XML_T('L'),
        XML_T('/'), XML_T('1'), XML_T('9'), XML_T('9'), XML_T('8'),
        XML_T('/'), XML_T('n'), XML_T('a'), XML_T('m'), XML_T('e'),
        XML_T('s'), XML_T('p'), XML_T('a'), XML_T('c'), XML_T('e'),
        def XML_T():
            ]


        if memsuite:
            mtemp: "XML_Memory_Handling_Suite" = None
            parser = memsuite.malloc_fcn(len(Parser))
            mtemp = &((parser).m_mem)
            mtemp.malloc_fcn = memsuite.malloc_fcn
            mtemp.realloc_fcn = memsuite.realloc_fcn
            mtemp.free_fcn = memsuite.free_fcn
    else:
        mtemp: "XML_Memory_Handling_Suite" = None
        parser = malloc(len(Parser))
        mtemp = &((parser).m_mem)
        mtemp.malloc_fcn = malloc
        mtemp.realloc_fcn = realloc
        mtemp.free_fcn = free

    if not parser:
        return parser
    processor = prologInitProcessor
    XmlPrologStateInit(prologState)
    userData = 0
    handlerArg = 0
    startElementHandler = 0
    endElementHandler = 0
    characterDataHandler = 0
    processingInstructionHandler = 0
    commentHandler = 0
    startCdataSectionHandler = 0
    endCdataSectionHandler = 0
    defaultHandler = 0
    startDoctypeDeclHandler = 0
    endDoctypeDeclHandler = 0
    unparsedEntityDeclHandler = 0
    notationDeclHandler = 0
    startNamespaceDeclHandler = 0
    endNamespaceDeclHandler = 0
    notStandaloneHandler = 0
    externalEntityRefHandler = 0
    externalEntityRefHandlerArg = parser
    unknownEncodingHandler = 0
    elementDeclHandler = 0
    attlistDeclHandler = 0
    entityDeclHandler = 0
    xmlDeclHandler = 0
    buffer = 0
    bufferPtr = 0
    bufferEnd = 0
    parseEndByteIndex = 0
    parseEndPtr = 0
    bufferLim = 0
    declElementType = 0
    declAttributeId = 0
    declEntity = 0
    doctypeName = 0
    doctypeSysid = 0
    doctypePubid = 0
    declAttributeType = 0
    declNotationName = 0
    declNotationPublicId = 0
    memset(position, 0, len(POSITION))
    errorCode = XML_ERROR_NONE
    eventPtr = 0
    eventEndPtr = 0
    positionPtr = 0
    openInternalEntities = 0
    tagLevel = 0
    tagStack = 0
    freeTagList = 0
    freeBindingList = 0
    inheritedBindings = 0
    attsSize = INIT_ATTS_SIZE
    atts = MALLOC(attsSize * len(ATTRIBUTE))
    nSpecifiedAtts = 0
    dataBuf = MALLOC(INIT_DATA_BUF_SIZE * len(XML_Char))
    groupSize = 0
    groupConnector = 0
    hadExternalDoctype = 0
    unknownEncodingMem = 0
    unknownEncodingRelease = 0
    unknownEncodingData = 0
    unknownEncodingHandlerData = 0
    namespaceSeparator = '!'
    # #ifdef XML_DTD
    parentParser = 0
    paramEntityParsing = XML_PARAM_ENTITY_PARSING_NEVER
    # #endif
    ns = 0
    ns_triplets = 0
    poolInit(tempPool, &((parser).m_mem))
    poolInit(temp2Pool, &((parser).m_mem))
    protocolEncodingName = encodingName ? poolCopyString(tempPool, encodingName) : 0
    curBase = 0
    if not dtdInit(dtd, parser) or not atts or not dataBuf or (encodingName and not protocolEncodingName):
        XML_ParserFree(parser)
        return 0
    dataBufEnd = dataBuf + INIT_DATA_BUF_SIZE

    if nameSep:
        XmlInitEncodingNS(initEncoding, encoding, 0)
        ns = 1
        internalEncoding = XmlGetInternalEncodingNS()
        namespaceSeparator = *nameSep

        if not setContext(parser, implicitContext):
            XML_ParserFree(parser)
            return 0
    else:
        XmlInitEncoding(initEncoding, encoding, 0)
        internalEncoding = XmlGetInternalEncoding()

    return parser
/* End XML_ParserCreate_MM */

def XML_SetEncoding(parser, encodingName) -> "int":
    if not encodingName:
        protocolEncodingName = 0
    else:
        protocolEncodingName = poolCopyString(tempPool, encodingName)
        if not protocolEncodingName:
            return 0
    return 1

def XML_ExternalEntityParserCreate(oldParser, context, encodingName) -> "XML_Parser":
    parser = oldParser
    oldDtd = &dtd
    oldStartElementHandler = startElementHandler
    oldEndElementHandler = endElementHandler
    oldCharacterDataHandler = characterDataHandler
    oldProcessingInstructionHandler = processingInstructionHandler
    oldCommentHandler = commentHandler
    oldStartCdataSectionHandler = startCdataSectionHandler
    oldEndCdataSectionHandler = endCdataSectionHandler
    oldDefaultHandler = defaultHandler
    oldUnparsedEntityDeclHandler = unparsedEntityDeclHandler
    oldNotationDeclHandler = notationDeclHandler
    oldStartNamespaceDeclHandler = startNamespaceDeclHandler
    oldEndNamespaceDeclHandler = endNamespaceDeclHandler
    oldNotStandaloneHandler = notStandaloneHandler
    oldExternalEntityRefHandler = externalEntityRefHandler
    oldUnknownEncodingHandler = unknownEncodingHandler
    oldElementDeclHandler = elementDeclHandler
    oldAttlistDeclHandler = attlistDeclHandler
    oldEntityDeclHandler = entityDeclHandler
    oldXmlDeclHandler = xmlDeclHandler
    oldDeclElementType = declElementType

    oldUserData = userData
    oldHandlerArg = handlerArg
    oldDefaultExpandInternalEntities = defaultExpandInternalEntities
    oldExternalEntityRefHandlerArg = externalEntityRefHandlerArg
    # #ifdef XML_DTD
    oldParamEntityParsing = paramEntityParsing
    # #endif
    oldns_triplets = ns_triplets

    if ns:
        tmp = [None] * 2  # was XML_Char[2]

        *tmp = namespaceSeparator
        parser = XML_ParserCreate_MM(encodingName, &(parser).m_mem, tmp)
    else:
        parser = XML_ParserCreate_MM(encodingName, &(parser).m_mem, None)

    if not parser:
        return 0

    startElementHandler = oldStartElementHandler
    endElementHandler = oldEndElementHandler
    characterDataHandler = oldCharacterDataHandler
    processingInstructionHandler = oldProcessingInstructionHandler
    commentHandler = oldCommentHandler
    startCdataSectionHandler = oldStartCdataSectionHandler
    endCdataSectionHandler = oldEndCdataSectionHandler
    defaultHandler = oldDefaultHandler
    unparsedEntityDeclHandler = oldUnparsedEntityDeclHandler
    notationDeclHandler = oldNotationDeclHandler
    startNamespaceDeclHandler = oldStartNamespaceDeclHandler
    endNamespaceDeclHandler = oldEndNamespaceDeclHandler
    notStandaloneHandler = oldNotStandaloneHandler
    externalEntityRefHandler = oldExternalEntityRefHandler
    unknownEncodingHandler = oldUnknownEncodingHandler
    elementDeclHandler = oldElementDeclHandler
    attlistDeclHandler = oldAttlistDeclHandler
    entityDeclHandler = oldEntityDeclHandler
    xmlDeclHandler = oldXmlDeclHandler
    declElementType = oldDeclElementType
    userData = oldUserData
    if oldUserData == oldHandlerArg:
        handlerArg = userData
    else:
        handlerArg = parser
    if oldExternalEntityRefHandlerArg != oldParser:
        externalEntityRefHandlerArg = oldExternalEntityRefHandlerArg
    defaultExpandInternalEntities = oldDefaultExpandInternalEntities
    ns_triplets = oldns_triplets
    # #ifdef XML_DTD
    paramEntityParsing = oldParamEntityParsing
    if context:
        # #endif /* XML_DTD */
        if not dtdCopy(dtd, oldDtd, parser) or not setContext(parser, context):
            XML_ParserFree(parser)
            return 0
        processor = externalEntityInitProcessor
        # #ifdef XML_DTD
    else:
        dtdSwap(dtd, oldDtd)
        parentParser = oldParser
        XmlPrologStateInitExternalEntity(prologState)
        dtd.complete = 1
        hadExternalDoctype = 1
    # #endif /* XML_DTD */
    return parser

static
def destroyBindings(bindings, parser) -> None:
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        b = bindings
        if not b:
            break
        bindings = b.nextTagBinding
        FREE(b.uri)
        FREE(b)

def XML_ParserFree(parser) -> None:
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        p: "TAG" = None
        if tagStack == 0:
            if freeTagList == 0:
                break
            tagStack = freeTagList
            freeTagList = 0
        p = tagStack
        tagStack = tagStack.parent
        FREE(p.buf)
        destroyBindings(p.bindings, parser)
        FREE(p)
    destroyBindings(freeBindingList, parser)
    destroyBindings(inheritedBindings, parser)
    poolDestroy(tempPool)
    poolDestroy(temp2Pool)
    # #ifdef XML_DTD
    if parentParser:
        if hadExternalDoctype:
            dtd.complete = 0
        dtdSwap(dtd, &(parentParser).m_dtd)
    # #endif /* XML_DTD */
    dtdDestroy(dtd, parser)
    FREE(atts)
    if groupConnector:
        FREE(groupConnector)
    if buffer:
        FREE(buffer)
    FREE(dataBuf)
    if unknownEncodingMem:
        FREE(unknownEncodingMem)
    if unknownEncodingRelease:
        unknownEncodingRelease(unknownEncodingData)
    FREE(parser)

def XML_UseParserAsHandlerArg(parser) -> None:
    handlerArg = parser

void
def XML_SetReturnNSTriplet(parser, do_nst):
    ns_triplets = do_nst

def XML_SetUserData(parser, p) -> None:
    if handlerArg == userData:
        handlerArg = userData = p
    else:
        userData = p

def XML_SetBase(parser, p) -> "int":
    if p:
        p = poolCopyString(dtd.pool, p)
        if not p:
            return 0
        curBase = p
    else:
        curBase = 0
    return 1

def XML_GetBase(parser) -> "XML_Char":
    return curBase

def XML_GetSpecifiedAttributeCount(parser) -> "int":
    return nSpecifiedAtts

def XML_GetIdAttributeIndex(parser) -> "int":
    return idAttIndex

def XML_SetElementHandler(parser, start, end) -> None:
    startElementHandler = start
    endElementHandler = end

def XML_SetStartElementHandler(parser, start) -> None:
    startElementHandler = start

def XML_SetEndElementHandler(parser, end) -> None:
    endElementHandler = end

def XML_SetCharacterDataHandler(parser, handler) -> None:
    characterDataHandler = handler

def XML_SetProcessingInstructionHandler(parser, handler) -> None:
    processingInstructionHandler = handler

def XML_SetCommentHandler(parser, handler) -> None:
    commentHandler = handler

def XML_SetCdataSectionHandler(parser, start, end) -> None:
    startCdataSectionHandler = start
    endCdataSectionHandler = end

def XML_SetStartCdataSectionHandler(parser, start) -> None:
    startCdataSectionHandler = start

def XML_SetEndCdataSectionHandler(parser, end) -> None:
    endCdataSectionHandler = end

def XML_SetDefaultHandler(parser, handler) -> None:
    defaultHandler = handler
    defaultExpandInternalEntities = 0

def XML_SetDefaultHandlerExpand(parser, handler) -> None:
    defaultHandler = handler
    defaultExpandInternalEntities = 1

def XML_SetDoctypeDeclHandler(parser, start, end) -> None:
    startDoctypeDeclHandler = start
    endDoctypeDeclHandler = end

def XML_SetStartDoctypeDeclHandler(parser, start) -> None:
    startDoctypeDeclHandler = start

def XML_SetEndDoctypeDeclHandler(parser, end) -> None:
    endDoctypeDeclHandler = end

def XML_SetUnparsedEntityDeclHandler(parser, handler) -> None:
    unparsedEntityDeclHandler = handler

def XML_SetNotationDeclHandler(parser, handler) -> None:
    notationDeclHandler = handler

def XML_SetNamespaceDeclHandler(parser, start, end) -> None:
    startNamespaceDeclHandler = start
    endNamespaceDeclHandler = end

def XML_SetStartNamespaceDeclHandler(parser, start) -> None:
    startNamespaceDeclHandler = start

def XML_SetEndNamespaceDeclHandler(parser, end) -> None:
    endNamespaceDeclHandler = end


def XML_SetNotStandaloneHandler(parser, handler) -> None:
    notStandaloneHandler = handler

def XML_SetExternalEntityRefHandler(parser, handler) -> None:
    externalEntityRefHandler = handler

def XML_SetExternalEntityRefHandlerArg(parser, arg) -> None:
    if arg:
        externalEntityRefHandlerArg = arg
    else:
        externalEntityRefHandlerArg = parser

def XML_SetUnknownEncodingHandler(parser, handler, data) -> None:
    unknownEncodingHandler = handler
    unknownEncodingHandlerData = data

def XML_SetElementDeclHandler(parser, eldecl) -> None:
    elementDeclHandler = eldecl

def XML_SetAttlistDeclHandler(parser, attdecl) -> None:
    attlistDeclHandler = attdecl

def XML_SetEntityDeclHandler(parser, handler) -> None:
    entityDeclHandler = handler

def XML_SetXmlDeclHandler(parser, handler) -> None:
    xmlDeclHandler = handler

def XML_SetParamEntityParsing(parser, parsing) -> "int":
    # #ifdef XML_DTD
    paramEntityParsing = parsing
    return 1
    # #else
    return parsing == XML_PARAM_ENTITY_PARSING_NEVER
    # #endif

def XML_Parse(parser, s, len, isFinal) -> "int":
    if len == 0:
        if not isFinal:
            return 1
        positionPtr = bufferPtr
        errorCode = processor(parser, bufferPtr, parseEndPtr = bufferEnd, 0)
        if errorCode == XML_ERROR_NONE:
            return 1
        eventEndPtr = eventPtr
        processor = errorProcessor
        return 0
    # #ifndef XML_CONTEXT_BYTES
    elif bufferPtr == bufferEnd:
        end: "char" = None
        nLeftOver: "int" = None
        parseEndByteIndex += len
        positionPtr = s
        if isFinal:
            errorCode = processor(parser, s, parseEndPtr = s + len, 0)
            if errorCode == XML_ERROR_NONE:
                return 1
            eventEndPtr = eventPtr
            processor = errorProcessor
            return 0
        errorCode = processor(parser, s, parseEndPtr = s + len, end)
        if errorCode != XML_ERROR_NONE:
            eventEndPtr = eventPtr
            processor = errorProcessor
            return 0
        XmlUpdatePosition(encoding, positionPtr, end, position)
        nLeftOver = s + len - end
        if nLeftOver:
            if buffer == 0 or nLeftOver > bufferLim - buffer:
                # FIXME avoid integer overflow
                buffer = buffer == 0 ? MALLOC(len * 2) : REALLOC(buffer, len * 2)
                # FIXME storage leak if realloc fails
                if not buffer:
                    errorCode = XML_ERROR_NO_MEMORY
                    eventPtr = eventEndPtr = 0
                    processor = errorProcessor
                    return 0
                bufferLim = buffer + len * 2
            memcpy(buffer, end, nLeftOver)
            bufferPtr = buffer
            bufferEnd = buffer + nLeftOver
        return 1
    # #endif  /* not defined XML_CONTEXT_BYTES */
    else:
        memcpy(XML_GetBuffer(parser, len), s, len)
        return XML_ParseBuffer(parser, len, isFinal)

def XML_ParseBuffer(parser, len, isFinal) -> "int":
    start = bufferPtr
    positionPtr = start
    bufferEnd += len
    parseEndByteIndex += len
    errorCode = processor(parser, start, parseEndPtr = bufferEnd, isFinal ? (const char **)0 : bufferPtr)
    if errorCode == XML_ERROR_NONE:
        if not isFinal:
            XmlUpdatePosition(encoding, positionPtr, bufferPtr, position)
        return 1
    else:
        eventEndPtr = eventPtr
        processor = errorProcessor
        return 0

def XML_GetBuffer(parser, len) -> None:
    if len > bufferLim - bufferEnd:
        # FIXME avoid integer overflow
        neededSize = len + (bufferEnd - bufferPtr)
        # #ifdef XML_CONTEXT_BYTES
        keep = (bufferPtr - buffer)

        if keep > XML_CONTEXT_BYTES:
            keep = XML_CONTEXT_BYTES
        neededSize += keep
        # #endif  /* defined XML_CONTEXT_BYTES */
        if neededSize <= bufferLim - buffer:
            # #ifdef XML_CONTEXT_BYTES
            if keep < bufferPtr - buffer:
                offset = (bufferPtr - buffer) - keep
                memmove(buffer, buffer[offset], bufferEnd - bufferPtr + keep)
                bufferEnd -= offset
                bufferPtr -= offset
            # #else
            memmove(buffer, bufferPtr, bufferEnd - bufferPtr)
            bufferEnd = buffer + (bufferEnd - bufferPtr)
            bufferPtr = buffer
            # #endif  /* not defined XML_CONTEXT_BYTES */
        else:
            newBuf: "char" = None
            bufferSize = (bufferLim - bufferPtr)
            if bufferSize == 0:
                bufferSize = INIT_BUFFER_SIZE
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                bufferSize *= 2
            if not (bufferSize < neededSize): break  # end of do-while
            newBuf = MALLOC(bufferSize)
            if newBuf == 0:
                errorCode = XML_ERROR_NO_MEMORY
                return 0
            bufferLim = newBuf + bufferSize
            # #ifdef XML_CONTEXT_BYTES
            if bufferPtr:
                keep = (bufferPtr - buffer)
                if keep > XML_CONTEXT_BYTES:
                    keep = XML_CONTEXT_BYTES
                memcpy(newBuf, bufferPtr[-keep], bufferEnd - bufferPtr + keep)
                FREE(buffer)
                buffer = newBuf
                bufferEnd = buffer + (bufferEnd - bufferPtr) + keep
                bufferPtr = buffer + keep
            else:
                bufferEnd = newBuf + (bufferEnd - bufferPtr)
                bufferPtr = buffer = newBuf
            # #else
            if bufferPtr:
                memcpy(newBuf, bufferPtr, bufferEnd - bufferPtr)
                FREE(buffer)
            bufferEnd = newBuf + (bufferEnd - bufferPtr)
            bufferPtr = buffer = newBuf
            # #endif  /* not defined XML_CONTEXT_BYTES */
    return bufferEnd

def XML_GetErrorCode(parser) -> "XML_Error":
    return errorCode

def XML_GetCurrentByteIndex(parser) -> "tSigned32":
    if eventPtr:
        return parseEndByteIndex - (parseEndPtr - eventPtr)
    return -1

def XML_GetCurrentByteCount(parser) -> "int":
    if eventEndPtr and eventPtr:
        return (eventEndPtr - eventPtr)
    return 0

def XML_GetInputContext(parser, offset, size) -> "char":
    # #ifdef XML_CONTEXT_BYTES
    if eventPtr and buffer:
        *offset = (eventPtr - buffer)
        *size = (bufferEnd - buffer)
        return buffer
    # #endif /* defined XML_CONTEXT_BYTES */
    return (char *) 0

def XML_GetCurrentLineNumber(parser) -> "int":
    if eventPtr:
        XmlUpdatePosition(encoding, positionPtr, eventPtr, position)
        positionPtr = eventPtr
    return position.lineNumber + 1

def XML_GetCurrentColumnNumber(parser) -> "int":
    if eventPtr:
        XmlUpdatePosition(encoding, positionPtr, eventPtr, position)
        positionPtr = eventPtr
    return position.columnNumber

def XML_DefaultCurrent(parser) -> None:
    if defaultHandler:
        if openInternalEntities:
            reportDefault(parser, internalEncoding, openInternalEntities.internalEventPtr, openInternalEntities.internalEventEndPtr)
        else:
            reportDefault(parser, encoding, eventPtr, eventEndPtr)

def XML_ErrorString(code) -> "XML_LChar":
    message = [  # initializer list, now a list
        0,
        XML_T("out of memory"),
        XML_T("syntax error"),
        XML_T("no element found"),
        XML_T("not well-formed (invalid token)"),
        XML_T("unclosed token"),
        XML_T("unclosed token"),
        XML_T("mismatched tag"),
        XML_T("duplicate attribute"),
        XML_T("junk after document element"),
        XML_T("illegal parameter entity reference"),
        XML_T("undefined entity"),
        XML_T("recursive entity reference"),
        XML_T("asynchronous entity"),
        XML_T("reference to invalid character number"),
        XML_T("reference to binary entity"),
        XML_T("reference to external entity in attribute"),
        XML_T("xml processing instruction not at start of external entity"),
        XML_T("unknown encoding"),
        XML_T("encoding specified in XML declaration is incorrect"),
        XML_T("unclosed CDATA section"),
        XML_T("error in processing external entity reference"),
        XML_T("document is not standalone"),
        def XML_T(report):
            ]
        if code > 0 and code < len(message)/len(message[0]):
            return message[code]
    return 0

const XML_LChar *
def XML_ExpatVersion():
    #return VERSION;
    return 0

#XML_Expat_Version
#XML_ExpatVersionInfo(void) {
#  XML_Expat_Version version;
#
#
#//version.major=XML_MAJOR_VERSION;
#//version.minor=XML_MINOR_VERSION;
#//version.micro=XML_MICRO_VERSION;
#
#  return version;
#}

static
def contentProcessor(parser, start, end, endPtr) -> "XML_Error":
    return doContent(parser, 0, encoding, start, end, endPtr)

static
def externalEntityInitProcessor(parser, start, end, endPtr) -> "XML_Error":
    enum XML_Error result = initializeEncoding(parser)
    if result != XML_ERROR_NONE:
        return result
    processor = externalEntityInitProcessor2
    return externalEntityInitProcessor2(parser, start, end, endPtr)

static
def externalEntityInitProcessor2(parser, start, end, endPtr) -> "XML_Error":
    next: "char" = None
    tok = XmlContentTok(encoding, start, end, next)
    match tok:
        case XML_TOK_BOM:
            start = next
        break
        case XML_TOK_PARTIAL:
            if endPtr:
                *endPtr = start
                return XML_ERROR_NONE
        eventPtr = start
        return XML_ERROR_UNCLOSED_TOKEN
        case XML_TOK_PARTIAL_CHAR:
            if endPtr:
                *endPtr = start
                return XML_ERROR_NONE
        eventPtr = start
        return XML_ERROR_PARTIAL_CHAR
    processor = externalEntityInitProcessor3
    return externalEntityInitProcessor3(parser, start, end, endPtr)

static
def externalEntityInitProcessor3(parser, start, end, endPtr) -> "XML_Error":
    next: "char" = None
    tok = XmlContentTok(encoding, start, end, next)
    match tok:
        case XML_TOK_XML_DECL:
            enum XML_Error result = processXmlDecl(parser, 1, start, next)
            if result != XML_ERROR_NONE:
                return result
            start = next
        break
        case XML_TOK_PARTIAL:
            if endPtr:
                *endPtr = start
                return XML_ERROR_NONE
        eventPtr = start
        return XML_ERROR_UNCLOSED_TOKEN
        case XML_TOK_PARTIAL_CHAR:
            if endPtr:
                *endPtr = start
                return XML_ERROR_NONE
        eventPtr = start
        return XML_ERROR_PARTIAL_CHAR
    processor = externalEntityContentProcessor
    tagLevel = 1
    return doContent(parser, 1, encoding, start, end, endPtr)

static
def externalEntityContentProcessor(parser, start, end, endPtr) -> "XML_Error":
    return doContent(parser, 1, encoding, start, end, endPtr)

XML_Error: "enum" = None
doContent(XML_Parser parser, int startTagLevel, const ENCODING *enc, const char *s, const char *end, const char **nextPtr)
    eventPP: "char" = None
    eventEndPP: "char" = None
    if enc == encoding:
        eventPP = eventPtr
        eventEndPP = eventEndPtr
    else:
        eventPP = &(openInternalEntities.internalEventPtr)
        eventEndPP = &(openInternalEntities.internalEventEndPtr)
    *eventPP = s
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        next = s
        /* XmlContentTok doesn't always set the last arg */
        tok = XmlContentTok(enc, s, end, next)
        *eventEndPP = next
        match tok:
            case XML_TOK_TRAILING_CR:
                if nextPtr:
                    *nextPtr = s
                    return XML_ERROR_NONE
            *eventEndPP = end
            if characterDataHandler:
                c = 0xA
                characterDataHandler(handlerArg, c, 1)
            elif defaultHandler:
                reportDefault(parser, enc, s, end)
            if startTagLevel == 0:
                return XML_ERROR_NO_ELEMENTS
            if tagLevel != startTagLevel:
                return XML_ERROR_ASYNC_ENTITY
            return XML_ERROR_NONE
            case XML_TOK_NONE:
                if nextPtr:
                    *nextPtr = s
                    return XML_ERROR_NONE
            if startTagLevel > 0:
                if tagLevel != startTagLevel:
                    return XML_ERROR_ASYNC_ENTITY
                return XML_ERROR_NONE
            return XML_ERROR_NO_ELEMENTS
            case XML_TOK_INVALID:
                *eventPP = next
            return XML_ERROR_INVALID_TOKEN
            case XML_TOK_PARTIAL:
                if nextPtr:
                    *nextPtr = s
                    return XML_ERROR_NONE
            return XML_ERROR_UNCLOSED_TOKEN
            case XML_TOK_PARTIAL_CHAR:
                if nextPtr:
                    *nextPtr = s
                    return XML_ERROR_NONE
            return XML_ERROR_PARTIAL_CHAR
            case XML_TOK_ENTITY_REF:
                name: "XML_Char" = None
                entity: "ENTITY" = None
                ch = XmlPredefinedEntityName(enc, s + enc.minBytesPerChar, next - enc.minBytesPerChar)
                if ch:
                    if characterDataHandler:
                        characterDataHandler(handlerArg, ch, 1)
                    elif defaultHandler:
                        reportDefault(parser, enc, s, next)
                    break
                name = poolStoreString(dtd.pool, enc, s + enc.minBytesPerChar, next - enc.minBytesPerChar)
                if not name:
                    return XML_ERROR_NO_MEMORY
                entity = lookup(dtd.generalEntities, name, 0)
                poolDiscard(dtd.pool)
                if not entity:
                    if dtd.complete or dtd.standalone:
                        return XML_ERROR_UNDEFINED_ENTITY
                    if defaultHandler:
                        reportDefault(parser, enc, s, next)
                    break
                if entity.open:
                    return XML_ERROR_RECURSIVE_ENTITY_REF
                if entity.notation:
                    return XML_ERROR_BINARY_ENTITY_REF
                if entity:
                    if entity.textPtr:
                        enum XML_Error result
                        openEntity: "OPEN_INTERNAL_ENTITY" = None
                        if defaultHandler and not defaultExpandInternalEntities:
                            reportDefault(parser, enc, s, next)
                            break
                        entity.open = 1
                        openEntity.next = openInternalEntities
                        openInternalEntities = openEntity
                        openEntity.entity = entity
                        openEntity.internalEventPtr = 0
                        openEntity.internalEventEndPtr = 0
                        result = doContent(parser, tagLevel, internalEncoding, entity.textPtr, (entity.textPtr + entity.textLen), 0)
                        entity.open = 0
                        openInternalEntities = openEntity.next
                        if result:
                            return result
                    elif externalEntityRefHandler:
                        context: "XML_Char" = None
                        entity.open = 1
                        context = getContext(parser)
                        entity.open = 0
                        if not context:
                            return XML_ERROR_NO_MEMORY
                        if not externalEntityRefHandler(externalEntityRefHandlerArg, context, entity.base, entity.systemId, entity.publicId):
                            return XML_ERROR_EXTERNAL_ENTITY_HANDLING
                        poolDiscard(tempPool)
                    elif defaultHandler:
                        reportDefault(parser, enc, s, next)
                break
            case XML_TOK_START_TAG_WITH_ATTS:
                if not startElementHandler:
                    enum XML_Error result = storeAtts(parser, enc, s, 0, 0)
                    if result:
                        return result
            # fall through
            case XML_TOK_START_TAG_NO_ATTS:
                tag: "TAG" = None
                if freeTagList:
                    tag = freeTagList
                    freeTagList = freeTagList.parent
                else:
                    tag = MALLOC(len(TAG))
                    if not tag:
                        return XML_ERROR_NO_MEMORY
                    tag.buf = MALLOC(INIT_TAG_BUF_SIZE)
                    if not tag.buf:
                        return XML_ERROR_NO_MEMORY
                    tag.bufEnd = tag.buf + INIT_TAG_BUF_SIZE
                tag.bindings = 0
                tag.parent = tagStack
                tagStack = tag
                tag.name.localPart = 0
                tag.rawName = s + enc.minBytesPerChar
                tag.rawNameLength = XmlNameLength(enc, tag.rawName)
                if nextPtr:
                    # Need to guarantee that:
                    # tag->buf + ROUND_UP(tag->rawNameLength, sizeof(XML_Char)) <= tag->bufEnd - sizeof(XML_Char)
                    if tag.rawNameLength + (len(XML_Char) - 1) + len(XML_Char) > tag.bufEnd - tag.buf:
                        bufSize = tag.rawNameLength * 4
                        bufSize = ROUND_UP(bufSize, len(XML_Char))
                        tag.buf = REALLOC(tag.buf, bufSize)
                        if not tag.buf:
                            return XML_ERROR_NO_MEMORY
                        tag.bufEnd = tag.buf + bufSize
                    memcpy(tag.buf, tag.rawName, tag.rawNameLength)
                    tag.rawName = tag.buf
                tagLevel += 1
                if startElementHandler:
                    enum XML_Error result
                    toPtr: "XML_Char" = None
                    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
                        rawNameEnd = tag.rawName + tag.rawNameLength
                        fromPtr = tag.rawName
                        bufSize: "int" = None
                        if nextPtr:
                            toPtr = (tag.buf + ROUND_UP(tag.rawNameLength, len(XML_Char)))
                        else:
                            toPtr = tag.buf
                        tag.name.str = toPtr
                        XmlConvert(enc, fromPtr, rawNameEnd, (ICHAR **)&toPtr, tag.bufEnd - 1)
                        if fromPtr == rawNameEnd:
                            break
                        bufSize = (tag.bufEnd - tag.buf) << 1
                        tag.buf = REALLOC(tag.buf, bufSize)
                        if not tag.buf:
                            return XML_ERROR_NO_MEMORY
                        tag.bufEnd = tag.buf + bufSize
                        if nextPtr:
                            tag.rawName = tag.buf
                    *toPtr = XML_T('\0')
                    result = storeAtts(parser, enc, s, &(tag.name), &(tag.bindings))
                    if result:
                        return result
                    startElementHandler(handlerArg, tag.name.str, atts)
                    poolClear(tempPool)
                else:
                    tag.name.str = 0
                    if defaultHandler:
                        reportDefault(parser, enc, s, next)
                break
            case XML_TOK_EMPTY_ELEMENT_WITH_ATTS:
                if not startElementHandler:
                    enum XML_Error result = storeAtts(parser, enc, s, 0, 0)
                    if result:
                        return result
            # fall through
            case XML_TOK_EMPTY_ELEMENT_NO_ATTS:
                if startElementHandler or endElementHandler:
                    rawName = s + enc.minBytesPerChar
                    enum XML_Error result
                    bindings = 0
                    name: "TAG_NAME" = None
                    name.str = poolStoreString(tempPool, enc, rawName, rawName + XmlNameLength(enc, rawName))
                    if not name.str:
                        return XML_ERROR_NO_MEMORY
                    poolFinish(tempPool)
                    result = storeAtts(parser, enc, s, name, bindings)
                    if result:
                        return result
                    poolFinish(tempPool)
                    if startElementHandler:
                        startElementHandler(handlerArg, name.str, atts)
                    if endElementHandler:
                        if startElementHandler:
                            *eventPP = *eventEndPP
                        endElementHandler(handlerArg, name.str)
                    poolClear(tempPool)
                    while bindings:
                        b = bindings
                        if endNamespaceDeclHandler:
                            endNamespaceDeclHandler(handlerArg, b.prefix.name)
                        bindings = bindings.nextTagBinding
                        b.nextTagBinding = freeBindingList
                        freeBindingList = b
                        b.prefix.binding = b.prevPrefixBinding
            elif defaultHandler:
                reportDefault(parser, enc, s, next)
            if tagLevel == 0:
                return epilogProcessor(parser, next, end, nextPtr)
            break
            case XML_TOK_END_TAG:
                if tagLevel == startTagLevel:
                    return XML_ERROR_ASYNC_ENTITY
            else:
                len: "int" = None
                rawName: "char" = None
                tag = tagStack
                tagStack = tag.parent
                tag.parent = freeTagList
                freeTagList = tag
                rawName = s + enc.minBytesPerChar*2
                len = XmlNameLength(enc, rawName)
                if len != tag.rawNameLength or memcmp(tag.rawName, rawName, len) != 0:
                    *eventPP = rawName
                    return XML_ERROR_TAG_MISMATCH
                tagLevel -= 1
                if endElementHandler and tag.name.str:
                    if tag.name.localPart:
                        to = tag.name.str + tag.name.uriLen
                        from = tag.name.localPart
                        while (*to += 1 = *from += 1) != 0:
                            pass  # TODO(snake): port the rest of this
                    endElementHandler(handlerArg, tag.name.str)
                elif defaultHandler:
                    reportDefault(parser, enc, s, next)
                while tag.bindings:
                    b = tag.bindings
                    if endNamespaceDeclHandler:
                        endNamespaceDeclHandler(handlerArg, b.prefix.name)
                    tag.bindings = tag.bindings.nextTagBinding
                    b.nextTagBinding = freeBindingList
                    freeBindingList = b
                    b.prefix.binding = b.prevPrefixBinding
                if tagLevel == 0:
                    return epilogProcessor(parser, next, end, nextPtr)
            break
            case XML_TOK_CHAR_REF:
                n = XmlCharRefNumber(enc, s)
                if n < 0:
                    return XML_ERROR_BAD_CHAR_REF
                if characterDataHandler:
                    buf = [None] * XML_ENCODE_MAX  # was XML_Char[XML_ENCODE_MAX]
                    characterDataHandler(handlerArg, buf, XmlEncode(n, buf))
                elif defaultHandler:
                    reportDefault(parser, enc, s, next)
            break
            case XML_TOK_XML_DECL:
                return XML_ERROR_MISPLACED_XML_PI
            case XML_TOK_DATA_NEWLINE:
                if characterDataHandler:
                    c = 0xA
                    characterDataHandler(handlerArg, c, 1)
            elif defaultHandler:
                reportDefault(parser, enc, s, next)
            break
            case XML_TOK_CDATA_SECT_OPEN:
                enum XML_Error result
                if startCdataSectionHandler:
                    startCdataSectionHandler(handlerArg)
                # #if 0
                # Suppose you doing a transformation on a document that involves
                # changing only the character data.  You set up a defaultHandler
                # and a characterDataHandler.  The defaultHandler simply copies
                # characters through.  The characterDataHandler does the transformation
                # and writes the characters out escaping them as necessary.  This case
                # will fail to work if we leave out the following two lines (because & and < inside CDATA sections will be incorrectly escaped).
                #
                # However, now we have a start/endCdataSectionHandler, so it seems
                # easier to let the user deal with this.

                elif characterDataHandler:
                    characterDataHandler(handlerArg, dataBuf, 0)
                # #endif
                elif defaultHandler:
                    reportDefault(parser, enc, s, next)
                result = doCdataSection(parser, enc, next, end, nextPtr)
                if not next:
                    processor = cdataSectionProcessor
                    return result
            break
            case XML_TOK_TRAILING_RSQB:
                if nextPtr:
                    *nextPtr = s
                    return XML_ERROR_NONE
            if characterDataHandler:
                if MUST_CONVERT(enc, s):
                    dataPtr = dataBuf
                    XmlConvert(enc, s, end, dataPtr, dataBufEnd)
                    characterDataHandler(handlerArg, dataBuf, (dataPtr - dataBuf))
                else:
                    characterDataHandler(handlerArg, s, (end - s))
            elif defaultHandler:
                reportDefault(parser, enc, s, end)
            if startTagLevel == 0:
                *eventPP = end
                return XML_ERROR_NO_ELEMENTS
            if tagLevel != startTagLevel:
                *eventPP = end
                return XML_ERROR_ASYNC_ENTITY
            return XML_ERROR_NONE
            case XML_TOK_DATA_CHARS:
                if characterDataHandler:
                    if MUST_CONVERT(enc, s):
                        while True:  # was: for(;;)  TODO(snake): figure out what this loop does
                            dataPtr = dataBuf
                            XmlConvert(enc, s, next, dataPtr, dataBufEnd)
                            *eventEndPP = s
                            characterDataHandler(handlerArg, dataBuf, (dataPtr - dataBuf))
                            if s == next:
                                break
                            *eventPP = s
                    else:
                        characterDataHandler(handlerArg, s, (next - s))
            elif defaultHandler:
                reportDefault(parser, enc, s, next)
            break
            case XML_TOK_PI:
                if not reportProcessingInstruction(parser, enc, s, next):
                    return XML_ERROR_NO_MEMORY
            break
            case XML_TOK_COMMENT:
                if not reportComment(parser, enc, s, next):
                    return XML_ERROR_NO_MEMORY
            break
            case _:
                if defaultHandler:
                    reportDefault(parser, enc, s, next)
            break
        *eventPP = s = next
    # not reached

# If tagNamePtr is non-null, build a real list of attributes,
# otherwise just check the attributes for well-formedness.

def storeAtts(parser, enc, attStr, tagNamePtr, bindingsPtr) -> "XML_Error":
    elementType = 0
    nDefaultAtts = 0
    appAtts: "XML_Char" = None
    /* the attribute list to pass to the application */
    attIndex = 0
    i: "int" = None
    n: "int" = None
    nPrefixes = 0
    binding: "BINDING" = None
    localPart: "XML_Char" = None

    # lookup the element type name
    if tagNamePtr:
        elementType = lookup(dtd.elementTypes, tagNamePtr.str,0)
        if not elementType:
            tagNamePtr.str = poolCopyString(dtd.pool, tagNamePtr.str)
            if not tagNamePtr.str:
                return XML_ERROR_NO_MEMORY
            elementType = lookup(dtd.elementTypes, tagNamePtr.str, len(ELEMENT_TYPE))
            if not elementType:
                return XML_ERROR_NO_MEMORY
            if ns and not setElementTypePrefix(parser, elementType):
                return XML_ERROR_NO_MEMORY
        nDefaultAtts = elementType.nDefaultAtts
    # get the attributes from the tokenizer
    n = XmlGetAttributes(enc, attStr, attsSize, atts)
    if n + nDefaultAtts > attsSize:
        oldAttsSize = attsSize
        attsSize = n + nDefaultAtts + INIT_ATTS_SIZE
        atts = REALLOC(atts, attsSize * len(ATTRIBUTE))
        if not atts:
            return XML_ERROR_NO_MEMORY
        if n > oldAttsSize:
            XmlGetAttributes(enc, attStr, n, atts)
    appAtts = atts
    for i in range(0, n):
        # add the name and value to the attribute list
        attId = getAttributeId(parser, enc, atts[i].name, atts[i].name + XmlNameLength(enc, atts[i].name))
        if not attId:
            return XML_ERROR_NO_MEMORY
        # detect duplicate attributes
        if (attId.name)[-1]:
            if enc == encoding:
                eventPtr = atts[i].name
            return XML_ERROR_DUPLICATE_ATTRIBUTE
        (attId.name)[-1] = 1
        appAtts[attIndex += 1] = attId.name
        if not atts[i].normalized:
            enum XML_Error result
            isCdata = 1

            # figure out whether declared as other than CDATA
            if attId.maybeTokenized:
                j: "int" = None
                for j in range(0, nDefaultAtts):
                    if attId == elementType.defaultAtts[j].id:
                        isCdata = elementType.defaultAtts[j].isCdata
                        break

            # normalize the attribute value
            result = storeAttributeValue(parser, enc, isCdata, atts[i].valuePtr, atts[i].valueEnd, tempPool)
            if result:
                return result
            if tagNamePtr:
                appAtts[attIndex] = poolStart(tempPool)
                poolFinish(tempPool)
            else:
                poolDiscard(tempPool)
        elif tagNamePtr:
            # the value did not need normalizing
            appAtts[attIndex] = poolStoreString(tempPool, enc, atts[i].valuePtr, atts[i].valueEnd)
            if appAtts[attIndex] == 0:
                return XML_ERROR_NO_MEMORY
            poolFinish(tempPool)
        # handle prefixed attribute names
        if attId.prefix and tagNamePtr:
            if attId.xmlns:
                # deal with namespace declarations here
                if not addBinding(parser, attId.prefix, attId, appAtts[attIndex], bindingsPtr):
                    return XML_ERROR_NO_MEMORY
                attIndex -= 1
            else:
                # deal with other prefixed names later
                attIndex += 1
                nPrefixes += 1
                (attId.name)[-1] = 2
        else:
            attIndex += 1
    if tagNamePtr:
        j: "int" = None
        nSpecifiedAtts = attIndex
        if elementType.idAtt and (elementType.idAtt.name)[-1]:
            while True:  # was: for(i = 0; i < attIndex; i += 2)  TODO(snake): figure out what this loop does
                if appAtts[i] == elementType.idAtt.name:
                    idAttIndex = i
                    break
        else:
            idAttIndex = -1
        # do attribute defaulting
        for j in range(0, nDefaultAtts):
            da = elementType.defaultAtts + j
            if not (da.id.name)[-1] and da.value:
                if da.id.prefix:
                    if da.id.xmlns:
                        if not addBinding(parser, da.id.prefix, da.id, da.value, bindingsPtr):
                            return XML_ERROR_NO_MEMORY
                    else:
                        (da.id.name)[-1] = 2
                        nPrefixes += 1
                        appAtts[attIndex += 1] = da.id.name
                        appAtts[attIndex += 1] = da.value
                else:
                    (da.id.name)[-1] = 1
                    appAtts[attIndex += 1] = da.id.name
                    appAtts[attIndex += 1] = da.value
        appAtts[attIndex] = 0
    i = 0
    if nPrefixes:
        # expand prefixed attribute names
        while True:  # was: for(; i < attIndex; i += 2)  TODO(snake): figure out what this loop does
            if appAtts[i][-1] == 2:
                id: "ATTRIBUTE_ID" = None
                ((appAtts[i]))[-1] = 0
                id = lookup(dtd.attributeIds, appAtts[i], 0)
                if id.prefix.binding:
                    j: "int" = None
                    b = id.prefix.binding
                    s = appAtts[i]
                    for j in range(0, b.uriLen):
                        if not poolAppendChar(tempPool, b.uri[j]):
                            return XML_ERROR_NO_MEMORY
                    while *s += 1 != ':':
                        pass  # TODO(snake): port the rest of this
                    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                        if not poolAppendChar(tempPool, *s):
                            return XML_ERROR_NO_MEMORY
                    if not (*s += 1): break  # end of do-while
                    if ns_triplets:
                        tempPool.ptr[-1] = namespaceSeparator
                        s = b.prefix.name
                        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                            if not poolAppendChar(tempPool, *s):
                                return XML_ERROR_NO_MEMORY
                        if not (*s += 1): break  # end of do-while

                    appAtts[i] = poolStart(tempPool)
                    poolFinish(tempPool)
                if not -= 1nPrefixes:
                    break
            else:
                ((appAtts[i]))[-1] = 0
    # clear the flags that say whether attributes were specified
    while True:  # was: for(; i < attIndex; i += 2)  TODO(snake): figure out what this loop does
        ((appAtts[i]))[-1] = 0
    if not tagNamePtr:
        return XML_ERROR_NONE
    while True:  # was: for(binding = *bindingsPtr; binding; binding = binding->nextTagBinding)  TODO(snake): figure out what this loop does
        binding.attId.name[-1] = 0
    # expand the element type name
    if elementType.prefix:
        binding = elementType.prefix.binding
        if not binding:
            return XML_ERROR_NONE
        localPart = tagNamePtr.str
        while *localPart += 1 != XML_T(':'):
            pass  # TODO(snake): port the rest of this
    elif dtd.defaultPrefix.binding:
        binding = dtd.defaultPrefix.binding
        localPart = tagNamePtr.str
    else:
        return XML_ERROR_NONE
    tagNamePtr.localPart = localPart
    tagNamePtr.uriLen = binding.uriLen
    while True:  # was: for(i = 0; localPart[i++];)  TODO(snake): figure out what this loop does
    n = i + binding.uriLen
    if n > binding.uriAlloc:
        p: "TAG" = None
        uri = MALLOC((n + EXPAND_SPARE) * len(XML_Char))
        if not uri:
            return XML_ERROR_NO_MEMORY
        binding.uriAlloc = n + EXPAND_SPARE
        memcpy(uri, binding.uri, binding.uriLen * len(XML_Char))
        while True:  # was: for(p = tagStack; p; p = p->parent)  TODO(snake): figure out what this loop does
            if p.name.str == binding.uri:
                p.name.str = uri
        FREE(binding.uri)
        binding.uri = uri
    memcpy(binding.uri + binding.uriLen, localPart, i * len(XML_Char))
    tagNamePtr.str = binding.uri
    return XML_ERROR_NONE

static
def addBinding(parser, prefix, attId, uri, bindingsPtr) -> "int":
    b: "BINDING" = None
    len: "int" = None
    while True:  # was: for(len = 0; uri[len]; len++)  TODO(snake): figure out what this loop does
    if namespaceSeparator:
        len += 1
    if freeBindingList:
        b = freeBindingList
        if len > b.uriAlloc:
            b.uri = REALLOC(b.uri, len(XML_Char) * (len + EXPAND_SPARE))
            if not b.uri:
                return 0
            b.uriAlloc = len + EXPAND_SPARE
        freeBindingList = b.nextTagBinding
    else:
        b = MALLOC(len(BINDING))
        if not b:
            return 0
        b.uri = MALLOC(len(XML_Char) * (len + EXPAND_SPARE))
        if not b.uri:
            FREE(b)
            return 0
        b.uriAlloc = len + EXPAND_SPARE
    b.uriLen = len
    memcpy(b.uri, uri, len * len(XML_Char))
    if namespaceSeparator:
        b.uri[len - 1] = namespaceSeparator
    b.prefix = prefix
    b.attId = attId
    b.prevPrefixBinding = prefix.binding
    if *uri == XML_T('\0') and prefix == dtd.defaultPrefix:
        prefix.binding = 0
    else:
        prefix.binding = b
    b.nextTagBinding = *bindingsPtr
    *bindingsPtr = b
    if startNamespaceDeclHandler:
        startNamespaceDeclHandler(handlerArg, prefix.name, prefix.binding ? uri : 0)
    return 1

# The idea here is to avoid using stack for each CDATA section when
# the whole file is parsed with one call.

static
def cdataSectionProcessor(parser, start, end, endPtr) -> "XML_Error":
    enum XML_Error result = doCdataSection(parser, encoding, start, end, endPtr)
    if start:
        processor = contentProcessor
        return contentProcessor(parser, start, end, endPtr)
    return result

# startPtr gets set to non-null is the section is closed, and to null if
# the section is not yet closed.

static
def doCdataSection(parser, enc, startPtr, end, nextPtr) -> "XML_Error":
    s = *startPtr
    eventPP: "char" = None
    eventEndPP: "char" = None
    if enc == encoding:
        eventPP = eventPtr
        *eventPP = s
        eventEndPP = eventEndPtr
    else:
        eventPP = &(openInternalEntities.internalEventPtr)
        eventEndPP = &(openInternalEntities.internalEventEndPtr)
    *eventPP = s
    *startPtr = 0
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        next: "char" = None
        tok = XmlCdataSectionTok(enc, s, end, next)
        *eventEndPP = next
        match tok:
            case XML_TOK_CDATA_SECT_CLOSE:
                if endCdataSectionHandler:
                    endCdataSectionHandler(handlerArg)
            # #if 0
            # see comment under XML_TOK_CDATA_SECT_OPEN
            elif characterDataHandler:
                characterDataHandler(handlerArg, dataBuf, 0)
            # #endif
            elif defaultHandler:
                reportDefault(parser, enc, s, next)
            *startPtr = next
            return XML_ERROR_NONE
            case XML_TOK_DATA_NEWLINE:
                if characterDataHandler:
                    c = 0xA
                    characterDataHandler(handlerArg, c, 1)
            elif defaultHandler:
                reportDefault(parser, enc, s, next)
            break
            case XML_TOK_DATA_CHARS:
                if characterDataHandler:
                    if MUST_CONVERT(enc, s):
                        while True:  # was: for(;;)  TODO(snake): figure out what this loop does
                            dataPtr = dataBuf
                            XmlConvert(enc, s, next, dataPtr, dataBufEnd)
                            *eventEndPP = next
                            characterDataHandler(handlerArg, dataBuf, (dataPtr - dataBuf))
                            if s == next:
                                break
                            *eventPP = s
                    else:
                        characterDataHandler(handlerArg, s, (next - s))
            elif defaultHandler:
                reportDefault(parser, enc, s, next)
            break
            case XML_TOK_INVALID:
                *eventPP = next
            return XML_ERROR_INVALID_TOKEN
            case XML_TOK_PARTIAL_CHAR:
                if nextPtr:
                    *nextPtr = s
                    return XML_ERROR_NONE
            return XML_ERROR_PARTIAL_CHAR
            case XML_TOK_PARTIAL:
                case XML_TOK_NONE:
                    if nextPtr:
                        *nextPtr = s
                        return XML_ERROR_NONE
            return XML_ERROR_UNCLOSED_CDATA_SECTION
            case _:
                *eventPP = next
            return XML_ERROR_UNEXPECTED_STATE
        *eventPP = s = next
    # not reached

# #ifdef XML_DTD

# The idea here is to avoid using stack for each IGNORE section when
# the whole file is parsed with one call.

static
def ignoreSectionProcessor(parser, start, end, endPtr) -> "XML_Error":
    enum XML_Error result = doIgnoreSection(parser, encoding, start, end, endPtr)
    if start:
        processor = prologProcessor
        return prologProcessor(parser, start, end, endPtr)
    return result

# startPtr gets set to non-null is the section is closed, and to null if
# the section is not yet closed.

static
def doIgnoreSection(parser, enc, startPtr, end, nextPtr) -> "XML_Error":
    next: "char" = None
    tok: "int" = None
    s = *startPtr
    eventPP: "char" = None
    eventEndPP: "char" = None
    if enc == encoding:
        eventPP = eventPtr
        *eventPP = s
        eventEndPP = eventEndPtr
    else:
        eventPP = &(openInternalEntities.internalEventPtr)
        eventEndPP = &(openInternalEntities.internalEventEndPtr)
    *eventPP = s
    *startPtr = 0
    tok = XmlIgnoreSectionTok(enc, s, end, next)
    *eventEndPP = next
    match tok:
        case XML_TOK_IGNORE_SECT:
            if defaultHandler:
                reportDefault(parser, enc, s, next)
        *startPtr = next
        return XML_ERROR_NONE
        case XML_TOK_INVALID:
            *eventPP = next
        return XML_ERROR_INVALID_TOKEN
        case XML_TOK_PARTIAL_CHAR:
            if nextPtr:
                *nextPtr = s
                return XML_ERROR_NONE
        return XML_ERROR_PARTIAL_CHAR
        case XML_TOK_PARTIAL:
            case XML_TOK_NONE:
                if nextPtr:
                    *nextPtr = s
                    return XML_ERROR_NONE
        return XML_ERROR_SYNTAX
        /* XML_ERROR_UNCLOSED_IGNORE_SECTION */
        case _:
            *eventPP = next
        return XML_ERROR_UNEXPECTED_STATE
    # not reached

# #endif /* XML_DTD */

XML_Error: "enum" = None
initializeEncoding(XML_Parser parser)
    s: "char" = None
    # #ifdef XML_UNICODE
    encodingBuf = [None] * 128  # was char[128]
    if not protocolEncodingName:
        s = 0
    else:
        i: "int" = None
        while True:  # was: for(i = 0; protocolEncodingName[i]; i++)  TODO(snake): figure out what this loop does
            if i == len(encodingBuf) - 1 or (protocolEncodingName[i] & ~0x7f) != 0:
                encodingBuf[0] = '\0'
                break
            encodingBuf[i] = protocolEncodingName[i]
        encodingBuf[i] = '\0'
        s = encodingBuf
    # #else
    s = protocolEncodingName
    # #endif
    if (ns ? XmlInitEncodingNS : XmlInitEncoding)(initEncoding, encoding, s):
        return XML_ERROR_NONE
    return handleUnknownEncoding(parser, protocolEncodingName)

XML_Error: "enum" = None
processXmlDecl(XML_Parser parser, int isGeneralTextEntity, const char *s, const char *next)
    encodingName = 0
    storedEncName = 0
    newEncoding = 0
    version = 0
    versionend: "char" = None
    storedversion = 0
    standalone = -1
    if not (ns ? XmlParseXmlDeclNS : XmlParseXmlDecl)(isGeneralTextEntity, encoding, s, next, eventPtr, version, versionend, encodingName, newEncoding, standalone):
        return XML_ERROR_SYNTAX
    if not isGeneralTextEntity and standalone == 1:
        dtd.standalone = 1
        # #ifdef XML_DTD
        if paramEntityParsing == XML_PARAM_ENTITY_PARSING_UNLESS_STANDALONE:
            paramEntityParsing = XML_PARAM_ENTITY_PARSING_NEVER
        # #endif /* XML_DTD */
    if xmlDeclHandler:
        if encodingName:
            storedEncName = poolStoreString(temp2Pool, encoding, encodingName, encodingName + XmlNameLength(encoding, encodingName))
            if not storedEncName:
                return XML_ERROR_NO_MEMORY
            poolFinish(temp2Pool)
        if version:
            storedversion = poolStoreString(temp2Pool, encoding, version, versionend - encoding.minBytesPerChar)
            if not storedversion:
                return XML_ERROR_NO_MEMORY
        xmlDeclHandler(handlerArg, storedversion, storedEncName, standalone)
    elif defaultHandler:
        reportDefault(parser, encoding, s, next)
    if not protocolEncodingName:
        if newEncoding:
            if newEncoding.minBytesPerChar != encoding.minBytesPerChar:
                eventPtr = encodingName
                return XML_ERROR_INCORRECT_ENCODING
            encoding = newEncoding
        elif encodingName:
            enum XML_Error result
            if not storedEncName:
                storedEncName = poolStoreString(temp2Pool, encoding, encodingName, encodingName + XmlNameLength(encoding, encodingName))
                if not storedEncName:
                    return XML_ERROR_NO_MEMORY
            result = handleUnknownEncoding(parser, storedEncName)
            poolClear(tempPool)
            if result == XML_ERROR_UNKNOWN_ENCODING:
                eventPtr = encodingName
            return result

    if storedEncName or storedversion:
        poolClear(temp2Pool)

    return XML_ERROR_NONE

XML_Error: "enum" = None
handleUnknownEncoding(XML_Parser parser, const XML_Char *encodingName)
    if unknownEncodingHandler:
        info: "XML_Encoding" = None
        i: "int" = None
        for i in range(0, 256):
            info.map[i] = -1
        info.convert = 0
        info.data = 0
        info.release = 0
        if unknownEncodingHandler(unknownEncodingHandlerData, encodingName, info):
            enc: "ENCODING" = None
            unknownEncodingMem = MALLOC(XmlSizeOfUnknownEncoding())
            if not unknownEncodingMem:
                if info.release:
                    info.release(info.data)
                return XML_ERROR_NO_MEMORY
            enc = (ns ? XmlInitUnknownEncodingNS : XmlInitUnknownEncoding)(unknownEncodingMem, info.map, info.convert, info.data)
            if enc:
                unknownEncodingData = info.data
                unknownEncodingRelease = info.release
                encoding = enc
                return XML_ERROR_NONE
        if info.release:
            info.release(info.data)
    return XML_ERROR_UNKNOWN_ENCODING

XML_Error: "enum" = None
prologInitProcessor(XML_Parser parser, const char *s, const char *end, const char **nextPtr)
    enum XML_Error result = initializeEncoding(parser)
    if result != XML_ERROR_NONE:
        return result
    processor = prologProcessor
    return prologProcessor(parser, s, end, nextPtr)

XML_Error: "enum" = None
prologProcessor(XML_Parser parser, const char *s, const char *end, const char **nextPtr)
    next: "char" = None
    tok = XmlPrologTok(encoding, s, end, next)
    return doProlog(parser, encoding, s, end, tok, next, nextPtr)

XML_Error: "enum" = None
doProlog(XML_Parser parser, const ENCODING *enc, const char *s, const char *end, int tok, const char *next, const char **nextPtr)
    # #ifdef XML_DTD
    externalSubsetName = [ '#' , '\0' ]
    # #endif /* XML_DTD */

    eventPP: "char" = None
    eventEndPP: "char" = None
    enum XML_Content_Quant quant

    if enc == encoding:
        eventPP = eventPtr
        eventEndPP = eventEndPtr
    else:
        eventPP = &(openInternalEntities.internalEventPtr)
        eventEndPP = &(openInternalEntities.internalEventEndPtr)
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        role: "int" = None
        *eventPP = s
        *eventEndPP = next
        if tok <= 0:
            if nextPtr != 0 and tok != XML_TOK_INVALID:
                *nextPtr = s
                return XML_ERROR_NONE
            match tok:
                case XML_TOK_INVALID:
                    *eventPP = next
                return XML_ERROR_INVALID_TOKEN
                case XML_TOK_PARTIAL:
                    return XML_ERROR_UNCLOSED_TOKEN
                case XML_TOK_PARTIAL_CHAR:
                    return XML_ERROR_PARTIAL_CHAR
                case XML_TOK_NONE:
                    # #ifdef XML_DTD
                    if enc != encoding:
                        return XML_ERROR_NONE
                if parentParser:
                    if XmlTokenRole(prologState, XML_TOK_NONE, end, end, enc) == XML_ROLE_ERROR:
                        return XML_ERROR_SYNTAX
                    hadExternalDoctype = 0
                    return XML_ERROR_NONE
                # #endif /* XML_DTD */
                return XML_ERROR_NO_ELEMENTS
                case _:
                    tok = -tok
                next = end
                break
        role = XmlTokenRole(prologState, tok, s, next, enc)
        match role:
            case XML_ROLE_XML_DECL:
                enum XML_Error result = processXmlDecl(parser, 0, s, next)
                if result != XML_ERROR_NONE:
                    return result
                enc = encoding
            break
            case XML_ROLE_DOCTYPE_NAME:
                if startDoctypeDeclHandler:
                    doctypeName = poolStoreString(tempPool, enc, s, next)
                    if not doctypeName:
                        return XML_ERROR_NO_MEMORY
                    poolFinish(tempPool)
                    doctypeSysid = 0
                    doctypePubid = 0
            break
            case XML_ROLE_DOCTYPE_INTERNAL_SUBSET:
                if startDoctypeDeclHandler:
                    startDoctypeDeclHandler(handlerArg, doctypeName, doctypeSysid, doctypePubid, 1)
                    doctypeName = 0
                    poolClear(tempPool)
            break
            # #ifdef XML_DTD
            case XML_ROLE_TEXT_DECL:
                enum XML_Error result = processXmlDecl(parser, 1, s, next)
                if result != XML_ERROR_NONE:
                    return result
                enc = encoding
            break
            # #endif /* XML_DTD */
            case XML_ROLE_DOCTYPE_PUBLIC_ID:
                if startDoctypeDeclHandler:
                    doctypePubid = poolStoreString(tempPool, enc, s + 1, next - 1)
                    if not doctypePubid:
                        return XML_ERROR_NO_MEMORY
                    poolFinish(tempPool)
            # #ifdef XML_DTD
            declEntity = lookup(dtd.paramEntities, externalSubsetName, len(ENTITY))
            if not declEntity:
                return XML_ERROR_NO_MEMORY
            # #endif /* XML_DTD */
            # fall through
            case XML_ROLE_ENTITY_PUBLIC_ID:
                if not XmlIsPublicId(enc, s, next, eventPP):
                    return XML_ERROR_SYNTAX
            if declEntity:
                tem = poolStoreString(dtd.pool, enc, s + enc.minBytesPerChar, next - enc.minBytesPerChar)
                if not tem:
                    return XML_ERROR_NO_MEMORY
                normalizePublicId(tem)
                declEntity.publicId = tem
                poolFinish(dtd.pool)
            break
            case XML_ROLE_DOCTYPE_CLOSE:
                if doctypeName:
                    startDoctypeDeclHandler(handlerArg, doctypeName, doctypeSysid, doctypePubid, 0)
                    poolClear(tempPool)
            if dtd.complete and hadExternalDoctype:
                dtd.complete = 0
                # #ifdef XML_DTD
                if paramEntityParsing and externalEntityRefHandler:
                    entity = lookup(dtd.paramEntities, externalSubsetName, 0)
                    if not externalEntityRefHandler(externalEntityRefHandlerArg, 0, entity.base, entity.systemId, entity.publicId):
                        return XML_ERROR_EXTERNAL_ENTITY_HANDLING
                # #endif /* XML_DTD */
                if not dtd.complete and not dtd.standalone and notStandaloneHandler and not notStandaloneHandler(handlerArg):
                    return XML_ERROR_NOT_STANDALONE
            if endDoctypeDeclHandler:
                endDoctypeDeclHandler(handlerArg)
            break
            case XML_ROLE_INSTANCE_START:
                processor = contentProcessor
            return contentProcessor(parser, s, end, nextPtr)
            case XML_ROLE_ATTLIST_ELEMENT_NAME:
                declElementType = getElementType(parser, enc, s, next)
            if not declElementType:
                return XML_ERROR_NO_MEMORY
            break
            case XML_ROLE_ATTRIBUTE_NAME:
                declAttributeId = getAttributeId(parser, enc, s, next)
            if not declAttributeId:
                return XML_ERROR_NO_MEMORY
            declAttributeIsCdata = 0
            declAttributeType = 0
            declAttributeIsId = 0
            break
            case XML_ROLE_ATTRIBUTE_TYPE_CDATA:
                declAttributeIsCdata = 1
            declAttributeType = "CDATA"
            break
            case XML_ROLE_ATTRIBUTE_TYPE_ID:
                declAttributeIsId = 1
            declAttributeType = "ID"
            break
            case XML_ROLE_ATTRIBUTE_TYPE_IDREF:
                declAttributeType = "IDREF"
            break
            case XML_ROLE_ATTRIBUTE_TYPE_IDREFS:
                declAttributeType = "IDREFS"
            break
            case XML_ROLE_ATTRIBUTE_TYPE_ENTITY:
                declAttributeType = "ENTITY"
            break
            case XML_ROLE_ATTRIBUTE_TYPE_ENTITIES:
                declAttributeType = "ENTITIES"
            break
            case XML_ROLE_ATTRIBUTE_TYPE_NMTOKEN:
                declAttributeType = "NMTOKEN"
            break
            case XML_ROLE_ATTRIBUTE_TYPE_NMTOKENS:
                declAttributeType = "NMTOKENS"
            break

            case XML_ROLE_ATTRIBUTE_ENUM_VALUE:
                case XML_ROLE_ATTRIBUTE_NOTATION_VALUE:
                    if attlistDeclHandler:
                        prefix: "char" = None
                        if declAttributeType:
                            prefix = "|"
                        else:
                            prefix = (role == XML_ROLE_ATTRIBUTE_NOTATION_VALUE ? "NOTATION(" : "("); } if (not poolAppendString(tempPool, prefix)) return XML_ERROR_NO_MEMORY; if (not poolAppend(tempPool, enc, s, next)) return XML_ERROR_NO_MEMORY; declAttributeType = tempPool.start; } break; case XML_ROLE_IMPLIED_ATTRIBUTE_VALUE: case XML_ROLE_REQUIRED_ATTRIBUTE_VALUE: if (dtd.complete and not defineAttribute(declElementType, declAttributeId, declAttributeIsCdata, declAttributeIsId, 0, parser)) return XML_ERROR_NO_MEMORY; if (attlistDeclHandler and declAttributeType)
                            unparsedEntityDeclHandler(handlerArg, declEntity.name, declEntity.base, declEntity.systemId, declEntity.publicId, declEntity.notation)
                        elif entityDeclHandler:
                            *eventEndPP = s
                            entityDeclHandler(handlerArg, declEntity.name, 0,0,0, declEntity.base, declEntity.systemId, declEntity.publicId, declEntity.notation)
            break
            case XML_ROLE_GENERAL_ENTITY_NAME:
                name: "XML_Char" = None
                if XmlPredefinedEntityName(enc, s, next):
                    declEntity = 0
                    break
                name = poolStoreString(dtd.pool, enc, s, next)
                if not name:
                    return XML_ERROR_NO_MEMORY
                if dtd.complete:
                    declEntity = lookup(dtd.generalEntities, name, len(ENTITY))
                    if not declEntity:
                        return XML_ERROR_NO_MEMORY
                    if declEntity.name != name:
                        poolDiscard(dtd.pool)
                        declEntity = 0
                    else:
                        poolFinish(dtd.pool)
                        declEntity.publicId = 0
                        declEntity.is_param = 0
                else:
                    poolDiscard(dtd.pool)
                    declEntity = 0
            break
            case XML_ROLE_PARAM_ENTITY_NAME:
                # #ifdef XML_DTD
                if dtd.complete:
                    name = poolStoreString(dtd.pool, enc, s, next)
                    if not name:
                        return XML_ERROR_NO_MEMORY
                    declEntity = lookup(dtd.paramEntities, name, len(ENTITY))
                    if not declEntity:
                        return XML_ERROR_NO_MEMORY
                    if declEntity.name != name:
                        poolDiscard(dtd.pool)
                        declEntity = 0
                    else:
                        poolFinish(dtd.pool)
                        declEntity.publicId = 0
                        declEntity.is_param = 1
            # #else /* not XML_DTD */
            declEntity = 0
            # #endif /* not XML_DTD */
            break
            case XML_ROLE_NOTATION_NAME:
                declNotationPublicId = 0
            declNotationName = 0
            if notationDeclHandler:
                declNotationName = poolStoreString(tempPool, enc, s, next)
                if not declNotationName:
                    return XML_ERROR_NO_MEMORY
                poolFinish(tempPool)
            break
            case XML_ROLE_NOTATION_PUBLIC_ID:
                if not XmlIsPublicId(enc, s, next, eventPP):
                    return XML_ERROR_SYNTAX
            if declNotationName:
                tem = poolStoreString(tempPool, enc, s + enc.minBytesPerChar, next - enc.minBytesPerChar)
                if not tem:
                    return XML_ERROR_NO_MEMORY
                normalizePublicId(tem)
                declNotationPublicId = tem
                poolFinish(tempPool)
            break
            case XML_ROLE_NOTATION_SYSTEM_ID:
                if declNotationName and notationDeclHandler:
                    systemId: "XML_Char" = None
                    = poolStoreString(tempPool, enc, s + enc.minBytesPerChar, next - enc.minBytesPerChar)
                    if not systemId:
                        return XML_ERROR_NO_MEMORY
                    *eventEndPP = s
                    notationDeclHandler(handlerArg, declNotationName, curBase, systemId, declNotationPublicId)
            poolClear(tempPool)
            break
            case XML_ROLE_NOTATION_NO_SYSTEM_ID:
                if declNotationPublicId and notationDeclHandler:
                    *eventEndPP = s
                    notationDeclHandler(handlerArg, declNotationName, curBase, 0, declNotationPublicId)
            poolClear(tempPool)
            break
            case XML_ROLE_ERROR:
                match tok:
                    case XML_TOK_PARAM_ENTITY_REF:
                        return XML_ERROR_PARAM_ENTITY_REF
                    case XML_TOK_XML_DECL:
                        return XML_ERROR_MISPLACED_XML_PI
                    case _:
                        return XML_ERROR_SYNTAX
            # #ifdef XML_DTD
            case XML_ROLE_IGNORE_SECT:
                enum XML_Error result
                if defaultHandler:
                    reportDefault(parser, enc, s, next)
                result = doIgnoreSection(parser, enc, next, end, nextPtr)
                if not next:
                    processor = ignoreSectionProcessor
                    return result
            break
            # #endif /* XML_DTD */
            case XML_ROLE_GROUP_OPEN:
                if prologState.level >= groupSize:
                    if groupSize:
                        groupConnector = REALLOC(groupConnector, groupSize *= 2)
                        if dtd.scaffIndex:
                            dtd.scaffIndex = REALLOC(dtd.scaffIndex, groupSize * len(int))
                    else:
                        groupConnector = MALLOC(groupSize = 32)
                    if not groupConnector:
                        return XML_ERROR_NO_MEMORY
            groupConnector[prologState.level] = 0
            if dtd.in_eldecl:
                myindex = nextScaffoldPart(parser)
                if myindex < 0:
                    return XML_ERROR_NO_MEMORY
                dtd.scaffIndex[dtd.scaffLevel] = myindex
                dtd.scaffLevel += 1
                dtd.scaffold[myindex].type = XML_CTYPE_SEQ
            break
            case XML_ROLE_GROUP_SEQUENCE:
                if groupConnector[prologState.level] == '|':
                    return XML_ERROR_SYNTAX
            groupConnector[prologState.level] = ','
            break
            case XML_ROLE_GROUP_CHOICE:
                if groupConnector[prologState.level] == ',':
                    return XML_ERROR_SYNTAX
            if dtd.in_eldecl and not groupConnector[prologState.level] and dtd.scaffold[dtd.scaffIndex[dtd.scaffLevel - 1]].type != XML_CTYPE_MIXED:
                dtd.scaffold[dtd.scaffIndex[dtd.scaffLevel - 1]].type = XML_CTYPE_CHOICE
            groupConnector[prologState.level] = '|'
            break
            case XML_ROLE_PARAM_ENTITY_REF:
                # #ifdef XML_DTD
                case XML_ROLE_INNER_PARAM_ENTITY_REF:
                    if paramEntityParsing and (dtd.complete or role == XML_ROLE_INNER_PARAM_ENTITY_REF):
                        name: "XML_Char" = None
                        entity: "ENTITY" = None
                        name = poolStoreString(dtd.pool, enc, s + enc.minBytesPerChar, next - enc.minBytesPerChar)
                        if not name:
                            return XML_ERROR_NO_MEMORY
                        entity = lookup(dtd.paramEntities, name, 0)
                        poolDiscard(dtd.pool)
                        if not entity:
                            # FIXME what to do if !dtd.complete?
                            return XML_ERROR_UNDEFINED_ENTITY
                        if entity.open:
                            return XML_ERROR_RECURSIVE_ENTITY_REF
                        if entity.textPtr:
                            enum XML_Error result
                            result = processInternalParamEntity(parser, entity)
                            if result != XML_ERROR_NONE:
                                return result
                            break
                        if role == XML_ROLE_INNER_PARAM_ENTITY_REF:
                            return XML_ERROR_PARAM_ENTITY_REF
                        if externalEntityRefHandler:
                            dtd.complete = 0
                            entity.open = 1
                            if not externalEntityRefHandler(externalEntityRefHandlerArg, 0, entity.base, entity.systemId, entity.publicId):
                                entity.open = 0
                                return XML_ERROR_EXTERNAL_ENTITY_HANDLING
                            entity.open = 0
                            if dtd.complete:
                                break
            # #endif /* XML_DTD */
            if not dtd.standalone and notStandaloneHandler and not notStandaloneHandler(handlerArg):
                return XML_ERROR_NOT_STANDALONE
            dtd.complete = 0
            if defaultHandler:
                reportDefault(parser, enc, s, next)
            break

            # Element declaration stuff

            case XML_ROLE_ELEMENT_NAME:
                if elementDeclHandler:
                    declElementType = getElementType(parser, enc, s, next)
                    if not declElementType:
                        return XML_ERROR_NO_MEMORY
                    dtd.scaffLevel = 0
                    dtd.scaffCount = 0
                    dtd.in_eldecl = 1
            break

            case XML_ROLE_CONTENT_ANY:
                case XML_ROLE_CONTENT_EMPTY:
                    if dtd.in_eldecl:
                        if elementDeclHandler:
                            content = MALLOC(len(XML_Content))
                            if not content:
                                return XML_ERROR_NO_MEMORY
                            content.quant = XML_CQUANT_NONE
                            content.name = 0
                            content.numchildren = 0
                            content.children = 0
                            content.type = ((role == XML_ROLE_CONTENT_ANY) ? XML_CTYPE_ANY : XML_CTYPE_EMPTY)
                            *eventEndPP = s
                            elementDeclHandler(handlerArg, declElementType.name, content)
                        dtd.in_eldecl = 0
            break

            case XML_ROLE_CONTENT_PCDATA:
                if dtd.in_eldecl:
                    dtd.scaffold[dtd.scaffIndex[dtd.scaffLevel - 1]].type = XML_CTYPE_MIXED
            break

            case XML_ROLE_CONTENT_ELEMENT:
                quant = XML_CQUANT_NONE
            raise GotoError('elementContent')  # python does not do goto. we are sorry.
            case XML_ROLE_CONTENT_ELEMENT_OPT:
                quant = XML_CQUANT_OPT
            raise GotoError('elementContent')  # python does not do goto. we are sorry.
            case XML_ROLE_CONTENT_ELEMENT_REP:
                quant = XML_CQUANT_REP
            raise GotoError('elementContent')  # python does not do goto. we are sorry.
            case XML_ROLE_CONTENT_ELEMENT_PLUS:
                quant = XML_CQUANT_PLUS
            elementContent:
                pass  # TODO(snake): port the rest of this
            if dtd.in_eldecl:
                el: "ELEMENT_TYPE" = None
                nxt = quant == XML_CQUANT_NONE ? next : next - 1
                myindex = nextScaffoldPart(parser)
                if myindex < 0:
                    return XML_ERROR_NO_MEMORY
                dtd.scaffold[myindex].type = XML_CTYPE_NAME
                dtd.scaffold[myindex].quant = quant
                el = getElementType(parser, enc, s, nxt)
                if not el:
                    return XML_ERROR_NO_MEMORY
                dtd.scaffold[myindex].name = el.name
                dtd.contentStringLen += (nxt - s) + 1
            break

            case XML_ROLE_GROUP_CLOSE:
                quant = XML_CQUANT_NONE
            raise GotoError('closeGroup')  # python does not do goto. we are sorry.
            case XML_ROLE_GROUP_CLOSE_OPT:
                quant = XML_CQUANT_OPT
            raise GotoError('closeGroup')  # python does not do goto. we are sorry.
            case XML_ROLE_GROUP_CLOSE_REP:
                quant = XML_CQUANT_REP
            raise GotoError('closeGroup')  # python does not do goto. we are sorry.
            case XML_ROLE_GROUP_CLOSE_PLUS:
                quant = XML_CQUANT_PLUS
            closeGroup:
                pass  # TODO(snake): port the rest of this
            if dtd.in_eldecl:
                dtd.scaffLevel -= 1
                dtd.scaffold[dtd.scaffIndex[dtd.scaffLevel]].quant = quant
                if dtd.scaffLevel == 0:
                    if elementDeclHandler:
                        model = build_model(parser)
                        if not model:
                            return XML_ERROR_NO_MEMORY
                        *eventEndPP = s
                        elementDeclHandler(handlerArg, declElementType.name, model)
                    dtd.in_eldecl = 0
                    dtd.contentStringLen = 0
            break
            # End element declaration stuff

            case XML_ROLE_NONE:
                match tok:
                    case XML_TOK_PI:
                        if not reportProcessingInstruction(parser, enc, s, next):
                            return XML_ERROR_NO_MEMORY
                    break
                    case XML_TOK_COMMENT:
                        if not reportComment(parser, enc, s, next):
                            return XML_ERROR_NO_MEMORY
                    break
            break
        if defaultHandler:
            match tok:
                case XML_TOK_PI:
                    case XML_TOK_COMMENT:
                        case XML_TOK_BOM:
                            case XML_TOK_XML_DECL:
                                # #ifdef XML_DTD
                                case XML_TOK_IGNORE_SECT:
                                    # #endif /* XML_DTD */
                                    case XML_TOK_PARAM_ENTITY_REF:
                                        break
                case _:
                    # #ifdef XML_DTD
                    if role != XML_ROLE_IGNORE_SECT:
                        # #endif /* XML_DTD */
                        reportDefault(parser, enc, s, next)
        s = next
        tok = XmlPrologTok(enc, s, end, next)
    # not reached

static
def epilogProcessor(parser, s, end, nextPtr) -> "XML_Error":
    processor = epilogProcessor
    eventPtr = s
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        next: "char" = None
        tok = XmlPrologTok(encoding, s, end, next)
        eventEndPtr = next
        match tok:
            case -XML_TOK_PROLOG_S:
                if defaultHandler:
                    eventEndPtr = end
                    reportDefault(parser, encoding, s, end)
            # fall through
            case XML_TOK_NONE:
                if nextPtr:
                    *nextPtr = end
            return XML_ERROR_NONE
            case XML_TOK_PROLOG_S:
                if defaultHandler:
                    reportDefault(parser, encoding, s, next)
            break
            case XML_TOK_PI:
                if not reportProcessingInstruction(parser, encoding, s, next):
                    return XML_ERROR_NO_MEMORY
            break
            case XML_TOK_COMMENT:
                if not reportComment(parser, encoding, s, next):
                    return XML_ERROR_NO_MEMORY
            break
            case XML_TOK_INVALID:
                eventPtr = next
            return XML_ERROR_INVALID_TOKEN
            case XML_TOK_PARTIAL:
                if nextPtr:
                    *nextPtr = s
                    return XML_ERROR_NONE
            return XML_ERROR_UNCLOSED_TOKEN
            case XML_TOK_PARTIAL_CHAR:
                if nextPtr:
                    *nextPtr = s
                    return XML_ERROR_NONE
            return XML_ERROR_PARTIAL_CHAR
            case _:
                return XML_ERROR_JUNK_AFTER_DOC_ELEMENT
        eventPtr = s = next

# #ifdef XML_DTD

XML_Error: "enum" = None
processInternalParamEntity(XML_Parser parser, ENTITY *entity)
    const char *s, *end, *next
    tok: "int" = None
    enum XML_Error result
    openEntity: "OPEN_INTERNAL_ENTITY" = None
    entity.open = 1
    openEntity.next = openInternalEntities
    openInternalEntities = openEntity
    openEntity.entity = entity
    openEntity.internalEventPtr = 0
    openEntity.internalEventEndPtr = 0
    s = entity.textPtr
    end = (entity.textPtr + entity.textLen)
    tok = XmlPrologTok(internalEncoding, s, end, next)
    result = doProlog(parser, internalEncoding, s, end, tok, next, 0)
    entity.open = 0
    openInternalEntities = openEntity.next
    return result

# #endif /* XML_DTD */

static
def errorProcessor(parser, s, end, nextPtr) -> "XML_Error":
    return errorCode

XML_Error: "enum" = None
storeAttributeValue(XML_Parser parser, const ENCODING *enc, int isCdata, const char *ptr, const char *end, STRING_POOL *pool)
    enum XML_Error result = appendAttributeValue(parser, enc, isCdata, ptr, end, pool)
    if result:
        return result
    if not isCdata and poolLength(pool) and poolLastChar(pool) == 0x20:
        poolChop(pool)
    if not poolAppendChar(pool, XML_T('\0')):
        return XML_ERROR_NO_MEMORY
    return XML_ERROR_NONE

XML_Error: "enum" = None
appendAttributeValue(XML_Parser parser, const ENCODING *enc, int isCdata, const char *ptr, const char *end, STRING_POOL *pool)
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        next: "char" = None
        tok = XmlAttributeValueTok(enc, ptr, end, next)
        match tok:
            case XML_TOK_NONE:
                return XML_ERROR_NONE
            case XML_TOK_INVALID:
                if enc == encoding:
                    eventPtr = next
            return XML_ERROR_INVALID_TOKEN
            case XML_TOK_PARTIAL:
                if enc == encoding:
                    eventPtr = ptr
            return XML_ERROR_INVALID_TOKEN
            case XML_TOK_CHAR_REF:
                buf = [None] * XML_ENCODE_MAX  # was XML_Char[XML_ENCODE_MAX]
                i: "int" = None
                n = XmlCharRefNumber(enc, ptr)
                if n < 0:
                    if enc == encoding:
                        eventPtr = ptr
                    return XML_ERROR_BAD_CHAR_REF
                if not isCdata and n == 0x20 /* space */ and (poolLength(pool) == 0 or poolLastChar(pool) == 0x20):
                    break
                n = XmlEncode(n, buf)
                if not n:
                    if enc == encoding:
                        eventPtr = ptr
                    return XML_ERROR_BAD_CHAR_REF
                for i in range(0, n):
                    if not poolAppendChar(pool, buf[i]):
                        return XML_ERROR_NO_MEMORY
            break
            case XML_TOK_DATA_CHARS:
                if not poolAppend(pool, enc, ptr, next):
                    return XML_ERROR_NO_MEMORY
            break
            break
            case XML_TOK_TRAILING_CR:
                next = ptr + enc.minBytesPerChar
            # fall through
            case XML_TOK_ATTRIBUTE_VALUE_S:
                case XML_TOK_DATA_NEWLINE:
                    if not isCdata and (poolLength(pool) == 0 or poolLastChar(pool) == 0x20):
                        break
            if not poolAppendChar(pool, 0x20):
                return XML_ERROR_NO_MEMORY
            break
            case XML_TOK_ENTITY_REF:
                name: "XML_Char" = None
                entity: "ENTITY" = None
                ch = XmlPredefinedEntityName(enc, ptr + enc.minBytesPerChar, next - enc.minBytesPerChar)
                if ch:
                    if not poolAppendChar(pool, ch):
                        return XML_ERROR_NO_MEMORY
                    break
                name = poolStoreString(temp2Pool, enc, ptr + enc.minBytesPerChar, next - enc.minBytesPerChar)
                if not name:
                    return XML_ERROR_NO_MEMORY
                entity = lookup(dtd.generalEntities, name, 0)
                poolDiscard(temp2Pool)
                if not entity:
                    if dtd.complete:
                        if enc == encoding:
                            eventPtr = ptr
                        return XML_ERROR_UNDEFINED_ENTITY
                elif entity.open:
                    if enc == encoding:
                        eventPtr = ptr
                    return XML_ERROR_RECURSIVE_ENTITY_REF
                elif entity.notation:
                    if enc == encoding:
                        eventPtr = ptr
                    return XML_ERROR_BINARY_ENTITY_REF
                elif not entity.textPtr:
                    if enc == encoding:
                        eventPtr = ptr
                    return XML_ERROR_ATTRIBUTE_EXTERNAL_ENTITY_REF
                else:
                    enum XML_Error result
                    textEnd = entity.textPtr + entity.textLen
                    entity.open = 1
                    result = appendAttributeValue(parser, internalEncoding, isCdata, entity.textPtr, textEnd, pool)
                    entity.open = 0
                    if result:
                        return result
            break
            case _:
                if enc == encoding:
                    eventPtr = ptr
            return XML_ERROR_UNEXPECTED_STATE
        ptr = next
    # not reached

static
def storeEntityValue(parser, enc, entityTextPtr, entityTextEnd) -> "XML_Error":
    pool = &(dtd.pool)
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        next: "char" = None
        tok = XmlEntityValueTok(enc, entityTextPtr, entityTextEnd, next)
        match tok:
            case XML_TOK_PARAM_ENTITY_REF:
                # #ifdef XML_DTD
                if parentParser or enc != encoding:
                    enum XML_Error result
                    name: "XML_Char" = None
                    entity: "ENTITY" = None
                    name = poolStoreString(tempPool, enc, entityTextPtr + enc.minBytesPerChar, next - enc.minBytesPerChar)
                    if not name:
                        return XML_ERROR_NO_MEMORY
                    entity = lookup(dtd.paramEntities, name, 0)
                    poolDiscard(tempPool)
                    if not entity:
                        if enc == encoding:
                            eventPtr = entityTextPtr
                        return XML_ERROR_UNDEFINED_ENTITY
                    if entity.open:
                        if enc == encoding:
                            eventPtr = entityTextPtr
                        return XML_ERROR_RECURSIVE_ENTITY_REF
                    if entity.systemId:
                        if enc == encoding:
                            eventPtr = entityTextPtr
                        return XML_ERROR_PARAM_ENTITY_REF
                    entity.open = 1
                    result = storeEntityValue(parser, internalEncoding, entity.textPtr, (entity.textPtr + entity.textLen))
                    entity.open = 0
                    if result:
                        return result
                    break
            # #endif /* XML_DTD */
            eventPtr = entityTextPtr
            return XML_ERROR_SYNTAX
            case XML_TOK_NONE:
                return XML_ERROR_NONE
            case XML_TOK_ENTITY_REF:
                case XML_TOK_DATA_CHARS:
                    if not poolAppend(pool, enc, entityTextPtr, next):
                        return XML_ERROR_NO_MEMORY
            break
            case XML_TOK_TRAILING_CR:
                next = entityTextPtr + enc.minBytesPerChar
            # fall through
            case XML_TOK_DATA_NEWLINE:
                if pool.end == pool.ptr and not poolGrow(pool):
                    return XML_ERROR_NO_MEMORY
            *(pool.ptr)++ = 0xA
            break
            case XML_TOK_CHAR_REF:
                buf = [None] * XML_ENCODE_MAX  # was XML_Char[XML_ENCODE_MAX]
                i: "int" = None
                n = XmlCharRefNumber(enc, entityTextPtr)
                if n < 0:
                    if enc == encoding:
                        eventPtr = entityTextPtr
                    return XML_ERROR_BAD_CHAR_REF
                n = XmlEncode(n, buf)
                if not n:
                    if enc == encoding:
                        eventPtr = entityTextPtr
                    return XML_ERROR_BAD_CHAR_REF
                for i in range(0, n):
                    if pool.end == pool.ptr and not poolGrow(pool):
                        return XML_ERROR_NO_MEMORY
                    *(pool.ptr)++ = buf[i]
            break
            case XML_TOK_PARTIAL:
                if enc == encoding:
                    eventPtr = entityTextPtr
            return XML_ERROR_INVALID_TOKEN
            case XML_TOK_INVALID:
                if enc == encoding:
                    eventPtr = next
            return XML_ERROR_INVALID_TOKEN
            case _:
                if enc == encoding:
                    eventPtr = entityTextPtr
            return XML_ERROR_UNEXPECTED_STATE
        entityTextPtr = next
    # not reached

void: "static" = None
normalizeLines(XML_Char *s)
    p: "XML_Char" = None
    while True:  # was: for(;; s++)  TODO(snake): figure out what this loop does
        if *s == XML_T('\0'):
            return
        if *s == 0xD:
            break
    p = s
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if *s == 0xD:
            *p += 1 = 0xA
            if *s += 1 == 0xA:
                s += 1
        else:
            *p += 1 = *s += 1
    if not (*s): break  # end of do-while
    *p = XML_T('\0')

int: "static" = None
reportProcessingInstruction(XML_Parser parser, const ENCODING *enc, const char *start, const char *end)
    target: "XML_Char" = None
    data: "XML_Char" = None
    tem: "char" = None
    if not processingInstructionHandler:
        if defaultHandler:
            reportDefault(parser, enc, start, end)
        return 1
    start += enc.minBytesPerChar * 2
    tem = start + XmlNameLength(enc, start)
    target = poolStoreString(tempPool, enc, start, tem)
    if not target:
        return 0
    poolFinish(tempPool)
    data = poolStoreString(tempPool, enc, XmlSkipS(enc, tem), end - enc.minBytesPerChar*2)
    if not data:
        return 0
    normalizeLines(data)
    processingInstructionHandler(handlerArg, target, data)
    poolClear(tempPool)
    return 1

int: "static" = None
reportComment(XML_Parser parser, const ENCODING *enc, const char *start, const char *end)
    data: "XML_Char" = None
    if not commentHandler:
        if defaultHandler:
            reportDefault(parser, enc, start, end)
        return 1
    data = poolStoreString(tempPool, enc, start + enc.minBytesPerChar * 4, end - enc.minBytesPerChar * 3)
    if not data:
        return 0
    normalizeLines(data)
    commentHandler(handlerArg, data)
    poolClear(tempPool)
    return 1

void: "static" = None
reportDefault(XML_Parser parser, const ENCODING *enc, const char *s, const char *end)
    if MUST_CONVERT(enc, s):
        eventPP: "char" = None
        eventEndPP: "char" = None
        if enc == encoding:
            eventPP = eventPtr
            eventEndPP = eventEndPtr
        else:
            eventPP = &(openInternalEntities.internalEventPtr)
            eventEndPP = &(openInternalEntities.internalEventEndPtr)
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            dataPtr = dataBuf
            XmlConvert(enc, s, end, dataPtr, dataBufEnd)
            *eventEndPP = s
            defaultHandler(handlerArg, dataBuf, (dataPtr - dataBuf))
            *eventPP = s
        if not (s != end): break  # end of do-while
    else:
        defaultHandler(handlerArg, s, (end - s))


int: "static" = None
defineAttribute(ELEMENT_TYPE *type, ATTRIBUTE_ID *attId, int isCdata, int isId, const XML_Char *value, XML_Parser parser)
    att: "DEFAULT_ATTRIBUTE" = None
    if value or isId:
        # The handling of default attributes gets messed up if we have
        # a default which duplicates a non-default.
        i: "int" = None
        for i in range(0, type.nDefaultAtts):
            if attId == type.defaultAtts[i].id:
                return 1
        if isId and not type.idAtt and not attId.xmlns:
            type.idAtt = attId
    if type.nDefaultAtts == type.allocDefaultAtts:
        if type.allocDefaultAtts == 0:
            type.allocDefaultAtts = 8
            type.defaultAtts = MALLOC(type.allocDefaultAtts*len(DEFAULT_ATTRIBUTE))
        else:
            type.allocDefaultAtts *= 2
            type.defaultAtts = REALLOC(type.defaultAtts, type.allocDefaultAtts*len(DEFAULT_ATTRIBUTE))
        if not type.defaultAtts:
            return 0
    att = type.defaultAtts + type.nDefaultAtts
    att.id = attId
    att.value = value
    att.isCdata = isCdata
    if not isCdata:
        attId.maybeTokenized = 1
    type.nDefaultAtts += 1
    return 1

def setElementTypePrefix(parser, elementType) -> "int":
    name: "XML_Char" = None
    while True:  # was: for(name = elementType->name; *name; name++)  TODO(snake): figure out what this loop does
        if *name == XML_T(':'):
            prefix: "PREFIX" = None
            s: "XML_Char" = None
            for s in range(elementType.name, name):
                if not poolAppendChar(dtd.pool, *s):
                    return 0
            if not poolAppendChar(dtd.pool, XML_T('\0')):
                return 0
            prefix = lookup(dtd.prefixes, poolStart(dtd.pool), len(PREFIX))
            if not prefix:
                return 0
            if prefix.name == poolStart(dtd.pool):
                poolFinish(dtd.pool)
            else:
                poolDiscard(dtd.pool)
            elementType.prefix = prefix

    return 1

static ATTRIBUTE_ID *
getAttributeId(XML_Parser parser, const ENCODING *enc, const char *start, const char *end)
    id: "ATTRIBUTE_ID" = None
    name: "XML_Char" = None
    if not poolAppendChar(dtd.pool, XML_T('\0')):
        return 0
    name = poolStoreString(dtd.pool, enc, start, end)
    if not name:
        return 0
    name += 1
    id = lookup(dtd.attributeIds, name, len(ATTRIBUTE_ID))
    if not id:
        return 0
    if id.name != name:
        poolDiscard(dtd.pool)
    else:
        poolFinish(dtd.pool)
        if not ns:
            pass  # TODO(snake): port the rest of this
        elif name[0] == 'x' and name[1] == 'm' and name[2] == 'l' and name[3] == 'n' and name[4] == 's' and (name[5] == XML_T('\0') or name[5] == XML_T(':')):
            if name[5] == '\0':
                id.prefix = dtd.defaultPrefix
            else:
                id.prefix = lookup(dtd.prefixes, name + 6, len(PREFIX))
            id.xmlns = 1
        else:
            i: "int" = None
            while True:  # was: for(i = 0; name[i]; i++)  TODO(snake): figure out what this loop does
                if name[i] == XML_T(':'):
                    j: "int" = None
                    for j in range(0, i):
                        if not poolAppendChar(dtd.pool, name[j]):
                            return 0
                    if not poolAppendChar(dtd.pool, XML_T('\0')):
                        return 0
                    id.prefix = lookup(dtd.prefixes, poolStart(dtd.pool), len(PREFIX))
                    if id.prefix.name == poolStart(dtd.pool):
                        poolFinish(dtd.pool)
                    else:
                        poolDiscard(dtd.pool)
                    break
    return id

CONTEXT_SEP = XML_T('\f')

static
def getContext(parser) -> "XML_Char":
    iter: "HASH_TABLE_ITER" = None
    needSep = 0

    if dtd.defaultPrefix.binding:
        i: "int" = None
        len: "int" = None
        if not poolAppendChar(tempPool, XML_T('=')):
            return 0
        len = dtd.defaultPrefix.binding.uriLen
        if namespaceSeparator != XML_T('\0'):
            len -= 1
        for i in range(0, len):
            if not poolAppendChar(tempPool, dtd.defaultPrefix.binding.uri[i]):
                return 0
        needSep = 1

    hashTableIterInit(iter, &(dtd.prefixes))
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        i: "int" = None
        len: "int" = None
        s: "XML_Char" = None
        prefix = hashTableIterNext(iter)
        if not prefix:
            break
        if not prefix.binding:
            continue
        if needSep and not poolAppendChar(tempPool, CONTEXT_SEP):
            return 0
        while True:  # was: for(s = prefix->name; *s; s++)  TODO(snake): figure out what this loop does
            if not poolAppendChar(tempPool, *s):
                return 0
        if not poolAppendChar(tempPool, XML_T('=')):
            return 0
        len = prefix.binding.uriLen
        if namespaceSeparator != XML_T('\0'):
            len -= 1
        for i in range(0, len):
            if not poolAppendChar(tempPool, prefix.binding.uri[i]):
                return 0
        needSep = 1


    hashTableIterInit(iter, &(dtd.generalEntities))
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        s: "XML_Char" = None
        e = hashTableIterNext(iter)
        if not e:
            break
        if not e.open:
            continue
        if needSep and not poolAppendChar(tempPool, CONTEXT_SEP):
            return 0
        while True:  # was: for(s = e->name; *s; s++)  TODO(snake): figure out what this loop does
            if not poolAppendChar(tempPool, *s):
                return 0
        needSep = 1

    if not poolAppendChar(tempPool, XML_T('\0')):
        return 0
    return tempPool.start

static
def setContext(parser, context) -> "int":
    s = context

    while *context != XML_T('\0'):
        if *s == CONTEXT_SEP or *s == XML_T('\0'):
            e: "ENTITY" = None
            if not poolAppendChar(tempPool, XML_T('\0')):
                return 0
            e = lookup(dtd.generalEntities, poolStart(tempPool), 0)
            if e:
                e.open = 1
            if *s != XML_T('\0'):
                s += 1
            context = s
            poolDiscard(tempPool)
        elif *s == '=':
            prefix: "PREFIX" = None
            if poolLength(tempPool) == 0:
                prefix = dtd.defaultPrefix
            else:
                if not poolAppendChar(tempPool, XML_T('\0')):
                    return 0
                prefix = lookup(dtd.prefixes, poolStart(tempPool), len(PREFIX))
                if not prefix:
                    return 0
                if prefix.name == poolStart(tempPool):
                    prefix.name = poolCopyString(dtd.pool, prefix.name)
                    if not prefix.name:
                        return 0
                poolDiscard(tempPool)
            while True:  # was: for(context = s + 1; *context != CONTEXT_SEP && *context != XML_T('\0'); context++)  TODO(snake): figure out what this loop does
                if not poolAppendChar(tempPool, *context):
                    return 0
            if not poolAppendChar(tempPool, XML_T('\0')):
                return 0
            if not addBinding(parser, prefix, 0, poolStart(tempPool), inheritedBindings):
                return 0
            poolDiscard(tempPool)
            if *context != XML_T('\0'):
                context += 1
            s = context
        else:
            if not poolAppendChar(tempPool, *s):
                return 0
            s += 1
    return 1


static
def normalizePublicId(publicId) -> None:
    p = publicId
    s: "XML_Char" = None
    while True:  # was: for(s = publicId; *s; s++)  TODO(snake): figure out what this loop does
        match *s:
            case 0x20:
                case 0xD:
                    case 0xA:
                        if p != publicId and p[-1] != 0x20:
                            *p += 1 = 0x20
            break
            case _:
                *p += 1 = *s
    if p != publicId and p[-1] == 0x20:
        p -= 1
    *p = XML_T('\0')

def dtdInit(p, parser) -> "int":
    ms = &(parser).m_mem
    poolInit(&(p.pool), ms)
    hashTableInit(&(p.generalEntities), ms)
    hashTableInit(&(p.elementTypes), ms)
    hashTableInit(&(p.attributeIds), ms)
    hashTableInit(&(p.prefixes), ms)
    p.complete = 1
    p.standalone = 0
    # #ifdef XML_DTD
    hashTableInit(&(p.paramEntities), ms)
    # #endif /* XML_DTD */
    p.defaultPrefix.name = 0
    p.defaultPrefix.binding = 0

    p.in_eldecl = 0
    p.scaffIndex = 0
    p.scaffLevel = 0
    p.scaffold = 0
    p.contentStringLen = 0
    p.scaffSize = 0
    p.scaffCount = 0

    return 1

# #ifdef XML_DTD

def dtdSwap(p1, p2) -> None:
    tem: "DTD" = None
    memcpy(tem, p1, len(DTD))
    memcpy(p1, p2, len(DTD))
    memcpy(p2, tem, len(DTD))

# #endif /* XML_DTD */

def dtdDestroy(p, parser) -> None:
    iter: "HASH_TABLE_ITER" = None
    hashTableIterInit(iter, &(p.elementTypes))
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        e = hashTableIterNext(iter)
        if not e:
            break
        if e.allocDefaultAtts != 0:
            FREE(e.defaultAtts)
    hashTableDestroy(&(p.generalEntities))
    # #ifdef XML_DTD
    hashTableDestroy(&(p.paramEntities))
    # #endif /* XML_DTD */
    hashTableDestroy(&(p.elementTypes))
    hashTableDestroy(&(p.attributeIds))
    hashTableDestroy(&(p.prefixes))
    poolDestroy(&(p.pool))
    if p.scaffIndex:
        FREE(p.scaffIndex)
    if p.scaffold:
        FREE(p.scaffold)

# Do a deep copy of the DTD.  Return 0 for out of memory; non-zero otherwise.
# The new DTD has already been initialized.

def dtdCopy(newDtd, oldDtd, parser) -> "int":
    iter: "HASH_TABLE_ITER" = None

    # Copy the prefix table.

    hashTableIterInit(iter, &(oldDtd.prefixes))
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        name: "XML_Char" = None
        oldP = hashTableIterNext(iter)
        if not oldP:
            break
        name = poolCopyString(&(newDtd.pool), oldP.name)
        if not name:
            return 0
        if not lookup(&(newDtd.prefixes), name, len(PREFIX)):
            return 0

    hashTableIterInit(iter, &(oldDtd.attributeIds))

    # Copy the attribute id table.

    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        newA: "ATTRIBUTE_ID" = None
        name: "XML_Char" = None
        oldA = hashTableIterNext(iter)

        if not oldA:
            break
        # Remember to allocate the scratch byte before the name.
        if not poolAppendChar(&(newDtd.pool), XML_T('\0')):
            return 0
        name = poolCopyString(&(newDtd.pool), oldA.name)
        if not name:
            return 0
        name += 1
        newA = lookup(&(newDtd.attributeIds), name, len(ATTRIBUTE_ID))
        if not newA:
            return 0
        newA.maybeTokenized = oldA.maybeTokenized
        if oldA.prefix:
            newA.xmlns = oldA.xmlns
            if oldA.prefix == oldDtd.defaultPrefix:
                newA.prefix = newDtd.defaultPrefix
            else:
                newA.prefix = lookup(&(newDtd.prefixes), oldA.prefix.name, 0)

    # Copy the element type table.

    hashTableIterInit(iter, &(oldDtd.elementTypes))

    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        i: "int" = None
        newE: "ELEMENT_TYPE" = None
        name: "XML_Char" = None
        oldE = hashTableIterNext(iter)
        if not oldE:
            break
        name = poolCopyString(&(newDtd.pool), oldE.name)
        if not name:
            return 0
        newE = lookup(&(newDtd.elementTypes), name, len(ELEMENT_TYPE))
        if not newE:
            return 0
        if oldE.nDefaultAtts:
            newE.defaultAtts = MALLOC(oldE.nDefaultAtts * len(DEFAULT_ATTRIBUTE))
            if not newE.defaultAtts:
                return 0
        if oldE.idAtt:
            newE.idAtt = lookup(&(newDtd.attributeIds), oldE.idAtt.name, 0)
        newE.allocDefaultAtts = newE.nDefaultAtts = oldE.nDefaultAtts
        if oldE.prefix:
            newE.prefix = lookup(&(newDtd.prefixes), oldE.prefix.name, 0)
        for i in range(0, newE.nDefaultAtts):
            newE.defaultAtts[i].id = lookup(&(newDtd.attributeIds), oldE.defaultAtts[i].id.name, 0)
            newE.defaultAtts[i].isCdata = oldE.defaultAtts[i].isCdata
            if oldE.defaultAtts[i].value:
                newE.defaultAtts[i].value = poolCopyString(&(newDtd.pool), oldE.defaultAtts[i].value)
                if not newE.defaultAtts[i].value:
                    return 0
            else:
                newE.defaultAtts[i].value = 0

    # Copy the entity tables.
    if not copyEntityTable(&(newDtd.generalEntities), &(newDtd.pool), &(oldDtd.generalEntities), parser):
        return 0

    # #ifdef XML_DTD
    if not copyEntityTable(&(newDtd.paramEntities), &(newDtd.pool), &(oldDtd.paramEntities), parser):
        return 0
    # #endif /* XML_DTD */

    newDtd.complete = oldDtd.complete
    newDtd.standalone = oldDtd.standalone

    # Don't want deep copying for scaffolding
    newDtd.in_eldecl = oldDtd.in_eldecl
    newDtd.scaffold = oldDtd.scaffold
    newDtd.contentStringLen = oldDtd.contentStringLen
    newDtd.scaffSize = oldDtd.scaffSize
    newDtd.scaffLevel = oldDtd.scaffLevel
    newDtd.scaffIndex = oldDtd.scaffIndex

    return 1
/* End dtdCopy */

def copyEntityTable(newTable, newPool, oldTable, parser) -> "int":
    iter: "HASH_TABLE_ITER" = None
    cachedOldBase = 0
    cachedNewBase = 0

    hashTableIterInit(iter, oldTable)

    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        newE: "ENTITY" = None
        name: "XML_Char" = None
        oldE = hashTableIterNext(iter)
        if not oldE:
            break
        name = poolCopyString(newPool, oldE.name)
        if not name:
            return 0
        newE = lookup(newTable, name, len(ENTITY))
        if not newE:
            return 0
        if oldE.systemId:
            tem = poolCopyString(newPool, oldE.systemId)
            if not tem:
                return 0
            newE.systemId = tem
            if oldE.base:
                if oldE.base == cachedOldBase:
                    newE.base = cachedNewBase
                else:
                    cachedOldBase = oldE.base
                    tem = poolCopyString(newPool, cachedOldBase)
                    if not tem:
                        return 0
                    cachedNewBase = newE.base = tem
        else:
            tem = poolCopyStringN(newPool, oldE.textPtr, oldE.textLen)
            if not tem:
                return 0
            newE.textPtr = tem
            newE.textLen = oldE.textLen
        if oldE.notation:
            tem = poolCopyString(newPool, oldE.notation)
            if not tem:
                return 0
            newE.notation = tem
    return 1

INIT_SIZE = 64

static
def keyeq(s1, s2) -> "int":
    while True:  # was: for(; *s1 == *s2; s1++, s2++)  TODO(snake): figure out what this loop does
        if *s1 == 0:
            return 1
    return 0

static
def hash(s) -> "tUnsigned32":
    h = 0
    while *s:
        h = (h << 5) + h + (unsigned char)*s += 1
    return h

static
def lookup(table, name, createSize) -> "NAMED":
    i: "size_t" = None
    if table.size == 0:
        tsize: "size_t" = None

        if not createSize:
            return 0
        tsize = INIT_SIZE * len(NAMED *)
        table.v = table.mem.malloc_fcn(tsize)
        if not table.v:
            return 0
        memset(table.v, 0, tsize)
        table.size = INIT_SIZE
        table.usedLim = INIT_SIZE / 2
        i = hash(name) & (table.size - 1)
    else:
        h = hash(name)
        while True:  # was: for(i = h & (table->size - 1); table->v[i]; i == 0 ? i = table->size - 1 : --i)  TODO(snake): figure out what this loop does
            if keyeq(name, table.v[i].name):
                return table.v[i]
        if not createSize:
            return 0
        if table.used == table.usedLim:
            # check for overflow
            newSize = table.size * 2
            tsize = newSize * len(NAMED *)
            newV = table.mem.malloc_fcn(tsize)
            if not newV:
                return 0
            memset(newV, 0, tsize)
            for i in range(0, table.size):
                if table.v[i]:
                    j: "size_t" = None
                    while True:  # was: for(j = hash(table->v[i]->name) & (newSize - 1); newV[j]; j == 0 ? j = newSize - 1 : --j)  TODO(snake): figure out what this loop does
                    newV[j] = table.v[i]
            table.mem.free_fcn(table.v)
            table.v = newV
            table.size = newSize
            table.usedLim = newSize/2
            while True:  # was: for(i = h & (table->size - 1); table->v[i]; i == 0 ? i = table->size - 1 : --i)  TODO(snake): figure out what this loop does
    table.v[i] = table.mem.malloc_fcn(createSize)
    if not table.v[i]:
        return 0
    memset(table.v[i], 0, createSize)
    table.v[i].name = name
    (table.used)++
    return table.v[i]

static
def hashTableDestroy(table) -> None:
    i: "size_t" = None
    for i in range(0, table.size):
        p = table.v[i]
        if p:
            table.mem.free_fcn(p)
    if table.v:
        table.mem.free_fcn(table.v)

static
def hashTableInit(p, ms) -> None:
    p.size = 0
    p.usedLim = 0
    p.used = 0
    p.v = 0
    p.mem = ms

static
def hashTableIterInit(iter, table) -> None:
    iter.p = table.v
    iter.end = iter.p + table.size

static
def hashTableIterNext(iter) -> "NAMED":
    while iter.p != iter.end:
        tem = *(iter.p)++
        if tem:
            return tem
    return 0


static
def poolInit(pool, ms) -> None:
    pool.blocks = 0
    pool.freeBlocks = 0
    pool.start = 0
    pool.ptr = 0
    pool.end = 0
    pool.mem = ms

static
def poolClear(pool) -> None:
    if not pool.freeBlocks:
        pool.freeBlocks = pool.blocks
    else:
        p = pool.blocks
        while p:
            tem = p.next
            p.next = pool.freeBlocks
            pool.freeBlocks = p
            p = tem
    pool.blocks = 0
    pool.start = 0
    pool.ptr = 0
    pool.end = 0

static
def poolDestroy(pool) -> None:
    p = pool.blocks
    while p:
        tem = p.next
        pool.mem.free_fcn(p)
        p = tem
    pool.blocks = 0
    p = pool.freeBlocks
    while p:
        tem = p.next
        pool.mem.free_fcn(p)
        p = tem
    pool.freeBlocks = 0
    pool.ptr = 0
    pool.start = 0
    pool.end = 0

static
def poolAppend(pool, enc, ptr, end) -> "XML_Char":
    if not pool.ptr and not poolGrow(pool):
        return 0
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        XmlConvert(enc, ptr, end, (ICHAR **)&(pool.ptr), pool.end)
        if ptr == end:
            break
        if not poolGrow(pool):
            return 0
    return pool.start

def poolCopyString(pool, s) -> "XML_Char":
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if not poolAppendChar(pool, *s):
            return 0
    if not (*s += 1): break  # end of do-while
    s = pool.start
    poolFinish(pool)
    return s

def poolCopyStringN(pool, s, n) -> "XML_Char":
    if not pool.ptr and not poolGrow(pool):
        return 0
    while True:  # was: for(; n > 0; --n, s++)  TODO(snake): figure out what this loop does
        if not poolAppendChar(pool, *s):
            return 0

    s = pool.start
    poolFinish(pool)
    return s

static
def poolAppendString(pool, s) -> "XML_Char":
    while *s:
        if not poolAppendChar(pool, *s):
            return 0
        s += 1
    return pool.start
/* End poolAppendString */

static
def poolStoreString(pool, enc, ptr, end) -> "XML_Char":
    if not poolAppend(pool, enc, ptr, end):
        return 0
    if pool.ptr == pool.end and not poolGrow(pool):
        return 0
    *(pool.ptr)++ = 0
    return pool.start

static
def poolGrow(pool) -> "int":
    if pool.freeBlocks:
        if pool.start == 0:
            pool.blocks = pool.freeBlocks
            pool.freeBlocks = pool.freeBlocks.next
            pool.blocks.next = 0
            pool.start = pool.blocks.s
            pool.end = pool.start + pool.blocks.size
            pool.ptr = pool.start
            return 1
        if pool.end - pool.start < pool.freeBlocks.size:
            tem = pool.freeBlocks.next
            pool.freeBlocks.next = pool.blocks
            pool.blocks = pool.freeBlocks
            pool.freeBlocks = tem
            memcpy(pool.blocks.s, pool.start, (pool.end - pool.start) * len(XML_Char))
            pool.ptr = pool.blocks.s + (pool.ptr - pool.start)
            pool.start = pool.blocks.s
            pool.end = pool.start + pool.blocks.size
            return 1
    if pool.blocks and pool.start == pool.blocks.s:
        blockSize = (pool.end - pool.start)*2
        pool.blocks = pool.mem.realloc_fcn(pool.blocks, offsetof(BLOCK, s) + blockSize * len(XML_Char))
        if not pool.blocks:
            return 0
        pool.blocks.size = blockSize
        pool.ptr = pool.blocks.s + (pool.ptr - pool.start)
        pool.start = pool.blocks.s
        pool.end = pool.start + blockSize
    else:
        tem: "BLOCK" = None
        blockSize = (pool.end - pool.start)
        if blockSize < INIT_BLOCK_SIZE:
            blockSize = INIT_BLOCK_SIZE
        else:
            blockSize *= 2
        tem = pool.mem.malloc_fcn(offsetof(BLOCK, s) + blockSize * len(XML_Char))
        if not tem:
            return 0
        tem.size = blockSize
        tem.next = pool.blocks
        pool.blocks = tem
        if pool.ptr != pool.start:
            memcpy(tem.s, pool.start, (pool.ptr - pool.start) * len(XML_Char))
        pool.ptr = tem.s + (pool.ptr - pool.start)
        pool.start = tem.s
        pool.end = tem.s + blockSize
    return 1

int: "static" = None
nextScaffoldPart(XML_Parser parser)
    me: "CONTENT_SCAFFOLD" = None
    next: "int" = None

    if not dtd.scaffIndex:
        dtd.scaffIndex = MALLOC(groupSize * len(int))
        if not dtd.scaffIndex:
            return -1
        dtd.scaffIndex[0] = 0

    if dtd.scaffCount >= dtd.scaffSize:
        if dtd.scaffold:
            dtd.scaffSize *= 2
            dtd.scaffold = REALLOC(dtd.scaffold, dtd.scaffSize * len(CONTENT_SCAFFOLD))
        else:
            dtd.scaffSize = 32
            dtd.scaffold = MALLOC(dtd.scaffSize * len(CONTENT_SCAFFOLD))
        if not dtd.scaffold:
            return -1
    next = dtd.scaffCount += 1
    me = dtd.scaffold[next]
    if dtd.scaffLevel:
        parent = &dtd.scaffold[dtd.scaffIndex[dtd.scaffLevel - 1]]
        if parent.lastchild:
            dtd.scaffold[parent.lastchild].nextsib = next
        if not parent.childcnt:
            parent.firstchild = next
        parent.lastchild = next
        parent.childcnt += 1
    me.firstchild = me.lastchild = me.childcnt = me.nextsib = 0
    return next
/* End nextScaffoldPart */

void: "static" = None
build_node (XML_Parser parser, int src_node, XML_Content *dest, XML_Content **contpos, char **strpos)
    dest.type = dtd.scaffold[src_node].type
    dest.quant = dtd.scaffold[src_node].quant
    if dest.type == XML_CTYPE_NAME:
        src: "char" = None
        dest.name = *strpos
        src = dtd.scaffold[src_node].name
        while True:  # was: for(;;)  TODO(snake): figure out what this loop does
            *(*strpos)++ = *src
            if not *src:
                break
            src += 1
        dest.numchildren = 0
        dest.children = 0
    else:
        i: "int" = None
        cn: "int" = None
        dest.numchildren = dtd.scaffold[src_node].childcnt
        dest.children = *contpos
        *contpos += dest.numchildren
        while True:  # was: for(i = 0, cn = dtd.scaffold[src_node].firstchild; i < dest->numchildren; i++, cn = dtd.scaffold[cn].nextsib)  TODO(snake): figure out what this loop does
            build_node(parser, cn, &(dest.children[i]), contpos, strpos)
        dest.name = 0
/* End build_node */

static XML_Content *
build_model (XML_Parser parser)
    ret: "XML_Content" = None
    cpos: "XML_Content" = None
    str: "char" = None
    allocsize = dtd.scaffCount * len(XML_Content) + dtd.contentStringLen

    ret = MALLOC(allocsize)
    if not ret:
        return 0

    str = (ret[dtd.scaffCount])
    cpos = ret[1]

    build_node(parser, 0, ret, cpos, str)
    return ret
/* End build_model */

static ELEMENT_TYPE *
getElementType(XML_Parser parser, const ENCODING *enc, const char *ptr, const char *end)
    name = poolStoreString(dtd.pool, enc, ptr, end)
    ret: "ELEMENT_TYPE" = None

    if not name:
        return 0
    ret = lookup(dtd.elementTypes, name, len(ELEMENT_TYPE))
    if not ret:
        return 0
    if ret.name != name:
        poolDiscard(dtd.pool)
    else:
        poolFinish(dtd.pool)
        if not setElementTypePrefix(parser, ret):
            return 0
    return ret
/* End getElementType */
