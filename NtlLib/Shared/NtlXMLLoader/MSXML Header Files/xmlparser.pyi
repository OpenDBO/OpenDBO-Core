# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlXMLLoader/MSXML Header Files/xmlparser.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlXMLLoader/MSXML Header Files/xmlparser.h` (2110 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401




# this ALWAYS GENERATED file contains the definitions for the interfaces


# File created by MIDL compiler version 6.00.0363
# Compiler settings for xmlparser.idl:
# Oicf, W1, Zp8, env=Win32 (32b run)
# protocol : dce , ms_ext, c_ext
# error checks: allocation ref bounds_check enum stub_data
# VC __declspec() decoration level:
# __declspec(uuid()), __declspec(selectany), __declspec(novtable)
# DECLSPEC_UUID(), MIDL_INTERFACE()
#@@MIDL_FILE_HEADING(  )

# #pragma warning( disable: 4049 )  /* more than 64k source lines */


# verify that the <rpcndr.h> version is high enough to compile this file
# #ifndef __REQUIRED_RPCNDR_H_VERSION__  (preprocessor? i barely know her)
__REQUIRED_RPCNDR_H_VERSION__ = 440
# #endif

from rpc import *  # noqa: F403 (it is fine)
from rpcndr import *  # noqa: F403 (it is fine)

# #ifndef __xmlparser_h__
__xmlparser_h__ = True

# #if defined(_MSC_VER) && (_MSC_VER >= 1020)
# pragma once: Python only imports a module once, so this is now a feature
# #endif

# Forward Declarations

# #ifndef __IXMLNodeSource_FWD_DEFINED__
__IXMLNodeSource_FWD_DEFINED__ = True
IXMLNodeSource = interface IXMLNodeSource
# #endif 	/* __IXMLNodeSource_FWD_DEFINED__ */


# #ifndef __IXMLParser_FWD_DEFINED__
__IXMLParser_FWD_DEFINED__ = True
IXMLParser = interface IXMLParser
# #endif 	/* __IXMLParser_FWD_DEFINED__ */


# #ifndef __IXMLParser2_FWD_DEFINED__
__IXMLParser2_FWD_DEFINED__ = True
IXMLParser2 = interface IXMLParser2
# #endif 	/* __IXMLParser2_FWD_DEFINED__ */


# #ifndef __IXMLParser3_FWD_DEFINED__
__IXMLParser3_FWD_DEFINED__ = True
IXMLParser3 = interface IXMLParser3
# #endif 	/* __IXMLParser3_FWD_DEFINED__ */


# #ifndef __IXMLNodeFactory_FWD_DEFINED__
__IXMLNodeFactory_FWD_DEFINED__ = True
IXMLNodeFactory = interface IXMLNodeFactory
# #endif 	/* __IXMLNodeFactory_FWD_DEFINED__ */


# #ifndef __XMLParser_FWD_DEFINED__
__XMLParser_FWD_DEFINED__ = True

# #ifdef __cplusplus
XMLParser = class XMLParser
# #else
XMLParser = struct XMLParser
# #endif /* __cplusplus */

# #endif 	/* __XMLParser_FWD_DEFINED__ */


# #ifndef __XMLParser26_FWD_DEFINED__
__XMLParser26_FWD_DEFINED__ = True

# #ifdef __cplusplus
XMLParser26 = class XMLParser26
# #else
XMLParser26 = struct XMLParser26
# #endif /* __cplusplus */

# #endif 	/* __XMLParser26_FWD_DEFINED__ */


# #ifndef __XMLParser30_FWD_DEFINED__
__XMLParser30_FWD_DEFINED__ = True

# #ifdef __cplusplus
XMLParser30 = class XMLParser30
# #else
XMLParser30 = struct XMLParser30
# #endif /* __cplusplus */

# #endif 	/* __XMLParser30_FWD_DEFINED__ */


# header files for imported files
from unknwn import *  # noqa: F403 (it is fine)
from objidl import *  # noqa: F403 (it is fine)
from oaidl import *  # noqa: F403 (it is fine)

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif

    void * __RPC_USER MIDL_user_allocate(size_t)
    void __RPC_USER MIDL_user_free( void * )

    # interface __MIDL_itf_xmlparser_0000
    # [local]

    #+-------------------------------------------------------------------------
    #
    #  Microsoft Windows
    #  Copyright (C) Microsoft Corporation, 1998.
    #
    #--------------------------------------------------------------------------




    # typedef /* [public] */
    class __MIDL___MIDL_itf_xmlparser_0000_0001(IntEnum):
        { XML_ELEMENT = 1,
    XML_ATTRIBUTE = XML_ELEMENT + 1,
    XML_PI = XML_ATTRIBUTE + 1,
    XML_XMLDECL = XML_PI + 1,
    XML_DOCTYPE = XML_XMLDECL + 1,
    XML_DTDATTRIBUTE = XML_DOCTYPE + 1,
    XML_ENTITYDECL = XML_DTDATTRIBUTE + 1,
    XML_ELEMENTDECL = XML_ENTITYDECL + 1,
    XML_ATTLISTDECL = XML_ELEMENTDECL + 1,
    XML_NOTATION = XML_ATTLISTDECL + 1,
    XML_GROUP = XML_NOTATION + 1,
    XML_INCLUDESECT = XML_GROUP + 1,
    XML_PCDATA = XML_INCLUDESECT + 1,
    XML_CDATA = XML_PCDATA + 1,
    XML_IGNORESECT = XML_CDATA + 1,
    XML_COMMENT = XML_IGNORESECT + 1,
    XML_ENTITYREF = XML_COMMENT + 1,
    XML_WHITESPACE = XML_ENTITYREF + 1,
    XML_NAME = XML_WHITESPACE + 1,
    XML_NMTOKEN = XML_NAME + 1,
    XML_STRING = XML_NMTOKEN + 1,
    XML_PEREF = XML_STRING + 1,
    XML_MODEL = XML_PEREF + 1,
    XML_ATTDEF = XML_MODEL + 1,
    XML_ATTTYPE = XML_ATTDEF + 1,
    XML_ATTPRESENCE = XML_ATTTYPE + 1,
    XML_DTDSUBSET = XML_ATTPRESENCE + 1,
    XML_LASTNODETYPE = XML_DTDSUBSET + 1

# typedef /* [public] */
class __MIDL___MIDL_itf_xmlparser_0000_0002(IntEnum):
    { XML_VERSION = XML_LASTNODETYPE,
XML_ENCODING = XML_VERSION + 1,
XML_STANDALONE = XML_ENCODING + 1,
XML_NS = XML_STANDALONE + 1,
XML_XMLSPACE = XML_NS + 1,
XML_XMLLANG = XML_XMLSPACE + 1,
XML_SYSTEM = XML_XMLLANG + 1,
XML_PUBLIC = XML_SYSTEM + 1,
XML_NDATA = XML_PUBLIC + 1,
XML_AT_CDATA = XML_NDATA + 1,
XML_AT_ID = XML_AT_CDATA + 1,
XML_AT_IDREF = XML_AT_ID + 1,
XML_AT_IDREFS = XML_AT_IDREF + 1,
XML_AT_ENTITY = XML_AT_IDREFS + 1,
XML_AT_ENTITIES = XML_AT_ENTITY + 1,
XML_AT_NMTOKEN = XML_AT_ENTITIES + 1,
XML_AT_NMTOKENS = XML_AT_NMTOKEN + 1,
XML_AT_NOTATION = XML_AT_NMTOKENS + 1,
XML_AT_REQUIRED = XML_AT_NOTATION + 1,
XML_AT_IMPLIED = XML_AT_REQUIRED + 1,
XML_AT_FIXED = XML_AT_IMPLIED + 1,
XML_PENTITYDECL = XML_AT_FIXED + 1,
XML_EMPTY = XML_PENTITYDECL + 1,
XML_ANY = XML_EMPTY + 1,
XML_MIXED = XML_ANY + 1,
XML_SEQUENCE = XML_MIXED + 1,
XML_CHOICE = XML_SEQUENCE + 1,
XML_STAR = XML_CHOICE + 1,
XML_PLUS = XML_STAR + 1,
XML_QUESTIONMARK = XML_PLUS + 1,
XML_LASTSUBNODETYPE = XML_QUESTIONMARK + 1

# typedef /* [public] */
class __MIDL___MIDL_itf_xmlparser_0000_0003(IntEnum):
    { XML_E_PARSEERRORBASE = 0xc00ce500,
XML_E_ENDOFINPUT = XML_E_PARSEERRORBASE,
XML_E_MISSINGEQUALS = XML_E_ENDOFINPUT + 1,
XML_E_MISSINGQUOTE = XML_E_MISSINGEQUALS + 1,
XML_E_COMMENTSYNTAX = XML_E_MISSINGQUOTE + 1,
XML_E_BADSTARTNAMECHAR = XML_E_COMMENTSYNTAX + 1,
XML_E_BADNAMECHAR = XML_E_BADSTARTNAMECHAR + 1,
XML_E_BADCHARINSTRING = XML_E_BADNAMECHAR + 1,
XML_E_XMLDECLSYNTAX = XML_E_BADCHARINSTRING + 1,
XML_E_BADCHARDATA = XML_E_XMLDECLSYNTAX + 1,
XML_E_MISSINGWHITESPACE = XML_E_BADCHARDATA + 1,
XML_E_EXPECTINGTAGEND = XML_E_MISSINGWHITESPACE + 1,
XML_E_BADCHARINDTD = XML_E_EXPECTINGTAGEND + 1,
XML_E_BADCHARINDECL = XML_E_BADCHARINDTD + 1,
XML_E_MISSINGSEMICOLON = XML_E_BADCHARINDECL + 1,
XML_E_BADCHARINENTREF = XML_E_MISSINGSEMICOLON + 1,
XML_E_UNBALANCEDPAREN = XML_E_BADCHARINENTREF + 1,
XML_E_EXPECTINGOPENBRACKET = XML_E_UNBALANCEDPAREN + 1,
XML_E_BADENDCONDSECT = XML_E_EXPECTINGOPENBRACKET + 1,
XML_E_INTERNALERROR = XML_E_BADENDCONDSECT + 1,
XML_E_UNEXPECTED_WHITESPACE = XML_E_INTERNALERROR + 1,
XML_E_INCOMPLETE_ENCODING = XML_E_UNEXPECTED_WHITESPACE + 1,
XML_E_BADCHARINMIXEDMODEL = XML_E_INCOMPLETE_ENCODING + 1,
XML_E_MISSING_STAR = XML_E_BADCHARINMIXEDMODEL + 1,
XML_E_BADCHARINMODEL = XML_E_MISSING_STAR + 1,
XML_E_MISSING_PAREN = XML_E_BADCHARINMODEL + 1,
XML_E_BADCHARINENUMERATION = XML_E_MISSING_PAREN + 1,
XML_E_PIDECLSYNTAX = XML_E_BADCHARINENUMERATION + 1,
XML_E_EXPECTINGCLOSEQUOTE = XML_E_PIDECLSYNTAX + 1,
XML_E_MULTIPLE_COLONS = XML_E_EXPECTINGCLOSEQUOTE + 1,
XML_E_INVALID_DECIMAL = XML_E_MULTIPLE_COLONS + 1,
XML_E_INVALID_HEXIDECIMAL = XML_E_INVALID_DECIMAL + 1,
XML_E_INVALID_UNICODE = XML_E_INVALID_HEXIDECIMAL + 1,
XML_E_WHITESPACEORQUESTIONMARK = XML_E_INVALID_UNICODE + 1,
XML_E_ENDOFPE = XML_E_WHITESPACEORQUESTIONMARK + 1,
XML_E_TOKEN_ERROR = XML_E_PARSEERRORBASE + 0x50,
XML_E_SUSPENDED = XML_E_TOKEN_ERROR,
XML_E_STOPPED = XML_E_SUSPENDED + 1,
XML_E_UNEXPECTEDENDTAG = XML_E_STOPPED + 1,
XML_E_UNCLOSEDTAG = XML_E_UNEXPECTEDENDTAG + 1,
XML_E_DUPLICATEATTRIBUTE = XML_E_UNCLOSEDTAG + 1,
XML_E_MULTIPLEROOTS = XML_E_DUPLICATEATTRIBUTE + 1,
XML_E_INVALIDATROOTLEVEL = XML_E_MULTIPLEROOTS + 1,
XML_E_BADXMLDECL = XML_E_INVALIDATROOTLEVEL + 1,
XML_E_MISSINGROOT = XML_E_BADXMLDECL + 1,
XML_E_UNEXPECTEDEOF = XML_E_MISSINGROOT + 1,
XML_E_BADPEREFINSUBSET = XML_E_UNEXPECTEDEOF + 1,
XML_E_PE_NESTING = XML_E_BADPEREFINSUBSET + 1,
XML_E_INVALID_CDATACLOSINGTAG = XML_E_PE_NESTING + 1,
XML_E_UNCLOSEDPI = XML_E_INVALID_CDATACLOSINGTAG + 1,
XML_E_UNCLOSEDSTARTTAG = XML_E_UNCLOSEDPI + 1,
XML_E_UNCLOSEDENDTAG = XML_E_UNCLOSEDSTARTTAG + 1,
XML_E_UNCLOSEDSTRING = XML_E_UNCLOSEDENDTAG + 1,
XML_E_UNCLOSEDCOMMENT = XML_E_UNCLOSEDSTRING + 1,
XML_E_UNCLOSEDDECL = XML_E_UNCLOSEDCOMMENT + 1,
XML_E_UNCLOSEDMARKUPDECL = XML_E_UNCLOSEDDECL + 1,
XML_E_UNCLOSEDCDATA = XML_E_UNCLOSEDMARKUPDECL + 1,
XML_E_BADDECLNAME = XML_E_UNCLOSEDCDATA + 1,
XML_E_BADEXTERNALID = XML_E_BADDECLNAME + 1,
XML_E_BADELEMENTINDTD = XML_E_BADEXTERNALID + 1,
XML_E_RESERVEDNAMESPACE = XML_E_BADELEMENTINDTD + 1,
XML_E_EXPECTING_VERSION = XML_E_RESERVEDNAMESPACE + 1,
XML_E_EXPECTING_ENCODING = XML_E_EXPECTING_VERSION + 1,
XML_E_EXPECTING_NAME = XML_E_EXPECTING_ENCODING + 1,
XML_E_UNEXPECTED_ATTRIBUTE = XML_E_EXPECTING_NAME + 1,
XML_E_ENDTAGMISMATCH = XML_E_UNEXPECTED_ATTRIBUTE + 1,
XML_E_INVALIDENCODING = XML_E_ENDTAGMISMATCH + 1,
XML_E_INVALIDSWITCH = XML_E_INVALIDENCODING + 1,
XML_E_EXPECTING_NDATA = XML_E_INVALIDSWITCH + 1,
XML_E_INVALID_MODEL = XML_E_EXPECTING_NDATA + 1,
XML_E_INVALID_TYPE = XML_E_INVALID_MODEL + 1,
XML_E_INVALIDXMLSPACE = XML_E_INVALID_TYPE + 1,
XML_E_MULTI_ATTR_VALUE = XML_E_INVALIDXMLSPACE + 1,
XML_E_INVALID_PRESENCE = XML_E_MULTI_ATTR_VALUE + 1,
XML_E_BADXMLCASE = XML_E_INVALID_PRESENCE + 1,
XML_E_CONDSECTINSUBSET = XML_E_BADXMLCASE + 1,
XML_E_CDATAINVALID = XML_E_CONDSECTINSUBSET + 1,
XML_E_INVALID_STANDALONE = XML_E_CDATAINVALID + 1,
XML_E_UNEXPECTED_STANDALONE = XML_E_INVALID_STANDALONE + 1,
XML_E_DOCTYPE_IN_DTD = XML_E_UNEXPECTED_STANDALONE + 1,
XML_E_MISSING_ENTITY = XML_E_DOCTYPE_IN_DTD + 1,
XML_E_ENTITYREF_INNAME = XML_E_MISSING_ENTITY + 1,
XML_E_DOCTYPE_OUTSIDE_PROLOG = XML_E_ENTITYREF_INNAME + 1,
XML_E_INVALID_VERSION = XML_E_DOCTYPE_OUTSIDE_PROLOG + 1,
XML_E_DTDELEMENT_OUTSIDE_DTD = XML_E_INVALID_VERSION + 1,
XML_E_DUPLICATEDOCTYPE = XML_E_DTDELEMENT_OUTSIDE_DTD + 1,
XML_E_RESOURCE = XML_E_DUPLICATEDOCTYPE + 1,
XML_E_MISSINGNAME = XML_E_RESOURCE + 1,
XML_E_LASTERROR = XML_E_MISSINGNAME + 1

# typedef /* [public] */
class __MIDL___MIDL_itf_xmlparser_0000_0004(IntEnum):
    { XMLPARSER_IDLE = 0,
XMLPARSER_WAITING = XMLPARSER_IDLE + 1,
XMLPARSER_BUSY = XMLPARSER_WAITING + 1,
XMLPARSER_ERROR = XMLPARSER_BUSY + 1,
XMLPARSER_STOPPED = XMLPARSER_ERROR + 1,
XMLPARSER_SUSPENDED = XMLPARSER_STOPPED + 1

# typedef /* [public] */
class __MIDL___MIDL_itf_xmlparser_0000_0005(IntEnum):
    { XMLFLAG_FLOATINGAMP = 0x1,
XMLFLAG_SHORTENDTAGS = 0x2,
XMLFLAG_CASEINSENSITIVE = 0x4,
XMLFLAG_NONAMESPACES = 0x8,
XMLFLAG_NOWHITESPACE = 0x10,
XMLFLAG_IE4QUIRKS = 0x20,
XMLFLAG_NODTDNODES = 0x40,
XMLFLAG_IE4COMPATIBILITY = 0xff,
XMLFLAG_IGNORESXMLDECL = 0x100,
XMLFLAG_SAX = 0x200,
XMLFLAG_NORMALIZELB = 0x400,
XMLFLAG_IGNOREENCODING = 0x800,
XMLFLAG_USEWINHTTP = 0x1000,
XMLFLAG_RUNBUFFERONLY = 0x2000,
XMLFLAG_LAZYRESYNC = 0x4000,
XMLFLAG_PROHIBIT_DTD = 0x8000,
XMLFLAG_IGNOREILLEGALCHARS = 0x10000,
XMLFLAG_IE5COMPATIBILITY = 0xf0100

# typedef /* [public][public] */
class __MIDL___MIDL_itf_xmlparser_0000_0006(IntEnum):
    { XMLNF_STARTDOCUMENT = 0,
XMLNF_STARTDTD = XMLNF_STARTDOCUMENT + 1,
XMLNF_ENDDTD = XMLNF_STARTDTD + 1,
XMLNF_STARTDTDSUBSET = XMLNF_ENDDTD + 1,
XMLNF_ENDDTDSUBSET = XMLNF_STARTDTDSUBSET + 1,
XMLNF_ENDPROLOG = XMLNF_ENDDTDSUBSET + 1,
XMLNF_STARTENTITY = XMLNF_ENDPROLOG + 1,
XMLNF_ENDENTITY = XMLNF_STARTENTITY + 1,
XMLNF_ENDDOCUMENT = XMLNF_ENDENTITY + 1,
XMLNF_DATAAVAILABLE = XMLNF_ENDDOCUMENT + 1,
XMLNF_LASTEVENT = XMLNF_DATAAVAILABLE

@dataclass  # was a struct
class _XML_NODE_INFO:
    self.dwSize: "DWORD" = None
    self.dwType: "DWORD" = None
    self.dwSubType: "DWORD" = None
    self.fTerminal: "BOOL" = None
    self.pwcText: "WCHAR" = None
    self.ulLen: "ULONG" = None
    self.ulNsPrefixLen: "ULONG" = None
    self.pNode: "PVOID" = None
    self.pReserved: "PVOID" = None



__MIDL_itf_xmlparser_0000_v0_0_c_ifspec: "RPC_IF_HANDLE" = None
__MIDL_itf_xmlparser_0000_v0_0_s_ifspec: "RPC_IF_HANDLE" = None


# #ifndef __XMLPSR_LIBRARY_DEFINED__
__XMLPSR_LIBRARY_DEFINED__ = True

# library XMLPSR
# [version][lcid][helpstring][uuid]


EXTERN_C const IID LIBID_XMLPSR

# #ifndef __IXMLNodeSource_INTERFACE_DEFINED__
__IXMLNodeSource_INTERFACE_DEFINED__ = True

# interface IXMLNodeSource
# [unique][helpstring][uuid][local][object]


EXTERN_C const IID IID_IXMLNodeSource

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(b0ec3d39):
    IXMLNodeSource : public IUnknown
    # public:  (we are all consenting adults here)
    virtual HRESULT STDMETHODCALLTYPE SetFactory( /* [in] */ IXMLNodeFactory *pNodeFactory) = 0

    virtual HRESULT STDMETHODCALLTYPE GetFactory( /* [out] */ IXMLNodeFactory **ppNodeFactory) = 0

    virtual HRESULT STDMETHODCALLTYPE Abort( /* [in] */ BSTR bstrErrorInfo) = 0

    virtual ULONG STDMETHODCALLTYPE GetLineNumber( void) = 0

    virtual ULONG STDMETHODCALLTYPE GetLinePosition( void) = 0

    virtual ULONG STDMETHODCALLTYPE GetAbsolutePosition( void) = 0

    virtual HRESULT STDMETHODCALLTYPE GetLineBuffer( /* [out] */ const WCHAR **ppwcBuf, /* [out] */ ULONG *pulLen, /* [out] */ ULONG *pulStartPos) = 0

    virtual HRESULT STDMETHODCALLTYPE GetLastError( void) = 0

    virtual HRESULT STDMETHODCALLTYPE GetErrorInfo( /* [out] */ BSTR *pbstrErrorInfo) = 0

    virtual ULONG STDMETHODCALLTYPE GetFlags( void) = 0

    virtual HRESULT STDMETHODCALLTYPE GetURL( /* [out] */ const WCHAR **ppwcBuf) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLNodeSourceVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pNodeFactory): ...

    def HRESULT(self, This, ppNodeFactory): ...

    def HRESULT(self, This, bstrErrorInfo): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, ppwcBuf, pulLen, pulStartPos): ...

    def HRESULT(self, This): ...

    def HRESULT(self, This, pbstrErrorInfo): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, ppwcBuf): ...

    END_INTERFACE

IXMLNodeSource: "interface" = None
    CONST_VTBL struct IXMLNodeSourceVtbl *lpVtbl



# #ifdef COBJMACROS


IXMLNodeSource_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLNodeSource_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLNodeSource_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLNodeSource_SetFactory = lambda This,pNodeFactory: None
(This).lpVtbl . SetFactory(This,pNodeFactory)

IXMLNodeSource_GetFactory = lambda This,ppNodeFactory: None
(This).lpVtbl . GetFactory(This,ppNodeFactory)

IXMLNodeSource_Abort = lambda This,bstrErrorInfo: None
(This).lpVtbl . Abort(This,bstrErrorInfo)

IXMLNodeSource_GetLineNumber = lambda This: None
(This).lpVtbl . GetLineNumber(This)

IXMLNodeSource_GetLinePosition = lambda This: None
(This).lpVtbl . GetLinePosition(This)

IXMLNodeSource_GetAbsolutePosition = lambda This: None
(This).lpVtbl . GetAbsolutePosition(This)

IXMLNodeSource_GetLineBuffer = lambda This,ppwcBuf,pulLen,pulStartPos: None
(This).lpVtbl . GetLineBuffer(This,ppwcBuf,pulLen,pulStartPos)

IXMLNodeSource_GetLastError = lambda This: None
(This).lpVtbl . GetLastError(This)

IXMLNodeSource_GetErrorInfo = lambda This,pbstrErrorInfo: None
(This).lpVtbl . GetErrorInfo(This,pbstrErrorInfo)

IXMLNodeSource_GetFlags = lambda This: None
(This).lpVtbl . GetFlags(This)

IXMLNodeSource_GetURL = lambda This,ppwcBuf: None
(This).lpVtbl . GetURL(This,ppwcBuf)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



def IXMLNodeSource_SetFactory_Proxy(This, pNodeFactory) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLNodeSource_SetFactory_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IXMLNodeSource_GetFactory_Proxy(This, ppNodeFactory) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLNodeSource_GetFactory_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IXMLNodeSource_Abort_Proxy(This, bstrErrorInfo) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLNodeSource_Abort_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IXMLNodeSource_GetLineNumber_Proxy(This) -> "ULONG STDMETHODCALLTYPE": ...


def IXMLNodeSource_GetLineNumber_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IXMLNodeSource_GetLinePosition_Proxy(This) -> "ULONG STDMETHODCALLTYPE": ...


def IXMLNodeSource_GetLinePosition_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IXMLNodeSource_GetAbsolutePosition_Proxy(This) -> "ULONG STDMETHODCALLTYPE": ...


def IXMLNodeSource_GetAbsolutePosition_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IXMLNodeSource_GetLineBuffer_Proxy(This, ppwcBuf, pulLen, pulStartPos) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLNodeSource_GetLineBuffer_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IXMLNodeSource_GetLastError_Proxy(This) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLNodeSource_GetLastError_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IXMLNodeSource_GetErrorInfo_Proxy(This, pbstrErrorInfo) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLNodeSource_GetErrorInfo_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IXMLNodeSource_GetFlags_Proxy(This) -> "ULONG STDMETHODCALLTYPE": ...


def IXMLNodeSource_GetFlags_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IXMLNodeSource_GetURL_Proxy(This, ppwcBuf) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLNodeSource_GetURL_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXMLNodeSource_INTERFACE_DEFINED__ */


# #ifndef __IXMLParser_INTERFACE_DEFINED__
__IXMLParser_INTERFACE_DEFINED__ = True

# interface IXMLParser
# [unique][helpstring][uuid][local][object]


EXTERN_C const IID IID_IXMLParser

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(b0ec3d39):
    IXMLParser : public IXMLNodeSource
    # public:  (we are all consenting adults here)
    virtual HRESULT STDMETHODCALLTYPE SetURL( /* [in] */ const WCHAR *pszBaseUrl, /* [in] */ const WCHAR *pszRelativeUrl, /* [in] */ BOOL fAsync) = 0

    virtual HRESULT STDMETHODCALLTYPE Load( /* [in] */ BOOL fFullyAvailable, /* [in] */ IMoniker *pimkName, /* [in] */ LPBC pibc, /* [in] */ DWORD grfMode) = 0

    virtual HRESULT STDMETHODCALLTYPE SetInput( /* [in] */ IUnknown *pStm) = 0

    virtual HRESULT STDMETHODCALLTYPE PushData( /* [in] */ const char *pData, /* [in] */ ULONG ulChars, /* [in] */ BOOL fLastBuffer) = 0

    virtual HRESULT STDMETHODCALLTYPE LoadDTD( /* [in] */ const WCHAR *pszBaseUrl, /* [in] */ const WCHAR *pszRelativeUrl) = 0

    virtual HRESULT STDMETHODCALLTYPE LoadEntity( /* [in] */ const WCHAR *pszBaseUrl, /* [in] */ const WCHAR *pszRelativeUrl, /* [in] */ BOOL fpe) = 0

    virtual HRESULT STDMETHODCALLTYPE ParseEntity( /* [in] */ const WCHAR *pwcText, /* [in] */ ULONG ulLen, /* [in] */ BOOL fpe) = 0

    virtual HRESULT STDMETHODCALLTYPE ExpandEntity( /* [in] */ const WCHAR *pwcText, /* [in] */ ULONG ulLen) = 0

    virtual HRESULT STDMETHODCALLTYPE SetRoot( /* [in] */ PVOID pRoot) = 0

    virtual HRESULT STDMETHODCALLTYPE GetRoot( /* [in] */ PVOID *ppRoot) = 0

    virtual HRESULT STDMETHODCALLTYPE Run( /* [in] */ long lChars) = 0

    virtual HRESULT STDMETHODCALLTYPE GetParserState( void) = 0

    virtual HRESULT STDMETHODCALLTYPE Suspend( void) = 0

    virtual HRESULT STDMETHODCALLTYPE Reset( void) = 0

    virtual HRESULT STDMETHODCALLTYPE SetFlags( /* [in] */ ULONG iFlags) = 0

    virtual HRESULT STDMETHODCALLTYPE SetSecureBaseURL( /* [in] */ const WCHAR *pszBaseUrl) = 0

    virtual HRESULT STDMETHODCALLTYPE GetSecureBaseURL( /* [out] */ const WCHAR **ppwcBuf) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLParserVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pNodeFactory): ...

    def HRESULT(self, This, ppNodeFactory): ...

    def HRESULT(self, This, bstrErrorInfo): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, ppwcBuf, pulLen, pulStartPos): ...

    def HRESULT(self, This): ...

    def HRESULT(self, This, pbstrErrorInfo): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, ppwcBuf): ...

    def HRESULT(self, This, pszBaseUrl, pszRelativeUrl, fAsync): ...

    def HRESULT(self, This, fFullyAvailable, pimkName, pibc, grfMode): ...

    def HRESULT(self, This, pStm): ...

    def HRESULT(self, This, pData, ulChars, fLastBuffer): ...

    def HRESULT(self, This, pszBaseUrl, pszRelativeUrl): ...

    def HRESULT(self, This, pszBaseUrl, pszRelativeUrl, fpe): ...

    def HRESULT(self, This, pwcText, ulLen, fpe): ...

    def HRESULT(self, This, pwcText, ulLen): ...

    def HRESULT(self, This, pRoot): ...

    def HRESULT(self, This, ppRoot): ...

    def HRESULT(self, This, lChars): ...

    def HRESULT(self, This): ...

    def HRESULT(self, This): ...

    def HRESULT(self, This): ...

    def HRESULT(self, This, iFlags): ...

    def HRESULT(self, This, pszBaseUrl): ...

    def HRESULT(self, This, ppwcBuf): ...

    END_INTERFACE

IXMLParser: "interface" = None
    CONST_VTBL struct IXMLParserVtbl *lpVtbl



# #ifdef COBJMACROS


IXMLParser_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLParser_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLParser_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLParser_SetFactory = lambda This,pNodeFactory: None
(This).lpVtbl . SetFactory(This,pNodeFactory)

IXMLParser_GetFactory = lambda This,ppNodeFactory: None
(This).lpVtbl . GetFactory(This,ppNodeFactory)

IXMLParser_Abort = lambda This,bstrErrorInfo: None
(This).lpVtbl . Abort(This,bstrErrorInfo)

IXMLParser_GetLineNumber = lambda This: None
(This).lpVtbl . GetLineNumber(This)

IXMLParser_GetLinePosition = lambda This: None
(This).lpVtbl . GetLinePosition(This)

IXMLParser_GetAbsolutePosition = lambda This: None
(This).lpVtbl . GetAbsolutePosition(This)

IXMLParser_GetLineBuffer = lambda This,ppwcBuf,pulLen,pulStartPos: None
(This).lpVtbl . GetLineBuffer(This,ppwcBuf,pulLen,pulStartPos)

IXMLParser_GetLastError = lambda This: None
(This).lpVtbl . GetLastError(This)

IXMLParser_GetErrorInfo = lambda This,pbstrErrorInfo: None
(This).lpVtbl . GetErrorInfo(This,pbstrErrorInfo)

IXMLParser_GetFlags = lambda This: None
(This).lpVtbl . GetFlags(This)

IXMLParser_GetURL = lambda This,ppwcBuf: None
(This).lpVtbl . GetURL(This,ppwcBuf)


IXMLParser_SetURL = lambda This,pszBaseUrl,pszRelativeUrl,fAsync: None
(This).lpVtbl . SetURL(This,pszBaseUrl,pszRelativeUrl,fAsync)

IXMLParser_Load = lambda This,fFullyAvailable,pimkName,pibc,grfMode: None
(This).lpVtbl . Load(This,fFullyAvailable,pimkName,pibc,grfMode)

IXMLParser_SetInput = lambda This,pStm: None
(This).lpVtbl . SetInput(This,pStm)

IXMLParser_PushData = lambda This,pData,ulChars,fLastBuffer: None
(This).lpVtbl . PushData(This,pData,ulChars,fLastBuffer)

IXMLParser_LoadDTD = lambda This,pszBaseUrl,pszRelativeUrl: None
(This).lpVtbl . LoadDTD(This,pszBaseUrl,pszRelativeUrl)

IXMLParser_LoadEntity = lambda This,pszBaseUrl,pszRelativeUrl,fpe: None
(This).lpVtbl . LoadEntity(This,pszBaseUrl,pszRelativeUrl,fpe)

IXMLParser_ParseEntity = lambda This,pwcText,ulLen,fpe: None
(This).lpVtbl . ParseEntity(This,pwcText,ulLen,fpe)

IXMLParser_ExpandEntity = lambda This,pwcText,ulLen: None
(This).lpVtbl . ExpandEntity(This,pwcText,ulLen)

IXMLParser_SetRoot = lambda This,pRoot: None
(This).lpVtbl . SetRoot(This,pRoot)

IXMLParser_GetRoot = lambda This,ppRoot: None
(This).lpVtbl . GetRoot(This,ppRoot)

IXMLParser_Run = lambda This,lChars: None
(This).lpVtbl . Run(This,lChars)

IXMLParser_GetParserState = lambda This: None
(This).lpVtbl . GetParserState(This)

IXMLParser_Suspend = lambda This: None
(This).lpVtbl . Suspend(This)

IXMLParser_Reset = lambda This: None
(This).lpVtbl . Reset(This)

IXMLParser_SetFlags = lambda This,iFlags: None
(This).lpVtbl . SetFlags(This,iFlags)

IXMLParser_SetSecureBaseURL = lambda This,pszBaseUrl: None
(This).lpVtbl . SetSecureBaseURL(This,pszBaseUrl)

IXMLParser_GetSecureBaseURL = lambda This,ppwcBuf: None
(This).lpVtbl . GetSecureBaseURL(This,ppwcBuf)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



def IXMLParser_SetURL_Proxy(This, pszBaseUrl, pszRelativeUrl, fAsync) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLParser_SetURL_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IXMLParser_Load_Proxy(This, fFullyAvailable, pimkName, pibc, grfMode) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLParser_Load_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IXMLParser_SetInput_Proxy(This, pStm) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLParser_SetInput_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IXMLParser_PushData_Proxy(This, pData, ulChars, fLastBuffer) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLParser_PushData_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IXMLParser_LoadDTD_Proxy(This, pszBaseUrl, pszRelativeUrl) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLParser_LoadDTD_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IXMLParser_LoadEntity_Proxy(This, pszBaseUrl, pszRelativeUrl, fpe) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLParser_LoadEntity_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IXMLParser_ParseEntity_Proxy(This, pwcText, ulLen, fpe) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLParser_ParseEntity_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IXMLParser_ExpandEntity_Proxy(This, pwcText, ulLen) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLParser_ExpandEntity_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IXMLParser_SetRoot_Proxy(This, pRoot) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLParser_SetRoot_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IXMLParser_GetRoot_Proxy(This, ppRoot) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLParser_GetRoot_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IXMLParser_Run_Proxy(This, lChars) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLParser_Run_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IXMLParser_GetParserState_Proxy(This) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLParser_GetParserState_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IXMLParser_Suspend_Proxy(This) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLParser_Suspend_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IXMLParser_Reset_Proxy(This) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLParser_Reset_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IXMLParser_SetFlags_Proxy(This, iFlags) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLParser_SetFlags_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IXMLParser_SetSecureBaseURL_Proxy(This, pszBaseUrl) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLParser_SetSecureBaseURL_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IXMLParser_GetSecureBaseURL_Proxy(This, ppwcBuf) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLParser_GetSecureBaseURL_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXMLParser_INTERFACE_DEFINED__ */


# #ifndef __IXMLParser2_INTERFACE_DEFINED__
__IXMLParser2_INTERFACE_DEFINED__ = True

# interface IXMLParser2
# [unique][helpstring][uuid][local][object]


EXTERN_C const IID IID_IXMLParser2

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(c62189e2cc):
    IXMLParser2 : public IXMLParser
    # public:  (we are all consenting adults here)
    virtual HRESULT STDMETHODCALLTYPE SetMaxXmlSize( /* [in] */ ULONG MaxSizeCch) = 0

    virtual HRESULT STDMETHODCALLTYPE GetMaxXmlSize( /* [out] */ ULONG *MaxSizeCch) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLParser2Vtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pNodeFactory): ...

    def HRESULT(self, This, ppNodeFactory): ...

    def HRESULT(self, This, bstrErrorInfo): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, ppwcBuf, pulLen, pulStartPos): ...

    def HRESULT(self, This): ...

    def HRESULT(self, This, pbstrErrorInfo): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, ppwcBuf): ...

    def HRESULT(self, This, pszBaseUrl, pszRelativeUrl, fAsync): ...

    def HRESULT(self, This, fFullyAvailable, pimkName, pibc, grfMode): ...

    def HRESULT(self, This, pStm): ...

    def HRESULT(self, This, pData, ulChars, fLastBuffer): ...

    def HRESULT(self, This, pszBaseUrl, pszRelativeUrl): ...

    def HRESULT(self, This, pszBaseUrl, pszRelativeUrl, fpe): ...

    def HRESULT(self, This, pwcText, ulLen, fpe): ...

    def HRESULT(self, This, pwcText, ulLen): ...

    def HRESULT(self, This, pRoot): ...

    def HRESULT(self, This, ppRoot): ...

    def HRESULT(self, This, lChars): ...

    def HRESULT(self, This): ...

    def HRESULT(self, This): ...

    def HRESULT(self, This): ...

    def HRESULT(self, This, iFlags): ...

    def HRESULT(self, This, pszBaseUrl): ...

    def HRESULT(self, This, ppwcBuf): ...

    def HRESULT(self, This, MaxSizeCch): ...

    def HRESULT(self, This, MaxSizeCch): ...

    END_INTERFACE

IXMLParser2: "interface" = None
    CONST_VTBL struct IXMLParser2Vtbl *lpVtbl



# #ifdef COBJMACROS


IXMLParser2_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLParser2_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLParser2_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLParser2_SetFactory = lambda This,pNodeFactory: None
(This).lpVtbl . SetFactory(This,pNodeFactory)

IXMLParser2_GetFactory = lambda This,ppNodeFactory: None
(This).lpVtbl . GetFactory(This,ppNodeFactory)

IXMLParser2_Abort = lambda This,bstrErrorInfo: None
(This).lpVtbl . Abort(This,bstrErrorInfo)

IXMLParser2_GetLineNumber = lambda This: None
(This).lpVtbl . GetLineNumber(This)

IXMLParser2_GetLinePosition = lambda This: None
(This).lpVtbl . GetLinePosition(This)

IXMLParser2_GetAbsolutePosition = lambda This: None
(This).lpVtbl . GetAbsolutePosition(This)

IXMLParser2_GetLineBuffer = lambda This,ppwcBuf,pulLen,pulStartPos: None
(This).lpVtbl . GetLineBuffer(This,ppwcBuf,pulLen,pulStartPos)

IXMLParser2_GetLastError = lambda This: None
(This).lpVtbl . GetLastError(This)

IXMLParser2_GetErrorInfo = lambda This,pbstrErrorInfo: None
(This).lpVtbl . GetErrorInfo(This,pbstrErrorInfo)

IXMLParser2_GetFlags = lambda This: None
(This).lpVtbl . GetFlags(This)

IXMLParser2_GetURL = lambda This,ppwcBuf: None
(This).lpVtbl . GetURL(This,ppwcBuf)


IXMLParser2_SetURL = lambda This,pszBaseUrl,pszRelativeUrl,fAsync: None
(This).lpVtbl . SetURL(This,pszBaseUrl,pszRelativeUrl,fAsync)

IXMLParser2_Load = lambda This,fFullyAvailable,pimkName,pibc,grfMode: None
(This).lpVtbl . Load(This,fFullyAvailable,pimkName,pibc,grfMode)

IXMLParser2_SetInput = lambda This,pStm: None
(This).lpVtbl . SetInput(This,pStm)

IXMLParser2_PushData = lambda This,pData,ulChars,fLastBuffer: None
(This).lpVtbl . PushData(This,pData,ulChars,fLastBuffer)

IXMLParser2_LoadDTD = lambda This,pszBaseUrl,pszRelativeUrl: None
(This).lpVtbl . LoadDTD(This,pszBaseUrl,pszRelativeUrl)

IXMLParser2_LoadEntity = lambda This,pszBaseUrl,pszRelativeUrl,fpe: None
(This).lpVtbl . LoadEntity(This,pszBaseUrl,pszRelativeUrl,fpe)

IXMLParser2_ParseEntity = lambda This,pwcText,ulLen,fpe: None
(This).lpVtbl . ParseEntity(This,pwcText,ulLen,fpe)

IXMLParser2_ExpandEntity = lambda This,pwcText,ulLen: None
(This).lpVtbl . ExpandEntity(This,pwcText,ulLen)

IXMLParser2_SetRoot = lambda This,pRoot: None
(This).lpVtbl . SetRoot(This,pRoot)

IXMLParser2_GetRoot = lambda This,ppRoot: None
(This).lpVtbl . GetRoot(This,ppRoot)

IXMLParser2_Run = lambda This,lChars: None
(This).lpVtbl . Run(This,lChars)

IXMLParser2_GetParserState = lambda This: None
(This).lpVtbl . GetParserState(This)

IXMLParser2_Suspend = lambda This: None
(This).lpVtbl . Suspend(This)

IXMLParser2_Reset = lambda This: None
(This).lpVtbl . Reset(This)

IXMLParser2_SetFlags = lambda This,iFlags: None
(This).lpVtbl . SetFlags(This,iFlags)

IXMLParser2_SetSecureBaseURL = lambda This,pszBaseUrl: None
(This).lpVtbl . SetSecureBaseURL(This,pszBaseUrl)

IXMLParser2_GetSecureBaseURL = lambda This,ppwcBuf: None
(This).lpVtbl . GetSecureBaseURL(This,ppwcBuf)


IXMLParser2_SetMaxXmlSize = lambda This,MaxSizeCch: None
(This).lpVtbl . SetMaxXmlSize(This,MaxSizeCch)

IXMLParser2_GetMaxXmlSize = lambda This,MaxSizeCch: None
(This).lpVtbl . GetMaxXmlSize(This,MaxSizeCch)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



def IXMLParser2_SetMaxXmlSize_Proxy(This, MaxSizeCch) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLParser2_SetMaxXmlSize_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IXMLParser2_GetMaxXmlSize_Proxy(This, MaxSizeCch) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLParser2_GetMaxXmlSize_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXMLParser2_INTERFACE_DEFINED__ */


# #ifndef __IXMLParser3_INTERFACE_DEFINED__
__IXMLParser3_INTERFACE_DEFINED__ = True

# interface IXMLParser3
# [unique][helpstring][uuid][local][object]


EXTERN_C const IID IID_IXMLParser3

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(A5677AEFCC86):
    IXMLParser3 : public IXMLParser2
    # public:  (we are all consenting adults here)
    virtual HRESULT STDMETHODCALLTYPE SetProperty( /* [in] */ const WCHAR *pwcName, /* [in] */ VARIANT value) = 0

    virtual HRESULT STDMETHODCALLTYPE GetProperty( /* [in] */ const WCHAR *pwcName, /* [retval][out] */ VARIANT *value) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLParser3Vtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pNodeFactory): ...

    def HRESULT(self, This, ppNodeFactory): ...

    def HRESULT(self, This, bstrErrorInfo): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, ppwcBuf, pulLen, pulStartPos): ...

    def HRESULT(self, This): ...

    def HRESULT(self, This, pbstrErrorInfo): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, ppwcBuf): ...

    def HRESULT(self, This, pszBaseUrl, pszRelativeUrl, fAsync): ...

    def HRESULT(self, This, fFullyAvailable, pimkName, pibc, grfMode): ...

    def HRESULT(self, This, pStm): ...

    def HRESULT(self, This, pData, ulChars, fLastBuffer): ...

    def HRESULT(self, This, pszBaseUrl, pszRelativeUrl): ...

    def HRESULT(self, This, pszBaseUrl, pszRelativeUrl, fpe): ...

    def HRESULT(self, This, pwcText, ulLen, fpe): ...

    def HRESULT(self, This, pwcText, ulLen): ...

    def HRESULT(self, This, pRoot): ...

    def HRESULT(self, This, ppRoot): ...

    def HRESULT(self, This, lChars): ...

    def HRESULT(self, This): ...

    def HRESULT(self, This): ...

    def HRESULT(self, This): ...

    def HRESULT(self, This, iFlags): ...

    def HRESULT(self, This, pszBaseUrl): ...

    def HRESULT(self, This, ppwcBuf): ...

    def HRESULT(self, This, MaxSizeCch): ...

    def HRESULT(self, This, MaxSizeCch): ...

    def HRESULT(self, This, pwcName, value): ...

    def HRESULT(self, This, pwcName, value): ...

    END_INTERFACE

IXMLParser3: "interface" = None
    CONST_VTBL struct IXMLParser3Vtbl *lpVtbl



# #ifdef COBJMACROS


IXMLParser3_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLParser3_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLParser3_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLParser3_SetFactory = lambda This,pNodeFactory: None
(This).lpVtbl . SetFactory(This,pNodeFactory)

IXMLParser3_GetFactory = lambda This,ppNodeFactory: None
(This).lpVtbl . GetFactory(This,ppNodeFactory)

IXMLParser3_Abort = lambda This,bstrErrorInfo: None
(This).lpVtbl . Abort(This,bstrErrorInfo)

IXMLParser3_GetLineNumber = lambda This: None
(This).lpVtbl . GetLineNumber(This)

IXMLParser3_GetLinePosition = lambda This: None
(This).lpVtbl . GetLinePosition(This)

IXMLParser3_GetAbsolutePosition = lambda This: None
(This).lpVtbl . GetAbsolutePosition(This)

IXMLParser3_GetLineBuffer = lambda This,ppwcBuf,pulLen,pulStartPos: None
(This).lpVtbl . GetLineBuffer(This,ppwcBuf,pulLen,pulStartPos)

IXMLParser3_GetLastError = lambda This: None
(This).lpVtbl . GetLastError(This)

IXMLParser3_GetErrorInfo = lambda This,pbstrErrorInfo: None
(This).lpVtbl . GetErrorInfo(This,pbstrErrorInfo)

IXMLParser3_GetFlags = lambda This: None
(This).lpVtbl . GetFlags(This)

IXMLParser3_GetURL = lambda This,ppwcBuf: None
(This).lpVtbl . GetURL(This,ppwcBuf)


IXMLParser3_SetURL = lambda This,pszBaseUrl,pszRelativeUrl,fAsync: None
(This).lpVtbl . SetURL(This,pszBaseUrl,pszRelativeUrl,fAsync)

IXMLParser3_Load = lambda This,fFullyAvailable,pimkName,pibc,grfMode: None
(This).lpVtbl . Load(This,fFullyAvailable,pimkName,pibc,grfMode)

IXMLParser3_SetInput = lambda This,pStm: None
(This).lpVtbl . SetInput(This,pStm)

IXMLParser3_PushData = lambda This,pData,ulChars,fLastBuffer: None
(This).lpVtbl . PushData(This,pData,ulChars,fLastBuffer)

IXMLParser3_LoadDTD = lambda This,pszBaseUrl,pszRelativeUrl: None
(This).lpVtbl . LoadDTD(This,pszBaseUrl,pszRelativeUrl)

IXMLParser3_LoadEntity = lambda This,pszBaseUrl,pszRelativeUrl,fpe: None
(This).lpVtbl . LoadEntity(This,pszBaseUrl,pszRelativeUrl,fpe)

IXMLParser3_ParseEntity = lambda This,pwcText,ulLen,fpe: None
(This).lpVtbl . ParseEntity(This,pwcText,ulLen,fpe)

IXMLParser3_ExpandEntity = lambda This,pwcText,ulLen: None
(This).lpVtbl . ExpandEntity(This,pwcText,ulLen)

IXMLParser3_SetRoot = lambda This,pRoot: None
(This).lpVtbl . SetRoot(This,pRoot)

IXMLParser3_GetRoot = lambda This,ppRoot: None
(This).lpVtbl . GetRoot(This,ppRoot)

IXMLParser3_Run = lambda This,lChars: None
(This).lpVtbl . Run(This,lChars)

IXMLParser3_GetParserState = lambda This: None
(This).lpVtbl . GetParserState(This)

IXMLParser3_Suspend = lambda This: None
(This).lpVtbl . Suspend(This)

IXMLParser3_Reset = lambda This: None
(This).lpVtbl . Reset(This)

IXMLParser3_SetFlags = lambda This,iFlags: None
(This).lpVtbl . SetFlags(This,iFlags)

IXMLParser3_SetSecureBaseURL = lambda This,pszBaseUrl: None
(This).lpVtbl . SetSecureBaseURL(This,pszBaseUrl)

IXMLParser3_GetSecureBaseURL = lambda This,ppwcBuf: None
(This).lpVtbl . GetSecureBaseURL(This,ppwcBuf)


IXMLParser3_SetMaxXmlSize = lambda This,MaxSizeCch: None
(This).lpVtbl . SetMaxXmlSize(This,MaxSizeCch)

IXMLParser3_GetMaxXmlSize = lambda This,MaxSizeCch: None
(This).lpVtbl . GetMaxXmlSize(This,MaxSizeCch)


IXMLParser3_SetProperty = lambda This,pwcName,value: None
(This).lpVtbl . SetProperty(This,pwcName,value)

IXMLParser3_GetProperty = lambda This,pwcName,value: None
(This).lpVtbl . GetProperty(This,pwcName,value)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



def IXMLParser3_SetProperty_Proxy(This, pwcName, value) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLParser3_SetProperty_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IXMLParser3_GetProperty_Proxy(This, pwcName, value) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLParser3_GetProperty_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXMLParser3_INTERFACE_DEFINED__ */


# #ifndef __IXMLNodeFactory_INTERFACE_DEFINED__
__IXMLNodeFactory_INTERFACE_DEFINED__ = True

# interface IXMLNodeFactory
# [unique][helpstring][uuid][local][object]


EXTERN_C const IID IID_IXMLNodeFactory

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(b0ec3d39):
    IXMLNodeFactory : public IUnknown
    # public:  (we are all consenting adults here)
    virtual HRESULT STDMETHODCALLTYPE NotifyEvent( /* [in] */ IXMLNodeSource *pSource, /* [in] */ XML_NODEFACTORY_EVENT iEvt) = 0

    virtual HRESULT STDMETHODCALLTYPE BeginChildren( /* [in] */ IXMLNodeSource *pSource, /* [in] */ XML_NODE_INFO *pNodeInfo) = 0

    virtual HRESULT STDMETHODCALLTYPE EndChildren( /* [in] */ IXMLNodeSource *pSource, /* [in] */ BOOL fEmpty, /* [in] */ XML_NODE_INFO *pNodeInfo) = 0

    virtual HRESULT STDMETHODCALLTYPE Error( /* [in] */ IXMLNodeSource *pSource, /* [in] */ HRESULT hrErrorCode, /* [in] */ USHORT cNumRecs, /* [in] */ XML_NODE_INFO **apNodeInfo) = 0

    virtual HRESULT STDMETHODCALLTYPE CreateNode( /* [in] */ IXMLNodeSource *pSource, /* [in] */ PVOID pNodeParent, /* [in] */ USHORT cNumRecs, /* [in] */ XML_NODE_INFO **apNodeInfo) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLNodeFactoryVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pSource, iEvt): ...

    def HRESULT(self, This, pSource, pNodeInfo): ...

    def HRESULT(self, This, pSource, fEmpty, pNodeInfo): ...

    def HRESULT(self, This, pSource, hrErrorCode, cNumRecs, apNodeInfo): ...

    def HRESULT(self, This, pSource, pNodeParent, cNumRecs, apNodeInfo): ...

    END_INTERFACE

IXMLNodeFactory: "interface" = None
    CONST_VTBL struct IXMLNodeFactoryVtbl *lpVtbl



# #ifdef COBJMACROS


IXMLNodeFactory_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLNodeFactory_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLNodeFactory_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLNodeFactory_NotifyEvent = lambda This,pSource,iEvt: None
(This).lpVtbl . NotifyEvent(This,pSource,iEvt)

IXMLNodeFactory_BeginChildren = lambda This,pSource,pNodeInfo: None
(This).lpVtbl . BeginChildren(This,pSource,pNodeInfo)

IXMLNodeFactory_EndChildren = lambda This,pSource,fEmpty,pNodeInfo: None
(This).lpVtbl . EndChildren(This,pSource,fEmpty,pNodeInfo)

IXMLNodeFactory_Error = lambda This,pSource,hrErrorCode,cNumRecs,apNodeInfo: None
(This).lpVtbl . Error(This,pSource,hrErrorCode,cNumRecs,apNodeInfo)

IXMLNodeFactory_CreateNode = lambda This,pSource,pNodeParent,cNumRecs,apNodeInfo: None
(This).lpVtbl . CreateNode(This,pSource,pNodeParent,cNumRecs,apNodeInfo)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



def IXMLNodeFactory_NotifyEvent_Proxy(This, pSource, iEvt) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLNodeFactory_NotifyEvent_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IXMLNodeFactory_BeginChildren_Proxy(This, pSource, pNodeInfo) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLNodeFactory_BeginChildren_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IXMLNodeFactory_EndChildren_Proxy(This, pSource, fEmpty, pNodeInfo) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLNodeFactory_EndChildren_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IXMLNodeFactory_Error_Proxy(This, pSource, hrErrorCode, cNumRecs, apNodeInfo) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLNodeFactory_Error_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IXMLNodeFactory_CreateNode_Proxy(This, pSource, pNodeParent, cNumRecs, apNodeInfo) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLNodeFactory_CreateNode_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXMLNodeFactory_INTERFACE_DEFINED__ */


EXTERN_C const CLSID CLSID_XMLParser

# #ifdef __cplusplus

def DECLSPEC_UUID(f81fe221) -> "class":
    XMLParser
# #endif

EXTERN_C const CLSID CLSID_XMLParser26

# #ifdef __cplusplus

def DECLSPEC_UUID(f81fe221) -> "class":
    XMLParser26
# #endif

EXTERN_C const CLSID CLSID_XMLParser30

# #ifdef __cplusplus

def DECLSPEC_UUID(f81fe221) -> "class":
    XMLParser30
# #endif
# #endif /* __XMLPSR_LIBRARY_DEFINED__ */

# Additional Prototypes for ALL interfaces

# end of Additional Prototypes

# #ifdef __cplusplus
# #endif

# #endif
