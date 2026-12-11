# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlXMLLoader/MSXML Header Files/msxml2.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlXMLLoader/MSXML Header Files/msxml2.h` (27784 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401




# this ALWAYS GENERATED file contains the definitions for the interfaces


# File created by MIDL compiler version 6.00.0363
# Compiler settings for msxml2.idl:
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

# #ifndef __msxml2_h__
__msxml2_h__ = True

# #if defined(_MSC_VER) && (_MSC_VER >= 1020)
# pragma once: Python only imports a module once, so this is now a feature
# #endif

# Forward Declarations

# #ifndef __IXMLDOMImplementation_FWD_DEFINED__
__IXMLDOMImplementation_FWD_DEFINED__ = True
IXMLDOMImplementation = interface IXMLDOMImplementation
# #endif 	/* __IXMLDOMImplementation_FWD_DEFINED__ */


# #ifndef __IXMLDOMNode_FWD_DEFINED__
__IXMLDOMNode_FWD_DEFINED__ = True
IXMLDOMNode = interface IXMLDOMNode
# #endif 	/* __IXMLDOMNode_FWD_DEFINED__ */


# #ifndef __IXMLDOMDocumentFragment_FWD_DEFINED__
__IXMLDOMDocumentFragment_FWD_DEFINED__ = True
IXMLDOMDocumentFragment = interface IXMLDOMDocumentFragment
# #endif 	/* __IXMLDOMDocumentFragment_FWD_DEFINED__ */


# #ifndef __IXMLDOMDocument_FWD_DEFINED__
__IXMLDOMDocument_FWD_DEFINED__ = True
IXMLDOMDocument = interface IXMLDOMDocument
# #endif 	/* __IXMLDOMDocument_FWD_DEFINED__ */


# #ifndef __IXMLDOMDocument2_FWD_DEFINED__
__IXMLDOMDocument2_FWD_DEFINED__ = True
IXMLDOMDocument2 = interface IXMLDOMDocument2
# #endif 	/* __IXMLDOMDocument2_FWD_DEFINED__ */


# #ifndef __IXMLDOMNodeList_FWD_DEFINED__
__IXMLDOMNodeList_FWD_DEFINED__ = True
IXMLDOMNodeList = interface IXMLDOMNodeList
# #endif 	/* __IXMLDOMNodeList_FWD_DEFINED__ */


# #ifndef __IXMLDOMNamedNodeMap_FWD_DEFINED__
__IXMLDOMNamedNodeMap_FWD_DEFINED__ = True
IXMLDOMNamedNodeMap = interface IXMLDOMNamedNodeMap
# #endif 	/* __IXMLDOMNamedNodeMap_FWD_DEFINED__ */


# #ifndef __IXMLDOMCharacterData_FWD_DEFINED__
__IXMLDOMCharacterData_FWD_DEFINED__ = True
IXMLDOMCharacterData = interface IXMLDOMCharacterData
# #endif 	/* __IXMLDOMCharacterData_FWD_DEFINED__ */


# #ifndef __IXMLDOMAttribute_FWD_DEFINED__
__IXMLDOMAttribute_FWD_DEFINED__ = True
IXMLDOMAttribute = interface IXMLDOMAttribute
# #endif 	/* __IXMLDOMAttribute_FWD_DEFINED__ */


# #ifndef __IXMLDOMElement_FWD_DEFINED__
__IXMLDOMElement_FWD_DEFINED__ = True
IXMLDOMElement = interface IXMLDOMElement
# #endif 	/* __IXMLDOMElement_FWD_DEFINED__ */


# #ifndef __IXMLDOMText_FWD_DEFINED__
__IXMLDOMText_FWD_DEFINED__ = True
IXMLDOMText = interface IXMLDOMText
# #endif 	/* __IXMLDOMText_FWD_DEFINED__ */


# #ifndef __IXMLDOMComment_FWD_DEFINED__
__IXMLDOMComment_FWD_DEFINED__ = True
IXMLDOMComment = interface IXMLDOMComment
# #endif 	/* __IXMLDOMComment_FWD_DEFINED__ */


# #ifndef __IXMLDOMProcessingInstruction_FWD_DEFINED__
__IXMLDOMProcessingInstruction_FWD_DEFINED__ = True
IXMLDOMProcessingInstruction = interface IXMLDOMProcessingInstruction
# #endif 	/* __IXMLDOMProcessingInstruction_FWD_DEFINED__ */


# #ifndef __IXMLDOMCDATASection_FWD_DEFINED__
__IXMLDOMCDATASection_FWD_DEFINED__ = True
IXMLDOMCDATASection = interface IXMLDOMCDATASection
# #endif 	/* __IXMLDOMCDATASection_FWD_DEFINED__ */


# #ifndef __IXMLDOMDocumentType_FWD_DEFINED__
__IXMLDOMDocumentType_FWD_DEFINED__ = True
IXMLDOMDocumentType = interface IXMLDOMDocumentType
# #endif 	/* __IXMLDOMDocumentType_FWD_DEFINED__ */


# #ifndef __IXMLDOMNotation_FWD_DEFINED__
__IXMLDOMNotation_FWD_DEFINED__ = True
IXMLDOMNotation = interface IXMLDOMNotation
# #endif 	/* __IXMLDOMNotation_FWD_DEFINED__ */


# #ifndef __IXMLDOMEntity_FWD_DEFINED__
__IXMLDOMEntity_FWD_DEFINED__ = True
IXMLDOMEntity = interface IXMLDOMEntity
# #endif 	/* __IXMLDOMEntity_FWD_DEFINED__ */


# #ifndef __IXMLDOMEntityReference_FWD_DEFINED__
__IXMLDOMEntityReference_FWD_DEFINED__ = True
IXMLDOMEntityReference = interface IXMLDOMEntityReference
# #endif 	/* __IXMLDOMEntityReference_FWD_DEFINED__ */


# #ifndef __IXMLDOMParseError_FWD_DEFINED__
__IXMLDOMParseError_FWD_DEFINED__ = True
IXMLDOMParseError = interface IXMLDOMParseError
# #endif 	/* __IXMLDOMParseError_FWD_DEFINED__ */


# #ifndef __IXMLDOMSchemaCollection_FWD_DEFINED__
__IXMLDOMSchemaCollection_FWD_DEFINED__ = True
IXMLDOMSchemaCollection = interface IXMLDOMSchemaCollection
# #endif 	/* __IXMLDOMSchemaCollection_FWD_DEFINED__ */


# #ifndef __IXTLRuntime_FWD_DEFINED__
__IXTLRuntime_FWD_DEFINED__ = True
IXTLRuntime = interface IXTLRuntime
# #endif 	/* __IXTLRuntime_FWD_DEFINED__ */


# #ifndef __IXSLTemplate_FWD_DEFINED__
__IXSLTemplate_FWD_DEFINED__ = True
IXSLTemplate = interface IXSLTemplate
# #endif 	/* __IXSLTemplate_FWD_DEFINED__ */


# #ifndef __IXSLProcessor_FWD_DEFINED__
__IXSLProcessor_FWD_DEFINED__ = True
IXSLProcessor = interface IXSLProcessor
# #endif 	/* __IXSLProcessor_FWD_DEFINED__ */


# #ifndef __ISAXXMLReader_FWD_DEFINED__
__ISAXXMLReader_FWD_DEFINED__ = True
ISAXXMLReader = interface ISAXXMLReader
# #endif 	/* __ISAXXMLReader_FWD_DEFINED__ */


# #ifndef __ISAXXMLFilter_FWD_DEFINED__
__ISAXXMLFilter_FWD_DEFINED__ = True
ISAXXMLFilter = interface ISAXXMLFilter
# #endif 	/* __ISAXXMLFilter_FWD_DEFINED__ */


# #ifndef __ISAXLocator_FWD_DEFINED__
__ISAXLocator_FWD_DEFINED__ = True
ISAXLocator = interface ISAXLocator
# #endif 	/* __ISAXLocator_FWD_DEFINED__ */


# #ifndef __ISAXEntityResolver_FWD_DEFINED__
__ISAXEntityResolver_FWD_DEFINED__ = True
ISAXEntityResolver = interface ISAXEntityResolver
# #endif 	/* __ISAXEntityResolver_FWD_DEFINED__ */


# #ifndef __ISAXContentHandler_FWD_DEFINED__
__ISAXContentHandler_FWD_DEFINED__ = True
ISAXContentHandler = interface ISAXContentHandler
# #endif 	/* __ISAXContentHandler_FWD_DEFINED__ */


# #ifndef __ISAXDTDHandler_FWD_DEFINED__
__ISAXDTDHandler_FWD_DEFINED__ = True
ISAXDTDHandler = interface ISAXDTDHandler
# #endif 	/* __ISAXDTDHandler_FWD_DEFINED__ */


# #ifndef __ISAXErrorHandler_FWD_DEFINED__
__ISAXErrorHandler_FWD_DEFINED__ = True
ISAXErrorHandler = interface ISAXErrorHandler
# #endif 	/* __ISAXErrorHandler_FWD_DEFINED__ */


# #ifndef __ISAXLexicalHandler_FWD_DEFINED__
__ISAXLexicalHandler_FWD_DEFINED__ = True
ISAXLexicalHandler = interface ISAXLexicalHandler
# #endif 	/* __ISAXLexicalHandler_FWD_DEFINED__ */


# #ifndef __ISAXDeclHandler_FWD_DEFINED__
__ISAXDeclHandler_FWD_DEFINED__ = True
ISAXDeclHandler = interface ISAXDeclHandler
# #endif 	/* __ISAXDeclHandler_FWD_DEFINED__ */


# #ifndef __ISAXAttributes_FWD_DEFINED__
__ISAXAttributes_FWD_DEFINED__ = True
ISAXAttributes = interface ISAXAttributes
# #endif 	/* __ISAXAttributes_FWD_DEFINED__ */


# #ifndef __IVBSAXXMLReader_FWD_DEFINED__
__IVBSAXXMLReader_FWD_DEFINED__ = True
IVBSAXXMLReader = interface IVBSAXXMLReader
# #endif 	/* __IVBSAXXMLReader_FWD_DEFINED__ */


# #ifndef __IVBSAXXMLFilter_FWD_DEFINED__
__IVBSAXXMLFilter_FWD_DEFINED__ = True
IVBSAXXMLFilter = interface IVBSAXXMLFilter
# #endif 	/* __IVBSAXXMLFilter_FWD_DEFINED__ */


# #ifndef __IVBSAXLocator_FWD_DEFINED__
__IVBSAXLocator_FWD_DEFINED__ = True
IVBSAXLocator = interface IVBSAXLocator
# #endif 	/* __IVBSAXLocator_FWD_DEFINED__ */


# #ifndef __IVBSAXEntityResolver_FWD_DEFINED__
__IVBSAXEntityResolver_FWD_DEFINED__ = True
IVBSAXEntityResolver = interface IVBSAXEntityResolver
# #endif 	/* __IVBSAXEntityResolver_FWD_DEFINED__ */


# #ifndef __IVBSAXContentHandler_FWD_DEFINED__
__IVBSAXContentHandler_FWD_DEFINED__ = True
IVBSAXContentHandler = interface IVBSAXContentHandler
# #endif 	/* __IVBSAXContentHandler_FWD_DEFINED__ */


# #ifndef __IVBSAXDTDHandler_FWD_DEFINED__
__IVBSAXDTDHandler_FWD_DEFINED__ = True
IVBSAXDTDHandler = interface IVBSAXDTDHandler
# #endif 	/* __IVBSAXDTDHandler_FWD_DEFINED__ */


# #ifndef __IVBSAXErrorHandler_FWD_DEFINED__
__IVBSAXErrorHandler_FWD_DEFINED__ = True
IVBSAXErrorHandler = interface IVBSAXErrorHandler
# #endif 	/* __IVBSAXErrorHandler_FWD_DEFINED__ */


# #ifndef __IVBSAXLexicalHandler_FWD_DEFINED__
__IVBSAXLexicalHandler_FWD_DEFINED__ = True
IVBSAXLexicalHandler = interface IVBSAXLexicalHandler
# #endif 	/* __IVBSAXLexicalHandler_FWD_DEFINED__ */


# #ifndef __IVBSAXDeclHandler_FWD_DEFINED__
__IVBSAXDeclHandler_FWD_DEFINED__ = True
IVBSAXDeclHandler = interface IVBSAXDeclHandler
# #endif 	/* __IVBSAXDeclHandler_FWD_DEFINED__ */


# #ifndef __IVBSAXAttributes_FWD_DEFINED__
__IVBSAXAttributes_FWD_DEFINED__ = True
IVBSAXAttributes = interface IVBSAXAttributes
# #endif 	/* __IVBSAXAttributes_FWD_DEFINED__ */


# #ifndef __IMXWriter_FWD_DEFINED__
__IMXWriter_FWD_DEFINED__ = True
IMXWriter = interface IMXWriter
# #endif 	/* __IMXWriter_FWD_DEFINED__ */


# #ifndef __IMXAttributes_FWD_DEFINED__
__IMXAttributes_FWD_DEFINED__ = True
IMXAttributes = interface IMXAttributes
# #endif 	/* __IMXAttributes_FWD_DEFINED__ */


# #ifndef __IMXReaderControl_FWD_DEFINED__
__IMXReaderControl_FWD_DEFINED__ = True
IMXReaderControl = interface IMXReaderControl
# #endif 	/* __IMXReaderControl_FWD_DEFINED__ */


# #ifndef __IMXSchemaDeclHandler_FWD_DEFINED__
__IMXSchemaDeclHandler_FWD_DEFINED__ = True
IMXSchemaDeclHandler = interface IMXSchemaDeclHandler
# #endif 	/* __IMXSchemaDeclHandler_FWD_DEFINED__ */


# #ifndef __IXMLDOMSchemaCollection2_FWD_DEFINED__
__IXMLDOMSchemaCollection2_FWD_DEFINED__ = True
IXMLDOMSchemaCollection2 = interface IXMLDOMSchemaCollection2
# #endif 	/* __IXMLDOMSchemaCollection2_FWD_DEFINED__ */


# #ifndef __ISchemaStringCollection_FWD_DEFINED__
__ISchemaStringCollection_FWD_DEFINED__ = True
ISchemaStringCollection = interface ISchemaStringCollection
# #endif 	/* __ISchemaStringCollection_FWD_DEFINED__ */


# #ifndef __ISchemaItemCollection_FWD_DEFINED__
__ISchemaItemCollection_FWD_DEFINED__ = True
ISchemaItemCollection = interface ISchemaItemCollection
# #endif 	/* __ISchemaItemCollection_FWD_DEFINED__ */


# #ifndef __ISchemaItem_FWD_DEFINED__
__ISchemaItem_FWD_DEFINED__ = True
ISchemaItem = interface ISchemaItem
# #endif 	/* __ISchemaItem_FWD_DEFINED__ */


# #ifndef __ISchema_FWD_DEFINED__
__ISchema_FWD_DEFINED__ = True
ISchema = interface ISchema
# #endif 	/* __ISchema_FWD_DEFINED__ */


# #ifndef __ISchemaParticle_FWD_DEFINED__
__ISchemaParticle_FWD_DEFINED__ = True
ISchemaParticle = interface ISchemaParticle
# #endif 	/* __ISchemaParticle_FWD_DEFINED__ */


# #ifndef __ISchemaAttribute_FWD_DEFINED__
__ISchemaAttribute_FWD_DEFINED__ = True
ISchemaAttribute = interface ISchemaAttribute
# #endif 	/* __ISchemaAttribute_FWD_DEFINED__ */


# #ifndef __ISchemaElement_FWD_DEFINED__
__ISchemaElement_FWD_DEFINED__ = True
ISchemaElement = interface ISchemaElement
# #endif 	/* __ISchemaElement_FWD_DEFINED__ */


# #ifndef __ISchemaType_FWD_DEFINED__
__ISchemaType_FWD_DEFINED__ = True
ISchemaType = interface ISchemaType
# #endif 	/* __ISchemaType_FWD_DEFINED__ */


# #ifndef __ISchemaComplexType_FWD_DEFINED__
__ISchemaComplexType_FWD_DEFINED__ = True
ISchemaComplexType = interface ISchemaComplexType
# #endif 	/* __ISchemaComplexType_FWD_DEFINED__ */


# #ifndef __ISchemaAttributeGroup_FWD_DEFINED__
__ISchemaAttributeGroup_FWD_DEFINED__ = True
ISchemaAttributeGroup = interface ISchemaAttributeGroup
# #endif 	/* __ISchemaAttributeGroup_FWD_DEFINED__ */


# #ifndef __ISchemaModelGroup_FWD_DEFINED__
__ISchemaModelGroup_FWD_DEFINED__ = True
ISchemaModelGroup = interface ISchemaModelGroup
# #endif 	/* __ISchemaModelGroup_FWD_DEFINED__ */


# #ifndef __ISchemaAny_FWD_DEFINED__
__ISchemaAny_FWD_DEFINED__ = True
ISchemaAny = interface ISchemaAny
# #endif 	/* __ISchemaAny_FWD_DEFINED__ */


# #ifndef __ISchemaIdentityConstraint_FWD_DEFINED__
__ISchemaIdentityConstraint_FWD_DEFINED__ = True
ISchemaIdentityConstraint = interface ISchemaIdentityConstraint
# #endif 	/* __ISchemaIdentityConstraint_FWD_DEFINED__ */


# #ifndef __ISchemaNotation_FWD_DEFINED__
__ISchemaNotation_FWD_DEFINED__ = True
ISchemaNotation = interface ISchemaNotation
# #endif 	/* __ISchemaNotation_FWD_DEFINED__ */


# #ifndef __IXMLElementCollection_FWD_DEFINED__
__IXMLElementCollection_FWD_DEFINED__ = True
IXMLElementCollection = interface IXMLElementCollection
# #endif 	/* __IXMLElementCollection_FWD_DEFINED__ */


# #ifndef __IXMLDocument_FWD_DEFINED__
__IXMLDocument_FWD_DEFINED__ = True
IXMLDocument = interface IXMLDocument
# #endif 	/* __IXMLDocument_FWD_DEFINED__ */


# #ifndef __IXMLDocument2_FWD_DEFINED__
__IXMLDocument2_FWD_DEFINED__ = True
IXMLDocument2 = interface IXMLDocument2
# #endif 	/* __IXMLDocument2_FWD_DEFINED__ */


# #ifndef __IXMLElement_FWD_DEFINED__
__IXMLElement_FWD_DEFINED__ = True
IXMLElement = interface IXMLElement
# #endif 	/* __IXMLElement_FWD_DEFINED__ */


# #ifndef __IXMLElement2_FWD_DEFINED__
__IXMLElement2_FWD_DEFINED__ = True
IXMLElement2 = interface IXMLElement2
# #endif 	/* __IXMLElement2_FWD_DEFINED__ */


# #ifndef __IXMLAttribute_FWD_DEFINED__
__IXMLAttribute_FWD_DEFINED__ = True
IXMLAttribute = interface IXMLAttribute
# #endif 	/* __IXMLAttribute_FWD_DEFINED__ */


# #ifndef __IXMLError_FWD_DEFINED__
__IXMLError_FWD_DEFINED__ = True
IXMLError = interface IXMLError
# #endif 	/* __IXMLError_FWD_DEFINED__ */


# #ifndef __IXMLDOMSelection_FWD_DEFINED__
__IXMLDOMSelection_FWD_DEFINED__ = True
IXMLDOMSelection = interface IXMLDOMSelection
# #endif 	/* __IXMLDOMSelection_FWD_DEFINED__ */


# #ifndef __XMLDOMDocumentEvents_FWD_DEFINED__
__XMLDOMDocumentEvents_FWD_DEFINED__ = True
XMLDOMDocumentEvents = interface XMLDOMDocumentEvents
# #endif 	/* __XMLDOMDocumentEvents_FWD_DEFINED__ */


# #ifndef __IDSOControl_FWD_DEFINED__
__IDSOControl_FWD_DEFINED__ = True
IDSOControl = interface IDSOControl
# #endif 	/* __IDSOControl_FWD_DEFINED__ */


# #ifndef __IXMLHTTPRequest_FWD_DEFINED__
__IXMLHTTPRequest_FWD_DEFINED__ = True
IXMLHTTPRequest = interface IXMLHTTPRequest
# #endif 	/* __IXMLHTTPRequest_FWD_DEFINED__ */


# #ifndef __IServerXMLHTTPRequest_FWD_DEFINED__
__IServerXMLHTTPRequest_FWD_DEFINED__ = True
IServerXMLHTTPRequest = interface IServerXMLHTTPRequest
# #endif 	/* __IServerXMLHTTPRequest_FWD_DEFINED__ */


# #ifndef __IServerXMLHTTPRequest2_FWD_DEFINED__
__IServerXMLHTTPRequest2_FWD_DEFINED__ = True
IServerXMLHTTPRequest2 = interface IServerXMLHTTPRequest2
# #endif 	/* __IServerXMLHTTPRequest2_FWD_DEFINED__ */


# #ifndef __IMXNamespacePrefixes_FWD_DEFINED__
__IMXNamespacePrefixes_FWD_DEFINED__ = True
IMXNamespacePrefixes = interface IMXNamespacePrefixes
# #endif 	/* __IMXNamespacePrefixes_FWD_DEFINED__ */


# #ifndef __IVBMXNamespaceManager_FWD_DEFINED__
__IVBMXNamespaceManager_FWD_DEFINED__ = True
IVBMXNamespaceManager = interface IVBMXNamespaceManager
# #endif 	/* __IVBMXNamespaceManager_FWD_DEFINED__ */


# #ifndef __IMXNamespaceManager_FWD_DEFINED__
__IMXNamespaceManager_FWD_DEFINED__ = True
IMXNamespaceManager = interface IMXNamespaceManager
# #endif 	/* __IMXNamespaceManager_FWD_DEFINED__ */


# #ifndef __DOMDocument_FWD_DEFINED__
__DOMDocument_FWD_DEFINED__ = True

# #ifdef __cplusplus
DOMDocument = class DOMDocument
# #else
DOMDocument = struct DOMDocument
# #endif /* __cplusplus */

# #endif 	/* __DOMDocument_FWD_DEFINED__ */


# #ifndef __DOMDocument26_FWD_DEFINED__
__DOMDocument26_FWD_DEFINED__ = True

# #ifdef __cplusplus
DOMDocument26 = class DOMDocument26
# #else
DOMDocument26 = struct DOMDocument26
# #endif /* __cplusplus */

# #endif 	/* __DOMDocument26_FWD_DEFINED__ */


# #ifndef __DOMDocument30_FWD_DEFINED__
__DOMDocument30_FWD_DEFINED__ = True

# #ifdef __cplusplus
DOMDocument30 = class DOMDocument30
# #else
DOMDocument30 = struct DOMDocument30
# #endif /* __cplusplus */

# #endif 	/* __DOMDocument30_FWD_DEFINED__ */


# #ifndef __DOMDocument40_FWD_DEFINED__
__DOMDocument40_FWD_DEFINED__ = True

# #ifdef __cplusplus
DOMDocument40 = class DOMDocument40
# #else
DOMDocument40 = struct DOMDocument40
# #endif /* __cplusplus */

# #endif 	/* __DOMDocument40_FWD_DEFINED__ */


# #ifndef __FreeThreadedDOMDocument_FWD_DEFINED__
__FreeThreadedDOMDocument_FWD_DEFINED__ = True

# #ifdef __cplusplus
FreeThreadedDOMDocument = class FreeThreadedDOMDocument
# #else
FreeThreadedDOMDocument = struct FreeThreadedDOMDocument
# #endif /* __cplusplus */

# #endif 	/* __FreeThreadedDOMDocument_FWD_DEFINED__ */


# #ifndef __FreeThreadedDOMDocument26_FWD_DEFINED__
__FreeThreadedDOMDocument26_FWD_DEFINED__ = True

# #ifdef __cplusplus
FreeThreadedDOMDocument26 = class FreeThreadedDOMDocument26
# #else
FreeThreadedDOMDocument26 = struct FreeThreadedDOMDocument26
# #endif /* __cplusplus */

# #endif 	/* __FreeThreadedDOMDocument26_FWD_DEFINED__ */


# #ifndef __FreeThreadedDOMDocument30_FWD_DEFINED__
__FreeThreadedDOMDocument30_FWD_DEFINED__ = True

# #ifdef __cplusplus
FreeThreadedDOMDocument30 = class FreeThreadedDOMDocument30
# #else
FreeThreadedDOMDocument30 = struct FreeThreadedDOMDocument30
# #endif /* __cplusplus */

# #endif 	/* __FreeThreadedDOMDocument30_FWD_DEFINED__ */


# #ifndef __FreeThreadedDOMDocument40_FWD_DEFINED__
__FreeThreadedDOMDocument40_FWD_DEFINED__ = True

# #ifdef __cplusplus
FreeThreadedDOMDocument40 = class FreeThreadedDOMDocument40
# #else
FreeThreadedDOMDocument40 = struct FreeThreadedDOMDocument40
# #endif /* __cplusplus */

# #endif 	/* __FreeThreadedDOMDocument40_FWD_DEFINED__ */


# #ifndef __XMLSchemaCache_FWD_DEFINED__
__XMLSchemaCache_FWD_DEFINED__ = True

# #ifdef __cplusplus
XMLSchemaCache = class XMLSchemaCache
# #else
XMLSchemaCache = struct XMLSchemaCache
# #endif /* __cplusplus */

# #endif 	/* __XMLSchemaCache_FWD_DEFINED__ */


# #ifndef __XMLSchemaCache26_FWD_DEFINED__
__XMLSchemaCache26_FWD_DEFINED__ = True

# #ifdef __cplusplus
XMLSchemaCache26 = class XMLSchemaCache26
# #else
XMLSchemaCache26 = struct XMLSchemaCache26
# #endif /* __cplusplus */

# #endif 	/* __XMLSchemaCache26_FWD_DEFINED__ */


# #ifndef __XMLSchemaCache30_FWD_DEFINED__
__XMLSchemaCache30_FWD_DEFINED__ = True

# #ifdef __cplusplus
XMLSchemaCache30 = class XMLSchemaCache30
# #else
XMLSchemaCache30 = struct XMLSchemaCache30
# #endif /* __cplusplus */

# #endif 	/* __XMLSchemaCache30_FWD_DEFINED__ */


# #ifndef __XMLSchemaCache40_FWD_DEFINED__
__XMLSchemaCache40_FWD_DEFINED__ = True

# #ifdef __cplusplus
XMLSchemaCache40 = class XMLSchemaCache40
# #else
XMLSchemaCache40 = struct XMLSchemaCache40
# #endif /* __cplusplus */

# #endif 	/* __XMLSchemaCache40_FWD_DEFINED__ */


# #ifndef __XSLTemplate_FWD_DEFINED__
__XSLTemplate_FWD_DEFINED__ = True

# #ifdef __cplusplus
XSLTemplate = class XSLTemplate
# #else
XSLTemplate = struct XSLTemplate
# #endif /* __cplusplus */

# #endif 	/* __XSLTemplate_FWD_DEFINED__ */


# #ifndef __XSLTemplate26_FWD_DEFINED__
__XSLTemplate26_FWD_DEFINED__ = True

# #ifdef __cplusplus
XSLTemplate26 = class XSLTemplate26
# #else
XSLTemplate26 = struct XSLTemplate26
# #endif /* __cplusplus */

# #endif 	/* __XSLTemplate26_FWD_DEFINED__ */


# #ifndef __XSLTemplate30_FWD_DEFINED__
__XSLTemplate30_FWD_DEFINED__ = True

# #ifdef __cplusplus
XSLTemplate30 = class XSLTemplate30
# #else
XSLTemplate30 = struct XSLTemplate30
# #endif /* __cplusplus */

# #endif 	/* __XSLTemplate30_FWD_DEFINED__ */


# #ifndef __XSLTemplate40_FWD_DEFINED__
__XSLTemplate40_FWD_DEFINED__ = True

# #ifdef __cplusplus
XSLTemplate40 = class XSLTemplate40
# #else
XSLTemplate40 = struct XSLTemplate40
# #endif /* __cplusplus */

# #endif 	/* __XSLTemplate40_FWD_DEFINED__ */


# #ifndef __DSOControl_FWD_DEFINED__
__DSOControl_FWD_DEFINED__ = True

# #ifdef __cplusplus
DSOControl = class DSOControl
# #else
DSOControl = struct DSOControl
# #endif /* __cplusplus */

# #endif 	/* __DSOControl_FWD_DEFINED__ */


# #ifndef __DSOControl26_FWD_DEFINED__
__DSOControl26_FWD_DEFINED__ = True

# #ifdef __cplusplus
DSOControl26 = class DSOControl26
# #else
DSOControl26 = struct DSOControl26
# #endif /* __cplusplus */

# #endif 	/* __DSOControl26_FWD_DEFINED__ */


# #ifndef __DSOControl30_FWD_DEFINED__
__DSOControl30_FWD_DEFINED__ = True

# #ifdef __cplusplus
DSOControl30 = class DSOControl30
# #else
DSOControl30 = struct DSOControl30
# #endif /* __cplusplus */

# #endif 	/* __DSOControl30_FWD_DEFINED__ */


# #ifndef __DSOControl40_FWD_DEFINED__
__DSOControl40_FWD_DEFINED__ = True

# #ifdef __cplusplus
DSOControl40 = class DSOControl40
# #else
DSOControl40 = struct DSOControl40
# #endif /* __cplusplus */

# #endif 	/* __DSOControl40_FWD_DEFINED__ */


# #ifndef __XMLHTTP_FWD_DEFINED__
__XMLHTTP_FWD_DEFINED__ = True

# #ifdef __cplusplus
XMLHTTP = class XMLHTTP
# #else
XMLHTTP = struct XMLHTTP
# #endif /* __cplusplus */

# #endif 	/* __XMLHTTP_FWD_DEFINED__ */


# #ifndef __XMLHTTP26_FWD_DEFINED__
__XMLHTTP26_FWD_DEFINED__ = True

# #ifdef __cplusplus
XMLHTTP26 = class XMLHTTP26
# #else
XMLHTTP26 = struct XMLHTTP26
# #endif /* __cplusplus */

# #endif 	/* __XMLHTTP26_FWD_DEFINED__ */


# #ifndef __XMLHTTP30_FWD_DEFINED__
__XMLHTTP30_FWD_DEFINED__ = True

# #ifdef __cplusplus
XMLHTTP30 = class XMLHTTP30
# #else
XMLHTTP30 = struct XMLHTTP30
# #endif /* __cplusplus */

# #endif 	/* __XMLHTTP30_FWD_DEFINED__ */


# #ifndef __XMLHTTP40_FWD_DEFINED__
__XMLHTTP40_FWD_DEFINED__ = True

# #ifdef __cplusplus
XMLHTTP40 = class XMLHTTP40
# #else
XMLHTTP40 = struct XMLHTTP40
# #endif /* __cplusplus */

# #endif 	/* __XMLHTTP40_FWD_DEFINED__ */


# #ifndef __ServerXMLHTTP_FWD_DEFINED__
__ServerXMLHTTP_FWD_DEFINED__ = True

# #ifdef __cplusplus
ServerXMLHTTP = class ServerXMLHTTP
# #else
ServerXMLHTTP = struct ServerXMLHTTP
# #endif /* __cplusplus */

# #endif 	/* __ServerXMLHTTP_FWD_DEFINED__ */


# #ifndef __ServerXMLHTTP30_FWD_DEFINED__
__ServerXMLHTTP30_FWD_DEFINED__ = True

# #ifdef __cplusplus
ServerXMLHTTP30 = class ServerXMLHTTP30
# #else
ServerXMLHTTP30 = struct ServerXMLHTTP30
# #endif /* __cplusplus */

# #endif 	/* __ServerXMLHTTP30_FWD_DEFINED__ */


# #ifndef __ServerXMLHTTP40_FWD_DEFINED__
__ServerXMLHTTP40_FWD_DEFINED__ = True

# #ifdef __cplusplus
ServerXMLHTTP40 = class ServerXMLHTTP40
# #else
ServerXMLHTTP40 = struct ServerXMLHTTP40
# #endif /* __cplusplus */

# #endif 	/* __ServerXMLHTTP40_FWD_DEFINED__ */


# #ifndef __SAXXMLReader_FWD_DEFINED__
__SAXXMLReader_FWD_DEFINED__ = True

# #ifdef __cplusplus
SAXXMLReader = class SAXXMLReader
# #else
SAXXMLReader = struct SAXXMLReader
# #endif /* __cplusplus */

# #endif 	/* __SAXXMLReader_FWD_DEFINED__ */


# #ifndef __SAXXMLReader30_FWD_DEFINED__
__SAXXMLReader30_FWD_DEFINED__ = True

# #ifdef __cplusplus
SAXXMLReader30 = class SAXXMLReader30
# #else
SAXXMLReader30 = struct SAXXMLReader30
# #endif /* __cplusplus */

# #endif 	/* __SAXXMLReader30_FWD_DEFINED__ */


# #ifndef __SAXXMLReader40_FWD_DEFINED__
__SAXXMLReader40_FWD_DEFINED__ = True

# #ifdef __cplusplus
SAXXMLReader40 = class SAXXMLReader40
# #else
SAXXMLReader40 = struct SAXXMLReader40
# #endif /* __cplusplus */

# #endif 	/* __SAXXMLReader40_FWD_DEFINED__ */


# #ifndef __MXXMLWriter_FWD_DEFINED__
__MXXMLWriter_FWD_DEFINED__ = True

# #ifdef __cplusplus
MXXMLWriter = class MXXMLWriter
# #else
MXXMLWriter = struct MXXMLWriter
# #endif /* __cplusplus */

# #endif 	/* __MXXMLWriter_FWD_DEFINED__ */


# #ifndef __MXXMLWriter30_FWD_DEFINED__
__MXXMLWriter30_FWD_DEFINED__ = True

# #ifdef __cplusplus
MXXMLWriter30 = class MXXMLWriter30
# #else
MXXMLWriter30 = struct MXXMLWriter30
# #endif /* __cplusplus */

# #endif 	/* __MXXMLWriter30_FWD_DEFINED__ */


# #ifndef __MXXMLWriter40_FWD_DEFINED__
__MXXMLWriter40_FWD_DEFINED__ = True

# #ifdef __cplusplus
MXXMLWriter40 = class MXXMLWriter40
# #else
MXXMLWriter40 = struct MXXMLWriter40
# #endif /* __cplusplus */

# #endif 	/* __MXXMLWriter40_FWD_DEFINED__ */


# #ifndef __MXHTMLWriter_FWD_DEFINED__
__MXHTMLWriter_FWD_DEFINED__ = True

# #ifdef __cplusplus
MXHTMLWriter = class MXHTMLWriter
# #else
MXHTMLWriter = struct MXHTMLWriter
# #endif /* __cplusplus */

# #endif 	/* __MXHTMLWriter_FWD_DEFINED__ */


# #ifndef __MXHTMLWriter30_FWD_DEFINED__
__MXHTMLWriter30_FWD_DEFINED__ = True

# #ifdef __cplusplus
MXHTMLWriter30 = class MXHTMLWriter30
# #else
MXHTMLWriter30 = struct MXHTMLWriter30
# #endif /* __cplusplus */

# #endif 	/* __MXHTMLWriter30_FWD_DEFINED__ */


# #ifndef __MXHTMLWriter40_FWD_DEFINED__
__MXHTMLWriter40_FWD_DEFINED__ = True

# #ifdef __cplusplus
MXHTMLWriter40 = class MXHTMLWriter40
# #else
MXHTMLWriter40 = struct MXHTMLWriter40
# #endif /* __cplusplus */

# #endif 	/* __MXHTMLWriter40_FWD_DEFINED__ */


# #ifndef __SAXAttributes_FWD_DEFINED__
__SAXAttributes_FWD_DEFINED__ = True

# #ifdef __cplusplus
SAXAttributes = class SAXAttributes
# #else
SAXAttributes = struct SAXAttributes
# #endif /* __cplusplus */

# #endif 	/* __SAXAttributes_FWD_DEFINED__ */


# #ifndef __SAXAttributes30_FWD_DEFINED__
__SAXAttributes30_FWD_DEFINED__ = True

# #ifdef __cplusplus
SAXAttributes30 = class SAXAttributes30
# #else
SAXAttributes30 = struct SAXAttributes30
# #endif /* __cplusplus */

# #endif 	/* __SAXAttributes30_FWD_DEFINED__ */


# #ifndef __SAXAttributes40_FWD_DEFINED__
__SAXAttributes40_FWD_DEFINED__ = True

# #ifdef __cplusplus
SAXAttributes40 = class SAXAttributes40
# #else
SAXAttributes40 = struct SAXAttributes40
# #endif /* __cplusplus */

# #endif 	/* __SAXAttributes40_FWD_DEFINED__ */


# #ifndef __MXNamespaceManager_FWD_DEFINED__
__MXNamespaceManager_FWD_DEFINED__ = True

# #ifdef __cplusplus
MXNamespaceManager = class MXNamespaceManager
# #else
MXNamespaceManager = struct MXNamespaceManager
# #endif /* __cplusplus */

# #endif 	/* __MXNamespaceManager_FWD_DEFINED__ */


# #ifndef __MXNamespaceManager40_FWD_DEFINED__
__MXNamespaceManager40_FWD_DEFINED__ = True

# #ifdef __cplusplus
MXNamespaceManager40 = class MXNamespaceManager40
# #else
MXNamespaceManager40 = struct MXNamespaceManager40
# #endif /* __cplusplus */

# #endif 	/* __MXNamespaceManager40_FWD_DEFINED__ */


# #ifndef __XMLDocument_FWD_DEFINED__
__XMLDocument_FWD_DEFINED__ = True

# #ifdef __cplusplus
XMLDocument = class XMLDocument
# #else
XMLDocument = struct XMLDocument
# #endif /* __cplusplus */

# #endif 	/* __XMLDocument_FWD_DEFINED__ */


# header files for imported files
from unknwn import *  # noqa: F403 (it is fine)
from objidl import *  # noqa: F403 (it is fine)
from oaidl import *  # noqa: F403 (it is fine)

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif

    void * __RPC_USER MIDL_user_allocate(size_t)
    void __RPC_USER MIDL_user_free( void * )

    # interface __MIDL_itf_msxml2_0000
    # [local]

    #+-------------------------------------------------------------------------
    #
    #  Microsoft Windows
    #  Copyright (C) Microsoft Corporation, 1997-1998.
    #
    #--------------------------------------------------------------------------
    DOMDocument = DOMDocument2
    CLSID_DOMDocument = CLSID_DOMDocument2

    # #ifdef __USE_MSXML2_NAMESPACE__
    class MSXML2:  # namespace (namespaces are just classes if you squint)
        # #endif
        # #ifndef __msxml_h__
        @dataclass  # was a struct
        class _xml_error:
            self._nLine: "int" = None
            self._pchBuf: "BSTR" = None
            self._cchBuf: "int" = None
            self._ich: "int" = None
            self._pszFound: "BSTR" = None
            self._pszExpected: "BSTR" = None
            self._reserved1: "DWORD" = None
            self._reserved2: "DWORD" = None

        # #endif
        # #ifndef __ISAXXMLReader_INTERFACE_DEFINED__
        # #undef __MSXML2_LIBRARY_DEFINED__
        # #endif


        __MIDL_itf_msxml2_0000_v0_0_c_ifspec: "RPC_IF_HANDLE" = None
        __MIDL_itf_msxml2_0000_v0_0_s_ifspec: "RPC_IF_HANDLE" = None


        # #ifndef __MSXML2_LIBRARY_DEFINED__
        __MSXML2_LIBRARY_DEFINED__ = True

        # library MSXML2
        # [lcid][helpstring][version][uuid]







































































        # #undef ParseURL
        # #if !defined(__msxml_h__)
        # typedef /* [helpstring] */
        class tagXMLEMEM_TYPE(IntEnum):
            { XMLELEMTYPE_ELEMENT = 0,
        XMLELEMTYPE_TEXT = XMLELEMTYPE_ELEMENT + 1,
        XMLELEMTYPE_COMMENT = XMLELEMTYPE_TEXT + 1,
        XMLELEMTYPE_DOCUMENT = XMLELEMTYPE_COMMENT + 1,
        XMLELEMTYPE_DTD = XMLELEMTYPE_DOCUMENT + 1,
        XMLELEMTYPE_PI = XMLELEMTYPE_DTD + 1,
        XMLELEMTYPE_OTHER = XMLELEMTYPE_PI + 1

    # #endif
    # #if !defined(__msxml_h__) || defined(__IXMLElementNotificationSink_INTERFACE_DEFINED__)
    # typedef /* [helpstring] */
    class tagDOMNodeType(IntEnum):
        { NODE_INVALID = 0,
    NODE_ELEMENT = NODE_INVALID + 1,
    NODE_ATTRIBUTE = NODE_ELEMENT + 1,
    NODE_TEXT = NODE_ATTRIBUTE + 1,
    NODE_CDATA_SECTION = NODE_TEXT + 1,
    NODE_ENTITY_REFERENCE = NODE_CDATA_SECTION + 1,
    NODE_ENTITY = NODE_ENTITY_REFERENCE + 1,
    NODE_PROCESSING_INSTRUCTION = NODE_ENTITY + 1,
    NODE_COMMENT = NODE_PROCESSING_INSTRUCTION + 1,
    NODE_DOCUMENT = NODE_COMMENT + 1,
    NODE_DOCUMENT_TYPE = NODE_DOCUMENT + 1,
    NODE_DOCUMENT_FRAGMENT = NODE_DOCUMENT_TYPE + 1,
    NODE_NOTATION = NODE_DOCUMENT_FRAGMENT + 1

# #endif
# typedef /* [helpstring] */
class _SERVERXMLHTTP_OPTION(IntEnum):
    { SXH_OPTION_URL = -1,
SXH_OPTION_URL_CODEPAGE = SXH_OPTION_URL + 1,
SXH_OPTION_ESCAPE_PERCENT_IN_URL = SXH_OPTION_URL_CODEPAGE + 1,
SXH_OPTION_IGNORE_SERVER_SSL_CERT_ERROR_FLAGS = SXH_OPTION_ESCAPE_PERCENT_IN_URL + 1,
SXH_OPTION_SELECT_CLIENT_SSL_CERT = SXH_OPTION_IGNORE_SERVER_SSL_CERT_ERROR_FLAGS + 1

# typedef /* [helpstring] */
class _SXH_SERVER_CERT_OPTION(IntEnum):
    { SXH_SERVER_CERT_IGNORE_UNKNOWN_CA = 0x100,
SXH_SERVER_CERT_IGNORE_WRONG_USAGE = 0x200,
SXH_SERVER_CERT_IGNORE_CERT_CN_INVALID = 0x1000,
SXH_SERVER_CERT_IGNORE_CERT_DATE_INVALID = 0x2000,
SXH_SERVER_CERT_IGNORE_ALL_SERVER_ERRORS = SXH_SERVER_CERT_IGNORE_UNKNOWN_CA + SXH_SERVER_CERT_IGNORE_WRONG_USAGE + SXH_SERVER_CERT_IGNORE_CERT_CN_INVALID + SXH_SERVER_CERT_IGNORE_CERT_DATE_INVALID

# typedef /* [helpstring] */
class _SXH_PROXY_SETTING(IntEnum):
    { SXH_PROXY_SET_DEFAULT = 0,
SXH_PROXY_SET_PRECONFIG = 0,
SXH_PROXY_SET_DIRECT = 0x1,
SXH_PROXY_SET_PROXY = 0x2

# typedef /* [helpstring] */
class _SOMITEMTYPE(IntEnum):
    { SOMITEM_SCHEMA = 0x1000,
SOMITEM_ATTRIBUTE = 0x1001,
SOMITEM_ATTRIBUTEGROUP = 0x1002,
SOMITEM_NOTATION = 0x1003,
SOMITEM_IDENTITYCONSTRAINT = 0x1100,
SOMITEM_KEY = 0x1101,
SOMITEM_KEYREF = 0x1102,
SOMITEM_UNIQUE = 0x1103,
SOMITEM_ANYTYPE = 0x2000,
SOMITEM_DATATYPE = 0x2100,
SOMITEM_DATATYPE_ANYTYPE = 0x2101,
SOMITEM_DATATYPE_ANYURI = 0x2102,
SOMITEM_DATATYPE_BASE64BINARY = 0x2103,
SOMITEM_DATATYPE_BOOLEAN = 0x2104,
SOMITEM_DATATYPE_BYTE = 0x2105,
SOMITEM_DATATYPE_DATE = 0x2106,
SOMITEM_DATATYPE_DATETIME = 0x2107,
SOMITEM_DATATYPE_DAY = 0x2108,
SOMITEM_DATATYPE_DECIMAL = 0x2109,
SOMITEM_DATATYPE_DOUBLE = 0x210a,
SOMITEM_DATATYPE_DURATION = 0x210b,
SOMITEM_DATATYPE_ENTITIES = 0x210c,
SOMITEM_DATATYPE_ENTITY = 0x210d,
SOMITEM_DATATYPE_FLOAT = 0x210e,
SOMITEM_DATATYPE_HEXBINARY = 0x210f,
SOMITEM_DATATYPE_ID = 0x2110,
SOMITEM_DATATYPE_IDREF = 0x2111,
SOMITEM_DATATYPE_IDREFS = 0x2112,
SOMITEM_DATATYPE_INT = 0x2113,
SOMITEM_DATATYPE_INTEGER = 0x2114,
SOMITEM_DATATYPE_LANGUAGE = 0x2115,
SOMITEM_DATATYPE_LONG = 0x2116,
SOMITEM_DATATYPE_MONTH = 0x2117,
SOMITEM_DATATYPE_MONTHDAY = 0x2118,
SOMITEM_DATATYPE_NAME = 0x2119,
SOMITEM_DATATYPE_NCNAME = 0x211a,
SOMITEM_DATATYPE_NEGATIVEINTEGER = 0x211b,
SOMITEM_DATATYPE_NMTOKEN = 0x211c,
SOMITEM_DATATYPE_NMTOKENS = 0x211d,
SOMITEM_DATATYPE_NONNEGATIVEINTEGER = 0x211e,
SOMITEM_DATATYPE_NONPOSITIVEINTEGER = 0x211f,
SOMITEM_DATATYPE_NORMALIZEDSTRING = 0x2120,
SOMITEM_DATATYPE_NOTATION = 0x2121,
SOMITEM_DATATYPE_POSITIVEINTEGER = 0x2122,
SOMITEM_DATATYPE_QNAME = 0x2123,
SOMITEM_DATATYPE_SHORT = 0x2124,
SOMITEM_DATATYPE_STRING = 0x2125,
SOMITEM_DATATYPE_TIME = 0x2126,
SOMITEM_DATATYPE_TOKEN = 0x2127,
SOMITEM_DATATYPE_UNSIGNEDBYTE = 0x2128,
SOMITEM_DATATYPE_UNSIGNEDINT = 0x2129,
SOMITEM_DATATYPE_UNSIGNEDLONG = 0x212a,
SOMITEM_DATATYPE_UNSIGNEDSHORT = 0x212b,
SOMITEM_DATATYPE_YEAR = 0x212c,
SOMITEM_DATATYPE_YEARMONTH = 0x212d,
SOMITEM_DATATYPE_ANYSIMPLETYPE = 0x21ff,
SOMITEM_SIMPLETYPE = 0x2200,
SOMITEM_COMPLEXTYPE = 0x2400,
SOMITEM_PARTICLE = 0x4000,
SOMITEM_ANY = 0x4001,
SOMITEM_ANYATTRIBUTE = 0x4002,
SOMITEM_ELEMENT = 0x4003,
SOMITEM_GROUP = 0x4100,
SOMITEM_ALL = 0x4101,
SOMITEM_CHOICE = 0x4102,
SOMITEM_SEQUENCE = 0x4103,
SOMITEM_EMPTYPARTICLE = 0x4104,
SOMITEM_NULL = 0x800,
SOMITEM_NULL_TYPE = 0x2800,
SOMITEM_NULL_ANY = 0x4801,
SOMITEM_NULL_ANYATTRIBUTE = 0x4802,
SOMITEM_NULL_ELEMENT = 0x4803

# typedef /* [helpstring] */
class _SCHEMAUSE(IntEnum):
    { SCHEMAUSE_OPTIONAL = 0,
SCHEMAUSE_PROHIBITED = SCHEMAUSE_OPTIONAL + 1,
SCHEMAUSE_REQUIRED = SCHEMAUSE_PROHIBITED + 1

# typedef /* [helpstring] */
class _SCHEMADERIVATIONMETHOD(IntEnum):
    { SCHEMADERIVATIONMETHOD_EMPTY = 0,
SCHEMADERIVATIONMETHOD_SUBSTITUTION = 0x1,
SCHEMADERIVATIONMETHOD_EXTENSION = 0x2,
SCHEMADERIVATIONMETHOD_RESTRICTION = 0x4,
SCHEMADERIVATIONMETHOD_LIST = 0x8,
SCHEMADERIVATIONMETHOD_UNION = 0x10,
SCHEMADERIVATIONMETHOD_ALL = 0xff,
SCHEMADERIVATIONMETHOD_NONE = 0x100

# typedef /* [helpstring] */
class _SCHEMACONTENTTYPE(IntEnum):
    { SCHEMACONTENTTYPE_EMPTY = 0,
SCHEMACONTENTTYPE_TEXTONLY = SCHEMACONTENTTYPE_EMPTY + 1,
SCHEMACONTENTTYPE_ELEMENTONLY = SCHEMACONTENTTYPE_TEXTONLY + 1,
SCHEMACONTENTTYPE_MIXED = SCHEMACONTENTTYPE_ELEMENTONLY + 1

# typedef /* [helpstring] */
class _SCHEMAPROCESSCONTENTS(IntEnum):
    { SCHEMAPROCESSCONTENTS_NONE = 0,
SCHEMAPROCESSCONTENTS_SKIP = SCHEMAPROCESSCONTENTS_NONE + 1,
SCHEMAPROCESSCONTENTS_LAX = SCHEMAPROCESSCONTENTS_SKIP + 1,
SCHEMAPROCESSCONTENTS_STRICT = SCHEMAPROCESSCONTENTS_LAX + 1

# typedef /* [helpstring] */
class _SCHEMAWHITESPACE(IntEnum):
    { SCHEMAWHITESPACE_NONE = -1,
SCHEMAWHITESPACE_PRESERVE = 0,
SCHEMAWHITESPACE_REPLACE = 1,
SCHEMAWHITESPACE_COLLAPSE = 2

# typedef /* [helpstring] */
class _SCHEMATYPEVARIETY(IntEnum):
    { SCHEMATYPEVARIETY_NONE = -1,
SCHEMATYPEVARIETY_ATOMIC = 0,
SCHEMATYPEVARIETY_LIST = 1,
SCHEMATYPEVARIETY_UNION = 2


EXTERN_C const IID LIBID_MSXML2

# #ifndef __IXMLDOMImplementation_INTERFACE_DEFINED__
__IXMLDOMImplementation_INTERFACE_DEFINED__ = True

# interface IXMLDOMImplementation
# [uuid][dual][oleautomation][unique][nonextensible][object][local]


EXTERN_C const IID IID_IXMLDOMImplementation

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(C04F983E60):
    IXMLDOMImplementation : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [id] */ HRESULT STDMETHODCALLTYPE hasFeature( /* [in] */ BSTR feature, /* [in] */ BSTR version, /* [retval][out] */ VARIANT_BOOL *hasFeature) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLDOMImplementationVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IXMLDOMImplementation * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [id]
    HRESULT ( STDMETHODCALLTYPE *hasFeature )(
    IXMLDOMImplementation * This,
    # [in]
    BSTR feature,
    # [in]
    BSTR version,
    # [retval][out]
    VARIANT_BOOL *hasFeature)

    END_INTERFACE

IXMLDOMImplementation: "interface" = None
    CONST_VTBL struct IXMLDOMImplementationVtbl *lpVtbl



# #ifdef COBJMACROS


IXMLDOMImplementation_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLDOMImplementation_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLDOMImplementation_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLDOMImplementation_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IXMLDOMImplementation_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IXMLDOMImplementation_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IXMLDOMImplementation_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IXMLDOMImplementation_hasFeature = lambda This,feature,version,hasFeature: None
(This).lpVtbl . hasFeature(This,feature,version,hasFeature)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [id]
HRESULT STDMETHODCALLTYPE IXMLDOMImplementation_hasFeature_Proxy(
IXMLDOMImplementation * This,
# [in]
BSTR feature,
# [in]
BSTR version,
# [retval][out]
VARIANT_BOOL *hasFeature)


def IXMLDOMImplementation_hasFeature_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXMLDOMImplementation_INTERFACE_DEFINED__ */


# #ifndef __IXMLDOMNode_INTERFACE_DEFINED__
__IXMLDOMNode_INTERFACE_DEFINED__ = True

# interface IXMLDOMNode
# [unique][helpstring][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_IXMLDOMNode

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(C04F983E60):
    IXMLDOMNode : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_nodeName( /* [retval][out] */ BSTR *name) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_nodeValue( /* [retval][out] */ VARIANT *value) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_nodeValue( /* [in] */ VARIANT value) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_nodeType( /* [retval][out] */ DOMNodeType *type) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_parentNode( /* [retval][out] */ IXMLDOMNode **parent) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_childNodes( /* [retval][out] */ IXMLDOMNodeList **childList) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_firstChild( /* [retval][out] */ IXMLDOMNode **firstChild) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_lastChild( /* [retval][out] */ IXMLDOMNode **lastChild) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_previousSibling( /* [retval][out] */ IXMLDOMNode **previousSibling) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_nextSibling( /* [retval][out] */ IXMLDOMNode **nextSibling) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_attributes( /* [retval][out] */ IXMLDOMNamedNodeMap **attributeMap) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE insertBefore( /* [in] */ IXMLDOMNode *newChild, /* [in] */ VARIANT refChild, /* [retval][out] */ IXMLDOMNode **outNewChild) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE replaceChild( /* [in] */ IXMLDOMNode *newChild, /* [in] */ IXMLDOMNode *oldChild, /* [retval][out] */ IXMLDOMNode **outOldChild) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE removeChild( /* [in] */ IXMLDOMNode *childNode, /* [retval][out] */ IXMLDOMNode **oldChild) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE appendChild( /* [in] */ IXMLDOMNode *newChild, /* [retval][out] */ IXMLDOMNode **outNewChild) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE hasChildNodes( /* [retval][out] */ VARIANT_BOOL *hasChild) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_ownerDocument( /* [retval][out] */ IXMLDOMDocument **DOMDocument) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE cloneNode( /* [in] */ VARIANT_BOOL deep, /* [retval][out] */ IXMLDOMNode **cloneRoot) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_nodeTypeString( /* [out][retval] */ BSTR *nodeType) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_text( /* [out][retval] */ BSTR *text) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_text( /* [in] */ BSTR text) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_specified( /* [retval][out] */ VARIANT_BOOL *isSpecified) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_definition( /* [out][retval] */ IXMLDOMNode **definitionNode) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_nodeTypedValue( /* [out][retval] */ VARIANT *typedValue) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_nodeTypedValue( /* [in] */ VARIANT typedValue) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_dataType( /* [out][retval] */ VARIANT *dataTypeName) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_dataType( /* [in] */ BSTR dataTypeName) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_xml( /* [out][retval] */ BSTR *xmlString) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE transformNode( /* [in] */ IXMLDOMNode *stylesheet, /* [out][retval] */ BSTR *xmlString) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE selectNodes( /* [in] */ BSTR queryString, /* [out][retval] */ IXMLDOMNodeList **resultList) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE selectSingleNode( /* [in] */ BSTR queryString, /* [out][retval] */ IXMLDOMNode **resultNode) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_parsed( /* [out][retval] */ VARIANT_BOOL *isParsed) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_namespaceURI( /* [out][retval] */ BSTR *namespaceURI) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_prefix( /* [out][retval] */ BSTR *prefixString) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_baseName( /* [out][retval] */ BSTR *nameString) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE transformNodeToObject( /* [in] */ IXMLDOMNode *stylesheet, /* [in] */ VARIANT outputObject) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLDOMNodeVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IXMLDOMNode * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeName )(
    IXMLDOMNode * This,
    # [retval][out]
    BSTR *name)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeValue )(
    IXMLDOMNode * This,
    # [retval][out]
    VARIANT *value)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_nodeValue )(
    IXMLDOMNode * This,
    # [in]
    VARIANT value)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeType )(
    IXMLDOMNode * This,
    # [retval][out]
    DOMNodeType *type)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parentNode )(
    IXMLDOMNode * This,
    # [retval][out]
    IXMLDOMNode **parent)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_childNodes )(
    IXMLDOMNode * This,
    # [retval][out]
    IXMLDOMNodeList **childList)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_firstChild )(
    IXMLDOMNode * This,
    # [retval][out]
    IXMLDOMNode **firstChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_lastChild )(
    IXMLDOMNode * This,
    # [retval][out]
    IXMLDOMNode **lastChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_previousSibling )(
    IXMLDOMNode * This,
    # [retval][out]
    IXMLDOMNode **previousSibling)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nextSibling )(
    IXMLDOMNode * This,
    # [retval][out]
    IXMLDOMNode **nextSibling)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_attributes )(
    IXMLDOMNode * This,
    # [retval][out]
    IXMLDOMNamedNodeMap **attributeMap)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *insertBefore )(
    IXMLDOMNode * This,
    # [in]
    IXMLDOMNode *newChild,
    # [in]
    VARIANT refChild,
    # [retval][out]
    IXMLDOMNode **outNewChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *replaceChild )(
    IXMLDOMNode * This,
    # [in]
    IXMLDOMNode *newChild,
    # [in]
    IXMLDOMNode *oldChild,
    # [retval][out]
    IXMLDOMNode **outOldChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *removeChild )(
    IXMLDOMNode * This,
    # [in]
    IXMLDOMNode *childNode,
    # [retval][out]
    IXMLDOMNode **oldChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *appendChild )(
    IXMLDOMNode * This,
    # [in]
    IXMLDOMNode *newChild,
    # [retval][out]
    IXMLDOMNode **outNewChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *hasChildNodes )(
    IXMLDOMNode * This,
    # [retval][out]
    VARIANT_BOOL *hasChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_ownerDocument )(
    IXMLDOMNode * This,
    # [retval][out]
    IXMLDOMDocument **DOMDocument)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *cloneNode )(
    IXMLDOMNode * This,
    # [in]
    VARIANT_BOOL deep,
    # [retval][out]
    IXMLDOMNode **cloneRoot)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeTypeString )(
    IXMLDOMNode * This,
    # [out][retval]
    BSTR *nodeType)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_text )(
    IXMLDOMNode * This,
    # [out][retval]
    BSTR *text)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_text )(
    IXMLDOMNode * This,
    # [in]
    BSTR text)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_specified )(
    IXMLDOMNode * This,
    # [retval][out]
    VARIANT_BOOL *isSpecified)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_definition )(
    IXMLDOMNode * This,
    # [out][retval]
    IXMLDOMNode **definitionNode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeTypedValue )(
    IXMLDOMNode * This,
    # [out][retval]
    VARIANT *typedValue)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_nodeTypedValue )(
    IXMLDOMNode * This,
    # [in]
    VARIANT typedValue)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_dataType )(
    IXMLDOMNode * This,
    # [out][retval]
    VARIANT *dataTypeName)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_dataType )(
    IXMLDOMNode * This,
    # [in]
    BSTR dataTypeName)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_xml )(
    IXMLDOMNode * This,
    # [out][retval]
    BSTR *xmlString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *transformNode )(
    IXMLDOMNode * This,
    # [in]
    IXMLDOMNode *stylesheet,
    # [out][retval]
    BSTR *xmlString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *selectNodes )(
    IXMLDOMNode * This,
    # [in]
    BSTR queryString,
    # [out][retval]
    IXMLDOMNodeList **resultList)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *selectSingleNode )(
    IXMLDOMNode * This,
    # [in]
    BSTR queryString,
    # [out][retval]
    IXMLDOMNode **resultNode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parsed )(
    IXMLDOMNode * This,
    # [out][retval]
    VARIANT_BOOL *isParsed)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_namespaceURI )(
    IXMLDOMNode * This,
    # [out][retval]
    BSTR *namespaceURI)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_prefix )(
    IXMLDOMNode * This,
    # [out][retval]
    BSTR *prefixString)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_baseName )(
    IXMLDOMNode * This,
    # [out][retval]
    BSTR *nameString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *transformNodeToObject )(
    IXMLDOMNode * This,
    # [in]
    IXMLDOMNode *stylesheet,
    # [in]
    VARIANT outputObject)

    END_INTERFACE

IXMLDOMNode: "interface" = None
    CONST_VTBL struct IXMLDOMNodeVtbl *lpVtbl



# #ifdef COBJMACROS


IXMLDOMNode_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLDOMNode_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLDOMNode_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLDOMNode_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IXMLDOMNode_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IXMLDOMNode_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IXMLDOMNode_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IXMLDOMNode_get_nodeName = lambda This,name: None
(This).lpVtbl . get_nodeName(This,name)

IXMLDOMNode_get_nodeValue = lambda This,value: None
(This).lpVtbl . get_nodeValue(This,value)

IXMLDOMNode_put_nodeValue = lambda This,value: None
(This).lpVtbl . put_nodeValue(This,value)

IXMLDOMNode_get_nodeType = lambda This,type: None
(This).lpVtbl . get_nodeType(This,type)

IXMLDOMNode_get_parentNode = lambda This,parent: None
(This).lpVtbl . get_parentNode(This,parent)

IXMLDOMNode_get_childNodes = lambda This,childList: None
(This).lpVtbl . get_childNodes(This,childList)

IXMLDOMNode_get_firstChild = lambda This,firstChild: None
(This).lpVtbl . get_firstChild(This,firstChild)

IXMLDOMNode_get_lastChild = lambda This,lastChild: None
(This).lpVtbl . get_lastChild(This,lastChild)

IXMLDOMNode_get_previousSibling = lambda This,previousSibling: None
(This).lpVtbl . get_previousSibling(This,previousSibling)

IXMLDOMNode_get_nextSibling = lambda This,nextSibling: None
(This).lpVtbl . get_nextSibling(This,nextSibling)

IXMLDOMNode_get_attributes = lambda This,attributeMap: None
(This).lpVtbl . get_attributes(This,attributeMap)

IXMLDOMNode_insertBefore = lambda This,newChild,refChild,outNewChild: None
(This).lpVtbl . insertBefore(This,newChild,refChild,outNewChild)

IXMLDOMNode_replaceChild = lambda This,newChild,oldChild,outOldChild: None
(This).lpVtbl . replaceChild(This,newChild,oldChild,outOldChild)

IXMLDOMNode_removeChild = lambda This,childNode,oldChild: None
(This).lpVtbl . removeChild(This,childNode,oldChild)

IXMLDOMNode_appendChild = lambda This,newChild,outNewChild: None
(This).lpVtbl . appendChild(This,newChild,outNewChild)

IXMLDOMNode_hasChildNodes = lambda This,hasChild: None
(This).lpVtbl . hasChildNodes(This,hasChild)

IXMLDOMNode_get_ownerDocument = lambda This,DOMDocument: None
(This).lpVtbl . get_ownerDocument(This,DOMDocument)

IXMLDOMNode_cloneNode = lambda This,deep,cloneRoot: None
(This).lpVtbl . cloneNode(This,deep,cloneRoot)

IXMLDOMNode_get_nodeTypeString = lambda This,nodeType: None
(This).lpVtbl . get_nodeTypeString(This,nodeType)

IXMLDOMNode_get_text = lambda This,text: None
(This).lpVtbl . get_text(This,text)

IXMLDOMNode_put_text = lambda This,text: None
(This).lpVtbl . put_text(This,text)

IXMLDOMNode_get_specified = lambda This,isSpecified: None
(This).lpVtbl . get_specified(This,isSpecified)

IXMLDOMNode_get_definition = lambda This,definitionNode: None
(This).lpVtbl . get_definition(This,definitionNode)

IXMLDOMNode_get_nodeTypedValue = lambda This,typedValue: None
(This).lpVtbl . get_nodeTypedValue(This,typedValue)

IXMLDOMNode_put_nodeTypedValue = lambda This,typedValue: None
(This).lpVtbl . put_nodeTypedValue(This,typedValue)

IXMLDOMNode_get_dataType = lambda This,dataTypeName: None
(This).lpVtbl . get_dataType(This,dataTypeName)

IXMLDOMNode_put_dataType = lambda This,dataTypeName: None
(This).lpVtbl . put_dataType(This,dataTypeName)

IXMLDOMNode_get_xml = lambda This,xmlString: None
(This).lpVtbl . get_xml(This,xmlString)

IXMLDOMNode_transformNode = lambda This,stylesheet,xmlString: None
(This).lpVtbl . transformNode(This,stylesheet,xmlString)

IXMLDOMNode_selectNodes = lambda This,queryString,resultList: None
(This).lpVtbl . selectNodes(This,queryString,resultList)

IXMLDOMNode_selectSingleNode = lambda This,queryString,resultNode: None
(This).lpVtbl . selectSingleNode(This,queryString,resultNode)

IXMLDOMNode_get_parsed = lambda This,isParsed: None
(This).lpVtbl . get_parsed(This,isParsed)

IXMLDOMNode_get_namespaceURI = lambda This,namespaceURI: None
(This).lpVtbl . get_namespaceURI(This,namespaceURI)

IXMLDOMNode_get_prefix = lambda This,prefixString: None
(This).lpVtbl . get_prefix(This,prefixString)

IXMLDOMNode_get_baseName = lambda This,nameString: None
(This).lpVtbl . get_baseName(This,nameString)

IXMLDOMNode_transformNodeToObject = lambda This,stylesheet,outputObject: None
(This).lpVtbl . transformNodeToObject(This,stylesheet,outputObject)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_get_nodeName_Proxy(
IXMLDOMNode * This,
# [retval][out]
BSTR *name)


def IXMLDOMNode_get_nodeName_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_get_nodeValue_Proxy(
IXMLDOMNode * This,
# [retval][out]
VARIANT *value)


def IXMLDOMNode_get_nodeValue_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_put_nodeValue_Proxy(
IXMLDOMNode * This,
# [in]
VARIANT value)


def IXMLDOMNode_put_nodeValue_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_get_nodeType_Proxy(
IXMLDOMNode * This,
# [retval][out]
DOMNodeType *type)


def IXMLDOMNode_get_nodeType_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_get_parentNode_Proxy(
IXMLDOMNode * This,
# [retval][out]
IXMLDOMNode **parent)


def IXMLDOMNode_get_parentNode_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_get_childNodes_Proxy(
IXMLDOMNode * This,
# [retval][out]
IXMLDOMNodeList **childList)


def IXMLDOMNode_get_childNodes_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_get_firstChild_Proxy(
IXMLDOMNode * This,
# [retval][out]
IXMLDOMNode **firstChild)


def IXMLDOMNode_get_firstChild_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_get_lastChild_Proxy(
IXMLDOMNode * This,
# [retval][out]
IXMLDOMNode **lastChild)


def IXMLDOMNode_get_lastChild_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_get_previousSibling_Proxy(
IXMLDOMNode * This,
# [retval][out]
IXMLDOMNode **previousSibling)


def IXMLDOMNode_get_previousSibling_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_get_nextSibling_Proxy(
IXMLDOMNode * This,
# [retval][out]
IXMLDOMNode **nextSibling)


def IXMLDOMNode_get_nextSibling_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_get_attributes_Proxy(
IXMLDOMNode * This,
# [retval][out]
IXMLDOMNamedNodeMap **attributeMap)


def IXMLDOMNode_get_attributes_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_insertBefore_Proxy(
IXMLDOMNode * This,
# [in]
IXMLDOMNode *newChild,
# [in]
VARIANT refChild,
# [retval][out]
IXMLDOMNode **outNewChild)


def IXMLDOMNode_insertBefore_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_replaceChild_Proxy(
IXMLDOMNode * This,
# [in]
IXMLDOMNode *newChild,
# [in]
IXMLDOMNode *oldChild,
# [retval][out]
IXMLDOMNode **outOldChild)


def IXMLDOMNode_replaceChild_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_removeChild_Proxy(
IXMLDOMNode * This,
# [in]
IXMLDOMNode *childNode,
# [retval][out]
IXMLDOMNode **oldChild)


def IXMLDOMNode_removeChild_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_appendChild_Proxy(
IXMLDOMNode * This,
# [in]
IXMLDOMNode *newChild,
# [retval][out]
IXMLDOMNode **outNewChild)


def IXMLDOMNode_appendChild_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_hasChildNodes_Proxy(
IXMLDOMNode * This,
# [retval][out]
VARIANT_BOOL *hasChild)


def IXMLDOMNode_hasChildNodes_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_get_ownerDocument_Proxy(
IXMLDOMNode * This,
# [retval][out]
IXMLDOMDocument **DOMDocument)


def IXMLDOMNode_get_ownerDocument_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_cloneNode_Proxy(
IXMLDOMNode * This,
# [in]
VARIANT_BOOL deep,
# [retval][out]
IXMLDOMNode **cloneRoot)


def IXMLDOMNode_cloneNode_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_get_nodeTypeString_Proxy(
IXMLDOMNode * This,
# [out][retval]
BSTR *nodeType)


def IXMLDOMNode_get_nodeTypeString_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_get_text_Proxy(
IXMLDOMNode * This,
# [out][retval]
BSTR *text)


def IXMLDOMNode_get_text_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_put_text_Proxy(
IXMLDOMNode * This,
# [in]
BSTR text)


def IXMLDOMNode_put_text_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_get_specified_Proxy(
IXMLDOMNode * This,
# [retval][out]
VARIANT_BOOL *isSpecified)


def IXMLDOMNode_get_specified_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_get_definition_Proxy(
IXMLDOMNode * This,
# [out][retval]
IXMLDOMNode **definitionNode)


def IXMLDOMNode_get_definition_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_get_nodeTypedValue_Proxy(
IXMLDOMNode * This,
# [out][retval]
VARIANT *typedValue)


def IXMLDOMNode_get_nodeTypedValue_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_put_nodeTypedValue_Proxy(
IXMLDOMNode * This,
# [in]
VARIANT typedValue)


def IXMLDOMNode_put_nodeTypedValue_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_get_dataType_Proxy(
IXMLDOMNode * This,
# [out][retval]
VARIANT *dataTypeName)


def IXMLDOMNode_get_dataType_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_put_dataType_Proxy(
IXMLDOMNode * This,
# [in]
BSTR dataTypeName)


def IXMLDOMNode_put_dataType_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_get_xml_Proxy(
IXMLDOMNode * This,
# [out][retval]
BSTR *xmlString)


def IXMLDOMNode_get_xml_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_transformNode_Proxy(
IXMLDOMNode * This,
# [in]
IXMLDOMNode *stylesheet,
# [out][retval]
BSTR *xmlString)


def IXMLDOMNode_transformNode_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_selectNodes_Proxy(
IXMLDOMNode * This,
# [in]
BSTR queryString,
# [out][retval]
IXMLDOMNodeList **resultList)


def IXMLDOMNode_selectNodes_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_selectSingleNode_Proxy(
IXMLDOMNode * This,
# [in]
BSTR queryString,
# [out][retval]
IXMLDOMNode **resultNode)


def IXMLDOMNode_selectSingleNode_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_get_parsed_Proxy(
IXMLDOMNode * This,
# [out][retval]
VARIANT_BOOL *isParsed)


def IXMLDOMNode_get_parsed_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_get_namespaceURI_Proxy(
IXMLDOMNode * This,
# [out][retval]
BSTR *namespaceURI)


def IXMLDOMNode_get_namespaceURI_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_get_prefix_Proxy(
IXMLDOMNode * This,
# [out][retval]
BSTR *prefixString)


def IXMLDOMNode_get_prefix_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_get_baseName_Proxy(
IXMLDOMNode * This,
# [out][retval]
BSTR *nameString)


def IXMLDOMNode_get_baseName_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMNode_transformNodeToObject_Proxy(
IXMLDOMNode * This,
# [in]
IXMLDOMNode *stylesheet,
# [in]
VARIANT outputObject)


def IXMLDOMNode_transformNodeToObject_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXMLDOMNode_INTERFACE_DEFINED__ */


# #ifndef __IXMLDOMDocumentFragment_INTERFACE_DEFINED__
__IXMLDOMDocumentFragment_INTERFACE_DEFINED__ = True

# interface IXMLDOMDocumentFragment
# [unique][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_IXMLDOMDocumentFragment

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(f87a7782):
    IXMLDOMDocumentFragment : public IXMLDOMNode
    # public:  (we are all consenting adults here)

# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLDOMDocumentFragmentVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IXMLDOMDocumentFragment * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeName )(
    IXMLDOMDocumentFragment * This,
    # [retval][out]
    BSTR *name)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeValue )(
    IXMLDOMDocumentFragment * This,
    # [retval][out]
    VARIANT *value)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_nodeValue )(
    IXMLDOMDocumentFragment * This,
    # [in]
    VARIANT value)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeType )(
    IXMLDOMDocumentFragment * This,
    # [retval][out]
    DOMNodeType *type)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parentNode )(
    IXMLDOMDocumentFragment * This,
    # [retval][out]
    IXMLDOMNode **parent)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_childNodes )(
    IXMLDOMDocumentFragment * This,
    # [retval][out]
    IXMLDOMNodeList **childList)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_firstChild )(
    IXMLDOMDocumentFragment * This,
    # [retval][out]
    IXMLDOMNode **firstChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_lastChild )(
    IXMLDOMDocumentFragment * This,
    # [retval][out]
    IXMLDOMNode **lastChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_previousSibling )(
    IXMLDOMDocumentFragment * This,
    # [retval][out]
    IXMLDOMNode **previousSibling)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nextSibling )(
    IXMLDOMDocumentFragment * This,
    # [retval][out]
    IXMLDOMNode **nextSibling)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_attributes )(
    IXMLDOMDocumentFragment * This,
    # [retval][out]
    IXMLDOMNamedNodeMap **attributeMap)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *insertBefore )(
    IXMLDOMDocumentFragment * This,
    # [in]
    IXMLDOMNode *newChild,
    # [in]
    VARIANT refChild,
    # [retval][out]
    IXMLDOMNode **outNewChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *replaceChild )(
    IXMLDOMDocumentFragment * This,
    # [in]
    IXMLDOMNode *newChild,
    # [in]
    IXMLDOMNode *oldChild,
    # [retval][out]
    IXMLDOMNode **outOldChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *removeChild )(
    IXMLDOMDocumentFragment * This,
    # [in]
    IXMLDOMNode *childNode,
    # [retval][out]
    IXMLDOMNode **oldChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *appendChild )(
    IXMLDOMDocumentFragment * This,
    # [in]
    IXMLDOMNode *newChild,
    # [retval][out]
    IXMLDOMNode **outNewChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *hasChildNodes )(
    IXMLDOMDocumentFragment * This,
    # [retval][out]
    VARIANT_BOOL *hasChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_ownerDocument )(
    IXMLDOMDocumentFragment * This,
    # [retval][out]
    IXMLDOMDocument **DOMDocument)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *cloneNode )(
    IXMLDOMDocumentFragment * This,
    # [in]
    VARIANT_BOOL deep,
    # [retval][out]
    IXMLDOMNode **cloneRoot)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeTypeString )(
    IXMLDOMDocumentFragment * This,
    # [out][retval]
    BSTR *nodeType)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_text )(
    IXMLDOMDocumentFragment * This,
    # [out][retval]
    BSTR *text)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_text )(
    IXMLDOMDocumentFragment * This,
    # [in]
    BSTR text)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_specified )(
    IXMLDOMDocumentFragment * This,
    # [retval][out]
    VARIANT_BOOL *isSpecified)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_definition )(
    IXMLDOMDocumentFragment * This,
    # [out][retval]
    IXMLDOMNode **definitionNode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeTypedValue )(
    IXMLDOMDocumentFragment * This,
    # [out][retval]
    VARIANT *typedValue)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_nodeTypedValue )(
    IXMLDOMDocumentFragment * This,
    # [in]
    VARIANT typedValue)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_dataType )(
    IXMLDOMDocumentFragment * This,
    # [out][retval]
    VARIANT *dataTypeName)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_dataType )(
    IXMLDOMDocumentFragment * This,
    # [in]
    BSTR dataTypeName)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_xml )(
    IXMLDOMDocumentFragment * This,
    # [out][retval]
    BSTR *xmlString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *transformNode )(
    IXMLDOMDocumentFragment * This,
    # [in]
    IXMLDOMNode *stylesheet,
    # [out][retval]
    BSTR *xmlString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *selectNodes )(
    IXMLDOMDocumentFragment * This,
    # [in]
    BSTR queryString,
    # [out][retval]
    IXMLDOMNodeList **resultList)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *selectSingleNode )(
    IXMLDOMDocumentFragment * This,
    # [in]
    BSTR queryString,
    # [out][retval]
    IXMLDOMNode **resultNode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parsed )(
    IXMLDOMDocumentFragment * This,
    # [out][retval]
    VARIANT_BOOL *isParsed)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_namespaceURI )(
    IXMLDOMDocumentFragment * This,
    # [out][retval]
    BSTR *namespaceURI)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_prefix )(
    IXMLDOMDocumentFragment * This,
    # [out][retval]
    BSTR *prefixString)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_baseName )(
    IXMLDOMDocumentFragment * This,
    # [out][retval]
    BSTR *nameString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *transformNodeToObject )(
    IXMLDOMDocumentFragment * This,
    # [in]
    IXMLDOMNode *stylesheet,
    # [in]
    VARIANT outputObject)

    END_INTERFACE

IXMLDOMDocumentFragment: "interface" = None
    CONST_VTBL struct IXMLDOMDocumentFragmentVtbl *lpVtbl



# #ifdef COBJMACROS


IXMLDOMDocumentFragment_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLDOMDocumentFragment_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLDOMDocumentFragment_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLDOMDocumentFragment_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IXMLDOMDocumentFragment_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IXMLDOMDocumentFragment_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IXMLDOMDocumentFragment_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IXMLDOMDocumentFragment_get_nodeName = lambda This,name: None
(This).lpVtbl . get_nodeName(This,name)

IXMLDOMDocumentFragment_get_nodeValue = lambda This,value: None
(This).lpVtbl . get_nodeValue(This,value)

IXMLDOMDocumentFragment_put_nodeValue = lambda This,value: None
(This).lpVtbl . put_nodeValue(This,value)

IXMLDOMDocumentFragment_get_nodeType = lambda This,type: None
(This).lpVtbl . get_nodeType(This,type)

IXMLDOMDocumentFragment_get_parentNode = lambda This,parent: None
(This).lpVtbl . get_parentNode(This,parent)

IXMLDOMDocumentFragment_get_childNodes = lambda This,childList: None
(This).lpVtbl . get_childNodes(This,childList)

IXMLDOMDocumentFragment_get_firstChild = lambda This,firstChild: None
(This).lpVtbl . get_firstChild(This,firstChild)

IXMLDOMDocumentFragment_get_lastChild = lambda This,lastChild: None
(This).lpVtbl . get_lastChild(This,lastChild)

IXMLDOMDocumentFragment_get_previousSibling = lambda This,previousSibling: None
(This).lpVtbl . get_previousSibling(This,previousSibling)

IXMLDOMDocumentFragment_get_nextSibling = lambda This,nextSibling: None
(This).lpVtbl . get_nextSibling(This,nextSibling)

IXMLDOMDocumentFragment_get_attributes = lambda This,attributeMap: None
(This).lpVtbl . get_attributes(This,attributeMap)

IXMLDOMDocumentFragment_insertBefore = lambda This,newChild,refChild,outNewChild: None
(This).lpVtbl . insertBefore(This,newChild,refChild,outNewChild)

IXMLDOMDocumentFragment_replaceChild = lambda This,newChild,oldChild,outOldChild: None
(This).lpVtbl . replaceChild(This,newChild,oldChild,outOldChild)

IXMLDOMDocumentFragment_removeChild = lambda This,childNode,oldChild: None
(This).lpVtbl . removeChild(This,childNode,oldChild)

IXMLDOMDocumentFragment_appendChild = lambda This,newChild,outNewChild: None
(This).lpVtbl . appendChild(This,newChild,outNewChild)

IXMLDOMDocumentFragment_hasChildNodes = lambda This,hasChild: None
(This).lpVtbl . hasChildNodes(This,hasChild)

IXMLDOMDocumentFragment_get_ownerDocument = lambda This,DOMDocument: None
(This).lpVtbl . get_ownerDocument(This,DOMDocument)

IXMLDOMDocumentFragment_cloneNode = lambda This,deep,cloneRoot: None
(This).lpVtbl . cloneNode(This,deep,cloneRoot)

IXMLDOMDocumentFragment_get_nodeTypeString = lambda This,nodeType: None
(This).lpVtbl . get_nodeTypeString(This,nodeType)

IXMLDOMDocumentFragment_get_text = lambda This,text: None
(This).lpVtbl . get_text(This,text)

IXMLDOMDocumentFragment_put_text = lambda This,text: None
(This).lpVtbl . put_text(This,text)

IXMLDOMDocumentFragment_get_specified = lambda This,isSpecified: None
(This).lpVtbl . get_specified(This,isSpecified)

IXMLDOMDocumentFragment_get_definition = lambda This,definitionNode: None
(This).lpVtbl . get_definition(This,definitionNode)

IXMLDOMDocumentFragment_get_nodeTypedValue = lambda This,typedValue: None
(This).lpVtbl . get_nodeTypedValue(This,typedValue)

IXMLDOMDocumentFragment_put_nodeTypedValue = lambda This,typedValue: None
(This).lpVtbl . put_nodeTypedValue(This,typedValue)

IXMLDOMDocumentFragment_get_dataType = lambda This,dataTypeName: None
(This).lpVtbl . get_dataType(This,dataTypeName)

IXMLDOMDocumentFragment_put_dataType = lambda This,dataTypeName: None
(This).lpVtbl . put_dataType(This,dataTypeName)

IXMLDOMDocumentFragment_get_xml = lambda This,xmlString: None
(This).lpVtbl . get_xml(This,xmlString)

IXMLDOMDocumentFragment_transformNode = lambda This,stylesheet,xmlString: None
(This).lpVtbl . transformNode(This,stylesheet,xmlString)

IXMLDOMDocumentFragment_selectNodes = lambda This,queryString,resultList: None
(This).lpVtbl . selectNodes(This,queryString,resultList)

IXMLDOMDocumentFragment_selectSingleNode = lambda This,queryString,resultNode: None
(This).lpVtbl . selectSingleNode(This,queryString,resultNode)

IXMLDOMDocumentFragment_get_parsed = lambda This,isParsed: None
(This).lpVtbl . get_parsed(This,isParsed)

IXMLDOMDocumentFragment_get_namespaceURI = lambda This,namespaceURI: None
(This).lpVtbl . get_namespaceURI(This,namespaceURI)

IXMLDOMDocumentFragment_get_prefix = lambda This,prefixString: None
(This).lpVtbl . get_prefix(This,prefixString)

IXMLDOMDocumentFragment_get_baseName = lambda This,nameString: None
(This).lpVtbl . get_baseName(This,nameString)

IXMLDOMDocumentFragment_transformNodeToObject = lambda This,stylesheet,outputObject: None
(This).lpVtbl . transformNodeToObject(This,stylesheet,outputObject)


# #endif /* COBJMACROS */


# #endif 	/* C style interface */




# #endif 	/* __IXMLDOMDocumentFragment_INTERFACE_DEFINED__ */


# #ifndef __IXMLDOMDocument_INTERFACE_DEFINED__
__IXMLDOMDocument_INTERFACE_DEFINED__ = True

# interface IXMLDOMDocument
# [hidden][unique][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_IXMLDOMDocument

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(C04F983E60):
    IXMLDOMDocument : public IXMLDOMNode
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_doctype( /* [retval][out] */ IXMLDOMDocumentType **documentType) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_implementation( /* [retval][out] */ IXMLDOMImplementation **impl) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_documentElement( /* [retval][out] */ IXMLDOMElement **DOMElement) = 0

    virtual /* [helpstring][id][propputref] */ HRESULT STDMETHODCALLTYPE putref_documentElement( /* [in] */ IXMLDOMElement *DOMElement) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE createElement( /* [in] */ BSTR tagName, /* [retval][out] */ IXMLDOMElement **element) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE createDocumentFragment( /* [retval][out] */ IXMLDOMDocumentFragment **docFrag) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE createTextNode( /* [in] */ BSTR data, /* [retval][out] */ IXMLDOMText **text) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE createComment( /* [in] */ BSTR data, /* [retval][out] */ IXMLDOMComment **comment) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE createCDATASection( /* [in] */ BSTR data, /* [retval][out] */ IXMLDOMCDATASection **cdata) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE createProcessingInstruction( /* [in] */ BSTR target, /* [in] */ BSTR data, /* [retval][out] */ IXMLDOMProcessingInstruction **pi) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE createAttribute( /* [in] */ BSTR name, /* [retval][out] */ IXMLDOMAttribute **attribute) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE createEntityReference( /* [in] */ BSTR name, /* [retval][out] */ IXMLDOMEntityReference **entityRef) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE getElementsByTagName( /* [in] */ BSTR tagName, /* [retval][out] */ IXMLDOMNodeList **resultList) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE createNode( /* [in] */ VARIANT Type, /* [in] */ BSTR name, /* [in] */ BSTR namespaceURI, /* [out][retval] */ IXMLDOMNode **node) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE nodeFromID( /* [in] */ BSTR idString, /* [out][retval] */ IXMLDOMNode **node) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE load( /* [in] */ VARIANT xmlSource, /* [retval][out] */ VARIANT_BOOL *isSuccessful) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_readyState( /* [out][retval] */ long *value) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_parseError( /* [out][retval] */ IXMLDOMParseError **errorObj) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_url( /* [out][retval] */ BSTR *urlString) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_async( /* [out][retval] */ VARIANT_BOOL *isAsync) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_async( /* [in] */ VARIANT_BOOL isAsync) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE abort( void) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE loadXML( /* [in] */ BSTR bstrXML, /* [retval][out] */ VARIANT_BOOL *isSuccessful) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE save( /* [in] */ VARIANT destination) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_validateOnParse( /* [out][retval] */ VARIANT_BOOL *isValidating) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_validateOnParse( /* [in] */ VARIANT_BOOL isValidating) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_resolveExternals( /* [out][retval] */ VARIANT_BOOL *isResolving) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_resolveExternals( /* [in] */ VARIANT_BOOL isResolving) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_preserveWhiteSpace( /* [out][retval] */ VARIANT_BOOL *isPreserving) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_preserveWhiteSpace( /* [in] */ VARIANT_BOOL isPreserving) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_onreadystatechange( /* [in] */ VARIANT readystatechangeSink) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_ondataavailable( /* [in] */ VARIANT ondataavailableSink) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_ontransformnode( /* [in] */ VARIANT ontransformnodeSink) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLDOMDocumentVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IXMLDOMDocument * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeName )(
    IXMLDOMDocument * This,
    # [retval][out]
    BSTR *name)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeValue )(
    IXMLDOMDocument * This,
    # [retval][out]
    VARIANT *value)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_nodeValue )(
    IXMLDOMDocument * This,
    # [in]
    VARIANT value)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeType )(
    IXMLDOMDocument * This,
    # [retval][out]
    DOMNodeType *type)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parentNode )(
    IXMLDOMDocument * This,
    # [retval][out]
    IXMLDOMNode **parent)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_childNodes )(
    IXMLDOMDocument * This,
    # [retval][out]
    IXMLDOMNodeList **childList)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_firstChild )(
    IXMLDOMDocument * This,
    # [retval][out]
    IXMLDOMNode **firstChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_lastChild )(
    IXMLDOMDocument * This,
    # [retval][out]
    IXMLDOMNode **lastChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_previousSibling )(
    IXMLDOMDocument * This,
    # [retval][out]
    IXMLDOMNode **previousSibling)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nextSibling )(
    IXMLDOMDocument * This,
    # [retval][out]
    IXMLDOMNode **nextSibling)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_attributes )(
    IXMLDOMDocument * This,
    # [retval][out]
    IXMLDOMNamedNodeMap **attributeMap)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *insertBefore )(
    IXMLDOMDocument * This,
    # [in]
    IXMLDOMNode *newChild,
    # [in]
    VARIANT refChild,
    # [retval][out]
    IXMLDOMNode **outNewChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *replaceChild )(
    IXMLDOMDocument * This,
    # [in]
    IXMLDOMNode *newChild,
    # [in]
    IXMLDOMNode *oldChild,
    # [retval][out]
    IXMLDOMNode **outOldChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *removeChild )(
    IXMLDOMDocument * This,
    # [in]
    IXMLDOMNode *childNode,
    # [retval][out]
    IXMLDOMNode **oldChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *appendChild )(
    IXMLDOMDocument * This,
    # [in]
    IXMLDOMNode *newChild,
    # [retval][out]
    IXMLDOMNode **outNewChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *hasChildNodes )(
    IXMLDOMDocument * This,
    # [retval][out]
    VARIANT_BOOL *hasChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_ownerDocument )(
    IXMLDOMDocument * This,
    # [retval][out]
    IXMLDOMDocument **DOMDocument)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *cloneNode )(
    IXMLDOMDocument * This,
    # [in]
    VARIANT_BOOL deep,
    # [retval][out]
    IXMLDOMNode **cloneRoot)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeTypeString )(
    IXMLDOMDocument * This,
    # [out][retval]
    BSTR *nodeType)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_text )(
    IXMLDOMDocument * This,
    # [out][retval]
    BSTR *text)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_text )(
    IXMLDOMDocument * This,
    # [in]
    BSTR text)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_specified )(
    IXMLDOMDocument * This,
    # [retval][out]
    VARIANT_BOOL *isSpecified)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_definition )(
    IXMLDOMDocument * This,
    # [out][retval]
    IXMLDOMNode **definitionNode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeTypedValue )(
    IXMLDOMDocument * This,
    # [out][retval]
    VARIANT *typedValue)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_nodeTypedValue )(
    IXMLDOMDocument * This,
    # [in]
    VARIANT typedValue)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_dataType )(
    IXMLDOMDocument * This,
    # [out][retval]
    VARIANT *dataTypeName)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_dataType )(
    IXMLDOMDocument * This,
    # [in]
    BSTR dataTypeName)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_xml )(
    IXMLDOMDocument * This,
    # [out][retval]
    BSTR *xmlString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *transformNode )(
    IXMLDOMDocument * This,
    # [in]
    IXMLDOMNode *stylesheet,
    # [out][retval]
    BSTR *xmlString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *selectNodes )(
    IXMLDOMDocument * This,
    # [in]
    BSTR queryString,
    # [out][retval]
    IXMLDOMNodeList **resultList)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *selectSingleNode )(
    IXMLDOMDocument * This,
    # [in]
    BSTR queryString,
    # [out][retval]
    IXMLDOMNode **resultNode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parsed )(
    IXMLDOMDocument * This,
    # [out][retval]
    VARIANT_BOOL *isParsed)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_namespaceURI )(
    IXMLDOMDocument * This,
    # [out][retval]
    BSTR *namespaceURI)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_prefix )(
    IXMLDOMDocument * This,
    # [out][retval]
    BSTR *prefixString)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_baseName )(
    IXMLDOMDocument * This,
    # [out][retval]
    BSTR *nameString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *transformNodeToObject )(
    IXMLDOMDocument * This,
    # [in]
    IXMLDOMNode *stylesheet,
    # [in]
    VARIANT outputObject)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_doctype )(
    IXMLDOMDocument * This,
    # [retval][out]
    IXMLDOMDocumentType **documentType)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_implementation )(
    IXMLDOMDocument * This,
    # [retval][out]
    IXMLDOMImplementation **impl)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_documentElement )(
    IXMLDOMDocument * This,
    # [retval][out]
    IXMLDOMElement **DOMElement)

    # [helpstring][id][propputref]
    HRESULT ( STDMETHODCALLTYPE *putref_documentElement )(
    IXMLDOMDocument * This,
    # [in]
    IXMLDOMElement *DOMElement)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *createElement )(
    IXMLDOMDocument * This,
    # [in]
    BSTR tagName,
    # [retval][out]
    IXMLDOMElement **element)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *createDocumentFragment )(
    IXMLDOMDocument * This,
    # [retval][out]
    IXMLDOMDocumentFragment **docFrag)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *createTextNode )(
    IXMLDOMDocument * This,
    # [in]
    BSTR data,
    # [retval][out]
    IXMLDOMText **text)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *createComment )(
    IXMLDOMDocument * This,
    # [in]
    BSTR data,
    # [retval][out]
    IXMLDOMComment **comment)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *createCDATASection )(
    IXMLDOMDocument * This,
    # [in]
    BSTR data,
    # [retval][out]
    IXMLDOMCDATASection **cdata)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *createProcessingInstruction )(
    IXMLDOMDocument * This,
    # [in]
    BSTR target,
    # [in]
    BSTR data,
    # [retval][out]
    IXMLDOMProcessingInstruction **pi)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *createAttribute )(
    IXMLDOMDocument * This,
    # [in]
    BSTR name,
    # [retval][out]
    IXMLDOMAttribute **attribute)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *createEntityReference )(
    IXMLDOMDocument * This,
    # [in]
    BSTR name,
    # [retval][out]
    IXMLDOMEntityReference **entityRef)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *getElementsByTagName )(
    IXMLDOMDocument * This,
    # [in]
    BSTR tagName,
    # [retval][out]
    IXMLDOMNodeList **resultList)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *createNode )(
    IXMLDOMDocument * This,
    # [in]
    VARIANT Type,
    # [in]
    BSTR name,
    # [in]
    BSTR namespaceURI,
    # [out][retval]
    IXMLDOMNode **node)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *nodeFromID )(
    IXMLDOMDocument * This,
    # [in]
    BSTR idString,
    # [out][retval]
    IXMLDOMNode **node)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *load )(
    IXMLDOMDocument * This,
    # [in]
    VARIANT xmlSource,
    # [retval][out]
    VARIANT_BOOL *isSuccessful)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_readyState )(
    IXMLDOMDocument * This,
    # [out][retval]
    long *value)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parseError )(
    IXMLDOMDocument * This,
    # [out][retval]
    IXMLDOMParseError **errorObj)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_url )(
    IXMLDOMDocument * This,
    # [out][retval]
    BSTR *urlString)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_async )(
    IXMLDOMDocument * This,
    # [out][retval]
    VARIANT_BOOL *isAsync)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_async )(
    IXMLDOMDocument * This,
    # [in]
    VARIANT_BOOL isAsync)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *abort )(
    IXMLDOMDocument * This)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *loadXML )(
    IXMLDOMDocument * This,
    # [in]
    BSTR bstrXML,
    # [retval][out]
    VARIANT_BOOL *isSuccessful)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *save )(
    IXMLDOMDocument * This,
    # [in]
    VARIANT destination)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_validateOnParse )(
    IXMLDOMDocument * This,
    # [out][retval]
    VARIANT_BOOL *isValidating)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_validateOnParse )(
    IXMLDOMDocument * This,
    # [in]
    VARIANT_BOOL isValidating)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_resolveExternals )(
    IXMLDOMDocument * This,
    # [out][retval]
    VARIANT_BOOL *isResolving)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_resolveExternals )(
    IXMLDOMDocument * This,
    # [in]
    VARIANT_BOOL isResolving)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_preserveWhiteSpace )(
    IXMLDOMDocument * This,
    # [out][retval]
    VARIANT_BOOL *isPreserving)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_preserveWhiteSpace )(
    IXMLDOMDocument * This,
    # [in]
    VARIANT_BOOL isPreserving)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_onreadystatechange )(
    IXMLDOMDocument * This,
    # [in]
    VARIANT readystatechangeSink)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_ondataavailable )(
    IXMLDOMDocument * This,
    # [in]
    VARIANT ondataavailableSink)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_ontransformnode )(
    IXMLDOMDocument * This,
    # [in]
    VARIANT ontransformnodeSink)

    END_INTERFACE

IXMLDOMDocument: "interface" = None
    CONST_VTBL struct IXMLDOMDocumentVtbl *lpVtbl



# #ifdef COBJMACROS


IXMLDOMDocument_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLDOMDocument_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLDOMDocument_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLDOMDocument_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IXMLDOMDocument_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IXMLDOMDocument_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IXMLDOMDocument_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IXMLDOMDocument_get_nodeName = lambda This,name: None
(This).lpVtbl . get_nodeName(This,name)

IXMLDOMDocument_get_nodeValue = lambda This,value: None
(This).lpVtbl . get_nodeValue(This,value)

IXMLDOMDocument_put_nodeValue = lambda This,value: None
(This).lpVtbl . put_nodeValue(This,value)

IXMLDOMDocument_get_nodeType = lambda This,type: None
(This).lpVtbl . get_nodeType(This,type)

IXMLDOMDocument_get_parentNode = lambda This,parent: None
(This).lpVtbl . get_parentNode(This,parent)

IXMLDOMDocument_get_childNodes = lambda This,childList: None
(This).lpVtbl . get_childNodes(This,childList)

IXMLDOMDocument_get_firstChild = lambda This,firstChild: None
(This).lpVtbl . get_firstChild(This,firstChild)

IXMLDOMDocument_get_lastChild = lambda This,lastChild: None
(This).lpVtbl . get_lastChild(This,lastChild)

IXMLDOMDocument_get_previousSibling = lambda This,previousSibling: None
(This).lpVtbl . get_previousSibling(This,previousSibling)

IXMLDOMDocument_get_nextSibling = lambda This,nextSibling: None
(This).lpVtbl . get_nextSibling(This,nextSibling)

IXMLDOMDocument_get_attributes = lambda This,attributeMap: None
(This).lpVtbl . get_attributes(This,attributeMap)

IXMLDOMDocument_insertBefore = lambda This,newChild,refChild,outNewChild: None
(This).lpVtbl . insertBefore(This,newChild,refChild,outNewChild)

IXMLDOMDocument_replaceChild = lambda This,newChild,oldChild,outOldChild: None
(This).lpVtbl . replaceChild(This,newChild,oldChild,outOldChild)

IXMLDOMDocument_removeChild = lambda This,childNode,oldChild: None
(This).lpVtbl . removeChild(This,childNode,oldChild)

IXMLDOMDocument_appendChild = lambda This,newChild,outNewChild: None
(This).lpVtbl . appendChild(This,newChild,outNewChild)

IXMLDOMDocument_hasChildNodes = lambda This,hasChild: None
(This).lpVtbl . hasChildNodes(This,hasChild)

IXMLDOMDocument_get_ownerDocument = lambda This,DOMDocument: None
(This).lpVtbl . get_ownerDocument(This,DOMDocument)

IXMLDOMDocument_cloneNode = lambda This,deep,cloneRoot: None
(This).lpVtbl . cloneNode(This,deep,cloneRoot)

IXMLDOMDocument_get_nodeTypeString = lambda This,nodeType: None
(This).lpVtbl . get_nodeTypeString(This,nodeType)

IXMLDOMDocument_get_text = lambda This,text: None
(This).lpVtbl . get_text(This,text)

IXMLDOMDocument_put_text = lambda This,text: None
(This).lpVtbl . put_text(This,text)

IXMLDOMDocument_get_specified = lambda This,isSpecified: None
(This).lpVtbl . get_specified(This,isSpecified)

IXMLDOMDocument_get_definition = lambda This,definitionNode: None
(This).lpVtbl . get_definition(This,definitionNode)

IXMLDOMDocument_get_nodeTypedValue = lambda This,typedValue: None
(This).lpVtbl . get_nodeTypedValue(This,typedValue)

IXMLDOMDocument_put_nodeTypedValue = lambda This,typedValue: None
(This).lpVtbl . put_nodeTypedValue(This,typedValue)

IXMLDOMDocument_get_dataType = lambda This,dataTypeName: None
(This).lpVtbl . get_dataType(This,dataTypeName)

IXMLDOMDocument_put_dataType = lambda This,dataTypeName: None
(This).lpVtbl . put_dataType(This,dataTypeName)

IXMLDOMDocument_get_xml = lambda This,xmlString: None
(This).lpVtbl . get_xml(This,xmlString)

IXMLDOMDocument_transformNode = lambda This,stylesheet,xmlString: None
(This).lpVtbl . transformNode(This,stylesheet,xmlString)

IXMLDOMDocument_selectNodes = lambda This,queryString,resultList: None
(This).lpVtbl . selectNodes(This,queryString,resultList)

IXMLDOMDocument_selectSingleNode = lambda This,queryString,resultNode: None
(This).lpVtbl . selectSingleNode(This,queryString,resultNode)

IXMLDOMDocument_get_parsed = lambda This,isParsed: None
(This).lpVtbl . get_parsed(This,isParsed)

IXMLDOMDocument_get_namespaceURI = lambda This,namespaceURI: None
(This).lpVtbl . get_namespaceURI(This,namespaceURI)

IXMLDOMDocument_get_prefix = lambda This,prefixString: None
(This).lpVtbl . get_prefix(This,prefixString)

IXMLDOMDocument_get_baseName = lambda This,nameString: None
(This).lpVtbl . get_baseName(This,nameString)

IXMLDOMDocument_transformNodeToObject = lambda This,stylesheet,outputObject: None
(This).lpVtbl . transformNodeToObject(This,stylesheet,outputObject)


IXMLDOMDocument_get_doctype = lambda This,documentType: None
(This).lpVtbl . get_doctype(This,documentType)

IXMLDOMDocument_get_implementation = lambda This,impl: None
(This).lpVtbl . get_implementation(This,impl)

IXMLDOMDocument_get_documentElement = lambda This,DOMElement: None
(This).lpVtbl . get_documentElement(This,DOMElement)

IXMLDOMDocument_putref_documentElement = lambda This,DOMElement: None
(This).lpVtbl . putref_documentElement(This,DOMElement)

IXMLDOMDocument_createElement = lambda This,tagName,element: None
(This).lpVtbl . createElement(This,tagName,element)

IXMLDOMDocument_createDocumentFragment = lambda This,docFrag: None
(This).lpVtbl . createDocumentFragment(This,docFrag)

IXMLDOMDocument_createTextNode = lambda This,data,text: None
(This).lpVtbl . createTextNode(This,data,text)

IXMLDOMDocument_createComment = lambda This,data,comment: None
(This).lpVtbl . createComment(This,data,comment)

IXMLDOMDocument_createCDATASection = lambda This,data,cdata: None
(This).lpVtbl . createCDATASection(This,data,cdata)

IXMLDOMDocument_createProcessingInstruction = lambda This,target,data,pi: None
(This).lpVtbl . createProcessingInstruction(This,target,data,pi)

IXMLDOMDocument_createAttribute = lambda This,name,attribute: None
(This).lpVtbl . createAttribute(This,name,attribute)

IXMLDOMDocument_createEntityReference = lambda This,name,entityRef: None
(This).lpVtbl . createEntityReference(This,name,entityRef)

IXMLDOMDocument_getElementsByTagName = lambda This,tagName,resultList: None
(This).lpVtbl . getElementsByTagName(This,tagName,resultList)

IXMLDOMDocument_createNode = lambda This,Type,name,namespaceURI,node: None
(This).lpVtbl . createNode(This,Type,name,namespaceURI,node)

IXMLDOMDocument_nodeFromID = lambda This,idString,node: None
(This).lpVtbl . nodeFromID(This,idString,node)

IXMLDOMDocument_load = lambda This,xmlSource,isSuccessful: None
(This).lpVtbl . load(This,xmlSource,isSuccessful)

IXMLDOMDocument_get_readyState = lambda This,value: None
(This).lpVtbl . get_readyState(This,value)

IXMLDOMDocument_get_parseError = lambda This,errorObj: None
(This).lpVtbl . get_parseError(This,errorObj)

IXMLDOMDocument_get_url = lambda This,urlString: None
(This).lpVtbl . get_url(This,urlString)

IXMLDOMDocument_get_async = lambda This,isAsync: None
(This).lpVtbl . get_async(This,isAsync)

IXMLDOMDocument_put_async = lambda This,isAsync: None
(This).lpVtbl . put_async(This,isAsync)

IXMLDOMDocument_abort = lambda This: None
(This).lpVtbl . abort(This)

IXMLDOMDocument_loadXML = lambda This,bstrXML,isSuccessful: None
(This).lpVtbl . loadXML(This,bstrXML,isSuccessful)

IXMLDOMDocument_save = lambda This,destination: None
(This).lpVtbl . save(This,destination)

IXMLDOMDocument_get_validateOnParse = lambda This,isValidating: None
(This).lpVtbl . get_validateOnParse(This,isValidating)

IXMLDOMDocument_put_validateOnParse = lambda This,isValidating: None
(This).lpVtbl . put_validateOnParse(This,isValidating)

IXMLDOMDocument_get_resolveExternals = lambda This,isResolving: None
(This).lpVtbl . get_resolveExternals(This,isResolving)

IXMLDOMDocument_put_resolveExternals = lambda This,isResolving: None
(This).lpVtbl . put_resolveExternals(This,isResolving)

IXMLDOMDocument_get_preserveWhiteSpace = lambda This,isPreserving: None
(This).lpVtbl . get_preserveWhiteSpace(This,isPreserving)

IXMLDOMDocument_put_preserveWhiteSpace = lambda This,isPreserving: None
(This).lpVtbl . put_preserveWhiteSpace(This,isPreserving)

IXMLDOMDocument_put_onreadystatechange = lambda This,readystatechangeSink: None
(This).lpVtbl . put_onreadystatechange(This,readystatechangeSink)

IXMLDOMDocument_put_ondataavailable = lambda This,ondataavailableSink: None
(This).lpVtbl . put_ondataavailable(This,ondataavailableSink)

IXMLDOMDocument_put_ontransformnode = lambda This,ontransformnodeSink: None
(This).lpVtbl . put_ontransformnode(This,ontransformnodeSink)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument_get_doctype_Proxy(
IXMLDOMDocument * This,
# [retval][out]
IXMLDOMDocumentType **documentType)


def IXMLDOMDocument_get_doctype_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument_get_implementation_Proxy(
IXMLDOMDocument * This,
# [retval][out]
IXMLDOMImplementation **impl)


def IXMLDOMDocument_get_implementation_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument_get_documentElement_Proxy(
IXMLDOMDocument * This,
# [retval][out]
IXMLDOMElement **DOMElement)


def IXMLDOMDocument_get_documentElement_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propputref]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument_putref_documentElement_Proxy(
IXMLDOMDocument * This,
# [in]
IXMLDOMElement *DOMElement)


def IXMLDOMDocument_putref_documentElement_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument_createElement_Proxy(
IXMLDOMDocument * This,
# [in]
BSTR tagName,
# [retval][out]
IXMLDOMElement **element)


def IXMLDOMDocument_createElement_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument_createDocumentFragment_Proxy(
IXMLDOMDocument * This,
# [retval][out]
IXMLDOMDocumentFragment **docFrag)


def IXMLDOMDocument_createDocumentFragment_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument_createTextNode_Proxy(
IXMLDOMDocument * This,
# [in]
BSTR data,
# [retval][out]
IXMLDOMText **text)


def IXMLDOMDocument_createTextNode_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument_createComment_Proxy(
IXMLDOMDocument * This,
# [in]
BSTR data,
# [retval][out]
IXMLDOMComment **comment)


def IXMLDOMDocument_createComment_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument_createCDATASection_Proxy(
IXMLDOMDocument * This,
# [in]
BSTR data,
# [retval][out]
IXMLDOMCDATASection **cdata)


def IXMLDOMDocument_createCDATASection_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument_createProcessingInstruction_Proxy(
IXMLDOMDocument * This,
# [in]
BSTR target,
# [in]
BSTR data,
# [retval][out]
IXMLDOMProcessingInstruction **pi)


def IXMLDOMDocument_createProcessingInstruction_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument_createAttribute_Proxy(
IXMLDOMDocument * This,
# [in]
BSTR name,
# [retval][out]
IXMLDOMAttribute **attribute)


def IXMLDOMDocument_createAttribute_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument_createEntityReference_Proxy(
IXMLDOMDocument * This,
# [in]
BSTR name,
# [retval][out]
IXMLDOMEntityReference **entityRef)


def IXMLDOMDocument_createEntityReference_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument_getElementsByTagName_Proxy(
IXMLDOMDocument * This,
# [in]
BSTR tagName,
# [retval][out]
IXMLDOMNodeList **resultList)


def IXMLDOMDocument_getElementsByTagName_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument_createNode_Proxy(
IXMLDOMDocument * This,
# [in]
VARIANT Type,
# [in]
BSTR name,
# [in]
BSTR namespaceURI,
# [out][retval]
IXMLDOMNode **node)


def IXMLDOMDocument_createNode_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument_nodeFromID_Proxy(
IXMLDOMDocument * This,
# [in]
BSTR idString,
# [out][retval]
IXMLDOMNode **node)


def IXMLDOMDocument_nodeFromID_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument_load_Proxy(
IXMLDOMDocument * This,
# [in]
VARIANT xmlSource,
# [retval][out]
VARIANT_BOOL *isSuccessful)


def IXMLDOMDocument_load_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument_get_readyState_Proxy(
IXMLDOMDocument * This,
# [out][retval]
long *value)


def IXMLDOMDocument_get_readyState_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument_get_parseError_Proxy(
IXMLDOMDocument * This,
# [out][retval]
IXMLDOMParseError **errorObj)


def IXMLDOMDocument_get_parseError_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument_get_url_Proxy(
IXMLDOMDocument * This,
# [out][retval]
BSTR *urlString)


def IXMLDOMDocument_get_url_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument_get_async_Proxy(
IXMLDOMDocument * This,
# [out][retval]
VARIANT_BOOL *isAsync)


def IXMLDOMDocument_get_async_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument_put_async_Proxy(
IXMLDOMDocument * This,
# [in]
VARIANT_BOOL isAsync)


def IXMLDOMDocument_put_async_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument_abort_Proxy(
IXMLDOMDocument * This)


def IXMLDOMDocument_abort_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument_loadXML_Proxy(
IXMLDOMDocument * This,
# [in]
BSTR bstrXML,
# [retval][out]
VARIANT_BOOL *isSuccessful)


def IXMLDOMDocument_loadXML_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument_save_Proxy(
IXMLDOMDocument * This,
# [in]
VARIANT destination)


def IXMLDOMDocument_save_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument_get_validateOnParse_Proxy(
IXMLDOMDocument * This,
# [out][retval]
VARIANT_BOOL *isValidating)


def IXMLDOMDocument_get_validateOnParse_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument_put_validateOnParse_Proxy(
IXMLDOMDocument * This,
# [in]
VARIANT_BOOL isValidating)


def IXMLDOMDocument_put_validateOnParse_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument_get_resolveExternals_Proxy(
IXMLDOMDocument * This,
# [out][retval]
VARIANT_BOOL *isResolving)


def IXMLDOMDocument_get_resolveExternals_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument_put_resolveExternals_Proxy(
IXMLDOMDocument * This,
# [in]
VARIANT_BOOL isResolving)


def IXMLDOMDocument_put_resolveExternals_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument_get_preserveWhiteSpace_Proxy(
IXMLDOMDocument * This,
# [out][retval]
VARIANT_BOOL *isPreserving)


def IXMLDOMDocument_get_preserveWhiteSpace_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument_put_preserveWhiteSpace_Proxy(
IXMLDOMDocument * This,
# [in]
VARIANT_BOOL isPreserving)


def IXMLDOMDocument_put_preserveWhiteSpace_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument_put_onreadystatechange_Proxy(
IXMLDOMDocument * This,
# [in]
VARIANT readystatechangeSink)


def IXMLDOMDocument_put_onreadystatechange_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument_put_ondataavailable_Proxy(
IXMLDOMDocument * This,
# [in]
VARIANT ondataavailableSink)


def IXMLDOMDocument_put_ondataavailable_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument_put_ontransformnode_Proxy(
IXMLDOMDocument * This,
# [in]
VARIANT ontransformnodeSink)


def IXMLDOMDocument_put_ontransformnode_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXMLDOMDocument_INTERFACE_DEFINED__ */


# #ifndef __IXMLDOMDocument2_INTERFACE_DEFINED__
__IXMLDOMDocument2_INTERFACE_DEFINED__ = True

# interface IXMLDOMDocument2
# [unique][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_IXMLDOMDocument2

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(C04F983E60):
    IXMLDOMDocument2 : public IXMLDOMDocument
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_namespaces( /* [retval][out] */ IXMLDOMSchemaCollection **namespaceCollection) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_schemas( /* [retval][out] */ VARIANT *otherCollection) = 0

    virtual /* [helpstring][id][propputref] */ HRESULT STDMETHODCALLTYPE putref_schemas( /* [in] */ VARIANT otherCollection) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE validate( /* [out][retval] */ IXMLDOMParseError **errorObj) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE setProperty( /* [in] */ BSTR name, /* [in] */ VARIANT value) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE getProperty( /* [in] */ BSTR name, /* [retval][out] */ VARIANT *value) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLDOMDocument2Vtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IXMLDOMDocument2 * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeName )(
    IXMLDOMDocument2 * This,
    # [retval][out]
    BSTR *name)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeValue )(
    IXMLDOMDocument2 * This,
    # [retval][out]
    VARIANT *value)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_nodeValue )(
    IXMLDOMDocument2 * This,
    # [in]
    VARIANT value)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeType )(
    IXMLDOMDocument2 * This,
    # [retval][out]
    DOMNodeType *type)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parentNode )(
    IXMLDOMDocument2 * This,
    # [retval][out]
    IXMLDOMNode **parent)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_childNodes )(
    IXMLDOMDocument2 * This,
    # [retval][out]
    IXMLDOMNodeList **childList)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_firstChild )(
    IXMLDOMDocument2 * This,
    # [retval][out]
    IXMLDOMNode **firstChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_lastChild )(
    IXMLDOMDocument2 * This,
    # [retval][out]
    IXMLDOMNode **lastChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_previousSibling )(
    IXMLDOMDocument2 * This,
    # [retval][out]
    IXMLDOMNode **previousSibling)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nextSibling )(
    IXMLDOMDocument2 * This,
    # [retval][out]
    IXMLDOMNode **nextSibling)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_attributes )(
    IXMLDOMDocument2 * This,
    # [retval][out]
    IXMLDOMNamedNodeMap **attributeMap)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *insertBefore )(
    IXMLDOMDocument2 * This,
    # [in]
    IXMLDOMNode *newChild,
    # [in]
    VARIANT refChild,
    # [retval][out]
    IXMLDOMNode **outNewChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *replaceChild )(
    IXMLDOMDocument2 * This,
    # [in]
    IXMLDOMNode *newChild,
    # [in]
    IXMLDOMNode *oldChild,
    # [retval][out]
    IXMLDOMNode **outOldChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *removeChild )(
    IXMLDOMDocument2 * This,
    # [in]
    IXMLDOMNode *childNode,
    # [retval][out]
    IXMLDOMNode **oldChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *appendChild )(
    IXMLDOMDocument2 * This,
    # [in]
    IXMLDOMNode *newChild,
    # [retval][out]
    IXMLDOMNode **outNewChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *hasChildNodes )(
    IXMLDOMDocument2 * This,
    # [retval][out]
    VARIANT_BOOL *hasChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_ownerDocument )(
    IXMLDOMDocument2 * This,
    # [retval][out]
    IXMLDOMDocument **DOMDocument)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *cloneNode )(
    IXMLDOMDocument2 * This,
    # [in]
    VARIANT_BOOL deep,
    # [retval][out]
    IXMLDOMNode **cloneRoot)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeTypeString )(
    IXMLDOMDocument2 * This,
    # [out][retval]
    BSTR *nodeType)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_text )(
    IXMLDOMDocument2 * This,
    # [out][retval]
    BSTR *text)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_text )(
    IXMLDOMDocument2 * This,
    # [in]
    BSTR text)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_specified )(
    IXMLDOMDocument2 * This,
    # [retval][out]
    VARIANT_BOOL *isSpecified)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_definition )(
    IXMLDOMDocument2 * This,
    # [out][retval]
    IXMLDOMNode **definitionNode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeTypedValue )(
    IXMLDOMDocument2 * This,
    # [out][retval]
    VARIANT *typedValue)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_nodeTypedValue )(
    IXMLDOMDocument2 * This,
    # [in]
    VARIANT typedValue)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_dataType )(
    IXMLDOMDocument2 * This,
    # [out][retval]
    VARIANT *dataTypeName)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_dataType )(
    IXMLDOMDocument2 * This,
    # [in]
    BSTR dataTypeName)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_xml )(
    IXMLDOMDocument2 * This,
    # [out][retval]
    BSTR *xmlString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *transformNode )(
    IXMLDOMDocument2 * This,
    # [in]
    IXMLDOMNode *stylesheet,
    # [out][retval]
    BSTR *xmlString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *selectNodes )(
    IXMLDOMDocument2 * This,
    # [in]
    BSTR queryString,
    # [out][retval]
    IXMLDOMNodeList **resultList)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *selectSingleNode )(
    IXMLDOMDocument2 * This,
    # [in]
    BSTR queryString,
    # [out][retval]
    IXMLDOMNode **resultNode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parsed )(
    IXMLDOMDocument2 * This,
    # [out][retval]
    VARIANT_BOOL *isParsed)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_namespaceURI )(
    IXMLDOMDocument2 * This,
    # [out][retval]
    BSTR *namespaceURI)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_prefix )(
    IXMLDOMDocument2 * This,
    # [out][retval]
    BSTR *prefixString)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_baseName )(
    IXMLDOMDocument2 * This,
    # [out][retval]
    BSTR *nameString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *transformNodeToObject )(
    IXMLDOMDocument2 * This,
    # [in]
    IXMLDOMNode *stylesheet,
    # [in]
    VARIANT outputObject)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_doctype )(
    IXMLDOMDocument2 * This,
    # [retval][out]
    IXMLDOMDocumentType **documentType)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_implementation )(
    IXMLDOMDocument2 * This,
    # [retval][out]
    IXMLDOMImplementation **impl)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_documentElement )(
    IXMLDOMDocument2 * This,
    # [retval][out]
    IXMLDOMElement **DOMElement)

    # [helpstring][id][propputref]
    HRESULT ( STDMETHODCALLTYPE *putref_documentElement )(
    IXMLDOMDocument2 * This,
    # [in]
    IXMLDOMElement *DOMElement)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *createElement )(
    IXMLDOMDocument2 * This,
    # [in]
    BSTR tagName,
    # [retval][out]
    IXMLDOMElement **element)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *createDocumentFragment )(
    IXMLDOMDocument2 * This,
    # [retval][out]
    IXMLDOMDocumentFragment **docFrag)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *createTextNode )(
    IXMLDOMDocument2 * This,
    # [in]
    BSTR data,
    # [retval][out]
    IXMLDOMText **text)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *createComment )(
    IXMLDOMDocument2 * This,
    # [in]
    BSTR data,
    # [retval][out]
    IXMLDOMComment **comment)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *createCDATASection )(
    IXMLDOMDocument2 * This,
    # [in]
    BSTR data,
    # [retval][out]
    IXMLDOMCDATASection **cdata)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *createProcessingInstruction )(
    IXMLDOMDocument2 * This,
    # [in]
    BSTR target,
    # [in]
    BSTR data,
    # [retval][out]
    IXMLDOMProcessingInstruction **pi)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *createAttribute )(
    IXMLDOMDocument2 * This,
    # [in]
    BSTR name,
    # [retval][out]
    IXMLDOMAttribute **attribute)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *createEntityReference )(
    IXMLDOMDocument2 * This,
    # [in]
    BSTR name,
    # [retval][out]
    IXMLDOMEntityReference **entityRef)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *getElementsByTagName )(
    IXMLDOMDocument2 * This,
    # [in]
    BSTR tagName,
    # [retval][out]
    IXMLDOMNodeList **resultList)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *createNode )(
    IXMLDOMDocument2 * This,
    # [in]
    VARIANT Type,
    # [in]
    BSTR name,
    # [in]
    BSTR namespaceURI,
    # [out][retval]
    IXMLDOMNode **node)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *nodeFromID )(
    IXMLDOMDocument2 * This,
    # [in]
    BSTR idString,
    # [out][retval]
    IXMLDOMNode **node)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *load )(
    IXMLDOMDocument2 * This,
    # [in]
    VARIANT xmlSource,
    # [retval][out]
    VARIANT_BOOL *isSuccessful)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_readyState )(
    IXMLDOMDocument2 * This,
    # [out][retval]
    long *value)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parseError )(
    IXMLDOMDocument2 * This,
    # [out][retval]
    IXMLDOMParseError **errorObj)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_url )(
    IXMLDOMDocument2 * This,
    # [out][retval]
    BSTR *urlString)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_async )(
    IXMLDOMDocument2 * This,
    # [out][retval]
    VARIANT_BOOL *isAsync)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_async )(
    IXMLDOMDocument2 * This,
    # [in]
    VARIANT_BOOL isAsync)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *abort )(
    IXMLDOMDocument2 * This)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *loadXML )(
    IXMLDOMDocument2 * This,
    # [in]
    BSTR bstrXML,
    # [retval][out]
    VARIANT_BOOL *isSuccessful)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *save )(
    IXMLDOMDocument2 * This,
    # [in]
    VARIANT destination)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_validateOnParse )(
    IXMLDOMDocument2 * This,
    # [out][retval]
    VARIANT_BOOL *isValidating)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_validateOnParse )(
    IXMLDOMDocument2 * This,
    # [in]
    VARIANT_BOOL isValidating)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_resolveExternals )(
    IXMLDOMDocument2 * This,
    # [out][retval]
    VARIANT_BOOL *isResolving)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_resolveExternals )(
    IXMLDOMDocument2 * This,
    # [in]
    VARIANT_BOOL isResolving)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_preserveWhiteSpace )(
    IXMLDOMDocument2 * This,
    # [out][retval]
    VARIANT_BOOL *isPreserving)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_preserveWhiteSpace )(
    IXMLDOMDocument2 * This,
    # [in]
    VARIANT_BOOL isPreserving)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_onreadystatechange )(
    IXMLDOMDocument2 * This,
    # [in]
    VARIANT readystatechangeSink)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_ondataavailable )(
    IXMLDOMDocument2 * This,
    # [in]
    VARIANT ondataavailableSink)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_ontransformnode )(
    IXMLDOMDocument2 * This,
    # [in]
    VARIANT ontransformnodeSink)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_namespaces )(
    IXMLDOMDocument2 * This,
    # [retval][out]
    IXMLDOMSchemaCollection **namespaceCollection)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_schemas )(
    IXMLDOMDocument2 * This,
    # [retval][out]
    VARIANT *otherCollection)

    # [helpstring][id][propputref]
    HRESULT ( STDMETHODCALLTYPE *putref_schemas )(
    IXMLDOMDocument2 * This,
    # [in]
    VARIANT otherCollection)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *validate )(
    IXMLDOMDocument2 * This,
    # [out][retval]
    IXMLDOMParseError **errorObj)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *setProperty )(
    IXMLDOMDocument2 * This,
    # [in]
    BSTR name,
    # [in]
    VARIANT value)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *getProperty )(
    IXMLDOMDocument2 * This,
    # [in]
    BSTR name,
    # [retval][out]
    VARIANT *value)

    END_INTERFACE

IXMLDOMDocument2: "interface" = None
    CONST_VTBL struct IXMLDOMDocument2Vtbl *lpVtbl



# #ifdef COBJMACROS


IXMLDOMDocument2_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLDOMDocument2_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLDOMDocument2_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLDOMDocument2_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IXMLDOMDocument2_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IXMLDOMDocument2_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IXMLDOMDocument2_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IXMLDOMDocument2_get_nodeName = lambda This,name: None
(This).lpVtbl . get_nodeName(This,name)

IXMLDOMDocument2_get_nodeValue = lambda This,value: None
(This).lpVtbl . get_nodeValue(This,value)

IXMLDOMDocument2_put_nodeValue = lambda This,value: None
(This).lpVtbl . put_nodeValue(This,value)

IXMLDOMDocument2_get_nodeType = lambda This,type: None
(This).lpVtbl . get_nodeType(This,type)

IXMLDOMDocument2_get_parentNode = lambda This,parent: None
(This).lpVtbl . get_parentNode(This,parent)

IXMLDOMDocument2_get_childNodes = lambda This,childList: None
(This).lpVtbl . get_childNodes(This,childList)

IXMLDOMDocument2_get_firstChild = lambda This,firstChild: None
(This).lpVtbl . get_firstChild(This,firstChild)

IXMLDOMDocument2_get_lastChild = lambda This,lastChild: None
(This).lpVtbl . get_lastChild(This,lastChild)

IXMLDOMDocument2_get_previousSibling = lambda This,previousSibling: None
(This).lpVtbl . get_previousSibling(This,previousSibling)

IXMLDOMDocument2_get_nextSibling = lambda This,nextSibling: None
(This).lpVtbl . get_nextSibling(This,nextSibling)

IXMLDOMDocument2_get_attributes = lambda This,attributeMap: None
(This).lpVtbl . get_attributes(This,attributeMap)

IXMLDOMDocument2_insertBefore = lambda This,newChild,refChild,outNewChild: None
(This).lpVtbl . insertBefore(This,newChild,refChild,outNewChild)

IXMLDOMDocument2_replaceChild = lambda This,newChild,oldChild,outOldChild: None
(This).lpVtbl . replaceChild(This,newChild,oldChild,outOldChild)

IXMLDOMDocument2_removeChild = lambda This,childNode,oldChild: None
(This).lpVtbl . removeChild(This,childNode,oldChild)

IXMLDOMDocument2_appendChild = lambda This,newChild,outNewChild: None
(This).lpVtbl . appendChild(This,newChild,outNewChild)

IXMLDOMDocument2_hasChildNodes = lambda This,hasChild: None
(This).lpVtbl . hasChildNodes(This,hasChild)

IXMLDOMDocument2_get_ownerDocument = lambda This,DOMDocument: None
(This).lpVtbl . get_ownerDocument(This,DOMDocument)

IXMLDOMDocument2_cloneNode = lambda This,deep,cloneRoot: None
(This).lpVtbl . cloneNode(This,deep,cloneRoot)

IXMLDOMDocument2_get_nodeTypeString = lambda This,nodeType: None
(This).lpVtbl . get_nodeTypeString(This,nodeType)

IXMLDOMDocument2_get_text = lambda This,text: None
(This).lpVtbl . get_text(This,text)

IXMLDOMDocument2_put_text = lambda This,text: None
(This).lpVtbl . put_text(This,text)

IXMLDOMDocument2_get_specified = lambda This,isSpecified: None
(This).lpVtbl . get_specified(This,isSpecified)

IXMLDOMDocument2_get_definition = lambda This,definitionNode: None
(This).lpVtbl . get_definition(This,definitionNode)

IXMLDOMDocument2_get_nodeTypedValue = lambda This,typedValue: None
(This).lpVtbl . get_nodeTypedValue(This,typedValue)

IXMLDOMDocument2_put_nodeTypedValue = lambda This,typedValue: None
(This).lpVtbl . put_nodeTypedValue(This,typedValue)

IXMLDOMDocument2_get_dataType = lambda This,dataTypeName: None
(This).lpVtbl . get_dataType(This,dataTypeName)

IXMLDOMDocument2_put_dataType = lambda This,dataTypeName: None
(This).lpVtbl . put_dataType(This,dataTypeName)

IXMLDOMDocument2_get_xml = lambda This,xmlString: None
(This).lpVtbl . get_xml(This,xmlString)

IXMLDOMDocument2_transformNode = lambda This,stylesheet,xmlString: None
(This).lpVtbl . transformNode(This,stylesheet,xmlString)

IXMLDOMDocument2_selectNodes = lambda This,queryString,resultList: None
(This).lpVtbl . selectNodes(This,queryString,resultList)

IXMLDOMDocument2_selectSingleNode = lambda This,queryString,resultNode: None
(This).lpVtbl . selectSingleNode(This,queryString,resultNode)

IXMLDOMDocument2_get_parsed = lambda This,isParsed: None
(This).lpVtbl . get_parsed(This,isParsed)

IXMLDOMDocument2_get_namespaceURI = lambda This,namespaceURI: None
(This).lpVtbl . get_namespaceURI(This,namespaceURI)

IXMLDOMDocument2_get_prefix = lambda This,prefixString: None
(This).lpVtbl . get_prefix(This,prefixString)

IXMLDOMDocument2_get_baseName = lambda This,nameString: None
(This).lpVtbl . get_baseName(This,nameString)

IXMLDOMDocument2_transformNodeToObject = lambda This,stylesheet,outputObject: None
(This).lpVtbl . transformNodeToObject(This,stylesheet,outputObject)


IXMLDOMDocument2_get_doctype = lambda This,documentType: None
(This).lpVtbl . get_doctype(This,documentType)

IXMLDOMDocument2_get_implementation = lambda This,impl: None
(This).lpVtbl . get_implementation(This,impl)

IXMLDOMDocument2_get_documentElement = lambda This,DOMElement: None
(This).lpVtbl . get_documentElement(This,DOMElement)

IXMLDOMDocument2_putref_documentElement = lambda This,DOMElement: None
(This).lpVtbl . putref_documentElement(This,DOMElement)

IXMLDOMDocument2_createElement = lambda This,tagName,element: None
(This).lpVtbl . createElement(This,tagName,element)

IXMLDOMDocument2_createDocumentFragment = lambda This,docFrag: None
(This).lpVtbl . createDocumentFragment(This,docFrag)

IXMLDOMDocument2_createTextNode = lambda This,data,text: None
(This).lpVtbl . createTextNode(This,data,text)

IXMLDOMDocument2_createComment = lambda This,data,comment: None
(This).lpVtbl . createComment(This,data,comment)

IXMLDOMDocument2_createCDATASection = lambda This,data,cdata: None
(This).lpVtbl . createCDATASection(This,data,cdata)

IXMLDOMDocument2_createProcessingInstruction = lambda This,target,data,pi: None
(This).lpVtbl . createProcessingInstruction(This,target,data,pi)

IXMLDOMDocument2_createAttribute = lambda This,name,attribute: None
(This).lpVtbl . createAttribute(This,name,attribute)

IXMLDOMDocument2_createEntityReference = lambda This,name,entityRef: None
(This).lpVtbl . createEntityReference(This,name,entityRef)

IXMLDOMDocument2_getElementsByTagName = lambda This,tagName,resultList: None
(This).lpVtbl . getElementsByTagName(This,tagName,resultList)

IXMLDOMDocument2_createNode = lambda This,Type,name,namespaceURI,node: None
(This).lpVtbl . createNode(This,Type,name,namespaceURI,node)

IXMLDOMDocument2_nodeFromID = lambda This,idString,node: None
(This).lpVtbl . nodeFromID(This,idString,node)

IXMLDOMDocument2_load = lambda This,xmlSource,isSuccessful: None
(This).lpVtbl . load(This,xmlSource,isSuccessful)

IXMLDOMDocument2_get_readyState = lambda This,value: None
(This).lpVtbl . get_readyState(This,value)

IXMLDOMDocument2_get_parseError = lambda This,errorObj: None
(This).lpVtbl . get_parseError(This,errorObj)

IXMLDOMDocument2_get_url = lambda This,urlString: None
(This).lpVtbl . get_url(This,urlString)

IXMLDOMDocument2_get_async = lambda This,isAsync: None
(This).lpVtbl . get_async(This,isAsync)

IXMLDOMDocument2_put_async = lambda This,isAsync: None
(This).lpVtbl . put_async(This,isAsync)

IXMLDOMDocument2_abort = lambda This: None
(This).lpVtbl . abort(This)

IXMLDOMDocument2_loadXML = lambda This,bstrXML,isSuccessful: None
(This).lpVtbl . loadXML(This,bstrXML,isSuccessful)

IXMLDOMDocument2_save = lambda This,destination: None
(This).lpVtbl . save(This,destination)

IXMLDOMDocument2_get_validateOnParse = lambda This,isValidating: None
(This).lpVtbl . get_validateOnParse(This,isValidating)

IXMLDOMDocument2_put_validateOnParse = lambda This,isValidating: None
(This).lpVtbl . put_validateOnParse(This,isValidating)

IXMLDOMDocument2_get_resolveExternals = lambda This,isResolving: None
(This).lpVtbl . get_resolveExternals(This,isResolving)

IXMLDOMDocument2_put_resolveExternals = lambda This,isResolving: None
(This).lpVtbl . put_resolveExternals(This,isResolving)

IXMLDOMDocument2_get_preserveWhiteSpace = lambda This,isPreserving: None
(This).lpVtbl . get_preserveWhiteSpace(This,isPreserving)

IXMLDOMDocument2_put_preserveWhiteSpace = lambda This,isPreserving: None
(This).lpVtbl . put_preserveWhiteSpace(This,isPreserving)

IXMLDOMDocument2_put_onreadystatechange = lambda This,readystatechangeSink: None
(This).lpVtbl . put_onreadystatechange(This,readystatechangeSink)

IXMLDOMDocument2_put_ondataavailable = lambda This,ondataavailableSink: None
(This).lpVtbl . put_ondataavailable(This,ondataavailableSink)

IXMLDOMDocument2_put_ontransformnode = lambda This,ontransformnodeSink: None
(This).lpVtbl . put_ontransformnode(This,ontransformnodeSink)


IXMLDOMDocument2_get_namespaces = lambda This,namespaceCollection: None
(This).lpVtbl . get_namespaces(This,namespaceCollection)

IXMLDOMDocument2_get_schemas = lambda This,otherCollection: None
(This).lpVtbl . get_schemas(This,otherCollection)

IXMLDOMDocument2_putref_schemas = lambda This,otherCollection: None
(This).lpVtbl . putref_schemas(This,otherCollection)

IXMLDOMDocument2_validate = lambda This,errorObj: None
(This).lpVtbl . validate(This,errorObj)

IXMLDOMDocument2_setProperty = lambda This,name,value: None
(This).lpVtbl . setProperty(This,name,value)

IXMLDOMDocument2_getProperty = lambda This,name,value: None
(This).lpVtbl . getProperty(This,name,value)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument2_get_namespaces_Proxy(
IXMLDOMDocument2 * This,
# [retval][out]
IXMLDOMSchemaCollection **namespaceCollection)


def IXMLDOMDocument2_get_namespaces_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument2_get_schemas_Proxy(
IXMLDOMDocument2 * This,
# [retval][out]
VARIANT *otherCollection)


def IXMLDOMDocument2_get_schemas_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propputref]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument2_putref_schemas_Proxy(
IXMLDOMDocument2 * This,
# [in]
VARIANT otherCollection)


def IXMLDOMDocument2_putref_schemas_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument2_validate_Proxy(
IXMLDOMDocument2 * This,
# [out][retval]
IXMLDOMParseError **errorObj)


def IXMLDOMDocument2_validate_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument2_setProperty_Proxy(
IXMLDOMDocument2 * This,
# [in]
BSTR name,
# [in]
VARIANT value)


def IXMLDOMDocument2_setProperty_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMDocument2_getProperty_Proxy(
IXMLDOMDocument2 * This,
# [in]
BSTR name,
# [retval][out]
VARIANT *value)


def IXMLDOMDocument2_getProperty_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXMLDOMDocument2_INTERFACE_DEFINED__ */


# #ifndef __IXMLDOMNodeList_INTERFACE_DEFINED__
__IXMLDOMNodeList_INTERFACE_DEFINED__ = True

# interface IXMLDOMNodeList
# [unique][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_IXMLDOMNodeList

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(C04F983E60):
    IXMLDOMNodeList : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_item( /* [in] */ long index, /* [retval][out] */ IXMLDOMNode **listItem) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_length( /* [retval][out] */ long *listLength) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE nextNode( /* [retval][out] */ IXMLDOMNode **nextItem) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE reset( void) = 0

    virtual /* [id][hidden][restricted][propget] */ HRESULT STDMETHODCALLTYPE get__newEnum( /* [out][retval] */ IUnknown **ppUnk) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLDOMNodeListVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IXMLDOMNodeList * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_item )(
    IXMLDOMNodeList * This,
    # [in]
    long index,
    # [retval][out]
    IXMLDOMNode **listItem)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_length )(
    IXMLDOMNodeList * This,
    # [retval][out]
    long *listLength)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *nextNode )(
    IXMLDOMNodeList * This,
    # [retval][out]
    IXMLDOMNode **nextItem)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *reset )(
    IXMLDOMNodeList * This)

    # [id][hidden][restricted][propget]
    HRESULT ( STDMETHODCALLTYPE *get__newEnum )(
    IXMLDOMNodeList * This,
    # [out][retval]
    IUnknown **ppUnk)

    END_INTERFACE

IXMLDOMNodeList: "interface" = None
    CONST_VTBL struct IXMLDOMNodeListVtbl *lpVtbl



# #ifdef COBJMACROS


IXMLDOMNodeList_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLDOMNodeList_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLDOMNodeList_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLDOMNodeList_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IXMLDOMNodeList_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IXMLDOMNodeList_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IXMLDOMNodeList_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IXMLDOMNodeList_get_item = lambda This,index,listItem: None
(This).lpVtbl . get_item(This,index,listItem)

IXMLDOMNodeList_get_length = lambda This,listLength: None
(This).lpVtbl . get_length(This,listLength)

IXMLDOMNodeList_nextNode = lambda This,nextItem: None
(This).lpVtbl . nextNode(This,nextItem)

IXMLDOMNodeList_reset = lambda This: None
(This).lpVtbl . reset(This)

IXMLDOMNodeList_get__newEnum = lambda This,ppUnk: None
(This).lpVtbl . get__newEnum(This,ppUnk)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMNodeList_get_item_Proxy(
IXMLDOMNodeList * This,
# [in]
long index,
# [retval][out]
IXMLDOMNode **listItem)


def IXMLDOMNodeList_get_item_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMNodeList_get_length_Proxy(
IXMLDOMNodeList * This,
# [retval][out]
long *listLength)


def IXMLDOMNodeList_get_length_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMNodeList_nextNode_Proxy(
IXMLDOMNodeList * This,
# [retval][out]
IXMLDOMNode **nextItem)


def IXMLDOMNodeList_nextNode_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMNodeList_reset_Proxy(
IXMLDOMNodeList * This)


def IXMLDOMNodeList_reset_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id][hidden][restricted][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMNodeList_get__newEnum_Proxy(
IXMLDOMNodeList * This,
# [out][retval]
IUnknown **ppUnk)


def IXMLDOMNodeList_get__newEnum_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXMLDOMNodeList_INTERFACE_DEFINED__ */


# #ifndef __IXMLDOMNamedNodeMap_INTERFACE_DEFINED__
__IXMLDOMNamedNodeMap_INTERFACE_DEFINED__ = True

# interface IXMLDOMNamedNodeMap
# [unique][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_IXMLDOMNamedNodeMap

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(C04F983E60):
    IXMLDOMNamedNodeMap : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE getNamedItem( /* [in] */ BSTR name, /* [retval][out] */ IXMLDOMNode **namedItem) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE setNamedItem( /* [in] */ IXMLDOMNode *newItem, /* [retval][out] */ IXMLDOMNode **nameItem) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE removeNamedItem( /* [in] */ BSTR name, /* [retval][out] */ IXMLDOMNode **namedItem) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_item( /* [in] */ long index, /* [retval][out] */ IXMLDOMNode **listItem) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_length( /* [retval][out] */ long *listLength) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE getQualifiedItem( /* [in] */ BSTR baseName, /* [in] */ BSTR namespaceURI, /* [retval][out] */ IXMLDOMNode **qualifiedItem) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE removeQualifiedItem( /* [in] */ BSTR baseName, /* [in] */ BSTR namespaceURI, /* [retval][out] */ IXMLDOMNode **qualifiedItem) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE nextNode( /* [retval][out] */ IXMLDOMNode **nextItem) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE reset( void) = 0

    virtual /* [id][hidden][restricted][propget] */ HRESULT STDMETHODCALLTYPE get__newEnum( /* [out][retval] */ IUnknown **ppUnk) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLDOMNamedNodeMapVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IXMLDOMNamedNodeMap * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *getNamedItem )(
    IXMLDOMNamedNodeMap * This,
    # [in]
    BSTR name,
    # [retval][out]
    IXMLDOMNode **namedItem)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *setNamedItem )(
    IXMLDOMNamedNodeMap * This,
    # [in]
    IXMLDOMNode *newItem,
    # [retval][out]
    IXMLDOMNode **nameItem)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *removeNamedItem )(
    IXMLDOMNamedNodeMap * This,
    # [in]
    BSTR name,
    # [retval][out]
    IXMLDOMNode **namedItem)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_item )(
    IXMLDOMNamedNodeMap * This,
    # [in]
    long index,
    # [retval][out]
    IXMLDOMNode **listItem)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_length )(
    IXMLDOMNamedNodeMap * This,
    # [retval][out]
    long *listLength)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *getQualifiedItem )(
    IXMLDOMNamedNodeMap * This,
    # [in]
    BSTR baseName,
    # [in]
    BSTR namespaceURI,
    # [retval][out]
    IXMLDOMNode **qualifiedItem)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *removeQualifiedItem )(
    IXMLDOMNamedNodeMap * This,
    # [in]
    BSTR baseName,
    # [in]
    BSTR namespaceURI,
    # [retval][out]
    IXMLDOMNode **qualifiedItem)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *nextNode )(
    IXMLDOMNamedNodeMap * This,
    # [retval][out]
    IXMLDOMNode **nextItem)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *reset )(
    IXMLDOMNamedNodeMap * This)

    # [id][hidden][restricted][propget]
    HRESULT ( STDMETHODCALLTYPE *get__newEnum )(
    IXMLDOMNamedNodeMap * This,
    # [out][retval]
    IUnknown **ppUnk)

    END_INTERFACE

IXMLDOMNamedNodeMap: "interface" = None
    CONST_VTBL struct IXMLDOMNamedNodeMapVtbl *lpVtbl



# #ifdef COBJMACROS


IXMLDOMNamedNodeMap_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLDOMNamedNodeMap_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLDOMNamedNodeMap_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLDOMNamedNodeMap_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IXMLDOMNamedNodeMap_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IXMLDOMNamedNodeMap_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IXMLDOMNamedNodeMap_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IXMLDOMNamedNodeMap_getNamedItem = lambda This,name,namedItem: None
(This).lpVtbl . getNamedItem(This,name,namedItem)

IXMLDOMNamedNodeMap_setNamedItem = lambda This,newItem,nameItem: None
(This).lpVtbl . setNamedItem(This,newItem,nameItem)

IXMLDOMNamedNodeMap_removeNamedItem = lambda This,name,namedItem: None
(This).lpVtbl . removeNamedItem(This,name,namedItem)

IXMLDOMNamedNodeMap_get_item = lambda This,index,listItem: None
(This).lpVtbl . get_item(This,index,listItem)

IXMLDOMNamedNodeMap_get_length = lambda This,listLength: None
(This).lpVtbl . get_length(This,listLength)

IXMLDOMNamedNodeMap_getQualifiedItem = lambda This,baseName,namespaceURI,qualifiedItem: None
(This).lpVtbl . getQualifiedItem(This,baseName,namespaceURI,qualifiedItem)

IXMLDOMNamedNodeMap_removeQualifiedItem = lambda This,baseName,namespaceURI,qualifiedItem: None
(This).lpVtbl . removeQualifiedItem(This,baseName,namespaceURI,qualifiedItem)

IXMLDOMNamedNodeMap_nextNode = lambda This,nextItem: None
(This).lpVtbl . nextNode(This,nextItem)

IXMLDOMNamedNodeMap_reset = lambda This: None
(This).lpVtbl . reset(This)

IXMLDOMNamedNodeMap_get__newEnum = lambda This,ppUnk: None
(This).lpVtbl . get__newEnum(This,ppUnk)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMNamedNodeMap_getNamedItem_Proxy(
IXMLDOMNamedNodeMap * This,
# [in]
BSTR name,
# [retval][out]
IXMLDOMNode **namedItem)


def IXMLDOMNamedNodeMap_getNamedItem_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMNamedNodeMap_setNamedItem_Proxy(
IXMLDOMNamedNodeMap * This,
# [in]
IXMLDOMNode *newItem,
# [retval][out]
IXMLDOMNode **nameItem)


def IXMLDOMNamedNodeMap_setNamedItem_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMNamedNodeMap_removeNamedItem_Proxy(
IXMLDOMNamedNodeMap * This,
# [in]
BSTR name,
# [retval][out]
IXMLDOMNode **namedItem)


def IXMLDOMNamedNodeMap_removeNamedItem_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMNamedNodeMap_get_item_Proxy(
IXMLDOMNamedNodeMap * This,
# [in]
long index,
# [retval][out]
IXMLDOMNode **listItem)


def IXMLDOMNamedNodeMap_get_item_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMNamedNodeMap_get_length_Proxy(
IXMLDOMNamedNodeMap * This,
# [retval][out]
long *listLength)


def IXMLDOMNamedNodeMap_get_length_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMNamedNodeMap_getQualifiedItem_Proxy(
IXMLDOMNamedNodeMap * This,
# [in]
BSTR baseName,
# [in]
BSTR namespaceURI,
# [retval][out]
IXMLDOMNode **qualifiedItem)


def IXMLDOMNamedNodeMap_getQualifiedItem_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMNamedNodeMap_removeQualifiedItem_Proxy(
IXMLDOMNamedNodeMap * This,
# [in]
BSTR baseName,
# [in]
BSTR namespaceURI,
# [retval][out]
IXMLDOMNode **qualifiedItem)


def IXMLDOMNamedNodeMap_removeQualifiedItem_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMNamedNodeMap_nextNode_Proxy(
IXMLDOMNamedNodeMap * This,
# [retval][out]
IXMLDOMNode **nextItem)


def IXMLDOMNamedNodeMap_nextNode_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMNamedNodeMap_reset_Proxy(
IXMLDOMNamedNodeMap * This)


def IXMLDOMNamedNodeMap_reset_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id][hidden][restricted][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMNamedNodeMap_get__newEnum_Proxy(
IXMLDOMNamedNodeMap * This,
# [out][retval]
IUnknown **ppUnk)


def IXMLDOMNamedNodeMap_get__newEnum_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXMLDOMNamedNodeMap_INTERFACE_DEFINED__ */


# #ifndef __IXMLDOMCharacterData_INTERFACE_DEFINED__
__IXMLDOMCharacterData_INTERFACE_DEFINED__ = True

# interface IXMLDOMCharacterData
# [unique][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_IXMLDOMCharacterData

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(C04F983E60):
    IXMLDOMCharacterData : public IXMLDOMNode
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_data( /* [retval][out] */ BSTR *data) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_data( /* [in] */ BSTR data) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_length( /* [retval][out] */ long *dataLength) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE substringData( /* [in] */ long offset, /* [in] */ long count, /* [retval][out] */ BSTR *data) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE appendData( /* [in] */ BSTR data) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE insertData( /* [in] */ long offset, /* [in] */ BSTR data) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE deleteData( /* [in] */ long offset, /* [in] */ long count) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE replaceData( /* [in] */ long offset, /* [in] */ long count, /* [in] */ BSTR data) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLDOMCharacterDataVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IXMLDOMCharacterData * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeName )(
    IXMLDOMCharacterData * This,
    # [retval][out]
    BSTR *name)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeValue )(
    IXMLDOMCharacterData * This,
    # [retval][out]
    VARIANT *value)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_nodeValue )(
    IXMLDOMCharacterData * This,
    # [in]
    VARIANT value)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeType )(
    IXMLDOMCharacterData * This,
    # [retval][out]
    DOMNodeType *type)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parentNode )(
    IXMLDOMCharacterData * This,
    # [retval][out]
    IXMLDOMNode **parent)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_childNodes )(
    IXMLDOMCharacterData * This,
    # [retval][out]
    IXMLDOMNodeList **childList)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_firstChild )(
    IXMLDOMCharacterData * This,
    # [retval][out]
    IXMLDOMNode **firstChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_lastChild )(
    IXMLDOMCharacterData * This,
    # [retval][out]
    IXMLDOMNode **lastChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_previousSibling )(
    IXMLDOMCharacterData * This,
    # [retval][out]
    IXMLDOMNode **previousSibling)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nextSibling )(
    IXMLDOMCharacterData * This,
    # [retval][out]
    IXMLDOMNode **nextSibling)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_attributes )(
    IXMLDOMCharacterData * This,
    # [retval][out]
    IXMLDOMNamedNodeMap **attributeMap)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *insertBefore )(
    IXMLDOMCharacterData * This,
    # [in]
    IXMLDOMNode *newChild,
    # [in]
    VARIANT refChild,
    # [retval][out]
    IXMLDOMNode **outNewChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *replaceChild )(
    IXMLDOMCharacterData * This,
    # [in]
    IXMLDOMNode *newChild,
    # [in]
    IXMLDOMNode *oldChild,
    # [retval][out]
    IXMLDOMNode **outOldChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *removeChild )(
    IXMLDOMCharacterData * This,
    # [in]
    IXMLDOMNode *childNode,
    # [retval][out]
    IXMLDOMNode **oldChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *appendChild )(
    IXMLDOMCharacterData * This,
    # [in]
    IXMLDOMNode *newChild,
    # [retval][out]
    IXMLDOMNode **outNewChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *hasChildNodes )(
    IXMLDOMCharacterData * This,
    # [retval][out]
    VARIANT_BOOL *hasChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_ownerDocument )(
    IXMLDOMCharacterData * This,
    # [retval][out]
    IXMLDOMDocument **DOMDocument)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *cloneNode )(
    IXMLDOMCharacterData * This,
    # [in]
    VARIANT_BOOL deep,
    # [retval][out]
    IXMLDOMNode **cloneRoot)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeTypeString )(
    IXMLDOMCharacterData * This,
    # [out][retval]
    BSTR *nodeType)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_text )(
    IXMLDOMCharacterData * This,
    # [out][retval]
    BSTR *text)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_text )(
    IXMLDOMCharacterData * This,
    # [in]
    BSTR text)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_specified )(
    IXMLDOMCharacterData * This,
    # [retval][out]
    VARIANT_BOOL *isSpecified)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_definition )(
    IXMLDOMCharacterData * This,
    # [out][retval]
    IXMLDOMNode **definitionNode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeTypedValue )(
    IXMLDOMCharacterData * This,
    # [out][retval]
    VARIANT *typedValue)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_nodeTypedValue )(
    IXMLDOMCharacterData * This,
    # [in]
    VARIANT typedValue)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_dataType )(
    IXMLDOMCharacterData * This,
    # [out][retval]
    VARIANT *dataTypeName)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_dataType )(
    IXMLDOMCharacterData * This,
    # [in]
    BSTR dataTypeName)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_xml )(
    IXMLDOMCharacterData * This,
    # [out][retval]
    BSTR *xmlString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *transformNode )(
    IXMLDOMCharacterData * This,
    # [in]
    IXMLDOMNode *stylesheet,
    # [out][retval]
    BSTR *xmlString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *selectNodes )(
    IXMLDOMCharacterData * This,
    # [in]
    BSTR queryString,
    # [out][retval]
    IXMLDOMNodeList **resultList)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *selectSingleNode )(
    IXMLDOMCharacterData * This,
    # [in]
    BSTR queryString,
    # [out][retval]
    IXMLDOMNode **resultNode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parsed )(
    IXMLDOMCharacterData * This,
    # [out][retval]
    VARIANT_BOOL *isParsed)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_namespaceURI )(
    IXMLDOMCharacterData * This,
    # [out][retval]
    BSTR *namespaceURI)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_prefix )(
    IXMLDOMCharacterData * This,
    # [out][retval]
    BSTR *prefixString)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_baseName )(
    IXMLDOMCharacterData * This,
    # [out][retval]
    BSTR *nameString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *transformNodeToObject )(
    IXMLDOMCharacterData * This,
    # [in]
    IXMLDOMNode *stylesheet,
    # [in]
    VARIANT outputObject)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_data )(
    IXMLDOMCharacterData * This,
    # [retval][out]
    BSTR *data)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_data )(
    IXMLDOMCharacterData * This,
    # [in]
    BSTR data)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_length )(
    IXMLDOMCharacterData * This,
    # [retval][out]
    long *dataLength)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *substringData )(
    IXMLDOMCharacterData * This,
    # [in]
    long offset,
    # [in]
    long count,
    # [retval][out]
    BSTR *data)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *appendData )(
    IXMLDOMCharacterData * This,
    # [in]
    BSTR data)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *insertData )(
    IXMLDOMCharacterData * This,
    # [in]
    long offset,
    # [in]
    BSTR data)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *deleteData )(
    IXMLDOMCharacterData * This,
    # [in]
    long offset,
    # [in]
    long count)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *replaceData )(
    IXMLDOMCharacterData * This,
    # [in]
    long offset,
    # [in]
    long count,
    # [in]
    BSTR data)

    END_INTERFACE

IXMLDOMCharacterData: "interface" = None
    CONST_VTBL struct IXMLDOMCharacterDataVtbl *lpVtbl



# #ifdef COBJMACROS


IXMLDOMCharacterData_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLDOMCharacterData_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLDOMCharacterData_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLDOMCharacterData_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IXMLDOMCharacterData_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IXMLDOMCharacterData_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IXMLDOMCharacterData_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IXMLDOMCharacterData_get_nodeName = lambda This,name: None
(This).lpVtbl . get_nodeName(This,name)

IXMLDOMCharacterData_get_nodeValue = lambda This,value: None
(This).lpVtbl . get_nodeValue(This,value)

IXMLDOMCharacterData_put_nodeValue = lambda This,value: None
(This).lpVtbl . put_nodeValue(This,value)

IXMLDOMCharacterData_get_nodeType = lambda This,type: None
(This).lpVtbl . get_nodeType(This,type)

IXMLDOMCharacterData_get_parentNode = lambda This,parent: None
(This).lpVtbl . get_parentNode(This,parent)

IXMLDOMCharacterData_get_childNodes = lambda This,childList: None
(This).lpVtbl . get_childNodes(This,childList)

IXMLDOMCharacterData_get_firstChild = lambda This,firstChild: None
(This).lpVtbl . get_firstChild(This,firstChild)

IXMLDOMCharacterData_get_lastChild = lambda This,lastChild: None
(This).lpVtbl . get_lastChild(This,lastChild)

IXMLDOMCharacterData_get_previousSibling = lambda This,previousSibling: None
(This).lpVtbl . get_previousSibling(This,previousSibling)

IXMLDOMCharacterData_get_nextSibling = lambda This,nextSibling: None
(This).lpVtbl . get_nextSibling(This,nextSibling)

IXMLDOMCharacterData_get_attributes = lambda This,attributeMap: None
(This).lpVtbl . get_attributes(This,attributeMap)

IXMLDOMCharacterData_insertBefore = lambda This,newChild,refChild,outNewChild: None
(This).lpVtbl . insertBefore(This,newChild,refChild,outNewChild)

IXMLDOMCharacterData_replaceChild = lambda This,newChild,oldChild,outOldChild: None
(This).lpVtbl . replaceChild(This,newChild,oldChild,outOldChild)

IXMLDOMCharacterData_removeChild = lambda This,childNode,oldChild: None
(This).lpVtbl . removeChild(This,childNode,oldChild)

IXMLDOMCharacterData_appendChild = lambda This,newChild,outNewChild: None
(This).lpVtbl . appendChild(This,newChild,outNewChild)

IXMLDOMCharacterData_hasChildNodes = lambda This,hasChild: None
(This).lpVtbl . hasChildNodes(This,hasChild)

IXMLDOMCharacterData_get_ownerDocument = lambda This,DOMDocument: None
(This).lpVtbl . get_ownerDocument(This,DOMDocument)

IXMLDOMCharacterData_cloneNode = lambda This,deep,cloneRoot: None
(This).lpVtbl . cloneNode(This,deep,cloneRoot)

IXMLDOMCharacterData_get_nodeTypeString = lambda This,nodeType: None
(This).lpVtbl . get_nodeTypeString(This,nodeType)

IXMLDOMCharacterData_get_text = lambda This,text: None
(This).lpVtbl . get_text(This,text)

IXMLDOMCharacterData_put_text = lambda This,text: None
(This).lpVtbl . put_text(This,text)

IXMLDOMCharacterData_get_specified = lambda This,isSpecified: None
(This).lpVtbl . get_specified(This,isSpecified)

IXMLDOMCharacterData_get_definition = lambda This,definitionNode: None
(This).lpVtbl . get_definition(This,definitionNode)

IXMLDOMCharacterData_get_nodeTypedValue = lambda This,typedValue: None
(This).lpVtbl . get_nodeTypedValue(This,typedValue)

IXMLDOMCharacterData_put_nodeTypedValue = lambda This,typedValue: None
(This).lpVtbl . put_nodeTypedValue(This,typedValue)

IXMLDOMCharacterData_get_dataType = lambda This,dataTypeName: None
(This).lpVtbl . get_dataType(This,dataTypeName)

IXMLDOMCharacterData_put_dataType = lambda This,dataTypeName: None
(This).lpVtbl . put_dataType(This,dataTypeName)

IXMLDOMCharacterData_get_xml = lambda This,xmlString: None
(This).lpVtbl . get_xml(This,xmlString)

IXMLDOMCharacterData_transformNode = lambda This,stylesheet,xmlString: None
(This).lpVtbl . transformNode(This,stylesheet,xmlString)

IXMLDOMCharacterData_selectNodes = lambda This,queryString,resultList: None
(This).lpVtbl . selectNodes(This,queryString,resultList)

IXMLDOMCharacterData_selectSingleNode = lambda This,queryString,resultNode: None
(This).lpVtbl . selectSingleNode(This,queryString,resultNode)

IXMLDOMCharacterData_get_parsed = lambda This,isParsed: None
(This).lpVtbl . get_parsed(This,isParsed)

IXMLDOMCharacterData_get_namespaceURI = lambda This,namespaceURI: None
(This).lpVtbl . get_namespaceURI(This,namespaceURI)

IXMLDOMCharacterData_get_prefix = lambda This,prefixString: None
(This).lpVtbl . get_prefix(This,prefixString)

IXMLDOMCharacterData_get_baseName = lambda This,nameString: None
(This).lpVtbl . get_baseName(This,nameString)

IXMLDOMCharacterData_transformNodeToObject = lambda This,stylesheet,outputObject: None
(This).lpVtbl . transformNodeToObject(This,stylesheet,outputObject)


IXMLDOMCharacterData_get_data = lambda This,data: None
(This).lpVtbl . get_data(This,data)

IXMLDOMCharacterData_put_data = lambda This,data: None
(This).lpVtbl . put_data(This,data)

IXMLDOMCharacterData_get_length = lambda This,dataLength: None
(This).lpVtbl . get_length(This,dataLength)

IXMLDOMCharacterData_substringData = lambda This,offset,count,data: None
(This).lpVtbl . substringData(This,offset,count,data)

IXMLDOMCharacterData_appendData = lambda This,data: None
(This).lpVtbl . appendData(This,data)

IXMLDOMCharacterData_insertData = lambda This,offset,data: None
(This).lpVtbl . insertData(This,offset,data)

IXMLDOMCharacterData_deleteData = lambda This,offset,count: None
(This).lpVtbl . deleteData(This,offset,count)

IXMLDOMCharacterData_replaceData = lambda This,offset,count,data: None
(This).lpVtbl . replaceData(This,offset,count,data)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMCharacterData_get_data_Proxy(
IXMLDOMCharacterData * This,
# [retval][out]
BSTR *data)


def IXMLDOMCharacterData_get_data_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IXMLDOMCharacterData_put_data_Proxy(
IXMLDOMCharacterData * This,
# [in]
BSTR data)


def IXMLDOMCharacterData_put_data_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMCharacterData_get_length_Proxy(
IXMLDOMCharacterData * This,
# [retval][out]
long *dataLength)


def IXMLDOMCharacterData_get_length_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMCharacterData_substringData_Proxy(
IXMLDOMCharacterData * This,
# [in]
long offset,
# [in]
long count,
# [retval][out]
BSTR *data)


def IXMLDOMCharacterData_substringData_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMCharacterData_appendData_Proxy(
IXMLDOMCharacterData * This,
# [in]
BSTR data)


def IXMLDOMCharacterData_appendData_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMCharacterData_insertData_Proxy(
IXMLDOMCharacterData * This,
# [in]
long offset,
# [in]
BSTR data)


def IXMLDOMCharacterData_insertData_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMCharacterData_deleteData_Proxy(
IXMLDOMCharacterData * This,
# [in]
long offset,
# [in]
long count)


def IXMLDOMCharacterData_deleteData_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMCharacterData_replaceData_Proxy(
IXMLDOMCharacterData * This,
# [in]
long offset,
# [in]
long count,
# [in]
BSTR data)


def IXMLDOMCharacterData_replaceData_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXMLDOMCharacterData_INTERFACE_DEFINED__ */


# #ifndef __IXMLDOMAttribute_INTERFACE_DEFINED__
__IXMLDOMAttribute_INTERFACE_DEFINED__ = True

# interface IXMLDOMAttribute
# [unique][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_IXMLDOMAttribute

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(C04F983E60):
    IXMLDOMAttribute : public IXMLDOMNode
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_name( /* [retval][out] */ BSTR *attributeName) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_value( /* [retval][out] */ VARIANT *attributeValue) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_value( /* [in] */ VARIANT attributeValue) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLDOMAttributeVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IXMLDOMAttribute * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeName )(
    IXMLDOMAttribute * This,
    # [retval][out]
    BSTR *name)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeValue )(
    IXMLDOMAttribute * This,
    # [retval][out]
    VARIANT *value)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_nodeValue )(
    IXMLDOMAttribute * This,
    # [in]
    VARIANT value)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeType )(
    IXMLDOMAttribute * This,
    # [retval][out]
    DOMNodeType *type)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parentNode )(
    IXMLDOMAttribute * This,
    # [retval][out]
    IXMLDOMNode **parent)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_childNodes )(
    IXMLDOMAttribute * This,
    # [retval][out]
    IXMLDOMNodeList **childList)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_firstChild )(
    IXMLDOMAttribute * This,
    # [retval][out]
    IXMLDOMNode **firstChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_lastChild )(
    IXMLDOMAttribute * This,
    # [retval][out]
    IXMLDOMNode **lastChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_previousSibling )(
    IXMLDOMAttribute * This,
    # [retval][out]
    IXMLDOMNode **previousSibling)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nextSibling )(
    IXMLDOMAttribute * This,
    # [retval][out]
    IXMLDOMNode **nextSibling)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_attributes )(
    IXMLDOMAttribute * This,
    # [retval][out]
    IXMLDOMNamedNodeMap **attributeMap)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *insertBefore )(
    IXMLDOMAttribute * This,
    # [in]
    IXMLDOMNode *newChild,
    # [in]
    VARIANT refChild,
    # [retval][out]
    IXMLDOMNode **outNewChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *replaceChild )(
    IXMLDOMAttribute * This,
    # [in]
    IXMLDOMNode *newChild,
    # [in]
    IXMLDOMNode *oldChild,
    # [retval][out]
    IXMLDOMNode **outOldChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *removeChild )(
    IXMLDOMAttribute * This,
    # [in]
    IXMLDOMNode *childNode,
    # [retval][out]
    IXMLDOMNode **oldChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *appendChild )(
    IXMLDOMAttribute * This,
    # [in]
    IXMLDOMNode *newChild,
    # [retval][out]
    IXMLDOMNode **outNewChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *hasChildNodes )(
    IXMLDOMAttribute * This,
    # [retval][out]
    VARIANT_BOOL *hasChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_ownerDocument )(
    IXMLDOMAttribute * This,
    # [retval][out]
    IXMLDOMDocument **DOMDocument)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *cloneNode )(
    IXMLDOMAttribute * This,
    # [in]
    VARIANT_BOOL deep,
    # [retval][out]
    IXMLDOMNode **cloneRoot)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeTypeString )(
    IXMLDOMAttribute * This,
    # [out][retval]
    BSTR *nodeType)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_text )(
    IXMLDOMAttribute * This,
    # [out][retval]
    BSTR *text)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_text )(
    IXMLDOMAttribute * This,
    # [in]
    BSTR text)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_specified )(
    IXMLDOMAttribute * This,
    # [retval][out]
    VARIANT_BOOL *isSpecified)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_definition )(
    IXMLDOMAttribute * This,
    # [out][retval]
    IXMLDOMNode **definitionNode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeTypedValue )(
    IXMLDOMAttribute * This,
    # [out][retval]
    VARIANT *typedValue)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_nodeTypedValue )(
    IXMLDOMAttribute * This,
    # [in]
    VARIANT typedValue)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_dataType )(
    IXMLDOMAttribute * This,
    # [out][retval]
    VARIANT *dataTypeName)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_dataType )(
    IXMLDOMAttribute * This,
    # [in]
    BSTR dataTypeName)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_xml )(
    IXMLDOMAttribute * This,
    # [out][retval]
    BSTR *xmlString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *transformNode )(
    IXMLDOMAttribute * This,
    # [in]
    IXMLDOMNode *stylesheet,
    # [out][retval]
    BSTR *xmlString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *selectNodes )(
    IXMLDOMAttribute * This,
    # [in]
    BSTR queryString,
    # [out][retval]
    IXMLDOMNodeList **resultList)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *selectSingleNode )(
    IXMLDOMAttribute * This,
    # [in]
    BSTR queryString,
    # [out][retval]
    IXMLDOMNode **resultNode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parsed )(
    IXMLDOMAttribute * This,
    # [out][retval]
    VARIANT_BOOL *isParsed)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_namespaceURI )(
    IXMLDOMAttribute * This,
    # [out][retval]
    BSTR *namespaceURI)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_prefix )(
    IXMLDOMAttribute * This,
    # [out][retval]
    BSTR *prefixString)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_baseName )(
    IXMLDOMAttribute * This,
    # [out][retval]
    BSTR *nameString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *transformNodeToObject )(
    IXMLDOMAttribute * This,
    # [in]
    IXMLDOMNode *stylesheet,
    # [in]
    VARIANT outputObject)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_name )(
    IXMLDOMAttribute * This,
    # [retval][out]
    BSTR *attributeName)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_value )(
    IXMLDOMAttribute * This,
    # [retval][out]
    VARIANT *attributeValue)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_value )(
    IXMLDOMAttribute * This,
    # [in]
    VARIANT attributeValue)

    END_INTERFACE

IXMLDOMAttribute: "interface" = None
    CONST_VTBL struct IXMLDOMAttributeVtbl *lpVtbl



# #ifdef COBJMACROS


IXMLDOMAttribute_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLDOMAttribute_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLDOMAttribute_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLDOMAttribute_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IXMLDOMAttribute_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IXMLDOMAttribute_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IXMLDOMAttribute_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IXMLDOMAttribute_get_nodeName = lambda This,name: None
(This).lpVtbl . get_nodeName(This,name)

IXMLDOMAttribute_get_nodeValue = lambda This,value: None
(This).lpVtbl . get_nodeValue(This,value)

IXMLDOMAttribute_put_nodeValue = lambda This,value: None
(This).lpVtbl . put_nodeValue(This,value)

IXMLDOMAttribute_get_nodeType = lambda This,type: None
(This).lpVtbl . get_nodeType(This,type)

IXMLDOMAttribute_get_parentNode = lambda This,parent: None
(This).lpVtbl . get_parentNode(This,parent)

IXMLDOMAttribute_get_childNodes = lambda This,childList: None
(This).lpVtbl . get_childNodes(This,childList)

IXMLDOMAttribute_get_firstChild = lambda This,firstChild: None
(This).lpVtbl . get_firstChild(This,firstChild)

IXMLDOMAttribute_get_lastChild = lambda This,lastChild: None
(This).lpVtbl . get_lastChild(This,lastChild)

IXMLDOMAttribute_get_previousSibling = lambda This,previousSibling: None
(This).lpVtbl . get_previousSibling(This,previousSibling)

IXMLDOMAttribute_get_nextSibling = lambda This,nextSibling: None
(This).lpVtbl . get_nextSibling(This,nextSibling)

IXMLDOMAttribute_get_attributes = lambda This,attributeMap: None
(This).lpVtbl . get_attributes(This,attributeMap)

IXMLDOMAttribute_insertBefore = lambda This,newChild,refChild,outNewChild: None
(This).lpVtbl . insertBefore(This,newChild,refChild,outNewChild)

IXMLDOMAttribute_replaceChild = lambda This,newChild,oldChild,outOldChild: None
(This).lpVtbl . replaceChild(This,newChild,oldChild,outOldChild)

IXMLDOMAttribute_removeChild = lambda This,childNode,oldChild: None
(This).lpVtbl . removeChild(This,childNode,oldChild)

IXMLDOMAttribute_appendChild = lambda This,newChild,outNewChild: None
(This).lpVtbl . appendChild(This,newChild,outNewChild)

IXMLDOMAttribute_hasChildNodes = lambda This,hasChild: None
(This).lpVtbl . hasChildNodes(This,hasChild)

IXMLDOMAttribute_get_ownerDocument = lambda This,DOMDocument: None
(This).lpVtbl . get_ownerDocument(This,DOMDocument)

IXMLDOMAttribute_cloneNode = lambda This,deep,cloneRoot: None
(This).lpVtbl . cloneNode(This,deep,cloneRoot)

IXMLDOMAttribute_get_nodeTypeString = lambda This,nodeType: None
(This).lpVtbl . get_nodeTypeString(This,nodeType)

IXMLDOMAttribute_get_text = lambda This,text: None
(This).lpVtbl . get_text(This,text)

IXMLDOMAttribute_put_text = lambda This,text: None
(This).lpVtbl . put_text(This,text)

IXMLDOMAttribute_get_specified = lambda This,isSpecified: None
(This).lpVtbl . get_specified(This,isSpecified)

IXMLDOMAttribute_get_definition = lambda This,definitionNode: None
(This).lpVtbl . get_definition(This,definitionNode)

IXMLDOMAttribute_get_nodeTypedValue = lambda This,typedValue: None
(This).lpVtbl . get_nodeTypedValue(This,typedValue)

IXMLDOMAttribute_put_nodeTypedValue = lambda This,typedValue: None
(This).lpVtbl . put_nodeTypedValue(This,typedValue)

IXMLDOMAttribute_get_dataType = lambda This,dataTypeName: None
(This).lpVtbl . get_dataType(This,dataTypeName)

IXMLDOMAttribute_put_dataType = lambda This,dataTypeName: None
(This).lpVtbl . put_dataType(This,dataTypeName)

IXMLDOMAttribute_get_xml = lambda This,xmlString: None
(This).lpVtbl . get_xml(This,xmlString)

IXMLDOMAttribute_transformNode = lambda This,stylesheet,xmlString: None
(This).lpVtbl . transformNode(This,stylesheet,xmlString)

IXMLDOMAttribute_selectNodes = lambda This,queryString,resultList: None
(This).lpVtbl . selectNodes(This,queryString,resultList)

IXMLDOMAttribute_selectSingleNode = lambda This,queryString,resultNode: None
(This).lpVtbl . selectSingleNode(This,queryString,resultNode)

IXMLDOMAttribute_get_parsed = lambda This,isParsed: None
(This).lpVtbl . get_parsed(This,isParsed)

IXMLDOMAttribute_get_namespaceURI = lambda This,namespaceURI: None
(This).lpVtbl . get_namespaceURI(This,namespaceURI)

IXMLDOMAttribute_get_prefix = lambda This,prefixString: None
(This).lpVtbl . get_prefix(This,prefixString)

IXMLDOMAttribute_get_baseName = lambda This,nameString: None
(This).lpVtbl . get_baseName(This,nameString)

IXMLDOMAttribute_transformNodeToObject = lambda This,stylesheet,outputObject: None
(This).lpVtbl . transformNodeToObject(This,stylesheet,outputObject)


IXMLDOMAttribute_get_name = lambda This,attributeName: None
(This).lpVtbl . get_name(This,attributeName)

IXMLDOMAttribute_get_value = lambda This,attributeValue: None
(This).lpVtbl . get_value(This,attributeValue)

IXMLDOMAttribute_put_value = lambda This,attributeValue: None
(This).lpVtbl . put_value(This,attributeValue)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMAttribute_get_name_Proxy(
IXMLDOMAttribute * This,
# [retval][out]
BSTR *attributeName)


def IXMLDOMAttribute_get_name_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMAttribute_get_value_Proxy(
IXMLDOMAttribute * This,
# [retval][out]
VARIANT *attributeValue)


def IXMLDOMAttribute_get_value_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IXMLDOMAttribute_put_value_Proxy(
IXMLDOMAttribute * This,
# [in]
VARIANT attributeValue)


def IXMLDOMAttribute_put_value_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXMLDOMAttribute_INTERFACE_DEFINED__ */


# #ifndef __IXMLDOMElement_INTERFACE_DEFINED__
__IXMLDOMElement_INTERFACE_DEFINED__ = True

# interface IXMLDOMElement
# [unique][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_IXMLDOMElement

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(C04F983E60):
    IXMLDOMElement : public IXMLDOMNode
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_tagName( /* [retval][out] */ BSTR *tagName) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE getAttribute( /* [in] */ BSTR name, /* [retval][out] */ VARIANT *value) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE setAttribute( /* [in] */ BSTR name, /* [in] */ VARIANT value) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE removeAttribute( /* [in] */ BSTR name) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE getAttributeNode( /* [in] */ BSTR name, /* [retval][out] */ IXMLDOMAttribute **attributeNode) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE setAttributeNode( /* [in] */ IXMLDOMAttribute *DOMAttribute, /* [retval][out] */ IXMLDOMAttribute **attributeNode) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE removeAttributeNode( /* [in] */ IXMLDOMAttribute *DOMAttribute, /* [retval][out] */ IXMLDOMAttribute **attributeNode) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE getElementsByTagName( /* [in] */ BSTR tagName, /* [retval][out] */ IXMLDOMNodeList **resultList) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE normalize( void) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLDOMElementVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IXMLDOMElement * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeName )(
    IXMLDOMElement * This,
    # [retval][out]
    BSTR *name)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeValue )(
    IXMLDOMElement * This,
    # [retval][out]
    VARIANT *value)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_nodeValue )(
    IXMLDOMElement * This,
    # [in]
    VARIANT value)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeType )(
    IXMLDOMElement * This,
    # [retval][out]
    DOMNodeType *type)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parentNode )(
    IXMLDOMElement * This,
    # [retval][out]
    IXMLDOMNode **parent)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_childNodes )(
    IXMLDOMElement * This,
    # [retval][out]
    IXMLDOMNodeList **childList)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_firstChild )(
    IXMLDOMElement * This,
    # [retval][out]
    IXMLDOMNode **firstChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_lastChild )(
    IXMLDOMElement * This,
    # [retval][out]
    IXMLDOMNode **lastChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_previousSibling )(
    IXMLDOMElement * This,
    # [retval][out]
    IXMLDOMNode **previousSibling)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nextSibling )(
    IXMLDOMElement * This,
    # [retval][out]
    IXMLDOMNode **nextSibling)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_attributes )(
    IXMLDOMElement * This,
    # [retval][out]
    IXMLDOMNamedNodeMap **attributeMap)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *insertBefore )(
    IXMLDOMElement * This,
    # [in]
    IXMLDOMNode *newChild,
    # [in]
    VARIANT refChild,
    # [retval][out]
    IXMLDOMNode **outNewChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *replaceChild )(
    IXMLDOMElement * This,
    # [in]
    IXMLDOMNode *newChild,
    # [in]
    IXMLDOMNode *oldChild,
    # [retval][out]
    IXMLDOMNode **outOldChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *removeChild )(
    IXMLDOMElement * This,
    # [in]
    IXMLDOMNode *childNode,
    # [retval][out]
    IXMLDOMNode **oldChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *appendChild )(
    IXMLDOMElement * This,
    # [in]
    IXMLDOMNode *newChild,
    # [retval][out]
    IXMLDOMNode **outNewChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *hasChildNodes )(
    IXMLDOMElement * This,
    # [retval][out]
    VARIANT_BOOL *hasChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_ownerDocument )(
    IXMLDOMElement * This,
    # [retval][out]
    IXMLDOMDocument **DOMDocument)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *cloneNode )(
    IXMLDOMElement * This,
    # [in]
    VARIANT_BOOL deep,
    # [retval][out]
    IXMLDOMNode **cloneRoot)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeTypeString )(
    IXMLDOMElement * This,
    # [out][retval]
    BSTR *nodeType)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_text )(
    IXMLDOMElement * This,
    # [out][retval]
    BSTR *text)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_text )(
    IXMLDOMElement * This,
    # [in]
    BSTR text)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_specified )(
    IXMLDOMElement * This,
    # [retval][out]
    VARIANT_BOOL *isSpecified)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_definition )(
    IXMLDOMElement * This,
    # [out][retval]
    IXMLDOMNode **definitionNode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeTypedValue )(
    IXMLDOMElement * This,
    # [out][retval]
    VARIANT *typedValue)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_nodeTypedValue )(
    IXMLDOMElement * This,
    # [in]
    VARIANT typedValue)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_dataType )(
    IXMLDOMElement * This,
    # [out][retval]
    VARIANT *dataTypeName)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_dataType )(
    IXMLDOMElement * This,
    # [in]
    BSTR dataTypeName)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_xml )(
    IXMLDOMElement * This,
    # [out][retval]
    BSTR *xmlString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *transformNode )(
    IXMLDOMElement * This,
    # [in]
    IXMLDOMNode *stylesheet,
    # [out][retval]
    BSTR *xmlString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *selectNodes )(
    IXMLDOMElement * This,
    # [in]
    BSTR queryString,
    # [out][retval]
    IXMLDOMNodeList **resultList)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *selectSingleNode )(
    IXMLDOMElement * This,
    # [in]
    BSTR queryString,
    # [out][retval]
    IXMLDOMNode **resultNode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parsed )(
    IXMLDOMElement * This,
    # [out][retval]
    VARIANT_BOOL *isParsed)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_namespaceURI )(
    IXMLDOMElement * This,
    # [out][retval]
    BSTR *namespaceURI)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_prefix )(
    IXMLDOMElement * This,
    # [out][retval]
    BSTR *prefixString)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_baseName )(
    IXMLDOMElement * This,
    # [out][retval]
    BSTR *nameString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *transformNodeToObject )(
    IXMLDOMElement * This,
    # [in]
    IXMLDOMNode *stylesheet,
    # [in]
    VARIANT outputObject)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_tagName )(
    IXMLDOMElement * This,
    # [retval][out]
    BSTR *tagName)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *getAttribute )(
    IXMLDOMElement * This,
    # [in]
    BSTR name,
    # [retval][out]
    VARIANT *value)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *setAttribute )(
    IXMLDOMElement * This,
    # [in]
    BSTR name,
    # [in]
    VARIANT value)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *removeAttribute )(
    IXMLDOMElement * This,
    # [in]
    BSTR name)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *getAttributeNode )(
    IXMLDOMElement * This,
    # [in]
    BSTR name,
    # [retval][out]
    IXMLDOMAttribute **attributeNode)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *setAttributeNode )(
    IXMLDOMElement * This,
    # [in]
    IXMLDOMAttribute *DOMAttribute,
    # [retval][out]
    IXMLDOMAttribute **attributeNode)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *removeAttributeNode )(
    IXMLDOMElement * This,
    # [in]
    IXMLDOMAttribute *DOMAttribute,
    # [retval][out]
    IXMLDOMAttribute **attributeNode)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *getElementsByTagName )(
    IXMLDOMElement * This,
    # [in]
    BSTR tagName,
    # [retval][out]
    IXMLDOMNodeList **resultList)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *normalize )(
    IXMLDOMElement * This)

    END_INTERFACE

IXMLDOMElement: "interface" = None
    CONST_VTBL struct IXMLDOMElementVtbl *lpVtbl



# #ifdef COBJMACROS


IXMLDOMElement_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLDOMElement_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLDOMElement_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLDOMElement_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IXMLDOMElement_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IXMLDOMElement_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IXMLDOMElement_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IXMLDOMElement_get_nodeName = lambda This,name: None
(This).lpVtbl . get_nodeName(This,name)

IXMLDOMElement_get_nodeValue = lambda This,value: None
(This).lpVtbl . get_nodeValue(This,value)

IXMLDOMElement_put_nodeValue = lambda This,value: None
(This).lpVtbl . put_nodeValue(This,value)

IXMLDOMElement_get_nodeType = lambda This,type: None
(This).lpVtbl . get_nodeType(This,type)

IXMLDOMElement_get_parentNode = lambda This,parent: None
(This).lpVtbl . get_parentNode(This,parent)

IXMLDOMElement_get_childNodes = lambda This,childList: None
(This).lpVtbl . get_childNodes(This,childList)

IXMLDOMElement_get_firstChild = lambda This,firstChild: None
(This).lpVtbl . get_firstChild(This,firstChild)

IXMLDOMElement_get_lastChild = lambda This,lastChild: None
(This).lpVtbl . get_lastChild(This,lastChild)

IXMLDOMElement_get_previousSibling = lambda This,previousSibling: None
(This).lpVtbl . get_previousSibling(This,previousSibling)

IXMLDOMElement_get_nextSibling = lambda This,nextSibling: None
(This).lpVtbl . get_nextSibling(This,nextSibling)

IXMLDOMElement_get_attributes = lambda This,attributeMap: None
(This).lpVtbl . get_attributes(This,attributeMap)

IXMLDOMElement_insertBefore = lambda This,newChild,refChild,outNewChild: None
(This).lpVtbl . insertBefore(This,newChild,refChild,outNewChild)

IXMLDOMElement_replaceChild = lambda This,newChild,oldChild,outOldChild: None
(This).lpVtbl . replaceChild(This,newChild,oldChild,outOldChild)

IXMLDOMElement_removeChild = lambda This,childNode,oldChild: None
(This).lpVtbl . removeChild(This,childNode,oldChild)

IXMLDOMElement_appendChild = lambda This,newChild,outNewChild: None
(This).lpVtbl . appendChild(This,newChild,outNewChild)

IXMLDOMElement_hasChildNodes = lambda This,hasChild: None
(This).lpVtbl . hasChildNodes(This,hasChild)

IXMLDOMElement_get_ownerDocument = lambda This,DOMDocument: None
(This).lpVtbl . get_ownerDocument(This,DOMDocument)

IXMLDOMElement_cloneNode = lambda This,deep,cloneRoot: None
(This).lpVtbl . cloneNode(This,deep,cloneRoot)

IXMLDOMElement_get_nodeTypeString = lambda This,nodeType: None
(This).lpVtbl . get_nodeTypeString(This,nodeType)

IXMLDOMElement_get_text = lambda This,text: None
(This).lpVtbl . get_text(This,text)

IXMLDOMElement_put_text = lambda This,text: None
(This).lpVtbl . put_text(This,text)

IXMLDOMElement_get_specified = lambda This,isSpecified: None
(This).lpVtbl . get_specified(This,isSpecified)

IXMLDOMElement_get_definition = lambda This,definitionNode: None
(This).lpVtbl . get_definition(This,definitionNode)

IXMLDOMElement_get_nodeTypedValue = lambda This,typedValue: None
(This).lpVtbl . get_nodeTypedValue(This,typedValue)

IXMLDOMElement_put_nodeTypedValue = lambda This,typedValue: None
(This).lpVtbl . put_nodeTypedValue(This,typedValue)

IXMLDOMElement_get_dataType = lambda This,dataTypeName: None
(This).lpVtbl . get_dataType(This,dataTypeName)

IXMLDOMElement_put_dataType = lambda This,dataTypeName: None
(This).lpVtbl . put_dataType(This,dataTypeName)

IXMLDOMElement_get_xml = lambda This,xmlString: None
(This).lpVtbl . get_xml(This,xmlString)

IXMLDOMElement_transformNode = lambda This,stylesheet,xmlString: None
(This).lpVtbl . transformNode(This,stylesheet,xmlString)

IXMLDOMElement_selectNodes = lambda This,queryString,resultList: None
(This).lpVtbl . selectNodes(This,queryString,resultList)

IXMLDOMElement_selectSingleNode = lambda This,queryString,resultNode: None
(This).lpVtbl . selectSingleNode(This,queryString,resultNode)

IXMLDOMElement_get_parsed = lambda This,isParsed: None
(This).lpVtbl . get_parsed(This,isParsed)

IXMLDOMElement_get_namespaceURI = lambda This,namespaceURI: None
(This).lpVtbl . get_namespaceURI(This,namespaceURI)

IXMLDOMElement_get_prefix = lambda This,prefixString: None
(This).lpVtbl . get_prefix(This,prefixString)

IXMLDOMElement_get_baseName = lambda This,nameString: None
(This).lpVtbl . get_baseName(This,nameString)

IXMLDOMElement_transformNodeToObject = lambda This,stylesheet,outputObject: None
(This).lpVtbl . transformNodeToObject(This,stylesheet,outputObject)


IXMLDOMElement_get_tagName = lambda This,tagName: None
(This).lpVtbl . get_tagName(This,tagName)

IXMLDOMElement_getAttribute = lambda This,name,value: None
(This).lpVtbl . getAttribute(This,name,value)

IXMLDOMElement_setAttribute = lambda This,name,value: None
(This).lpVtbl . setAttribute(This,name,value)

IXMLDOMElement_removeAttribute = lambda This,name: None
(This).lpVtbl . removeAttribute(This,name)

IXMLDOMElement_getAttributeNode = lambda This,name,attributeNode: None
(This).lpVtbl . getAttributeNode(This,name,attributeNode)

IXMLDOMElement_setAttributeNode = lambda This,DOMAttribute,attributeNode: None
(This).lpVtbl . setAttributeNode(This,DOMAttribute,attributeNode)

IXMLDOMElement_removeAttributeNode = lambda This,DOMAttribute,attributeNode: None
(This).lpVtbl . removeAttributeNode(This,DOMAttribute,attributeNode)

IXMLDOMElement_getElementsByTagName = lambda This,tagName,resultList: None
(This).lpVtbl . getElementsByTagName(This,tagName,resultList)

IXMLDOMElement_normalize = lambda This: None
(This).lpVtbl . normalize(This)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMElement_get_tagName_Proxy(
IXMLDOMElement * This,
# [retval][out]
BSTR *tagName)


def IXMLDOMElement_get_tagName_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMElement_getAttribute_Proxy(
IXMLDOMElement * This,
# [in]
BSTR name,
# [retval][out]
VARIANT *value)


def IXMLDOMElement_getAttribute_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMElement_setAttribute_Proxy(
IXMLDOMElement * This,
# [in]
BSTR name,
# [in]
VARIANT value)


def IXMLDOMElement_setAttribute_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMElement_removeAttribute_Proxy(
IXMLDOMElement * This,
# [in]
BSTR name)


def IXMLDOMElement_removeAttribute_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMElement_getAttributeNode_Proxy(
IXMLDOMElement * This,
# [in]
BSTR name,
# [retval][out]
IXMLDOMAttribute **attributeNode)


def IXMLDOMElement_getAttributeNode_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMElement_setAttributeNode_Proxy(
IXMLDOMElement * This,
# [in]
IXMLDOMAttribute *DOMAttribute,
# [retval][out]
IXMLDOMAttribute **attributeNode)


def IXMLDOMElement_setAttributeNode_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMElement_removeAttributeNode_Proxy(
IXMLDOMElement * This,
# [in]
IXMLDOMAttribute *DOMAttribute,
# [retval][out]
IXMLDOMAttribute **attributeNode)


def IXMLDOMElement_removeAttributeNode_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMElement_getElementsByTagName_Proxy(
IXMLDOMElement * This,
# [in]
BSTR tagName,
# [retval][out]
IXMLDOMNodeList **resultList)


def IXMLDOMElement_getElementsByTagName_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMElement_normalize_Proxy(
IXMLDOMElement * This)


def IXMLDOMElement_normalize_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXMLDOMElement_INTERFACE_DEFINED__ */


# #ifndef __IXMLDOMText_INTERFACE_DEFINED__
__IXMLDOMText_INTERFACE_DEFINED__ = True

# interface IXMLDOMText
# [unique][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_IXMLDOMText

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(C04F983E60):
    IXMLDOMText : public IXMLDOMCharacterData
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE splitText( /* [in] */ long offset, /* [retval][out] */ IXMLDOMText **rightHandTextNode) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLDOMTextVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IXMLDOMText * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeName )(
    IXMLDOMText * This,
    # [retval][out]
    BSTR *name)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeValue )(
    IXMLDOMText * This,
    # [retval][out]
    VARIANT *value)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_nodeValue )(
    IXMLDOMText * This,
    # [in]
    VARIANT value)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeType )(
    IXMLDOMText * This,
    # [retval][out]
    DOMNodeType *type)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parentNode )(
    IXMLDOMText * This,
    # [retval][out]
    IXMLDOMNode **parent)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_childNodes )(
    IXMLDOMText * This,
    # [retval][out]
    IXMLDOMNodeList **childList)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_firstChild )(
    IXMLDOMText * This,
    # [retval][out]
    IXMLDOMNode **firstChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_lastChild )(
    IXMLDOMText * This,
    # [retval][out]
    IXMLDOMNode **lastChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_previousSibling )(
    IXMLDOMText * This,
    # [retval][out]
    IXMLDOMNode **previousSibling)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nextSibling )(
    IXMLDOMText * This,
    # [retval][out]
    IXMLDOMNode **nextSibling)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_attributes )(
    IXMLDOMText * This,
    # [retval][out]
    IXMLDOMNamedNodeMap **attributeMap)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *insertBefore )(
    IXMLDOMText * This,
    # [in]
    IXMLDOMNode *newChild,
    # [in]
    VARIANT refChild,
    # [retval][out]
    IXMLDOMNode **outNewChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *replaceChild )(
    IXMLDOMText * This,
    # [in]
    IXMLDOMNode *newChild,
    # [in]
    IXMLDOMNode *oldChild,
    # [retval][out]
    IXMLDOMNode **outOldChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *removeChild )(
    IXMLDOMText * This,
    # [in]
    IXMLDOMNode *childNode,
    # [retval][out]
    IXMLDOMNode **oldChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *appendChild )(
    IXMLDOMText * This,
    # [in]
    IXMLDOMNode *newChild,
    # [retval][out]
    IXMLDOMNode **outNewChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *hasChildNodes )(
    IXMLDOMText * This,
    # [retval][out]
    VARIANT_BOOL *hasChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_ownerDocument )(
    IXMLDOMText * This,
    # [retval][out]
    IXMLDOMDocument **DOMDocument)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *cloneNode )(
    IXMLDOMText * This,
    # [in]
    VARIANT_BOOL deep,
    # [retval][out]
    IXMLDOMNode **cloneRoot)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeTypeString )(
    IXMLDOMText * This,
    # [out][retval]
    BSTR *nodeType)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_text )(
    IXMLDOMText * This,
    # [out][retval]
    BSTR *text)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_text )(
    IXMLDOMText * This,
    # [in]
    BSTR text)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_specified )(
    IXMLDOMText * This,
    # [retval][out]
    VARIANT_BOOL *isSpecified)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_definition )(
    IXMLDOMText * This,
    # [out][retval]
    IXMLDOMNode **definitionNode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeTypedValue )(
    IXMLDOMText * This,
    # [out][retval]
    VARIANT *typedValue)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_nodeTypedValue )(
    IXMLDOMText * This,
    # [in]
    VARIANT typedValue)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_dataType )(
    IXMLDOMText * This,
    # [out][retval]
    VARIANT *dataTypeName)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_dataType )(
    IXMLDOMText * This,
    # [in]
    BSTR dataTypeName)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_xml )(
    IXMLDOMText * This,
    # [out][retval]
    BSTR *xmlString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *transformNode )(
    IXMLDOMText * This,
    # [in]
    IXMLDOMNode *stylesheet,
    # [out][retval]
    BSTR *xmlString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *selectNodes )(
    IXMLDOMText * This,
    # [in]
    BSTR queryString,
    # [out][retval]
    IXMLDOMNodeList **resultList)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *selectSingleNode )(
    IXMLDOMText * This,
    # [in]
    BSTR queryString,
    # [out][retval]
    IXMLDOMNode **resultNode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parsed )(
    IXMLDOMText * This,
    # [out][retval]
    VARIANT_BOOL *isParsed)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_namespaceURI )(
    IXMLDOMText * This,
    # [out][retval]
    BSTR *namespaceURI)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_prefix )(
    IXMLDOMText * This,
    # [out][retval]
    BSTR *prefixString)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_baseName )(
    IXMLDOMText * This,
    # [out][retval]
    BSTR *nameString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *transformNodeToObject )(
    IXMLDOMText * This,
    # [in]
    IXMLDOMNode *stylesheet,
    # [in]
    VARIANT outputObject)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_data )(
    IXMLDOMText * This,
    # [retval][out]
    BSTR *data)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_data )(
    IXMLDOMText * This,
    # [in]
    BSTR data)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_length )(
    IXMLDOMText * This,
    # [retval][out]
    long *dataLength)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *substringData )(
    IXMLDOMText * This,
    # [in]
    long offset,
    # [in]
    long count,
    # [retval][out]
    BSTR *data)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *appendData )(
    IXMLDOMText * This,
    # [in]
    BSTR data)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *insertData )(
    IXMLDOMText * This,
    # [in]
    long offset,
    # [in]
    BSTR data)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *deleteData )(
    IXMLDOMText * This,
    # [in]
    long offset,
    # [in]
    long count)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *replaceData )(
    IXMLDOMText * This,
    # [in]
    long offset,
    # [in]
    long count,
    # [in]
    BSTR data)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *splitText )(
    IXMLDOMText * This,
    # [in]
    long offset,
    # [retval][out]
    IXMLDOMText **rightHandTextNode)

    END_INTERFACE

IXMLDOMText: "interface" = None
    CONST_VTBL struct IXMLDOMTextVtbl *lpVtbl



# #ifdef COBJMACROS


IXMLDOMText_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLDOMText_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLDOMText_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLDOMText_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IXMLDOMText_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IXMLDOMText_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IXMLDOMText_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IXMLDOMText_get_nodeName = lambda This,name: None
(This).lpVtbl . get_nodeName(This,name)

IXMLDOMText_get_nodeValue = lambda This,value: None
(This).lpVtbl . get_nodeValue(This,value)

IXMLDOMText_put_nodeValue = lambda This,value: None
(This).lpVtbl . put_nodeValue(This,value)

IXMLDOMText_get_nodeType = lambda This,type: None
(This).lpVtbl . get_nodeType(This,type)

IXMLDOMText_get_parentNode = lambda This,parent: None
(This).lpVtbl . get_parentNode(This,parent)

IXMLDOMText_get_childNodes = lambda This,childList: None
(This).lpVtbl . get_childNodes(This,childList)

IXMLDOMText_get_firstChild = lambda This,firstChild: None
(This).lpVtbl . get_firstChild(This,firstChild)

IXMLDOMText_get_lastChild = lambda This,lastChild: None
(This).lpVtbl . get_lastChild(This,lastChild)

IXMLDOMText_get_previousSibling = lambda This,previousSibling: None
(This).lpVtbl . get_previousSibling(This,previousSibling)

IXMLDOMText_get_nextSibling = lambda This,nextSibling: None
(This).lpVtbl . get_nextSibling(This,nextSibling)

IXMLDOMText_get_attributes = lambda This,attributeMap: None
(This).lpVtbl . get_attributes(This,attributeMap)

IXMLDOMText_insertBefore = lambda This,newChild,refChild,outNewChild: None
(This).lpVtbl . insertBefore(This,newChild,refChild,outNewChild)

IXMLDOMText_replaceChild = lambda This,newChild,oldChild,outOldChild: None
(This).lpVtbl . replaceChild(This,newChild,oldChild,outOldChild)

IXMLDOMText_removeChild = lambda This,childNode,oldChild: None
(This).lpVtbl . removeChild(This,childNode,oldChild)

IXMLDOMText_appendChild = lambda This,newChild,outNewChild: None
(This).lpVtbl . appendChild(This,newChild,outNewChild)

IXMLDOMText_hasChildNodes = lambda This,hasChild: None
(This).lpVtbl . hasChildNodes(This,hasChild)

IXMLDOMText_get_ownerDocument = lambda This,DOMDocument: None
(This).lpVtbl . get_ownerDocument(This,DOMDocument)

IXMLDOMText_cloneNode = lambda This,deep,cloneRoot: None
(This).lpVtbl . cloneNode(This,deep,cloneRoot)

IXMLDOMText_get_nodeTypeString = lambda This,nodeType: None
(This).lpVtbl . get_nodeTypeString(This,nodeType)

IXMLDOMText_get_text = lambda This,text: None
(This).lpVtbl . get_text(This,text)

IXMLDOMText_put_text = lambda This,text: None
(This).lpVtbl . put_text(This,text)

IXMLDOMText_get_specified = lambda This,isSpecified: None
(This).lpVtbl . get_specified(This,isSpecified)

IXMLDOMText_get_definition = lambda This,definitionNode: None
(This).lpVtbl . get_definition(This,definitionNode)

IXMLDOMText_get_nodeTypedValue = lambda This,typedValue: None
(This).lpVtbl . get_nodeTypedValue(This,typedValue)

IXMLDOMText_put_nodeTypedValue = lambda This,typedValue: None
(This).lpVtbl . put_nodeTypedValue(This,typedValue)

IXMLDOMText_get_dataType = lambda This,dataTypeName: None
(This).lpVtbl . get_dataType(This,dataTypeName)

IXMLDOMText_put_dataType = lambda This,dataTypeName: None
(This).lpVtbl . put_dataType(This,dataTypeName)

IXMLDOMText_get_xml = lambda This,xmlString: None
(This).lpVtbl . get_xml(This,xmlString)

IXMLDOMText_transformNode = lambda This,stylesheet,xmlString: None
(This).lpVtbl . transformNode(This,stylesheet,xmlString)

IXMLDOMText_selectNodes = lambda This,queryString,resultList: None
(This).lpVtbl . selectNodes(This,queryString,resultList)

IXMLDOMText_selectSingleNode = lambda This,queryString,resultNode: None
(This).lpVtbl . selectSingleNode(This,queryString,resultNode)

IXMLDOMText_get_parsed = lambda This,isParsed: None
(This).lpVtbl . get_parsed(This,isParsed)

IXMLDOMText_get_namespaceURI = lambda This,namespaceURI: None
(This).lpVtbl . get_namespaceURI(This,namespaceURI)

IXMLDOMText_get_prefix = lambda This,prefixString: None
(This).lpVtbl . get_prefix(This,prefixString)

IXMLDOMText_get_baseName = lambda This,nameString: None
(This).lpVtbl . get_baseName(This,nameString)

IXMLDOMText_transformNodeToObject = lambda This,stylesheet,outputObject: None
(This).lpVtbl . transformNodeToObject(This,stylesheet,outputObject)


IXMLDOMText_get_data = lambda This,data: None
(This).lpVtbl . get_data(This,data)

IXMLDOMText_put_data = lambda This,data: None
(This).lpVtbl . put_data(This,data)

IXMLDOMText_get_length = lambda This,dataLength: None
(This).lpVtbl . get_length(This,dataLength)

IXMLDOMText_substringData = lambda This,offset,count,data: None
(This).lpVtbl . substringData(This,offset,count,data)

IXMLDOMText_appendData = lambda This,data: None
(This).lpVtbl . appendData(This,data)

IXMLDOMText_insertData = lambda This,offset,data: None
(This).lpVtbl . insertData(This,offset,data)

IXMLDOMText_deleteData = lambda This,offset,count: None
(This).lpVtbl . deleteData(This,offset,count)

IXMLDOMText_replaceData = lambda This,offset,count,data: None
(This).lpVtbl . replaceData(This,offset,count,data)


IXMLDOMText_splitText = lambda This,offset,rightHandTextNode: None
(This).lpVtbl . splitText(This,offset,rightHandTextNode)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMText_splitText_Proxy(
IXMLDOMText * This,
# [in]
long offset,
# [retval][out]
IXMLDOMText **rightHandTextNode)


def IXMLDOMText_splitText_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXMLDOMText_INTERFACE_DEFINED__ */


# #ifndef __IXMLDOMComment_INTERFACE_DEFINED__
__IXMLDOMComment_INTERFACE_DEFINED__ = True

# interface IXMLDOMComment
# [unique][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_IXMLDOMComment

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(C04F983E60):
    IXMLDOMComment : public IXMLDOMCharacterData
    # public:  (we are all consenting adults here)

# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLDOMCommentVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IXMLDOMComment * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeName )(
    IXMLDOMComment * This,
    # [retval][out]
    BSTR *name)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeValue )(
    IXMLDOMComment * This,
    # [retval][out]
    VARIANT *value)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_nodeValue )(
    IXMLDOMComment * This,
    # [in]
    VARIANT value)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeType )(
    IXMLDOMComment * This,
    # [retval][out]
    DOMNodeType *type)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parentNode )(
    IXMLDOMComment * This,
    # [retval][out]
    IXMLDOMNode **parent)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_childNodes )(
    IXMLDOMComment * This,
    # [retval][out]
    IXMLDOMNodeList **childList)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_firstChild )(
    IXMLDOMComment * This,
    # [retval][out]
    IXMLDOMNode **firstChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_lastChild )(
    IXMLDOMComment * This,
    # [retval][out]
    IXMLDOMNode **lastChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_previousSibling )(
    IXMLDOMComment * This,
    # [retval][out]
    IXMLDOMNode **previousSibling)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nextSibling )(
    IXMLDOMComment * This,
    # [retval][out]
    IXMLDOMNode **nextSibling)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_attributes )(
    IXMLDOMComment * This,
    # [retval][out]
    IXMLDOMNamedNodeMap **attributeMap)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *insertBefore )(
    IXMLDOMComment * This,
    # [in]
    IXMLDOMNode *newChild,
    # [in]
    VARIANT refChild,
    # [retval][out]
    IXMLDOMNode **outNewChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *replaceChild )(
    IXMLDOMComment * This,
    # [in]
    IXMLDOMNode *newChild,
    # [in]
    IXMLDOMNode *oldChild,
    # [retval][out]
    IXMLDOMNode **outOldChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *removeChild )(
    IXMLDOMComment * This,
    # [in]
    IXMLDOMNode *childNode,
    # [retval][out]
    IXMLDOMNode **oldChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *appendChild )(
    IXMLDOMComment * This,
    # [in]
    IXMLDOMNode *newChild,
    # [retval][out]
    IXMLDOMNode **outNewChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *hasChildNodes )(
    IXMLDOMComment * This,
    # [retval][out]
    VARIANT_BOOL *hasChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_ownerDocument )(
    IXMLDOMComment * This,
    # [retval][out]
    IXMLDOMDocument **DOMDocument)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *cloneNode )(
    IXMLDOMComment * This,
    # [in]
    VARIANT_BOOL deep,
    # [retval][out]
    IXMLDOMNode **cloneRoot)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeTypeString )(
    IXMLDOMComment * This,
    # [out][retval]
    BSTR *nodeType)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_text )(
    IXMLDOMComment * This,
    # [out][retval]
    BSTR *text)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_text )(
    IXMLDOMComment * This,
    # [in]
    BSTR text)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_specified )(
    IXMLDOMComment * This,
    # [retval][out]
    VARIANT_BOOL *isSpecified)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_definition )(
    IXMLDOMComment * This,
    # [out][retval]
    IXMLDOMNode **definitionNode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeTypedValue )(
    IXMLDOMComment * This,
    # [out][retval]
    VARIANT *typedValue)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_nodeTypedValue )(
    IXMLDOMComment * This,
    # [in]
    VARIANT typedValue)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_dataType )(
    IXMLDOMComment * This,
    # [out][retval]
    VARIANT *dataTypeName)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_dataType )(
    IXMLDOMComment * This,
    # [in]
    BSTR dataTypeName)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_xml )(
    IXMLDOMComment * This,
    # [out][retval]
    BSTR *xmlString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *transformNode )(
    IXMLDOMComment * This,
    # [in]
    IXMLDOMNode *stylesheet,
    # [out][retval]
    BSTR *xmlString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *selectNodes )(
    IXMLDOMComment * This,
    # [in]
    BSTR queryString,
    # [out][retval]
    IXMLDOMNodeList **resultList)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *selectSingleNode )(
    IXMLDOMComment * This,
    # [in]
    BSTR queryString,
    # [out][retval]
    IXMLDOMNode **resultNode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parsed )(
    IXMLDOMComment * This,
    # [out][retval]
    VARIANT_BOOL *isParsed)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_namespaceURI )(
    IXMLDOMComment * This,
    # [out][retval]
    BSTR *namespaceURI)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_prefix )(
    IXMLDOMComment * This,
    # [out][retval]
    BSTR *prefixString)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_baseName )(
    IXMLDOMComment * This,
    # [out][retval]
    BSTR *nameString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *transformNodeToObject )(
    IXMLDOMComment * This,
    # [in]
    IXMLDOMNode *stylesheet,
    # [in]
    VARIANT outputObject)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_data )(
    IXMLDOMComment * This,
    # [retval][out]
    BSTR *data)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_data )(
    IXMLDOMComment * This,
    # [in]
    BSTR data)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_length )(
    IXMLDOMComment * This,
    # [retval][out]
    long *dataLength)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *substringData )(
    IXMLDOMComment * This,
    # [in]
    long offset,
    # [in]
    long count,
    # [retval][out]
    BSTR *data)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *appendData )(
    IXMLDOMComment * This,
    # [in]
    BSTR data)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *insertData )(
    IXMLDOMComment * This,
    # [in]
    long offset,
    # [in]
    BSTR data)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *deleteData )(
    IXMLDOMComment * This,
    # [in]
    long offset,
    # [in]
    long count)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *replaceData )(
    IXMLDOMComment * This,
    # [in]
    long offset,
    # [in]
    long count,
    # [in]
    BSTR data)

    END_INTERFACE

IXMLDOMComment: "interface" = None
    CONST_VTBL struct IXMLDOMCommentVtbl *lpVtbl



# #ifdef COBJMACROS


IXMLDOMComment_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLDOMComment_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLDOMComment_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLDOMComment_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IXMLDOMComment_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IXMLDOMComment_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IXMLDOMComment_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IXMLDOMComment_get_nodeName = lambda This,name: None
(This).lpVtbl . get_nodeName(This,name)

IXMLDOMComment_get_nodeValue = lambda This,value: None
(This).lpVtbl . get_nodeValue(This,value)

IXMLDOMComment_put_nodeValue = lambda This,value: None
(This).lpVtbl . put_nodeValue(This,value)

IXMLDOMComment_get_nodeType = lambda This,type: None
(This).lpVtbl . get_nodeType(This,type)

IXMLDOMComment_get_parentNode = lambda This,parent: None
(This).lpVtbl . get_parentNode(This,parent)

IXMLDOMComment_get_childNodes = lambda This,childList: None
(This).lpVtbl . get_childNodes(This,childList)

IXMLDOMComment_get_firstChild = lambda This,firstChild: None
(This).lpVtbl . get_firstChild(This,firstChild)

IXMLDOMComment_get_lastChild = lambda This,lastChild: None
(This).lpVtbl . get_lastChild(This,lastChild)

IXMLDOMComment_get_previousSibling = lambda This,previousSibling: None
(This).lpVtbl . get_previousSibling(This,previousSibling)

IXMLDOMComment_get_nextSibling = lambda This,nextSibling: None
(This).lpVtbl . get_nextSibling(This,nextSibling)

IXMLDOMComment_get_attributes = lambda This,attributeMap: None
(This).lpVtbl . get_attributes(This,attributeMap)

IXMLDOMComment_insertBefore = lambda This,newChild,refChild,outNewChild: None
(This).lpVtbl . insertBefore(This,newChild,refChild,outNewChild)

IXMLDOMComment_replaceChild = lambda This,newChild,oldChild,outOldChild: None
(This).lpVtbl . replaceChild(This,newChild,oldChild,outOldChild)

IXMLDOMComment_removeChild = lambda This,childNode,oldChild: None
(This).lpVtbl . removeChild(This,childNode,oldChild)

IXMLDOMComment_appendChild = lambda This,newChild,outNewChild: None
(This).lpVtbl . appendChild(This,newChild,outNewChild)

IXMLDOMComment_hasChildNodes = lambda This,hasChild: None
(This).lpVtbl . hasChildNodes(This,hasChild)

IXMLDOMComment_get_ownerDocument = lambda This,DOMDocument: None
(This).lpVtbl . get_ownerDocument(This,DOMDocument)

IXMLDOMComment_cloneNode = lambda This,deep,cloneRoot: None
(This).lpVtbl . cloneNode(This,deep,cloneRoot)

IXMLDOMComment_get_nodeTypeString = lambda This,nodeType: None
(This).lpVtbl . get_nodeTypeString(This,nodeType)

IXMLDOMComment_get_text = lambda This,text: None
(This).lpVtbl . get_text(This,text)

IXMLDOMComment_put_text = lambda This,text: None
(This).lpVtbl . put_text(This,text)

IXMLDOMComment_get_specified = lambda This,isSpecified: None
(This).lpVtbl . get_specified(This,isSpecified)

IXMLDOMComment_get_definition = lambda This,definitionNode: None
(This).lpVtbl . get_definition(This,definitionNode)

IXMLDOMComment_get_nodeTypedValue = lambda This,typedValue: None
(This).lpVtbl . get_nodeTypedValue(This,typedValue)

IXMLDOMComment_put_nodeTypedValue = lambda This,typedValue: None
(This).lpVtbl . put_nodeTypedValue(This,typedValue)

IXMLDOMComment_get_dataType = lambda This,dataTypeName: None
(This).lpVtbl . get_dataType(This,dataTypeName)

IXMLDOMComment_put_dataType = lambda This,dataTypeName: None
(This).lpVtbl . put_dataType(This,dataTypeName)

IXMLDOMComment_get_xml = lambda This,xmlString: None
(This).lpVtbl . get_xml(This,xmlString)

IXMLDOMComment_transformNode = lambda This,stylesheet,xmlString: None
(This).lpVtbl . transformNode(This,stylesheet,xmlString)

IXMLDOMComment_selectNodes = lambda This,queryString,resultList: None
(This).lpVtbl . selectNodes(This,queryString,resultList)

IXMLDOMComment_selectSingleNode = lambda This,queryString,resultNode: None
(This).lpVtbl . selectSingleNode(This,queryString,resultNode)

IXMLDOMComment_get_parsed = lambda This,isParsed: None
(This).lpVtbl . get_parsed(This,isParsed)

IXMLDOMComment_get_namespaceURI = lambda This,namespaceURI: None
(This).lpVtbl . get_namespaceURI(This,namespaceURI)

IXMLDOMComment_get_prefix = lambda This,prefixString: None
(This).lpVtbl . get_prefix(This,prefixString)

IXMLDOMComment_get_baseName = lambda This,nameString: None
(This).lpVtbl . get_baseName(This,nameString)

IXMLDOMComment_transformNodeToObject = lambda This,stylesheet,outputObject: None
(This).lpVtbl . transformNodeToObject(This,stylesheet,outputObject)


IXMLDOMComment_get_data = lambda This,data: None
(This).lpVtbl . get_data(This,data)

IXMLDOMComment_put_data = lambda This,data: None
(This).lpVtbl . put_data(This,data)

IXMLDOMComment_get_length = lambda This,dataLength: None
(This).lpVtbl . get_length(This,dataLength)

IXMLDOMComment_substringData = lambda This,offset,count,data: None
(This).lpVtbl . substringData(This,offset,count,data)

IXMLDOMComment_appendData = lambda This,data: None
(This).lpVtbl . appendData(This,data)

IXMLDOMComment_insertData = lambda This,offset,data: None
(This).lpVtbl . insertData(This,offset,data)

IXMLDOMComment_deleteData = lambda This,offset,count: None
(This).lpVtbl . deleteData(This,offset,count)

IXMLDOMComment_replaceData = lambda This,offset,count,data: None
(This).lpVtbl . replaceData(This,offset,count,data)


# #endif /* COBJMACROS */


# #endif 	/* C style interface */




# #endif 	/* __IXMLDOMComment_INTERFACE_DEFINED__ */


# #ifndef __IXMLDOMProcessingInstruction_INTERFACE_DEFINED__
__IXMLDOMProcessingInstruction_INTERFACE_DEFINED__ = True

# interface IXMLDOMProcessingInstruction
# [unique][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_IXMLDOMProcessingInstruction

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(C04F983E60):
    IXMLDOMProcessingInstruction : public IXMLDOMNode
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_target( /* [retval][out] */ BSTR *name) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_data( /* [retval][out] */ BSTR *value) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_data( /* [in] */ BSTR value) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLDOMProcessingInstructionVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IXMLDOMProcessingInstruction * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeName )(
    IXMLDOMProcessingInstruction * This,
    # [retval][out]
    BSTR *name)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeValue )(
    IXMLDOMProcessingInstruction * This,
    # [retval][out]
    VARIANT *value)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_nodeValue )(
    IXMLDOMProcessingInstruction * This,
    # [in]
    VARIANT value)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeType )(
    IXMLDOMProcessingInstruction * This,
    # [retval][out]
    DOMNodeType *type)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parentNode )(
    IXMLDOMProcessingInstruction * This,
    # [retval][out]
    IXMLDOMNode **parent)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_childNodes )(
    IXMLDOMProcessingInstruction * This,
    # [retval][out]
    IXMLDOMNodeList **childList)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_firstChild )(
    IXMLDOMProcessingInstruction * This,
    # [retval][out]
    IXMLDOMNode **firstChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_lastChild )(
    IXMLDOMProcessingInstruction * This,
    # [retval][out]
    IXMLDOMNode **lastChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_previousSibling )(
    IXMLDOMProcessingInstruction * This,
    # [retval][out]
    IXMLDOMNode **previousSibling)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nextSibling )(
    IXMLDOMProcessingInstruction * This,
    # [retval][out]
    IXMLDOMNode **nextSibling)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_attributes )(
    IXMLDOMProcessingInstruction * This,
    # [retval][out]
    IXMLDOMNamedNodeMap **attributeMap)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *insertBefore )(
    IXMLDOMProcessingInstruction * This,
    # [in]
    IXMLDOMNode *newChild,
    # [in]
    VARIANT refChild,
    # [retval][out]
    IXMLDOMNode **outNewChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *replaceChild )(
    IXMLDOMProcessingInstruction * This,
    # [in]
    IXMLDOMNode *newChild,
    # [in]
    IXMLDOMNode *oldChild,
    # [retval][out]
    IXMLDOMNode **outOldChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *removeChild )(
    IXMLDOMProcessingInstruction * This,
    # [in]
    IXMLDOMNode *childNode,
    # [retval][out]
    IXMLDOMNode **oldChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *appendChild )(
    IXMLDOMProcessingInstruction * This,
    # [in]
    IXMLDOMNode *newChild,
    # [retval][out]
    IXMLDOMNode **outNewChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *hasChildNodes )(
    IXMLDOMProcessingInstruction * This,
    # [retval][out]
    VARIANT_BOOL *hasChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_ownerDocument )(
    IXMLDOMProcessingInstruction * This,
    # [retval][out]
    IXMLDOMDocument **DOMDocument)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *cloneNode )(
    IXMLDOMProcessingInstruction * This,
    # [in]
    VARIANT_BOOL deep,
    # [retval][out]
    IXMLDOMNode **cloneRoot)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeTypeString )(
    IXMLDOMProcessingInstruction * This,
    # [out][retval]
    BSTR *nodeType)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_text )(
    IXMLDOMProcessingInstruction * This,
    # [out][retval]
    BSTR *text)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_text )(
    IXMLDOMProcessingInstruction * This,
    # [in]
    BSTR text)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_specified )(
    IXMLDOMProcessingInstruction * This,
    # [retval][out]
    VARIANT_BOOL *isSpecified)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_definition )(
    IXMLDOMProcessingInstruction * This,
    # [out][retval]
    IXMLDOMNode **definitionNode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeTypedValue )(
    IXMLDOMProcessingInstruction * This,
    # [out][retval]
    VARIANT *typedValue)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_nodeTypedValue )(
    IXMLDOMProcessingInstruction * This,
    # [in]
    VARIANT typedValue)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_dataType )(
    IXMLDOMProcessingInstruction * This,
    # [out][retval]
    VARIANT *dataTypeName)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_dataType )(
    IXMLDOMProcessingInstruction * This,
    # [in]
    BSTR dataTypeName)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_xml )(
    IXMLDOMProcessingInstruction * This,
    # [out][retval]
    BSTR *xmlString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *transformNode )(
    IXMLDOMProcessingInstruction * This,
    # [in]
    IXMLDOMNode *stylesheet,
    # [out][retval]
    BSTR *xmlString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *selectNodes )(
    IXMLDOMProcessingInstruction * This,
    # [in]
    BSTR queryString,
    # [out][retval]
    IXMLDOMNodeList **resultList)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *selectSingleNode )(
    IXMLDOMProcessingInstruction * This,
    # [in]
    BSTR queryString,
    # [out][retval]
    IXMLDOMNode **resultNode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parsed )(
    IXMLDOMProcessingInstruction * This,
    # [out][retval]
    VARIANT_BOOL *isParsed)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_namespaceURI )(
    IXMLDOMProcessingInstruction * This,
    # [out][retval]
    BSTR *namespaceURI)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_prefix )(
    IXMLDOMProcessingInstruction * This,
    # [out][retval]
    BSTR *prefixString)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_baseName )(
    IXMLDOMProcessingInstruction * This,
    # [out][retval]
    BSTR *nameString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *transformNodeToObject )(
    IXMLDOMProcessingInstruction * This,
    # [in]
    IXMLDOMNode *stylesheet,
    # [in]
    VARIANT outputObject)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_target )(
    IXMLDOMProcessingInstruction * This,
    # [retval][out]
    BSTR *name)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_data )(
    IXMLDOMProcessingInstruction * This,
    # [retval][out]
    BSTR *value)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_data )(
    IXMLDOMProcessingInstruction * This,
    # [in]
    BSTR value)

    END_INTERFACE

IXMLDOMProcessingInstruction: "interface" = None
    CONST_VTBL struct IXMLDOMProcessingInstructionVtbl *lpVtbl



# #ifdef COBJMACROS


IXMLDOMProcessingInstruction_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLDOMProcessingInstruction_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLDOMProcessingInstruction_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLDOMProcessingInstruction_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IXMLDOMProcessingInstruction_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IXMLDOMProcessingInstruction_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IXMLDOMProcessingInstruction_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IXMLDOMProcessingInstruction_get_nodeName = lambda This,name: None
(This).lpVtbl . get_nodeName(This,name)

IXMLDOMProcessingInstruction_get_nodeValue = lambda This,value: None
(This).lpVtbl . get_nodeValue(This,value)

IXMLDOMProcessingInstruction_put_nodeValue = lambda This,value: None
(This).lpVtbl . put_nodeValue(This,value)

IXMLDOMProcessingInstruction_get_nodeType = lambda This,type: None
(This).lpVtbl . get_nodeType(This,type)

IXMLDOMProcessingInstruction_get_parentNode = lambda This,parent: None
(This).lpVtbl . get_parentNode(This,parent)

IXMLDOMProcessingInstruction_get_childNodes = lambda This,childList: None
(This).lpVtbl . get_childNodes(This,childList)

IXMLDOMProcessingInstruction_get_firstChild = lambda This,firstChild: None
(This).lpVtbl . get_firstChild(This,firstChild)

IXMLDOMProcessingInstruction_get_lastChild = lambda This,lastChild: None
(This).lpVtbl . get_lastChild(This,lastChild)

IXMLDOMProcessingInstruction_get_previousSibling = lambda This,previousSibling: None
(This).lpVtbl . get_previousSibling(This,previousSibling)

IXMLDOMProcessingInstruction_get_nextSibling = lambda This,nextSibling: None
(This).lpVtbl . get_nextSibling(This,nextSibling)

IXMLDOMProcessingInstruction_get_attributes = lambda This,attributeMap: None
(This).lpVtbl . get_attributes(This,attributeMap)

IXMLDOMProcessingInstruction_insertBefore = lambda This,newChild,refChild,outNewChild: None
(This).lpVtbl . insertBefore(This,newChild,refChild,outNewChild)

IXMLDOMProcessingInstruction_replaceChild = lambda This,newChild,oldChild,outOldChild: None
(This).lpVtbl . replaceChild(This,newChild,oldChild,outOldChild)

IXMLDOMProcessingInstruction_removeChild = lambda This,childNode,oldChild: None
(This).lpVtbl . removeChild(This,childNode,oldChild)

IXMLDOMProcessingInstruction_appendChild = lambda This,newChild,outNewChild: None
(This).lpVtbl . appendChild(This,newChild,outNewChild)

IXMLDOMProcessingInstruction_hasChildNodes = lambda This,hasChild: None
(This).lpVtbl . hasChildNodes(This,hasChild)

IXMLDOMProcessingInstruction_get_ownerDocument = lambda This,DOMDocument: None
(This).lpVtbl . get_ownerDocument(This,DOMDocument)

IXMLDOMProcessingInstruction_cloneNode = lambda This,deep,cloneRoot: None
(This).lpVtbl . cloneNode(This,deep,cloneRoot)

IXMLDOMProcessingInstruction_get_nodeTypeString = lambda This,nodeType: None
(This).lpVtbl . get_nodeTypeString(This,nodeType)

IXMLDOMProcessingInstruction_get_text = lambda This,text: None
(This).lpVtbl . get_text(This,text)

IXMLDOMProcessingInstruction_put_text = lambda This,text: None
(This).lpVtbl . put_text(This,text)

IXMLDOMProcessingInstruction_get_specified = lambda This,isSpecified: None
(This).lpVtbl . get_specified(This,isSpecified)

IXMLDOMProcessingInstruction_get_definition = lambda This,definitionNode: None
(This).lpVtbl . get_definition(This,definitionNode)

IXMLDOMProcessingInstruction_get_nodeTypedValue = lambda This,typedValue: None
(This).lpVtbl . get_nodeTypedValue(This,typedValue)

IXMLDOMProcessingInstruction_put_nodeTypedValue = lambda This,typedValue: None
(This).lpVtbl . put_nodeTypedValue(This,typedValue)

IXMLDOMProcessingInstruction_get_dataType = lambda This,dataTypeName: None
(This).lpVtbl . get_dataType(This,dataTypeName)

IXMLDOMProcessingInstruction_put_dataType = lambda This,dataTypeName: None
(This).lpVtbl . put_dataType(This,dataTypeName)

IXMLDOMProcessingInstruction_get_xml = lambda This,xmlString: None
(This).lpVtbl . get_xml(This,xmlString)

IXMLDOMProcessingInstruction_transformNode = lambda This,stylesheet,xmlString: None
(This).lpVtbl . transformNode(This,stylesheet,xmlString)

IXMLDOMProcessingInstruction_selectNodes = lambda This,queryString,resultList: None
(This).lpVtbl . selectNodes(This,queryString,resultList)

IXMLDOMProcessingInstruction_selectSingleNode = lambda This,queryString,resultNode: None
(This).lpVtbl . selectSingleNode(This,queryString,resultNode)

IXMLDOMProcessingInstruction_get_parsed = lambda This,isParsed: None
(This).lpVtbl . get_parsed(This,isParsed)

IXMLDOMProcessingInstruction_get_namespaceURI = lambda This,namespaceURI: None
(This).lpVtbl . get_namespaceURI(This,namespaceURI)

IXMLDOMProcessingInstruction_get_prefix = lambda This,prefixString: None
(This).lpVtbl . get_prefix(This,prefixString)

IXMLDOMProcessingInstruction_get_baseName = lambda This,nameString: None
(This).lpVtbl . get_baseName(This,nameString)

IXMLDOMProcessingInstruction_transformNodeToObject = lambda This,stylesheet,outputObject: None
(This).lpVtbl . transformNodeToObject(This,stylesheet,outputObject)


IXMLDOMProcessingInstruction_get_target = lambda This,name: None
(This).lpVtbl . get_target(This,name)

IXMLDOMProcessingInstruction_get_data = lambda This,value: None
(This).lpVtbl . get_data(This,value)

IXMLDOMProcessingInstruction_put_data = lambda This,value: None
(This).lpVtbl . put_data(This,value)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMProcessingInstruction_get_target_Proxy(
IXMLDOMProcessingInstruction * This,
# [retval][out]
BSTR *name)


def IXMLDOMProcessingInstruction_get_target_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMProcessingInstruction_get_data_Proxy(
IXMLDOMProcessingInstruction * This,
# [retval][out]
BSTR *value)


def IXMLDOMProcessingInstruction_get_data_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IXMLDOMProcessingInstruction_put_data_Proxy(
IXMLDOMProcessingInstruction * This,
# [in]
BSTR value)


def IXMLDOMProcessingInstruction_put_data_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXMLDOMProcessingInstruction_INTERFACE_DEFINED__ */


# #ifndef __IXMLDOMCDATASection_INTERFACE_DEFINED__
__IXMLDOMCDATASection_INTERFACE_DEFINED__ = True

# interface IXMLDOMCDATASection
# [unique][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_IXMLDOMCDATASection

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(C04F983E60):
    IXMLDOMCDATASection : public IXMLDOMText
    # public:  (we are all consenting adults here)

# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLDOMCDATASectionVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IXMLDOMCDATASection * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeName )(
    IXMLDOMCDATASection * This,
    # [retval][out]
    BSTR *name)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeValue )(
    IXMLDOMCDATASection * This,
    # [retval][out]
    VARIANT *value)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_nodeValue )(
    IXMLDOMCDATASection * This,
    # [in]
    VARIANT value)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeType )(
    IXMLDOMCDATASection * This,
    # [retval][out]
    DOMNodeType *type)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parentNode )(
    IXMLDOMCDATASection * This,
    # [retval][out]
    IXMLDOMNode **parent)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_childNodes )(
    IXMLDOMCDATASection * This,
    # [retval][out]
    IXMLDOMNodeList **childList)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_firstChild )(
    IXMLDOMCDATASection * This,
    # [retval][out]
    IXMLDOMNode **firstChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_lastChild )(
    IXMLDOMCDATASection * This,
    # [retval][out]
    IXMLDOMNode **lastChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_previousSibling )(
    IXMLDOMCDATASection * This,
    # [retval][out]
    IXMLDOMNode **previousSibling)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nextSibling )(
    IXMLDOMCDATASection * This,
    # [retval][out]
    IXMLDOMNode **nextSibling)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_attributes )(
    IXMLDOMCDATASection * This,
    # [retval][out]
    IXMLDOMNamedNodeMap **attributeMap)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *insertBefore )(
    IXMLDOMCDATASection * This,
    # [in]
    IXMLDOMNode *newChild,
    # [in]
    VARIANT refChild,
    # [retval][out]
    IXMLDOMNode **outNewChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *replaceChild )(
    IXMLDOMCDATASection * This,
    # [in]
    IXMLDOMNode *newChild,
    # [in]
    IXMLDOMNode *oldChild,
    # [retval][out]
    IXMLDOMNode **outOldChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *removeChild )(
    IXMLDOMCDATASection * This,
    # [in]
    IXMLDOMNode *childNode,
    # [retval][out]
    IXMLDOMNode **oldChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *appendChild )(
    IXMLDOMCDATASection * This,
    # [in]
    IXMLDOMNode *newChild,
    # [retval][out]
    IXMLDOMNode **outNewChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *hasChildNodes )(
    IXMLDOMCDATASection * This,
    # [retval][out]
    VARIANT_BOOL *hasChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_ownerDocument )(
    IXMLDOMCDATASection * This,
    # [retval][out]
    IXMLDOMDocument **DOMDocument)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *cloneNode )(
    IXMLDOMCDATASection * This,
    # [in]
    VARIANT_BOOL deep,
    # [retval][out]
    IXMLDOMNode **cloneRoot)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeTypeString )(
    IXMLDOMCDATASection * This,
    # [out][retval]
    BSTR *nodeType)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_text )(
    IXMLDOMCDATASection * This,
    # [out][retval]
    BSTR *text)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_text )(
    IXMLDOMCDATASection * This,
    # [in]
    BSTR text)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_specified )(
    IXMLDOMCDATASection * This,
    # [retval][out]
    VARIANT_BOOL *isSpecified)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_definition )(
    IXMLDOMCDATASection * This,
    # [out][retval]
    IXMLDOMNode **definitionNode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeTypedValue )(
    IXMLDOMCDATASection * This,
    # [out][retval]
    VARIANT *typedValue)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_nodeTypedValue )(
    IXMLDOMCDATASection * This,
    # [in]
    VARIANT typedValue)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_dataType )(
    IXMLDOMCDATASection * This,
    # [out][retval]
    VARIANT *dataTypeName)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_dataType )(
    IXMLDOMCDATASection * This,
    # [in]
    BSTR dataTypeName)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_xml )(
    IXMLDOMCDATASection * This,
    # [out][retval]
    BSTR *xmlString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *transformNode )(
    IXMLDOMCDATASection * This,
    # [in]
    IXMLDOMNode *stylesheet,
    # [out][retval]
    BSTR *xmlString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *selectNodes )(
    IXMLDOMCDATASection * This,
    # [in]
    BSTR queryString,
    # [out][retval]
    IXMLDOMNodeList **resultList)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *selectSingleNode )(
    IXMLDOMCDATASection * This,
    # [in]
    BSTR queryString,
    # [out][retval]
    IXMLDOMNode **resultNode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parsed )(
    IXMLDOMCDATASection * This,
    # [out][retval]
    VARIANT_BOOL *isParsed)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_namespaceURI )(
    IXMLDOMCDATASection * This,
    # [out][retval]
    BSTR *namespaceURI)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_prefix )(
    IXMLDOMCDATASection * This,
    # [out][retval]
    BSTR *prefixString)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_baseName )(
    IXMLDOMCDATASection * This,
    # [out][retval]
    BSTR *nameString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *transformNodeToObject )(
    IXMLDOMCDATASection * This,
    # [in]
    IXMLDOMNode *stylesheet,
    # [in]
    VARIANT outputObject)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_data )(
    IXMLDOMCDATASection * This,
    # [retval][out]
    BSTR *data)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_data )(
    IXMLDOMCDATASection * This,
    # [in]
    BSTR data)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_length )(
    IXMLDOMCDATASection * This,
    # [retval][out]
    long *dataLength)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *substringData )(
    IXMLDOMCDATASection * This,
    # [in]
    long offset,
    # [in]
    long count,
    # [retval][out]
    BSTR *data)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *appendData )(
    IXMLDOMCDATASection * This,
    # [in]
    BSTR data)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *insertData )(
    IXMLDOMCDATASection * This,
    # [in]
    long offset,
    # [in]
    BSTR data)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *deleteData )(
    IXMLDOMCDATASection * This,
    # [in]
    long offset,
    # [in]
    long count)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *replaceData )(
    IXMLDOMCDATASection * This,
    # [in]
    long offset,
    # [in]
    long count,
    # [in]
    BSTR data)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *splitText )(
    IXMLDOMCDATASection * This,
    # [in]
    long offset,
    # [retval][out]
    IXMLDOMText **rightHandTextNode)

    END_INTERFACE

IXMLDOMCDATASection: "interface" = None
    CONST_VTBL struct IXMLDOMCDATASectionVtbl *lpVtbl



# #ifdef COBJMACROS


IXMLDOMCDATASection_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLDOMCDATASection_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLDOMCDATASection_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLDOMCDATASection_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IXMLDOMCDATASection_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IXMLDOMCDATASection_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IXMLDOMCDATASection_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IXMLDOMCDATASection_get_nodeName = lambda This,name: None
(This).lpVtbl . get_nodeName(This,name)

IXMLDOMCDATASection_get_nodeValue = lambda This,value: None
(This).lpVtbl . get_nodeValue(This,value)

IXMLDOMCDATASection_put_nodeValue = lambda This,value: None
(This).lpVtbl . put_nodeValue(This,value)

IXMLDOMCDATASection_get_nodeType = lambda This,type: None
(This).lpVtbl . get_nodeType(This,type)

IXMLDOMCDATASection_get_parentNode = lambda This,parent: None
(This).lpVtbl . get_parentNode(This,parent)

IXMLDOMCDATASection_get_childNodes = lambda This,childList: None
(This).lpVtbl . get_childNodes(This,childList)

IXMLDOMCDATASection_get_firstChild = lambda This,firstChild: None
(This).lpVtbl . get_firstChild(This,firstChild)

IXMLDOMCDATASection_get_lastChild = lambda This,lastChild: None
(This).lpVtbl . get_lastChild(This,lastChild)

IXMLDOMCDATASection_get_previousSibling = lambda This,previousSibling: None
(This).lpVtbl . get_previousSibling(This,previousSibling)

IXMLDOMCDATASection_get_nextSibling = lambda This,nextSibling: None
(This).lpVtbl . get_nextSibling(This,nextSibling)

IXMLDOMCDATASection_get_attributes = lambda This,attributeMap: None
(This).lpVtbl . get_attributes(This,attributeMap)

IXMLDOMCDATASection_insertBefore = lambda This,newChild,refChild,outNewChild: None
(This).lpVtbl . insertBefore(This,newChild,refChild,outNewChild)

IXMLDOMCDATASection_replaceChild = lambda This,newChild,oldChild,outOldChild: None
(This).lpVtbl . replaceChild(This,newChild,oldChild,outOldChild)

IXMLDOMCDATASection_removeChild = lambda This,childNode,oldChild: None
(This).lpVtbl . removeChild(This,childNode,oldChild)

IXMLDOMCDATASection_appendChild = lambda This,newChild,outNewChild: None
(This).lpVtbl . appendChild(This,newChild,outNewChild)

IXMLDOMCDATASection_hasChildNodes = lambda This,hasChild: None
(This).lpVtbl . hasChildNodes(This,hasChild)

IXMLDOMCDATASection_get_ownerDocument = lambda This,DOMDocument: None
(This).lpVtbl . get_ownerDocument(This,DOMDocument)

IXMLDOMCDATASection_cloneNode = lambda This,deep,cloneRoot: None
(This).lpVtbl . cloneNode(This,deep,cloneRoot)

IXMLDOMCDATASection_get_nodeTypeString = lambda This,nodeType: None
(This).lpVtbl . get_nodeTypeString(This,nodeType)

IXMLDOMCDATASection_get_text = lambda This,text: None
(This).lpVtbl . get_text(This,text)

IXMLDOMCDATASection_put_text = lambda This,text: None
(This).lpVtbl . put_text(This,text)

IXMLDOMCDATASection_get_specified = lambda This,isSpecified: None
(This).lpVtbl . get_specified(This,isSpecified)

IXMLDOMCDATASection_get_definition = lambda This,definitionNode: None
(This).lpVtbl . get_definition(This,definitionNode)

IXMLDOMCDATASection_get_nodeTypedValue = lambda This,typedValue: None
(This).lpVtbl . get_nodeTypedValue(This,typedValue)

IXMLDOMCDATASection_put_nodeTypedValue = lambda This,typedValue: None
(This).lpVtbl . put_nodeTypedValue(This,typedValue)

IXMLDOMCDATASection_get_dataType = lambda This,dataTypeName: None
(This).lpVtbl . get_dataType(This,dataTypeName)

IXMLDOMCDATASection_put_dataType = lambda This,dataTypeName: None
(This).lpVtbl . put_dataType(This,dataTypeName)

IXMLDOMCDATASection_get_xml = lambda This,xmlString: None
(This).lpVtbl . get_xml(This,xmlString)

IXMLDOMCDATASection_transformNode = lambda This,stylesheet,xmlString: None
(This).lpVtbl . transformNode(This,stylesheet,xmlString)

IXMLDOMCDATASection_selectNodes = lambda This,queryString,resultList: None
(This).lpVtbl . selectNodes(This,queryString,resultList)

IXMLDOMCDATASection_selectSingleNode = lambda This,queryString,resultNode: None
(This).lpVtbl . selectSingleNode(This,queryString,resultNode)

IXMLDOMCDATASection_get_parsed = lambda This,isParsed: None
(This).lpVtbl . get_parsed(This,isParsed)

IXMLDOMCDATASection_get_namespaceURI = lambda This,namespaceURI: None
(This).lpVtbl . get_namespaceURI(This,namespaceURI)

IXMLDOMCDATASection_get_prefix = lambda This,prefixString: None
(This).lpVtbl . get_prefix(This,prefixString)

IXMLDOMCDATASection_get_baseName = lambda This,nameString: None
(This).lpVtbl . get_baseName(This,nameString)

IXMLDOMCDATASection_transformNodeToObject = lambda This,stylesheet,outputObject: None
(This).lpVtbl . transformNodeToObject(This,stylesheet,outputObject)


IXMLDOMCDATASection_get_data = lambda This,data: None
(This).lpVtbl . get_data(This,data)

IXMLDOMCDATASection_put_data = lambda This,data: None
(This).lpVtbl . put_data(This,data)

IXMLDOMCDATASection_get_length = lambda This,dataLength: None
(This).lpVtbl . get_length(This,dataLength)

IXMLDOMCDATASection_substringData = lambda This,offset,count,data: None
(This).lpVtbl . substringData(This,offset,count,data)

IXMLDOMCDATASection_appendData = lambda This,data: None
(This).lpVtbl . appendData(This,data)

IXMLDOMCDATASection_insertData = lambda This,offset,data: None
(This).lpVtbl . insertData(This,offset,data)

IXMLDOMCDATASection_deleteData = lambda This,offset,count: None
(This).lpVtbl . deleteData(This,offset,count)

IXMLDOMCDATASection_replaceData = lambda This,offset,count,data: None
(This).lpVtbl . replaceData(This,offset,count,data)


IXMLDOMCDATASection_splitText = lambda This,offset,rightHandTextNode: None
(This).lpVtbl . splitText(This,offset,rightHandTextNode)


# #endif /* COBJMACROS */


# #endif 	/* C style interface */




# #endif 	/* __IXMLDOMCDATASection_INTERFACE_DEFINED__ */


# #ifndef __IXMLDOMDocumentType_INTERFACE_DEFINED__
__IXMLDOMDocumentType_INTERFACE_DEFINED__ = True

# interface IXMLDOMDocumentType
# [unique][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_IXMLDOMDocumentType

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(C04F983E60):
    IXMLDOMDocumentType : public IXMLDOMNode
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_name( /* [retval][out] */ BSTR *rootName) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_entities( /* [retval][out] */ IXMLDOMNamedNodeMap **entityMap) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_notations( /* [retval][out] */ IXMLDOMNamedNodeMap **notationMap) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLDOMDocumentTypeVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IXMLDOMDocumentType * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeName )(
    IXMLDOMDocumentType * This,
    # [retval][out]
    BSTR *name)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeValue )(
    IXMLDOMDocumentType * This,
    # [retval][out]
    VARIANT *value)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_nodeValue )(
    IXMLDOMDocumentType * This,
    # [in]
    VARIANT value)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeType )(
    IXMLDOMDocumentType * This,
    # [retval][out]
    DOMNodeType *type)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parentNode )(
    IXMLDOMDocumentType * This,
    # [retval][out]
    IXMLDOMNode **parent)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_childNodes )(
    IXMLDOMDocumentType * This,
    # [retval][out]
    IXMLDOMNodeList **childList)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_firstChild )(
    IXMLDOMDocumentType * This,
    # [retval][out]
    IXMLDOMNode **firstChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_lastChild )(
    IXMLDOMDocumentType * This,
    # [retval][out]
    IXMLDOMNode **lastChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_previousSibling )(
    IXMLDOMDocumentType * This,
    # [retval][out]
    IXMLDOMNode **previousSibling)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nextSibling )(
    IXMLDOMDocumentType * This,
    # [retval][out]
    IXMLDOMNode **nextSibling)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_attributes )(
    IXMLDOMDocumentType * This,
    # [retval][out]
    IXMLDOMNamedNodeMap **attributeMap)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *insertBefore )(
    IXMLDOMDocumentType * This,
    # [in]
    IXMLDOMNode *newChild,
    # [in]
    VARIANT refChild,
    # [retval][out]
    IXMLDOMNode **outNewChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *replaceChild )(
    IXMLDOMDocumentType * This,
    # [in]
    IXMLDOMNode *newChild,
    # [in]
    IXMLDOMNode *oldChild,
    # [retval][out]
    IXMLDOMNode **outOldChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *removeChild )(
    IXMLDOMDocumentType * This,
    # [in]
    IXMLDOMNode *childNode,
    # [retval][out]
    IXMLDOMNode **oldChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *appendChild )(
    IXMLDOMDocumentType * This,
    # [in]
    IXMLDOMNode *newChild,
    # [retval][out]
    IXMLDOMNode **outNewChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *hasChildNodes )(
    IXMLDOMDocumentType * This,
    # [retval][out]
    VARIANT_BOOL *hasChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_ownerDocument )(
    IXMLDOMDocumentType * This,
    # [retval][out]
    IXMLDOMDocument **DOMDocument)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *cloneNode )(
    IXMLDOMDocumentType * This,
    # [in]
    VARIANT_BOOL deep,
    # [retval][out]
    IXMLDOMNode **cloneRoot)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeTypeString )(
    IXMLDOMDocumentType * This,
    # [out][retval]
    BSTR *nodeType)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_text )(
    IXMLDOMDocumentType * This,
    # [out][retval]
    BSTR *text)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_text )(
    IXMLDOMDocumentType * This,
    # [in]
    BSTR text)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_specified )(
    IXMLDOMDocumentType * This,
    # [retval][out]
    VARIANT_BOOL *isSpecified)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_definition )(
    IXMLDOMDocumentType * This,
    # [out][retval]
    IXMLDOMNode **definitionNode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeTypedValue )(
    IXMLDOMDocumentType * This,
    # [out][retval]
    VARIANT *typedValue)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_nodeTypedValue )(
    IXMLDOMDocumentType * This,
    # [in]
    VARIANT typedValue)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_dataType )(
    IXMLDOMDocumentType * This,
    # [out][retval]
    VARIANT *dataTypeName)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_dataType )(
    IXMLDOMDocumentType * This,
    # [in]
    BSTR dataTypeName)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_xml )(
    IXMLDOMDocumentType * This,
    # [out][retval]
    BSTR *xmlString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *transformNode )(
    IXMLDOMDocumentType * This,
    # [in]
    IXMLDOMNode *stylesheet,
    # [out][retval]
    BSTR *xmlString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *selectNodes )(
    IXMLDOMDocumentType * This,
    # [in]
    BSTR queryString,
    # [out][retval]
    IXMLDOMNodeList **resultList)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *selectSingleNode )(
    IXMLDOMDocumentType * This,
    # [in]
    BSTR queryString,
    # [out][retval]
    IXMLDOMNode **resultNode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parsed )(
    IXMLDOMDocumentType * This,
    # [out][retval]
    VARIANT_BOOL *isParsed)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_namespaceURI )(
    IXMLDOMDocumentType * This,
    # [out][retval]
    BSTR *namespaceURI)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_prefix )(
    IXMLDOMDocumentType * This,
    # [out][retval]
    BSTR *prefixString)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_baseName )(
    IXMLDOMDocumentType * This,
    # [out][retval]
    BSTR *nameString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *transformNodeToObject )(
    IXMLDOMDocumentType * This,
    # [in]
    IXMLDOMNode *stylesheet,
    # [in]
    VARIANT outputObject)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_name )(
    IXMLDOMDocumentType * This,
    # [retval][out]
    BSTR *rootName)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_entities )(
    IXMLDOMDocumentType * This,
    # [retval][out]
    IXMLDOMNamedNodeMap **entityMap)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_notations )(
    IXMLDOMDocumentType * This,
    # [retval][out]
    IXMLDOMNamedNodeMap **notationMap)

    END_INTERFACE

IXMLDOMDocumentType: "interface" = None
    CONST_VTBL struct IXMLDOMDocumentTypeVtbl *lpVtbl



# #ifdef COBJMACROS


IXMLDOMDocumentType_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLDOMDocumentType_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLDOMDocumentType_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLDOMDocumentType_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IXMLDOMDocumentType_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IXMLDOMDocumentType_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IXMLDOMDocumentType_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IXMLDOMDocumentType_get_nodeName = lambda This,name: None
(This).lpVtbl . get_nodeName(This,name)

IXMLDOMDocumentType_get_nodeValue = lambda This,value: None
(This).lpVtbl . get_nodeValue(This,value)

IXMLDOMDocumentType_put_nodeValue = lambda This,value: None
(This).lpVtbl . put_nodeValue(This,value)

IXMLDOMDocumentType_get_nodeType = lambda This,type: None
(This).lpVtbl . get_nodeType(This,type)

IXMLDOMDocumentType_get_parentNode = lambda This,parent: None
(This).lpVtbl . get_parentNode(This,parent)

IXMLDOMDocumentType_get_childNodes = lambda This,childList: None
(This).lpVtbl . get_childNodes(This,childList)

IXMLDOMDocumentType_get_firstChild = lambda This,firstChild: None
(This).lpVtbl . get_firstChild(This,firstChild)

IXMLDOMDocumentType_get_lastChild = lambda This,lastChild: None
(This).lpVtbl . get_lastChild(This,lastChild)

IXMLDOMDocumentType_get_previousSibling = lambda This,previousSibling: None
(This).lpVtbl . get_previousSibling(This,previousSibling)

IXMLDOMDocumentType_get_nextSibling = lambda This,nextSibling: None
(This).lpVtbl . get_nextSibling(This,nextSibling)

IXMLDOMDocumentType_get_attributes = lambda This,attributeMap: None
(This).lpVtbl . get_attributes(This,attributeMap)

IXMLDOMDocumentType_insertBefore = lambda This,newChild,refChild,outNewChild: None
(This).lpVtbl . insertBefore(This,newChild,refChild,outNewChild)

IXMLDOMDocumentType_replaceChild = lambda This,newChild,oldChild,outOldChild: None
(This).lpVtbl . replaceChild(This,newChild,oldChild,outOldChild)

IXMLDOMDocumentType_removeChild = lambda This,childNode,oldChild: None
(This).lpVtbl . removeChild(This,childNode,oldChild)

IXMLDOMDocumentType_appendChild = lambda This,newChild,outNewChild: None
(This).lpVtbl . appendChild(This,newChild,outNewChild)

IXMLDOMDocumentType_hasChildNodes = lambda This,hasChild: None
(This).lpVtbl . hasChildNodes(This,hasChild)

IXMLDOMDocumentType_get_ownerDocument = lambda This,DOMDocument: None
(This).lpVtbl . get_ownerDocument(This,DOMDocument)

IXMLDOMDocumentType_cloneNode = lambda This,deep,cloneRoot: None
(This).lpVtbl . cloneNode(This,deep,cloneRoot)

IXMLDOMDocumentType_get_nodeTypeString = lambda This,nodeType: None
(This).lpVtbl . get_nodeTypeString(This,nodeType)

IXMLDOMDocumentType_get_text = lambda This,text: None
(This).lpVtbl . get_text(This,text)

IXMLDOMDocumentType_put_text = lambda This,text: None
(This).lpVtbl . put_text(This,text)

IXMLDOMDocumentType_get_specified = lambda This,isSpecified: None
(This).lpVtbl . get_specified(This,isSpecified)

IXMLDOMDocumentType_get_definition = lambda This,definitionNode: None
(This).lpVtbl . get_definition(This,definitionNode)

IXMLDOMDocumentType_get_nodeTypedValue = lambda This,typedValue: None
(This).lpVtbl . get_nodeTypedValue(This,typedValue)

IXMLDOMDocumentType_put_nodeTypedValue = lambda This,typedValue: None
(This).lpVtbl . put_nodeTypedValue(This,typedValue)

IXMLDOMDocumentType_get_dataType = lambda This,dataTypeName: None
(This).lpVtbl . get_dataType(This,dataTypeName)

IXMLDOMDocumentType_put_dataType = lambda This,dataTypeName: None
(This).lpVtbl . put_dataType(This,dataTypeName)

IXMLDOMDocumentType_get_xml = lambda This,xmlString: None
(This).lpVtbl . get_xml(This,xmlString)

IXMLDOMDocumentType_transformNode = lambda This,stylesheet,xmlString: None
(This).lpVtbl . transformNode(This,stylesheet,xmlString)

IXMLDOMDocumentType_selectNodes = lambda This,queryString,resultList: None
(This).lpVtbl . selectNodes(This,queryString,resultList)

IXMLDOMDocumentType_selectSingleNode = lambda This,queryString,resultNode: None
(This).lpVtbl . selectSingleNode(This,queryString,resultNode)

IXMLDOMDocumentType_get_parsed = lambda This,isParsed: None
(This).lpVtbl . get_parsed(This,isParsed)

IXMLDOMDocumentType_get_namespaceURI = lambda This,namespaceURI: None
(This).lpVtbl . get_namespaceURI(This,namespaceURI)

IXMLDOMDocumentType_get_prefix = lambda This,prefixString: None
(This).lpVtbl . get_prefix(This,prefixString)

IXMLDOMDocumentType_get_baseName = lambda This,nameString: None
(This).lpVtbl . get_baseName(This,nameString)

IXMLDOMDocumentType_transformNodeToObject = lambda This,stylesheet,outputObject: None
(This).lpVtbl . transformNodeToObject(This,stylesheet,outputObject)


IXMLDOMDocumentType_get_name = lambda This,rootName: None
(This).lpVtbl . get_name(This,rootName)

IXMLDOMDocumentType_get_entities = lambda This,entityMap: None
(This).lpVtbl . get_entities(This,entityMap)

IXMLDOMDocumentType_get_notations = lambda This,notationMap: None
(This).lpVtbl . get_notations(This,notationMap)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMDocumentType_get_name_Proxy(
IXMLDOMDocumentType * This,
# [retval][out]
BSTR *rootName)


def IXMLDOMDocumentType_get_name_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMDocumentType_get_entities_Proxy(
IXMLDOMDocumentType * This,
# [retval][out]
IXMLDOMNamedNodeMap **entityMap)


def IXMLDOMDocumentType_get_entities_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMDocumentType_get_notations_Proxy(
IXMLDOMDocumentType * This,
# [retval][out]
IXMLDOMNamedNodeMap **notationMap)


def IXMLDOMDocumentType_get_notations_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXMLDOMDocumentType_INTERFACE_DEFINED__ */


# #ifndef __IXMLDOMNotation_INTERFACE_DEFINED__
__IXMLDOMNotation_INTERFACE_DEFINED__ = True

# interface IXMLDOMNotation
# [unique][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_IXMLDOMNotation

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(C04F983E60):
    IXMLDOMNotation : public IXMLDOMNode
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_publicId( /* [retval][out] */ VARIANT *publicID) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_systemId( /* [retval][out] */ VARIANT *systemID) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLDOMNotationVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IXMLDOMNotation * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeName )(
    IXMLDOMNotation * This,
    # [retval][out]
    BSTR *name)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeValue )(
    IXMLDOMNotation * This,
    # [retval][out]
    VARIANT *value)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_nodeValue )(
    IXMLDOMNotation * This,
    # [in]
    VARIANT value)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeType )(
    IXMLDOMNotation * This,
    # [retval][out]
    DOMNodeType *type)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parentNode )(
    IXMLDOMNotation * This,
    # [retval][out]
    IXMLDOMNode **parent)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_childNodes )(
    IXMLDOMNotation * This,
    # [retval][out]
    IXMLDOMNodeList **childList)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_firstChild )(
    IXMLDOMNotation * This,
    # [retval][out]
    IXMLDOMNode **firstChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_lastChild )(
    IXMLDOMNotation * This,
    # [retval][out]
    IXMLDOMNode **lastChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_previousSibling )(
    IXMLDOMNotation * This,
    # [retval][out]
    IXMLDOMNode **previousSibling)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nextSibling )(
    IXMLDOMNotation * This,
    # [retval][out]
    IXMLDOMNode **nextSibling)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_attributes )(
    IXMLDOMNotation * This,
    # [retval][out]
    IXMLDOMNamedNodeMap **attributeMap)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *insertBefore )(
    IXMLDOMNotation * This,
    # [in]
    IXMLDOMNode *newChild,
    # [in]
    VARIANT refChild,
    # [retval][out]
    IXMLDOMNode **outNewChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *replaceChild )(
    IXMLDOMNotation * This,
    # [in]
    IXMLDOMNode *newChild,
    # [in]
    IXMLDOMNode *oldChild,
    # [retval][out]
    IXMLDOMNode **outOldChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *removeChild )(
    IXMLDOMNotation * This,
    # [in]
    IXMLDOMNode *childNode,
    # [retval][out]
    IXMLDOMNode **oldChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *appendChild )(
    IXMLDOMNotation * This,
    # [in]
    IXMLDOMNode *newChild,
    # [retval][out]
    IXMLDOMNode **outNewChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *hasChildNodes )(
    IXMLDOMNotation * This,
    # [retval][out]
    VARIANT_BOOL *hasChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_ownerDocument )(
    IXMLDOMNotation * This,
    # [retval][out]
    IXMLDOMDocument **DOMDocument)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *cloneNode )(
    IXMLDOMNotation * This,
    # [in]
    VARIANT_BOOL deep,
    # [retval][out]
    IXMLDOMNode **cloneRoot)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeTypeString )(
    IXMLDOMNotation * This,
    # [out][retval]
    BSTR *nodeType)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_text )(
    IXMLDOMNotation * This,
    # [out][retval]
    BSTR *text)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_text )(
    IXMLDOMNotation * This,
    # [in]
    BSTR text)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_specified )(
    IXMLDOMNotation * This,
    # [retval][out]
    VARIANT_BOOL *isSpecified)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_definition )(
    IXMLDOMNotation * This,
    # [out][retval]
    IXMLDOMNode **definitionNode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeTypedValue )(
    IXMLDOMNotation * This,
    # [out][retval]
    VARIANT *typedValue)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_nodeTypedValue )(
    IXMLDOMNotation * This,
    # [in]
    VARIANT typedValue)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_dataType )(
    IXMLDOMNotation * This,
    # [out][retval]
    VARIANT *dataTypeName)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_dataType )(
    IXMLDOMNotation * This,
    # [in]
    BSTR dataTypeName)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_xml )(
    IXMLDOMNotation * This,
    # [out][retval]
    BSTR *xmlString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *transformNode )(
    IXMLDOMNotation * This,
    # [in]
    IXMLDOMNode *stylesheet,
    # [out][retval]
    BSTR *xmlString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *selectNodes )(
    IXMLDOMNotation * This,
    # [in]
    BSTR queryString,
    # [out][retval]
    IXMLDOMNodeList **resultList)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *selectSingleNode )(
    IXMLDOMNotation * This,
    # [in]
    BSTR queryString,
    # [out][retval]
    IXMLDOMNode **resultNode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parsed )(
    IXMLDOMNotation * This,
    # [out][retval]
    VARIANT_BOOL *isParsed)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_namespaceURI )(
    IXMLDOMNotation * This,
    # [out][retval]
    BSTR *namespaceURI)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_prefix )(
    IXMLDOMNotation * This,
    # [out][retval]
    BSTR *prefixString)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_baseName )(
    IXMLDOMNotation * This,
    # [out][retval]
    BSTR *nameString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *transformNodeToObject )(
    IXMLDOMNotation * This,
    # [in]
    IXMLDOMNode *stylesheet,
    # [in]
    VARIANT outputObject)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_publicId )(
    IXMLDOMNotation * This,
    # [retval][out]
    VARIANT *publicID)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_systemId )(
    IXMLDOMNotation * This,
    # [retval][out]
    VARIANT *systemID)

    END_INTERFACE

IXMLDOMNotation: "interface" = None
    CONST_VTBL struct IXMLDOMNotationVtbl *lpVtbl



# #ifdef COBJMACROS


IXMLDOMNotation_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLDOMNotation_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLDOMNotation_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLDOMNotation_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IXMLDOMNotation_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IXMLDOMNotation_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IXMLDOMNotation_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IXMLDOMNotation_get_nodeName = lambda This,name: None
(This).lpVtbl . get_nodeName(This,name)

IXMLDOMNotation_get_nodeValue = lambda This,value: None
(This).lpVtbl . get_nodeValue(This,value)

IXMLDOMNotation_put_nodeValue = lambda This,value: None
(This).lpVtbl . put_nodeValue(This,value)

IXMLDOMNotation_get_nodeType = lambda This,type: None
(This).lpVtbl . get_nodeType(This,type)

IXMLDOMNotation_get_parentNode = lambda This,parent: None
(This).lpVtbl . get_parentNode(This,parent)

IXMLDOMNotation_get_childNodes = lambda This,childList: None
(This).lpVtbl . get_childNodes(This,childList)

IXMLDOMNotation_get_firstChild = lambda This,firstChild: None
(This).lpVtbl . get_firstChild(This,firstChild)

IXMLDOMNotation_get_lastChild = lambda This,lastChild: None
(This).lpVtbl . get_lastChild(This,lastChild)

IXMLDOMNotation_get_previousSibling = lambda This,previousSibling: None
(This).lpVtbl . get_previousSibling(This,previousSibling)

IXMLDOMNotation_get_nextSibling = lambda This,nextSibling: None
(This).lpVtbl . get_nextSibling(This,nextSibling)

IXMLDOMNotation_get_attributes = lambda This,attributeMap: None
(This).lpVtbl . get_attributes(This,attributeMap)

IXMLDOMNotation_insertBefore = lambda This,newChild,refChild,outNewChild: None
(This).lpVtbl . insertBefore(This,newChild,refChild,outNewChild)

IXMLDOMNotation_replaceChild = lambda This,newChild,oldChild,outOldChild: None
(This).lpVtbl . replaceChild(This,newChild,oldChild,outOldChild)

IXMLDOMNotation_removeChild = lambda This,childNode,oldChild: None
(This).lpVtbl . removeChild(This,childNode,oldChild)

IXMLDOMNotation_appendChild = lambda This,newChild,outNewChild: None
(This).lpVtbl . appendChild(This,newChild,outNewChild)

IXMLDOMNotation_hasChildNodes = lambda This,hasChild: None
(This).lpVtbl . hasChildNodes(This,hasChild)

IXMLDOMNotation_get_ownerDocument = lambda This,DOMDocument: None
(This).lpVtbl . get_ownerDocument(This,DOMDocument)

IXMLDOMNotation_cloneNode = lambda This,deep,cloneRoot: None
(This).lpVtbl . cloneNode(This,deep,cloneRoot)

IXMLDOMNotation_get_nodeTypeString = lambda This,nodeType: None
(This).lpVtbl . get_nodeTypeString(This,nodeType)

IXMLDOMNotation_get_text = lambda This,text: None
(This).lpVtbl . get_text(This,text)

IXMLDOMNotation_put_text = lambda This,text: None
(This).lpVtbl . put_text(This,text)

IXMLDOMNotation_get_specified = lambda This,isSpecified: None
(This).lpVtbl . get_specified(This,isSpecified)

IXMLDOMNotation_get_definition = lambda This,definitionNode: None
(This).lpVtbl . get_definition(This,definitionNode)

IXMLDOMNotation_get_nodeTypedValue = lambda This,typedValue: None
(This).lpVtbl . get_nodeTypedValue(This,typedValue)

IXMLDOMNotation_put_nodeTypedValue = lambda This,typedValue: None
(This).lpVtbl . put_nodeTypedValue(This,typedValue)

IXMLDOMNotation_get_dataType = lambda This,dataTypeName: None
(This).lpVtbl . get_dataType(This,dataTypeName)

IXMLDOMNotation_put_dataType = lambda This,dataTypeName: None
(This).lpVtbl . put_dataType(This,dataTypeName)

IXMLDOMNotation_get_xml = lambda This,xmlString: None
(This).lpVtbl . get_xml(This,xmlString)

IXMLDOMNotation_transformNode = lambda This,stylesheet,xmlString: None
(This).lpVtbl . transformNode(This,stylesheet,xmlString)

IXMLDOMNotation_selectNodes = lambda This,queryString,resultList: None
(This).lpVtbl . selectNodes(This,queryString,resultList)

IXMLDOMNotation_selectSingleNode = lambda This,queryString,resultNode: None
(This).lpVtbl . selectSingleNode(This,queryString,resultNode)

IXMLDOMNotation_get_parsed = lambda This,isParsed: None
(This).lpVtbl . get_parsed(This,isParsed)

IXMLDOMNotation_get_namespaceURI = lambda This,namespaceURI: None
(This).lpVtbl . get_namespaceURI(This,namespaceURI)

IXMLDOMNotation_get_prefix = lambda This,prefixString: None
(This).lpVtbl . get_prefix(This,prefixString)

IXMLDOMNotation_get_baseName = lambda This,nameString: None
(This).lpVtbl . get_baseName(This,nameString)

IXMLDOMNotation_transformNodeToObject = lambda This,stylesheet,outputObject: None
(This).lpVtbl . transformNodeToObject(This,stylesheet,outputObject)


IXMLDOMNotation_get_publicId = lambda This,publicID: None
(This).lpVtbl . get_publicId(This,publicID)

IXMLDOMNotation_get_systemId = lambda This,systemID: None
(This).lpVtbl . get_systemId(This,systemID)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMNotation_get_publicId_Proxy(
IXMLDOMNotation * This,
# [retval][out]
VARIANT *publicID)


def IXMLDOMNotation_get_publicId_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMNotation_get_systemId_Proxy(
IXMLDOMNotation * This,
# [retval][out]
VARIANT *systemID)


def IXMLDOMNotation_get_systemId_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXMLDOMNotation_INTERFACE_DEFINED__ */


# #ifndef __IXMLDOMEntity_INTERFACE_DEFINED__
__IXMLDOMEntity_INTERFACE_DEFINED__ = True

# interface IXMLDOMEntity
# [unique][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_IXMLDOMEntity

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(C04F983E60):
    IXMLDOMEntity : public IXMLDOMNode
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_publicId( /* [retval][out] */ VARIANT *publicID) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_systemId( /* [retval][out] */ VARIANT *systemID) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_notationName( /* [retval][out] */ BSTR *name) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLDOMEntityVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IXMLDOMEntity * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeName )(
    IXMLDOMEntity * This,
    # [retval][out]
    BSTR *name)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeValue )(
    IXMLDOMEntity * This,
    # [retval][out]
    VARIANT *value)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_nodeValue )(
    IXMLDOMEntity * This,
    # [in]
    VARIANT value)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeType )(
    IXMLDOMEntity * This,
    # [retval][out]
    DOMNodeType *type)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parentNode )(
    IXMLDOMEntity * This,
    # [retval][out]
    IXMLDOMNode **parent)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_childNodes )(
    IXMLDOMEntity * This,
    # [retval][out]
    IXMLDOMNodeList **childList)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_firstChild )(
    IXMLDOMEntity * This,
    # [retval][out]
    IXMLDOMNode **firstChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_lastChild )(
    IXMLDOMEntity * This,
    # [retval][out]
    IXMLDOMNode **lastChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_previousSibling )(
    IXMLDOMEntity * This,
    # [retval][out]
    IXMLDOMNode **previousSibling)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nextSibling )(
    IXMLDOMEntity * This,
    # [retval][out]
    IXMLDOMNode **nextSibling)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_attributes )(
    IXMLDOMEntity * This,
    # [retval][out]
    IXMLDOMNamedNodeMap **attributeMap)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *insertBefore )(
    IXMLDOMEntity * This,
    # [in]
    IXMLDOMNode *newChild,
    # [in]
    VARIANT refChild,
    # [retval][out]
    IXMLDOMNode **outNewChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *replaceChild )(
    IXMLDOMEntity * This,
    # [in]
    IXMLDOMNode *newChild,
    # [in]
    IXMLDOMNode *oldChild,
    # [retval][out]
    IXMLDOMNode **outOldChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *removeChild )(
    IXMLDOMEntity * This,
    # [in]
    IXMLDOMNode *childNode,
    # [retval][out]
    IXMLDOMNode **oldChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *appendChild )(
    IXMLDOMEntity * This,
    # [in]
    IXMLDOMNode *newChild,
    # [retval][out]
    IXMLDOMNode **outNewChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *hasChildNodes )(
    IXMLDOMEntity * This,
    # [retval][out]
    VARIANT_BOOL *hasChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_ownerDocument )(
    IXMLDOMEntity * This,
    # [retval][out]
    IXMLDOMDocument **DOMDocument)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *cloneNode )(
    IXMLDOMEntity * This,
    # [in]
    VARIANT_BOOL deep,
    # [retval][out]
    IXMLDOMNode **cloneRoot)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeTypeString )(
    IXMLDOMEntity * This,
    # [out][retval]
    BSTR *nodeType)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_text )(
    IXMLDOMEntity * This,
    # [out][retval]
    BSTR *text)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_text )(
    IXMLDOMEntity * This,
    # [in]
    BSTR text)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_specified )(
    IXMLDOMEntity * This,
    # [retval][out]
    VARIANT_BOOL *isSpecified)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_definition )(
    IXMLDOMEntity * This,
    # [out][retval]
    IXMLDOMNode **definitionNode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeTypedValue )(
    IXMLDOMEntity * This,
    # [out][retval]
    VARIANT *typedValue)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_nodeTypedValue )(
    IXMLDOMEntity * This,
    # [in]
    VARIANT typedValue)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_dataType )(
    IXMLDOMEntity * This,
    # [out][retval]
    VARIANT *dataTypeName)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_dataType )(
    IXMLDOMEntity * This,
    # [in]
    BSTR dataTypeName)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_xml )(
    IXMLDOMEntity * This,
    # [out][retval]
    BSTR *xmlString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *transformNode )(
    IXMLDOMEntity * This,
    # [in]
    IXMLDOMNode *stylesheet,
    # [out][retval]
    BSTR *xmlString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *selectNodes )(
    IXMLDOMEntity * This,
    # [in]
    BSTR queryString,
    # [out][retval]
    IXMLDOMNodeList **resultList)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *selectSingleNode )(
    IXMLDOMEntity * This,
    # [in]
    BSTR queryString,
    # [out][retval]
    IXMLDOMNode **resultNode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parsed )(
    IXMLDOMEntity * This,
    # [out][retval]
    VARIANT_BOOL *isParsed)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_namespaceURI )(
    IXMLDOMEntity * This,
    # [out][retval]
    BSTR *namespaceURI)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_prefix )(
    IXMLDOMEntity * This,
    # [out][retval]
    BSTR *prefixString)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_baseName )(
    IXMLDOMEntity * This,
    # [out][retval]
    BSTR *nameString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *transformNodeToObject )(
    IXMLDOMEntity * This,
    # [in]
    IXMLDOMNode *stylesheet,
    # [in]
    VARIANT outputObject)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_publicId )(
    IXMLDOMEntity * This,
    # [retval][out]
    VARIANT *publicID)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_systemId )(
    IXMLDOMEntity * This,
    # [retval][out]
    VARIANT *systemID)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_notationName )(
    IXMLDOMEntity * This,
    # [retval][out]
    BSTR *name)

    END_INTERFACE

IXMLDOMEntity: "interface" = None
    CONST_VTBL struct IXMLDOMEntityVtbl *lpVtbl



# #ifdef COBJMACROS


IXMLDOMEntity_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLDOMEntity_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLDOMEntity_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLDOMEntity_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IXMLDOMEntity_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IXMLDOMEntity_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IXMLDOMEntity_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IXMLDOMEntity_get_nodeName = lambda This,name: None
(This).lpVtbl . get_nodeName(This,name)

IXMLDOMEntity_get_nodeValue = lambda This,value: None
(This).lpVtbl . get_nodeValue(This,value)

IXMLDOMEntity_put_nodeValue = lambda This,value: None
(This).lpVtbl . put_nodeValue(This,value)

IXMLDOMEntity_get_nodeType = lambda This,type: None
(This).lpVtbl . get_nodeType(This,type)

IXMLDOMEntity_get_parentNode = lambda This,parent: None
(This).lpVtbl . get_parentNode(This,parent)

IXMLDOMEntity_get_childNodes = lambda This,childList: None
(This).lpVtbl . get_childNodes(This,childList)

IXMLDOMEntity_get_firstChild = lambda This,firstChild: None
(This).lpVtbl . get_firstChild(This,firstChild)

IXMLDOMEntity_get_lastChild = lambda This,lastChild: None
(This).lpVtbl . get_lastChild(This,lastChild)

IXMLDOMEntity_get_previousSibling = lambda This,previousSibling: None
(This).lpVtbl . get_previousSibling(This,previousSibling)

IXMLDOMEntity_get_nextSibling = lambda This,nextSibling: None
(This).lpVtbl . get_nextSibling(This,nextSibling)

IXMLDOMEntity_get_attributes = lambda This,attributeMap: None
(This).lpVtbl . get_attributes(This,attributeMap)

IXMLDOMEntity_insertBefore = lambda This,newChild,refChild,outNewChild: None
(This).lpVtbl . insertBefore(This,newChild,refChild,outNewChild)

IXMLDOMEntity_replaceChild = lambda This,newChild,oldChild,outOldChild: None
(This).lpVtbl . replaceChild(This,newChild,oldChild,outOldChild)

IXMLDOMEntity_removeChild = lambda This,childNode,oldChild: None
(This).lpVtbl . removeChild(This,childNode,oldChild)

IXMLDOMEntity_appendChild = lambda This,newChild,outNewChild: None
(This).lpVtbl . appendChild(This,newChild,outNewChild)

IXMLDOMEntity_hasChildNodes = lambda This,hasChild: None
(This).lpVtbl . hasChildNodes(This,hasChild)

IXMLDOMEntity_get_ownerDocument = lambda This,DOMDocument: None
(This).lpVtbl . get_ownerDocument(This,DOMDocument)

IXMLDOMEntity_cloneNode = lambda This,deep,cloneRoot: None
(This).lpVtbl . cloneNode(This,deep,cloneRoot)

IXMLDOMEntity_get_nodeTypeString = lambda This,nodeType: None
(This).lpVtbl . get_nodeTypeString(This,nodeType)

IXMLDOMEntity_get_text = lambda This,text: None
(This).lpVtbl . get_text(This,text)

IXMLDOMEntity_put_text = lambda This,text: None
(This).lpVtbl . put_text(This,text)

IXMLDOMEntity_get_specified = lambda This,isSpecified: None
(This).lpVtbl . get_specified(This,isSpecified)

IXMLDOMEntity_get_definition = lambda This,definitionNode: None
(This).lpVtbl . get_definition(This,definitionNode)

IXMLDOMEntity_get_nodeTypedValue = lambda This,typedValue: None
(This).lpVtbl . get_nodeTypedValue(This,typedValue)

IXMLDOMEntity_put_nodeTypedValue = lambda This,typedValue: None
(This).lpVtbl . put_nodeTypedValue(This,typedValue)

IXMLDOMEntity_get_dataType = lambda This,dataTypeName: None
(This).lpVtbl . get_dataType(This,dataTypeName)

IXMLDOMEntity_put_dataType = lambda This,dataTypeName: None
(This).lpVtbl . put_dataType(This,dataTypeName)

IXMLDOMEntity_get_xml = lambda This,xmlString: None
(This).lpVtbl . get_xml(This,xmlString)

IXMLDOMEntity_transformNode = lambda This,stylesheet,xmlString: None
(This).lpVtbl . transformNode(This,stylesheet,xmlString)

IXMLDOMEntity_selectNodes = lambda This,queryString,resultList: None
(This).lpVtbl . selectNodes(This,queryString,resultList)

IXMLDOMEntity_selectSingleNode = lambda This,queryString,resultNode: None
(This).lpVtbl . selectSingleNode(This,queryString,resultNode)

IXMLDOMEntity_get_parsed = lambda This,isParsed: None
(This).lpVtbl . get_parsed(This,isParsed)

IXMLDOMEntity_get_namespaceURI = lambda This,namespaceURI: None
(This).lpVtbl . get_namespaceURI(This,namespaceURI)

IXMLDOMEntity_get_prefix = lambda This,prefixString: None
(This).lpVtbl . get_prefix(This,prefixString)

IXMLDOMEntity_get_baseName = lambda This,nameString: None
(This).lpVtbl . get_baseName(This,nameString)

IXMLDOMEntity_transformNodeToObject = lambda This,stylesheet,outputObject: None
(This).lpVtbl . transformNodeToObject(This,stylesheet,outputObject)


IXMLDOMEntity_get_publicId = lambda This,publicID: None
(This).lpVtbl . get_publicId(This,publicID)

IXMLDOMEntity_get_systemId = lambda This,systemID: None
(This).lpVtbl . get_systemId(This,systemID)

IXMLDOMEntity_get_notationName = lambda This,name: None
(This).lpVtbl . get_notationName(This,name)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMEntity_get_publicId_Proxy(
IXMLDOMEntity * This,
# [retval][out]
VARIANT *publicID)


def IXMLDOMEntity_get_publicId_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMEntity_get_systemId_Proxy(
IXMLDOMEntity * This,
# [retval][out]
VARIANT *systemID)


def IXMLDOMEntity_get_systemId_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMEntity_get_notationName_Proxy(
IXMLDOMEntity * This,
# [retval][out]
BSTR *name)


def IXMLDOMEntity_get_notationName_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXMLDOMEntity_INTERFACE_DEFINED__ */


# #ifndef __IXMLDOMEntityReference_INTERFACE_DEFINED__
__IXMLDOMEntityReference_INTERFACE_DEFINED__ = True

# interface IXMLDOMEntityReference
# [unique][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_IXMLDOMEntityReference

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(C04F983E60):
    IXMLDOMEntityReference : public IXMLDOMNode
    # public:  (we are all consenting adults here)

# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLDOMEntityReferenceVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IXMLDOMEntityReference * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeName )(
    IXMLDOMEntityReference * This,
    # [retval][out]
    BSTR *name)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeValue )(
    IXMLDOMEntityReference * This,
    # [retval][out]
    VARIANT *value)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_nodeValue )(
    IXMLDOMEntityReference * This,
    # [in]
    VARIANT value)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeType )(
    IXMLDOMEntityReference * This,
    # [retval][out]
    DOMNodeType *type)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parentNode )(
    IXMLDOMEntityReference * This,
    # [retval][out]
    IXMLDOMNode **parent)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_childNodes )(
    IXMLDOMEntityReference * This,
    # [retval][out]
    IXMLDOMNodeList **childList)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_firstChild )(
    IXMLDOMEntityReference * This,
    # [retval][out]
    IXMLDOMNode **firstChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_lastChild )(
    IXMLDOMEntityReference * This,
    # [retval][out]
    IXMLDOMNode **lastChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_previousSibling )(
    IXMLDOMEntityReference * This,
    # [retval][out]
    IXMLDOMNode **previousSibling)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nextSibling )(
    IXMLDOMEntityReference * This,
    # [retval][out]
    IXMLDOMNode **nextSibling)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_attributes )(
    IXMLDOMEntityReference * This,
    # [retval][out]
    IXMLDOMNamedNodeMap **attributeMap)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *insertBefore )(
    IXMLDOMEntityReference * This,
    # [in]
    IXMLDOMNode *newChild,
    # [in]
    VARIANT refChild,
    # [retval][out]
    IXMLDOMNode **outNewChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *replaceChild )(
    IXMLDOMEntityReference * This,
    # [in]
    IXMLDOMNode *newChild,
    # [in]
    IXMLDOMNode *oldChild,
    # [retval][out]
    IXMLDOMNode **outOldChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *removeChild )(
    IXMLDOMEntityReference * This,
    # [in]
    IXMLDOMNode *childNode,
    # [retval][out]
    IXMLDOMNode **oldChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *appendChild )(
    IXMLDOMEntityReference * This,
    # [in]
    IXMLDOMNode *newChild,
    # [retval][out]
    IXMLDOMNode **outNewChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *hasChildNodes )(
    IXMLDOMEntityReference * This,
    # [retval][out]
    VARIANT_BOOL *hasChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_ownerDocument )(
    IXMLDOMEntityReference * This,
    # [retval][out]
    IXMLDOMDocument **DOMDocument)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *cloneNode )(
    IXMLDOMEntityReference * This,
    # [in]
    VARIANT_BOOL deep,
    # [retval][out]
    IXMLDOMNode **cloneRoot)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeTypeString )(
    IXMLDOMEntityReference * This,
    # [out][retval]
    BSTR *nodeType)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_text )(
    IXMLDOMEntityReference * This,
    # [out][retval]
    BSTR *text)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_text )(
    IXMLDOMEntityReference * This,
    # [in]
    BSTR text)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_specified )(
    IXMLDOMEntityReference * This,
    # [retval][out]
    VARIANT_BOOL *isSpecified)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_definition )(
    IXMLDOMEntityReference * This,
    # [out][retval]
    IXMLDOMNode **definitionNode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeTypedValue )(
    IXMLDOMEntityReference * This,
    # [out][retval]
    VARIANT *typedValue)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_nodeTypedValue )(
    IXMLDOMEntityReference * This,
    # [in]
    VARIANT typedValue)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_dataType )(
    IXMLDOMEntityReference * This,
    # [out][retval]
    VARIANT *dataTypeName)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_dataType )(
    IXMLDOMEntityReference * This,
    # [in]
    BSTR dataTypeName)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_xml )(
    IXMLDOMEntityReference * This,
    # [out][retval]
    BSTR *xmlString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *transformNode )(
    IXMLDOMEntityReference * This,
    # [in]
    IXMLDOMNode *stylesheet,
    # [out][retval]
    BSTR *xmlString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *selectNodes )(
    IXMLDOMEntityReference * This,
    # [in]
    BSTR queryString,
    # [out][retval]
    IXMLDOMNodeList **resultList)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *selectSingleNode )(
    IXMLDOMEntityReference * This,
    # [in]
    BSTR queryString,
    # [out][retval]
    IXMLDOMNode **resultNode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parsed )(
    IXMLDOMEntityReference * This,
    # [out][retval]
    VARIANT_BOOL *isParsed)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_namespaceURI )(
    IXMLDOMEntityReference * This,
    # [out][retval]
    BSTR *namespaceURI)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_prefix )(
    IXMLDOMEntityReference * This,
    # [out][retval]
    BSTR *prefixString)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_baseName )(
    IXMLDOMEntityReference * This,
    # [out][retval]
    BSTR *nameString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *transformNodeToObject )(
    IXMLDOMEntityReference * This,
    # [in]
    IXMLDOMNode *stylesheet,
    # [in]
    VARIANT outputObject)

    END_INTERFACE

IXMLDOMEntityReference: "interface" = None
    CONST_VTBL struct IXMLDOMEntityReferenceVtbl *lpVtbl



# #ifdef COBJMACROS


IXMLDOMEntityReference_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLDOMEntityReference_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLDOMEntityReference_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLDOMEntityReference_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IXMLDOMEntityReference_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IXMLDOMEntityReference_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IXMLDOMEntityReference_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IXMLDOMEntityReference_get_nodeName = lambda This,name: None
(This).lpVtbl . get_nodeName(This,name)

IXMLDOMEntityReference_get_nodeValue = lambda This,value: None
(This).lpVtbl . get_nodeValue(This,value)

IXMLDOMEntityReference_put_nodeValue = lambda This,value: None
(This).lpVtbl . put_nodeValue(This,value)

IXMLDOMEntityReference_get_nodeType = lambda This,type: None
(This).lpVtbl . get_nodeType(This,type)

IXMLDOMEntityReference_get_parentNode = lambda This,parent: None
(This).lpVtbl . get_parentNode(This,parent)

IXMLDOMEntityReference_get_childNodes = lambda This,childList: None
(This).lpVtbl . get_childNodes(This,childList)

IXMLDOMEntityReference_get_firstChild = lambda This,firstChild: None
(This).lpVtbl . get_firstChild(This,firstChild)

IXMLDOMEntityReference_get_lastChild = lambda This,lastChild: None
(This).lpVtbl . get_lastChild(This,lastChild)

IXMLDOMEntityReference_get_previousSibling = lambda This,previousSibling: None
(This).lpVtbl . get_previousSibling(This,previousSibling)

IXMLDOMEntityReference_get_nextSibling = lambda This,nextSibling: None
(This).lpVtbl . get_nextSibling(This,nextSibling)

IXMLDOMEntityReference_get_attributes = lambda This,attributeMap: None
(This).lpVtbl . get_attributes(This,attributeMap)

IXMLDOMEntityReference_insertBefore = lambda This,newChild,refChild,outNewChild: None
(This).lpVtbl . insertBefore(This,newChild,refChild,outNewChild)

IXMLDOMEntityReference_replaceChild = lambda This,newChild,oldChild,outOldChild: None
(This).lpVtbl . replaceChild(This,newChild,oldChild,outOldChild)

IXMLDOMEntityReference_removeChild = lambda This,childNode,oldChild: None
(This).lpVtbl . removeChild(This,childNode,oldChild)

IXMLDOMEntityReference_appendChild = lambda This,newChild,outNewChild: None
(This).lpVtbl . appendChild(This,newChild,outNewChild)

IXMLDOMEntityReference_hasChildNodes = lambda This,hasChild: None
(This).lpVtbl . hasChildNodes(This,hasChild)

IXMLDOMEntityReference_get_ownerDocument = lambda This,DOMDocument: None
(This).lpVtbl . get_ownerDocument(This,DOMDocument)

IXMLDOMEntityReference_cloneNode = lambda This,deep,cloneRoot: None
(This).lpVtbl . cloneNode(This,deep,cloneRoot)

IXMLDOMEntityReference_get_nodeTypeString = lambda This,nodeType: None
(This).lpVtbl . get_nodeTypeString(This,nodeType)

IXMLDOMEntityReference_get_text = lambda This,text: None
(This).lpVtbl . get_text(This,text)

IXMLDOMEntityReference_put_text = lambda This,text: None
(This).lpVtbl . put_text(This,text)

IXMLDOMEntityReference_get_specified = lambda This,isSpecified: None
(This).lpVtbl . get_specified(This,isSpecified)

IXMLDOMEntityReference_get_definition = lambda This,definitionNode: None
(This).lpVtbl . get_definition(This,definitionNode)

IXMLDOMEntityReference_get_nodeTypedValue = lambda This,typedValue: None
(This).lpVtbl . get_nodeTypedValue(This,typedValue)

IXMLDOMEntityReference_put_nodeTypedValue = lambda This,typedValue: None
(This).lpVtbl . put_nodeTypedValue(This,typedValue)

IXMLDOMEntityReference_get_dataType = lambda This,dataTypeName: None
(This).lpVtbl . get_dataType(This,dataTypeName)

IXMLDOMEntityReference_put_dataType = lambda This,dataTypeName: None
(This).lpVtbl . put_dataType(This,dataTypeName)

IXMLDOMEntityReference_get_xml = lambda This,xmlString: None
(This).lpVtbl . get_xml(This,xmlString)

IXMLDOMEntityReference_transformNode = lambda This,stylesheet,xmlString: None
(This).lpVtbl . transformNode(This,stylesheet,xmlString)

IXMLDOMEntityReference_selectNodes = lambda This,queryString,resultList: None
(This).lpVtbl . selectNodes(This,queryString,resultList)

IXMLDOMEntityReference_selectSingleNode = lambda This,queryString,resultNode: None
(This).lpVtbl . selectSingleNode(This,queryString,resultNode)

IXMLDOMEntityReference_get_parsed = lambda This,isParsed: None
(This).lpVtbl . get_parsed(This,isParsed)

IXMLDOMEntityReference_get_namespaceURI = lambda This,namespaceURI: None
(This).lpVtbl . get_namespaceURI(This,namespaceURI)

IXMLDOMEntityReference_get_prefix = lambda This,prefixString: None
(This).lpVtbl . get_prefix(This,prefixString)

IXMLDOMEntityReference_get_baseName = lambda This,nameString: None
(This).lpVtbl . get_baseName(This,nameString)

IXMLDOMEntityReference_transformNodeToObject = lambda This,stylesheet,outputObject: None
(This).lpVtbl . transformNodeToObject(This,stylesheet,outputObject)


# #endif /* COBJMACROS */


# #endif 	/* C style interface */




# #endif 	/* __IXMLDOMEntityReference_INTERFACE_DEFINED__ */


# #ifndef __IXMLDOMParseError_INTERFACE_DEFINED__
__IXMLDOMParseError_INTERFACE_DEFINED__ = True

# interface IXMLDOMParseError
# [unique][helpstring][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_IXMLDOMParseError

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(f87a7782):
    IXMLDOMParseError : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_errorCode( /* [out][retval] */ long *errorCode) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_url( /* [out][retval] */ BSTR *urlString) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_reason( /* [out][retval] */ BSTR *reasonString) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_srcText( /* [out][retval] */ BSTR *sourceString) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_line( /* [out][retval] */ long *lineNumber) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_linepos( /* [out][retval] */ long *linePosition) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_filepos( /* [out][retval] */ long *filePosition) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLDOMParseErrorVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IXMLDOMParseError * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_errorCode )(
    IXMLDOMParseError * This,
    # [out][retval]
    long *errorCode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_url )(
    IXMLDOMParseError * This,
    # [out][retval]
    BSTR *urlString)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_reason )(
    IXMLDOMParseError * This,
    # [out][retval]
    BSTR *reasonString)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_srcText )(
    IXMLDOMParseError * This,
    # [out][retval]
    BSTR *sourceString)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_line )(
    IXMLDOMParseError * This,
    # [out][retval]
    long *lineNumber)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_linepos )(
    IXMLDOMParseError * This,
    # [out][retval]
    long *linePosition)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_filepos )(
    IXMLDOMParseError * This,
    # [out][retval]
    long *filePosition)

    END_INTERFACE

IXMLDOMParseError: "interface" = None
    CONST_VTBL struct IXMLDOMParseErrorVtbl *lpVtbl



# #ifdef COBJMACROS


IXMLDOMParseError_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLDOMParseError_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLDOMParseError_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLDOMParseError_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IXMLDOMParseError_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IXMLDOMParseError_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IXMLDOMParseError_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IXMLDOMParseError_get_errorCode = lambda This,errorCode: None
(This).lpVtbl . get_errorCode(This,errorCode)

IXMLDOMParseError_get_url = lambda This,urlString: None
(This).lpVtbl . get_url(This,urlString)

IXMLDOMParseError_get_reason = lambda This,reasonString: None
(This).lpVtbl . get_reason(This,reasonString)

IXMLDOMParseError_get_srcText = lambda This,sourceString: None
(This).lpVtbl . get_srcText(This,sourceString)

IXMLDOMParseError_get_line = lambda This,lineNumber: None
(This).lpVtbl . get_line(This,lineNumber)

IXMLDOMParseError_get_linepos = lambda This,linePosition: None
(This).lpVtbl . get_linepos(This,linePosition)

IXMLDOMParseError_get_filepos = lambda This,filePosition: None
(This).lpVtbl . get_filepos(This,filePosition)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMParseError_get_errorCode_Proxy(
IXMLDOMParseError * This,
# [out][retval]
long *errorCode)


def IXMLDOMParseError_get_errorCode_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMParseError_get_url_Proxy(
IXMLDOMParseError * This,
# [out][retval]
BSTR *urlString)


def IXMLDOMParseError_get_url_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMParseError_get_reason_Proxy(
IXMLDOMParseError * This,
# [out][retval]
BSTR *reasonString)


def IXMLDOMParseError_get_reason_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMParseError_get_srcText_Proxy(
IXMLDOMParseError * This,
# [out][retval]
BSTR *sourceString)


def IXMLDOMParseError_get_srcText_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMParseError_get_line_Proxy(
IXMLDOMParseError * This,
# [out][retval]
long *lineNumber)


def IXMLDOMParseError_get_line_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMParseError_get_linepos_Proxy(
IXMLDOMParseError * This,
# [out][retval]
long *linePosition)


def IXMLDOMParseError_get_linepos_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMParseError_get_filepos_Proxy(
IXMLDOMParseError * This,
# [out][retval]
long *filePosition)


def IXMLDOMParseError_get_filepos_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXMLDOMParseError_INTERFACE_DEFINED__ */


# #ifndef __IXMLDOMSchemaCollection_INTERFACE_DEFINED__
__IXMLDOMSchemaCollection_INTERFACE_DEFINED__ = True

# interface IXMLDOMSchemaCollection
# [unique][helpstring][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_IXMLDOMSchemaCollection

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(ac83036ade):
    IXMLDOMSchemaCollection : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE add( /* [in] */ BSTR namespaceURI, /* [in] */ VARIANT var) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE get( /* [in] */ BSTR namespaceURI, /* [retval][out] */ IXMLDOMNode **schemaNode) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE remove( /* [in] */ BSTR namespaceURI) = 0

    virtual /* [propget][helpstring][id] */ HRESULT STDMETHODCALLTYPE get_length( /* [retval][out] */ long *length) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_namespaceURI( /* [in] */ long index, /* [retval][out] */ BSTR *length) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE addCollection( /* [in] */ IXMLDOMSchemaCollection *otherCollection) = 0

    virtual /* [id][hidden][restricted][propget] */ HRESULT STDMETHODCALLTYPE get__newEnum( /* [out][retval] */ IUnknown **ppUnk) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLDOMSchemaCollectionVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IXMLDOMSchemaCollection * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *add )(
    IXMLDOMSchemaCollection * This,
    # [in]
    BSTR namespaceURI,
    # [in]
    VARIANT var)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *get )(
    IXMLDOMSchemaCollection * This,
    # [in]
    BSTR namespaceURI,
    # [retval][out]
    IXMLDOMNode **schemaNode)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *remove )(
    IXMLDOMSchemaCollection * This,
    # [in]
    BSTR namespaceURI)

    # [propget][helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *get_length )(
    IXMLDOMSchemaCollection * This,
    # [retval][out]
    long *length)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_namespaceURI )(
    IXMLDOMSchemaCollection * This,
    # [in]
    long index,
    # [retval][out]
    BSTR *length)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *addCollection )(
    IXMLDOMSchemaCollection * This,
    # [in]
    IXMLDOMSchemaCollection *otherCollection)

    # [id][hidden][restricted][propget]
    HRESULT ( STDMETHODCALLTYPE *get__newEnum )(
    IXMLDOMSchemaCollection * This,
    # [out][retval]
    IUnknown **ppUnk)

    END_INTERFACE

IXMLDOMSchemaCollection: "interface" = None
    CONST_VTBL struct IXMLDOMSchemaCollectionVtbl *lpVtbl



# #ifdef COBJMACROS


IXMLDOMSchemaCollection_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLDOMSchemaCollection_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLDOMSchemaCollection_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLDOMSchemaCollection_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IXMLDOMSchemaCollection_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IXMLDOMSchemaCollection_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IXMLDOMSchemaCollection_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IXMLDOMSchemaCollection_add = lambda This,namespaceURI,var: None
(This).lpVtbl . add(This,namespaceURI,var)

IXMLDOMSchemaCollection_get = lambda This,namespaceURI,schemaNode: None
(This).lpVtbl . get(This,namespaceURI,schemaNode)

IXMLDOMSchemaCollection_remove = lambda This,namespaceURI: None
(This).lpVtbl . remove(This,namespaceURI)

IXMLDOMSchemaCollection_get_length = lambda This,length: None
(This).lpVtbl . get_length(This,length)

IXMLDOMSchemaCollection_get_namespaceURI = lambda This,index,length: None
(This).lpVtbl . get_namespaceURI(This,index,length)

IXMLDOMSchemaCollection_addCollection = lambda This,otherCollection: None
(This).lpVtbl . addCollection(This,otherCollection)

IXMLDOMSchemaCollection_get__newEnum = lambda This,ppUnk: None
(This).lpVtbl . get__newEnum(This,ppUnk)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMSchemaCollection_add_Proxy(
IXMLDOMSchemaCollection * This,
# [in]
BSTR namespaceURI,
# [in]
VARIANT var)


def IXMLDOMSchemaCollection_add_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMSchemaCollection_get_Proxy(
IXMLDOMSchemaCollection * This,
# [in]
BSTR namespaceURI,
# [retval][out]
IXMLDOMNode **schemaNode)


def IXMLDOMSchemaCollection_get_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMSchemaCollection_remove_Proxy(
IXMLDOMSchemaCollection * This,
# [in]
BSTR namespaceURI)


def IXMLDOMSchemaCollection_remove_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMSchemaCollection_get_length_Proxy(
IXMLDOMSchemaCollection * This,
# [retval][out]
long *length)


def IXMLDOMSchemaCollection_get_length_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMSchemaCollection_get_namespaceURI_Proxy(
IXMLDOMSchemaCollection * This,
# [in]
long index,
# [retval][out]
BSTR *length)


def IXMLDOMSchemaCollection_get_namespaceURI_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMSchemaCollection_addCollection_Proxy(
IXMLDOMSchemaCollection * This,
# [in]
IXMLDOMSchemaCollection *otherCollection)


def IXMLDOMSchemaCollection_addCollection_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id][hidden][restricted][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMSchemaCollection_get__newEnum_Proxy(
IXMLDOMSchemaCollection * This,
# [out][retval]
IUnknown **ppUnk)


def IXMLDOMSchemaCollection_get__newEnum_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXMLDOMSchemaCollection_INTERFACE_DEFINED__ */


# #ifndef __IXTLRuntime_INTERFACE_DEFINED__
__IXTLRuntime_INTERFACE_DEFINED__ = True

# interface IXTLRuntime
# [unique][helpstring][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_IXTLRuntime

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(f87a7782):
    IXTLRuntime : public IXMLDOMNode
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE uniqueID( /* [in] */ IXMLDOMNode *pNode, /* [retval][out] */ long *pID) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE depth( /* [in] */ IXMLDOMNode *pNode, /* [retval][out] */ long *pDepth) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE childNumber( /* [in] */ IXMLDOMNode *pNode, /* [retval][out] */ long *pNumber) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE ancestorChildNumber( /* [in] */ BSTR bstrNodeName, /* [in] */ IXMLDOMNode *pNode, /* [retval][out] */ long *pNumber) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE absoluteChildNumber( /* [in] */ IXMLDOMNode *pNode, /* [retval][out] */ long *pNumber) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE formatIndex( /* [in] */ long lIndex, /* [in] */ BSTR bstrFormat, /* [retval][out] */ BSTR *pbstrFormattedString) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE formatNumber( /* [in] */ double dblNumber, /* [in] */ BSTR bstrFormat, /* [retval][out] */ BSTR *pbstrFormattedString) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE formatDate( /* [in] */ VARIANT varDate, /* [in] */ BSTR bstrFormat, /* [optional][in] */ VARIANT varDestLocale, /* [retval][out] */ BSTR *pbstrFormattedString) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE formatTime( /* [in] */ VARIANT varTime, /* [in] */ BSTR bstrFormat, /* [optional][in] */ VARIANT varDestLocale, /* [retval][out] */ BSTR *pbstrFormattedString) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXTLRuntimeVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IXTLRuntime * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeName )(
    IXTLRuntime * This,
    # [retval][out]
    BSTR *name)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeValue )(
    IXTLRuntime * This,
    # [retval][out]
    VARIANT *value)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_nodeValue )(
    IXTLRuntime * This,
    # [in]
    VARIANT value)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeType )(
    IXTLRuntime * This,
    # [retval][out]
    DOMNodeType *type)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parentNode )(
    IXTLRuntime * This,
    # [retval][out]
    IXMLDOMNode **parent)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_childNodes )(
    IXTLRuntime * This,
    # [retval][out]
    IXMLDOMNodeList **childList)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_firstChild )(
    IXTLRuntime * This,
    # [retval][out]
    IXMLDOMNode **firstChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_lastChild )(
    IXTLRuntime * This,
    # [retval][out]
    IXMLDOMNode **lastChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_previousSibling )(
    IXTLRuntime * This,
    # [retval][out]
    IXMLDOMNode **previousSibling)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nextSibling )(
    IXTLRuntime * This,
    # [retval][out]
    IXMLDOMNode **nextSibling)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_attributes )(
    IXTLRuntime * This,
    # [retval][out]
    IXMLDOMNamedNodeMap **attributeMap)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *insertBefore )(
    IXTLRuntime * This,
    # [in]
    IXMLDOMNode *newChild,
    # [in]
    VARIANT refChild,
    # [retval][out]
    IXMLDOMNode **outNewChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *replaceChild )(
    IXTLRuntime * This,
    # [in]
    IXMLDOMNode *newChild,
    # [in]
    IXMLDOMNode *oldChild,
    # [retval][out]
    IXMLDOMNode **outOldChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *removeChild )(
    IXTLRuntime * This,
    # [in]
    IXMLDOMNode *childNode,
    # [retval][out]
    IXMLDOMNode **oldChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *appendChild )(
    IXTLRuntime * This,
    # [in]
    IXMLDOMNode *newChild,
    # [retval][out]
    IXMLDOMNode **outNewChild)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *hasChildNodes )(
    IXTLRuntime * This,
    # [retval][out]
    VARIANT_BOOL *hasChild)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_ownerDocument )(
    IXTLRuntime * This,
    # [retval][out]
    IXMLDOMDocument **DOMDocument)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *cloneNode )(
    IXTLRuntime * This,
    # [in]
    VARIANT_BOOL deep,
    # [retval][out]
    IXMLDOMNode **cloneRoot)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeTypeString )(
    IXTLRuntime * This,
    # [out][retval]
    BSTR *nodeType)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_text )(
    IXTLRuntime * This,
    # [out][retval]
    BSTR *text)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_text )(
    IXTLRuntime * This,
    # [in]
    BSTR text)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_specified )(
    IXTLRuntime * This,
    # [retval][out]
    VARIANT_BOOL *isSpecified)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_definition )(
    IXTLRuntime * This,
    # [out][retval]
    IXMLDOMNode **definitionNode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_nodeTypedValue )(
    IXTLRuntime * This,
    # [out][retval]
    VARIANT *typedValue)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_nodeTypedValue )(
    IXTLRuntime * This,
    # [in]
    VARIANT typedValue)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_dataType )(
    IXTLRuntime * This,
    # [out][retval]
    VARIANT *dataTypeName)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_dataType )(
    IXTLRuntime * This,
    # [in]
    BSTR dataTypeName)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_xml )(
    IXTLRuntime * This,
    # [out][retval]
    BSTR *xmlString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *transformNode )(
    IXTLRuntime * This,
    # [in]
    IXMLDOMNode *stylesheet,
    # [out][retval]
    BSTR *xmlString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *selectNodes )(
    IXTLRuntime * This,
    # [in]
    BSTR queryString,
    # [out][retval]
    IXMLDOMNodeList **resultList)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *selectSingleNode )(
    IXTLRuntime * This,
    # [in]
    BSTR queryString,
    # [out][retval]
    IXMLDOMNode **resultNode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parsed )(
    IXTLRuntime * This,
    # [out][retval]
    VARIANT_BOOL *isParsed)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_namespaceURI )(
    IXTLRuntime * This,
    # [out][retval]
    BSTR *namespaceURI)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_prefix )(
    IXTLRuntime * This,
    # [out][retval]
    BSTR *prefixString)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_baseName )(
    IXTLRuntime * This,
    # [out][retval]
    BSTR *nameString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *transformNodeToObject )(
    IXTLRuntime * This,
    # [in]
    IXMLDOMNode *stylesheet,
    # [in]
    VARIANT outputObject)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *uniqueID )(
    IXTLRuntime * This,
    # [in]
    IXMLDOMNode *pNode,
    # [retval][out]
    long *pID)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *depth )(
    IXTLRuntime * This,
    # [in]
    IXMLDOMNode *pNode,
    # [retval][out]
    long *pDepth)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *childNumber )(
    IXTLRuntime * This,
    # [in]
    IXMLDOMNode *pNode,
    # [retval][out]
    long *pNumber)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *ancestorChildNumber )(
    IXTLRuntime * This,
    # [in]
    BSTR bstrNodeName,
    # [in]
    IXMLDOMNode *pNode,
    # [retval][out]
    long *pNumber)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *absoluteChildNumber )(
    IXTLRuntime * This,
    # [in]
    IXMLDOMNode *pNode,
    # [retval][out]
    long *pNumber)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *formatIndex )(
    IXTLRuntime * This,
    # [in]
    long lIndex,
    # [in]
    BSTR bstrFormat,
    # [retval][out]
    BSTR *pbstrFormattedString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *formatNumber )(
    IXTLRuntime * This,
    # [in]
    double dblNumber,
    # [in]
    BSTR bstrFormat,
    # [retval][out]
    BSTR *pbstrFormattedString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *formatDate )(
    IXTLRuntime * This,
    # [in]
    VARIANT varDate,
    # [in]
    BSTR bstrFormat,
    # [optional][in]
    VARIANT varDestLocale,
    # [retval][out]
    BSTR *pbstrFormattedString)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *formatTime )(
    IXTLRuntime * This,
    # [in]
    VARIANT varTime,
    # [in]
    BSTR bstrFormat,
    # [optional][in]
    VARIANT varDestLocale,
    # [retval][out]
    BSTR *pbstrFormattedString)

    END_INTERFACE

IXTLRuntime: "interface" = None
    CONST_VTBL struct IXTLRuntimeVtbl *lpVtbl



# #ifdef COBJMACROS


IXTLRuntime_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXTLRuntime_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXTLRuntime_Release = lambda This: None
(This).lpVtbl . Release(This)


IXTLRuntime_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IXTLRuntime_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IXTLRuntime_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IXTLRuntime_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IXTLRuntime_get_nodeName = lambda This,name: None
(This).lpVtbl . get_nodeName(This,name)

IXTLRuntime_get_nodeValue = lambda This,value: None
(This).lpVtbl . get_nodeValue(This,value)

IXTLRuntime_put_nodeValue = lambda This,value: None
(This).lpVtbl . put_nodeValue(This,value)

IXTLRuntime_get_nodeType = lambda This,type: None
(This).lpVtbl . get_nodeType(This,type)

IXTLRuntime_get_parentNode = lambda This,parent: None
(This).lpVtbl . get_parentNode(This,parent)

IXTLRuntime_get_childNodes = lambda This,childList: None
(This).lpVtbl . get_childNodes(This,childList)

IXTLRuntime_get_firstChild = lambda This,firstChild: None
(This).lpVtbl . get_firstChild(This,firstChild)

IXTLRuntime_get_lastChild = lambda This,lastChild: None
(This).lpVtbl . get_lastChild(This,lastChild)

IXTLRuntime_get_previousSibling = lambda This,previousSibling: None
(This).lpVtbl . get_previousSibling(This,previousSibling)

IXTLRuntime_get_nextSibling = lambda This,nextSibling: None
(This).lpVtbl . get_nextSibling(This,nextSibling)

IXTLRuntime_get_attributes = lambda This,attributeMap: None
(This).lpVtbl . get_attributes(This,attributeMap)

IXTLRuntime_insertBefore = lambda This,newChild,refChild,outNewChild: None
(This).lpVtbl . insertBefore(This,newChild,refChild,outNewChild)

IXTLRuntime_replaceChild = lambda This,newChild,oldChild,outOldChild: None
(This).lpVtbl . replaceChild(This,newChild,oldChild,outOldChild)

IXTLRuntime_removeChild = lambda This,childNode,oldChild: None
(This).lpVtbl . removeChild(This,childNode,oldChild)

IXTLRuntime_appendChild = lambda This,newChild,outNewChild: None
(This).lpVtbl . appendChild(This,newChild,outNewChild)

IXTLRuntime_hasChildNodes = lambda This,hasChild: None
(This).lpVtbl . hasChildNodes(This,hasChild)

IXTLRuntime_get_ownerDocument = lambda This,DOMDocument: None
(This).lpVtbl . get_ownerDocument(This,DOMDocument)

IXTLRuntime_cloneNode = lambda This,deep,cloneRoot: None
(This).lpVtbl . cloneNode(This,deep,cloneRoot)

IXTLRuntime_get_nodeTypeString = lambda This,nodeType: None
(This).lpVtbl . get_nodeTypeString(This,nodeType)

IXTLRuntime_get_text = lambda This,text: None
(This).lpVtbl . get_text(This,text)

IXTLRuntime_put_text = lambda This,text: None
(This).lpVtbl . put_text(This,text)

IXTLRuntime_get_specified = lambda This,isSpecified: None
(This).lpVtbl . get_specified(This,isSpecified)

IXTLRuntime_get_definition = lambda This,definitionNode: None
(This).lpVtbl . get_definition(This,definitionNode)

IXTLRuntime_get_nodeTypedValue = lambda This,typedValue: None
(This).lpVtbl . get_nodeTypedValue(This,typedValue)

IXTLRuntime_put_nodeTypedValue = lambda This,typedValue: None
(This).lpVtbl . put_nodeTypedValue(This,typedValue)

IXTLRuntime_get_dataType = lambda This,dataTypeName: None
(This).lpVtbl . get_dataType(This,dataTypeName)

IXTLRuntime_put_dataType = lambda This,dataTypeName: None
(This).lpVtbl . put_dataType(This,dataTypeName)

IXTLRuntime_get_xml = lambda This,xmlString: None
(This).lpVtbl . get_xml(This,xmlString)

IXTLRuntime_transformNode = lambda This,stylesheet,xmlString: None
(This).lpVtbl . transformNode(This,stylesheet,xmlString)

IXTLRuntime_selectNodes = lambda This,queryString,resultList: None
(This).lpVtbl . selectNodes(This,queryString,resultList)

IXTLRuntime_selectSingleNode = lambda This,queryString,resultNode: None
(This).lpVtbl . selectSingleNode(This,queryString,resultNode)

IXTLRuntime_get_parsed = lambda This,isParsed: None
(This).lpVtbl . get_parsed(This,isParsed)

IXTLRuntime_get_namespaceURI = lambda This,namespaceURI: None
(This).lpVtbl . get_namespaceURI(This,namespaceURI)

IXTLRuntime_get_prefix = lambda This,prefixString: None
(This).lpVtbl . get_prefix(This,prefixString)

IXTLRuntime_get_baseName = lambda This,nameString: None
(This).lpVtbl . get_baseName(This,nameString)

IXTLRuntime_transformNodeToObject = lambda This,stylesheet,outputObject: None
(This).lpVtbl . transformNodeToObject(This,stylesheet,outputObject)


IXTLRuntime_uniqueID = lambda This,pNode,pID: None
(This).lpVtbl . uniqueID(This,pNode,pID)

IXTLRuntime_depth = lambda This,pNode,pDepth: None
(This).lpVtbl . depth(This,pNode,pDepth)

IXTLRuntime_childNumber = lambda This,pNode,pNumber: None
(This).lpVtbl . childNumber(This,pNode,pNumber)

IXTLRuntime_ancestorChildNumber = lambda This,bstrNodeName,pNode,pNumber: None
(This).lpVtbl . ancestorChildNumber(This,bstrNodeName,pNode,pNumber)

IXTLRuntime_absoluteChildNumber = lambda This,pNode,pNumber: None
(This).lpVtbl . absoluteChildNumber(This,pNode,pNumber)

IXTLRuntime_formatIndex = lambda This,lIndex,bstrFormat,pbstrFormattedString: None
(This).lpVtbl . formatIndex(This,lIndex,bstrFormat,pbstrFormattedString)

IXTLRuntime_formatNumber = lambda This,dblNumber,bstrFormat,pbstrFormattedString: None
(This).lpVtbl . formatNumber(This,dblNumber,bstrFormat,pbstrFormattedString)

IXTLRuntime_formatDate = lambda This,varDate,bstrFormat,varDestLocale,pbstrFormattedString: None
(This).lpVtbl . formatDate(This,varDate,bstrFormat,varDestLocale,pbstrFormattedString)

IXTLRuntime_formatTime = lambda This,varTime,bstrFormat,varDestLocale,pbstrFormattedString: None
(This).lpVtbl . formatTime(This,varTime,bstrFormat,varDestLocale,pbstrFormattedString)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXTLRuntime_uniqueID_Proxy(
IXTLRuntime * This,
# [in]
IXMLDOMNode *pNode,
# [retval][out]
long *pID)


def IXTLRuntime_uniqueID_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXTLRuntime_depth_Proxy(
IXTLRuntime * This,
# [in]
IXMLDOMNode *pNode,
# [retval][out]
long *pDepth)


def IXTLRuntime_depth_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXTLRuntime_childNumber_Proxy(
IXTLRuntime * This,
# [in]
IXMLDOMNode *pNode,
# [retval][out]
long *pNumber)


def IXTLRuntime_childNumber_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXTLRuntime_ancestorChildNumber_Proxy(
IXTLRuntime * This,
# [in]
BSTR bstrNodeName,
# [in]
IXMLDOMNode *pNode,
# [retval][out]
long *pNumber)


def IXTLRuntime_ancestorChildNumber_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXTLRuntime_absoluteChildNumber_Proxy(
IXTLRuntime * This,
# [in]
IXMLDOMNode *pNode,
# [retval][out]
long *pNumber)


def IXTLRuntime_absoluteChildNumber_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXTLRuntime_formatIndex_Proxy(
IXTLRuntime * This,
# [in]
long lIndex,
# [in]
BSTR bstrFormat,
# [retval][out]
BSTR *pbstrFormattedString)


def IXTLRuntime_formatIndex_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXTLRuntime_formatNumber_Proxy(
IXTLRuntime * This,
# [in]
double dblNumber,
# [in]
BSTR bstrFormat,
# [retval][out]
BSTR *pbstrFormattedString)


def IXTLRuntime_formatNumber_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXTLRuntime_formatDate_Proxy(
IXTLRuntime * This,
# [in]
VARIANT varDate,
# [in]
BSTR bstrFormat,
# [optional][in]
VARIANT varDestLocale,
# [retval][out]
BSTR *pbstrFormattedString)


def IXTLRuntime_formatDate_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXTLRuntime_formatTime_Proxy(
IXTLRuntime * This,
# [in]
VARIANT varTime,
# [in]
BSTR bstrFormat,
# [optional][in]
VARIANT varDestLocale,
# [retval][out]
BSTR *pbstrFormattedString)


def IXTLRuntime_formatTime_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXTLRuntime_INTERFACE_DEFINED__ */


# #ifndef __IXSLTemplate_INTERFACE_DEFINED__
__IXSLTemplate_INTERFACE_DEFINED__ = True

# interface IXSLTemplate
# [unique][helpstring][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_IXSLTemplate

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(C04F983E60):
    IXSLTemplate : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id][propputref] */ HRESULT STDMETHODCALLTYPE putref_stylesheet( /* [in] */ IXMLDOMNode *stylesheet) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_stylesheet( /* [retval][out] */ IXMLDOMNode **stylesheet) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE createProcessor( /* [retval][out] */ IXSLProcessor **ppProcessor) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXSLTemplateVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IXSLTemplate * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id][propputref]
    HRESULT ( STDMETHODCALLTYPE *putref_stylesheet )(
    IXSLTemplate * This,
    # [in]
    IXMLDOMNode *stylesheet)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_stylesheet )(
    IXSLTemplate * This,
    # [retval][out]
    IXMLDOMNode **stylesheet)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *createProcessor )(
    IXSLTemplate * This,
    # [retval][out]
    IXSLProcessor **ppProcessor)

    END_INTERFACE

IXSLTemplate: "interface" = None
    CONST_VTBL struct IXSLTemplateVtbl *lpVtbl



# #ifdef COBJMACROS


IXSLTemplate_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXSLTemplate_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXSLTemplate_Release = lambda This: None
(This).lpVtbl . Release(This)


IXSLTemplate_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IXSLTemplate_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IXSLTemplate_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IXSLTemplate_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IXSLTemplate_putref_stylesheet = lambda This,stylesheet: None
(This).lpVtbl . putref_stylesheet(This,stylesheet)

IXSLTemplate_get_stylesheet = lambda This,stylesheet: None
(This).lpVtbl . get_stylesheet(This,stylesheet)

IXSLTemplate_createProcessor = lambda This,ppProcessor: None
(This).lpVtbl . createProcessor(This,ppProcessor)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id][propputref]
HRESULT STDMETHODCALLTYPE IXSLTemplate_putref_stylesheet_Proxy(
IXSLTemplate * This,
# [in]
IXMLDOMNode *stylesheet)


def IXSLTemplate_putref_stylesheet_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXSLTemplate_get_stylesheet_Proxy(
IXSLTemplate * This,
# [retval][out]
IXMLDOMNode **stylesheet)


def IXSLTemplate_get_stylesheet_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXSLTemplate_createProcessor_Proxy(
IXSLTemplate * This,
# [retval][out]
IXSLProcessor **ppProcessor)


def IXSLTemplate_createProcessor_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXSLTemplate_INTERFACE_DEFINED__ */


# #ifndef __IXSLProcessor_INTERFACE_DEFINED__
__IXSLProcessor_INTERFACE_DEFINED__ = True

# interface IXSLProcessor
# [unique][helpstring][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_IXSLProcessor

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(C04F983E60):
    IXSLProcessor : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_input( /* [in] */ VARIANT var) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_input( /* [retval][out] */ VARIANT *pVar) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_ownerTemplate( /* [retval][out] */ IXSLTemplate **ppTemplate) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE setStartMode( /* [in] */ BSTR mode, /* [defaultvalue][in] */ BSTR namespaceURI = L"") = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_startMode( /* [retval][out] */ BSTR *mode) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_startModeURI( /* [retval][out] */ BSTR *namespaceURI) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_output( /* [in] */ VARIANT output) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_output( /* [retval][out] */ VARIANT *pOutput) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE transform( /* [retval][out] */ VARIANT_BOOL *pDone) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE reset( void) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_readyState( /* [retval][out] */ long *pReadyState) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE addParameter( /* [in] */ BSTR baseName, /* [in] */ VARIANT parameter, /* [defaultvalue][in] */ BSTR namespaceURI = L"") = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE addObject( /* [in] */ IDispatch *obj, /* [in] */ BSTR namespaceURI) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_stylesheet( /* [retval][out] */ IXMLDOMNode **stylesheet) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXSLProcessorVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IXSLProcessor * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_input )(
    IXSLProcessor * This,
    # [in]
    VARIANT var)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_input )(
    IXSLProcessor * This,
    # [retval][out]
    VARIANT *pVar)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_ownerTemplate )(
    IXSLProcessor * This,
    # [retval][out]
    IXSLTemplate **ppTemplate)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *setStartMode )(
    IXSLProcessor * This,
    # [in]
    BSTR mode,
    # [defaultvalue][in]
    BSTR namespaceURI)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_startMode )(
    IXSLProcessor * This,
    # [retval][out]
    BSTR *mode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_startModeURI )(
    IXSLProcessor * This,
    # [retval][out]
    BSTR *namespaceURI)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_output )(
    IXSLProcessor * This,
    # [in]
    VARIANT output)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_output )(
    IXSLProcessor * This,
    # [retval][out]
    VARIANT *pOutput)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *transform )(
    IXSLProcessor * This,
    # [retval][out]
    VARIANT_BOOL *pDone)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *reset )(
    IXSLProcessor * This)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_readyState )(
    IXSLProcessor * This,
    # [retval][out]
    long *pReadyState)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *addParameter )(
    IXSLProcessor * This,
    # [in]
    BSTR baseName,
    # [in]
    VARIANT parameter,
    # [defaultvalue][in]
    BSTR namespaceURI)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *addObject )(
    IXSLProcessor * This,
    # [in]
    IDispatch *obj,
    # [in]
    BSTR namespaceURI)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_stylesheet )(
    IXSLProcessor * This,
    # [retval][out]
    IXMLDOMNode **stylesheet)

    END_INTERFACE

IXSLProcessor: "interface" = None
    CONST_VTBL struct IXSLProcessorVtbl *lpVtbl



# #ifdef COBJMACROS


IXSLProcessor_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXSLProcessor_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXSLProcessor_Release = lambda This: None
(This).lpVtbl . Release(This)


IXSLProcessor_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IXSLProcessor_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IXSLProcessor_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IXSLProcessor_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IXSLProcessor_put_input = lambda This,var: None
(This).lpVtbl . put_input(This,var)

IXSLProcessor_get_input = lambda This,pVar: None
(This).lpVtbl . get_input(This,pVar)

IXSLProcessor_get_ownerTemplate = lambda This,ppTemplate: None
(This).lpVtbl . get_ownerTemplate(This,ppTemplate)

IXSLProcessor_setStartMode = lambda This,mode,namespaceURI: None
(This).lpVtbl . setStartMode(This,mode,namespaceURI)

IXSLProcessor_get_startMode = lambda This,mode: None
(This).lpVtbl . get_startMode(This,mode)

IXSLProcessor_get_startModeURI = lambda This,namespaceURI: None
(This).lpVtbl . get_startModeURI(This,namespaceURI)

IXSLProcessor_put_output = lambda This,output: None
(This).lpVtbl . put_output(This,output)

IXSLProcessor_get_output = lambda This,pOutput: None
(This).lpVtbl . get_output(This,pOutput)

IXSLProcessor_transform = lambda This,pDone: None
(This).lpVtbl . transform(This,pDone)

IXSLProcessor_reset = lambda This: None
(This).lpVtbl . reset(This)

IXSLProcessor_get_readyState = lambda This,pReadyState: None
(This).lpVtbl . get_readyState(This,pReadyState)

IXSLProcessor_addParameter = lambda This,baseName,parameter,namespaceURI: None
(This).lpVtbl . addParameter(This,baseName,parameter,namespaceURI)

IXSLProcessor_addObject = lambda This,obj,namespaceURI: None
(This).lpVtbl . addObject(This,obj,namespaceURI)

IXSLProcessor_get_stylesheet = lambda This,stylesheet: None
(This).lpVtbl . get_stylesheet(This,stylesheet)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IXSLProcessor_put_input_Proxy(
IXSLProcessor * This,
# [in]
VARIANT var)


def IXSLProcessor_put_input_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXSLProcessor_get_input_Proxy(
IXSLProcessor * This,
# [retval][out]
VARIANT *pVar)


def IXSLProcessor_get_input_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXSLProcessor_get_ownerTemplate_Proxy(
IXSLProcessor * This,
# [retval][out]
IXSLTemplate **ppTemplate)


def IXSLProcessor_get_ownerTemplate_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXSLProcessor_setStartMode_Proxy(
IXSLProcessor * This,
# [in]
BSTR mode,
# [defaultvalue][in]
BSTR namespaceURI)


def IXSLProcessor_setStartMode_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXSLProcessor_get_startMode_Proxy(
IXSLProcessor * This,
# [retval][out]
BSTR *mode)


def IXSLProcessor_get_startMode_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXSLProcessor_get_startModeURI_Proxy(
IXSLProcessor * This,
# [retval][out]
BSTR *namespaceURI)


def IXSLProcessor_get_startModeURI_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IXSLProcessor_put_output_Proxy(
IXSLProcessor * This,
# [in]
VARIANT output)


def IXSLProcessor_put_output_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXSLProcessor_get_output_Proxy(
IXSLProcessor * This,
# [retval][out]
VARIANT *pOutput)


def IXSLProcessor_get_output_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXSLProcessor_transform_Proxy(
IXSLProcessor * This,
# [retval][out]
VARIANT_BOOL *pDone)


def IXSLProcessor_transform_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXSLProcessor_reset_Proxy(
IXSLProcessor * This)


def IXSLProcessor_reset_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXSLProcessor_get_readyState_Proxy(
IXSLProcessor * This,
# [retval][out]
long *pReadyState)


def IXSLProcessor_get_readyState_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXSLProcessor_addParameter_Proxy(
IXSLProcessor * This,
# [in]
BSTR baseName,
# [in]
VARIANT parameter,
# [defaultvalue][in]
BSTR namespaceURI)


def IXSLProcessor_addParameter_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXSLProcessor_addObject_Proxy(
IXSLProcessor * This,
# [in]
IDispatch *obj,
# [in]
BSTR namespaceURI)


def IXSLProcessor_addObject_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXSLProcessor_get_stylesheet_Proxy(
IXSLProcessor * This,
# [retval][out]
IXMLDOMNode **stylesheet)


def IXSLProcessor_get_stylesheet_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXSLProcessor_INTERFACE_DEFINED__ */


# #ifndef __ISAXXMLReader_INTERFACE_DEFINED__
__ISAXXMLReader_INTERFACE_DEFINED__ = True

# interface ISAXXMLReader
# [unique][helpstring][uuid][local][object][hidden]


EXTERN_C const IID IID_ISAXXMLReader

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(cdc7bd2a0802):
    ISAXXMLReader : public IUnknown
    # public:  (we are all consenting adults here)
    virtual HRESULT STDMETHODCALLTYPE getFeature( /* [in] */ const wchar_t *pwchName, /* [retval][out] */ VARIANT_BOOL *pvfValue) = 0

    virtual HRESULT STDMETHODCALLTYPE putFeature( /* [in] */ const wchar_t *pwchName, /* [in] */ VARIANT_BOOL vfValue) = 0

    virtual HRESULT STDMETHODCALLTYPE getProperty( /* [in] */ const wchar_t *pwchName, /* [retval][out] */ VARIANT *pvarValue) = 0

    virtual HRESULT STDMETHODCALLTYPE putProperty( /* [in] */ const wchar_t *pwchName, /* [in] */ VARIANT varValue) = 0

    virtual HRESULT STDMETHODCALLTYPE getEntityResolver( /* [retval][out] */ ISAXEntityResolver **ppResolver) = 0

    virtual HRESULT STDMETHODCALLTYPE putEntityResolver( /* [in] */ ISAXEntityResolver *pResolver) = 0

    virtual HRESULT STDMETHODCALLTYPE getContentHandler( /* [retval][out] */ ISAXContentHandler **ppHandler) = 0

    virtual HRESULT STDMETHODCALLTYPE putContentHandler( /* [in] */ ISAXContentHandler *pHandler) = 0

    virtual HRESULT STDMETHODCALLTYPE getDTDHandler( /* [retval][out] */ ISAXDTDHandler **ppHandler) = 0

    virtual HRESULT STDMETHODCALLTYPE putDTDHandler( /* [in] */ ISAXDTDHandler *pHandler) = 0

    virtual HRESULT STDMETHODCALLTYPE getErrorHandler( /* [retval][out] */ ISAXErrorHandler **ppHandler) = 0

    virtual HRESULT STDMETHODCALLTYPE putErrorHandler( /* [in] */ ISAXErrorHandler *pHandler) = 0

    virtual HRESULT STDMETHODCALLTYPE getBaseURL( /* [retval][out] */ const wchar_t **ppwchBaseUrl) = 0

    virtual HRESULT STDMETHODCALLTYPE putBaseURL( /* [in] */ const wchar_t *pwchBaseUrl) = 0

    virtual HRESULT STDMETHODCALLTYPE getSecureBaseURL( /* [retval][out] */ const wchar_t **ppwchSecureBaseUrl) = 0

    virtual HRESULT STDMETHODCALLTYPE putSecureBaseURL( /* [in] */ const wchar_t *pwchSecureBaseUrl) = 0

    virtual HRESULT STDMETHODCALLTYPE parse( /* [in] */ VARIANT varInput) = 0

    virtual HRESULT STDMETHODCALLTYPE parseURL( /* [in] */ const wchar_t *pwchUrl) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class ISAXXMLReaderVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pwchName, pvfValue): ...

    def HRESULT(self, This, pwchName, vfValue): ...

    def HRESULT(self, This, pwchName, pvarValue): ...

    def HRESULT(self, This, pwchName, varValue): ...

    def HRESULT(self, This, ppResolver): ...

    def HRESULT(self, This, pResolver): ...

    def HRESULT(self, This, ppHandler): ...

    def HRESULT(self, This, pHandler): ...

    def HRESULT(self, This, ppHandler): ...

    def HRESULT(self, This, pHandler): ...

    def HRESULT(self, This, ppHandler): ...

    def HRESULT(self, This, pHandler): ...

    def HRESULT(self, This, ppwchBaseUrl): ...

    def HRESULT(self, This, pwchBaseUrl): ...

    def HRESULT(self, This, ppwchSecureBaseUrl): ...

    def HRESULT(self, This, pwchSecureBaseUrl): ...

    def HRESULT(self, This, varInput): ...

    def HRESULT(self, This, pwchUrl): ...

    END_INTERFACE

ISAXXMLReader: "interface" = None
    CONST_VTBL struct ISAXXMLReaderVtbl *lpVtbl



# #ifdef COBJMACROS


ISAXXMLReader_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

ISAXXMLReader_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

ISAXXMLReader_Release = lambda This: None
(This).lpVtbl . Release(This)


ISAXXMLReader_getFeature = lambda This,pwchName,pvfValue: None
(This).lpVtbl . getFeature(This,pwchName,pvfValue)

ISAXXMLReader_putFeature = lambda This,pwchName,vfValue: None
(This).lpVtbl . putFeature(This,pwchName,vfValue)

ISAXXMLReader_getProperty = lambda This,pwchName,pvarValue: None
(This).lpVtbl . getProperty(This,pwchName,pvarValue)

ISAXXMLReader_putProperty = lambda This,pwchName,varValue: None
(This).lpVtbl . putProperty(This,pwchName,varValue)

ISAXXMLReader_getEntityResolver = lambda This,ppResolver: None
(This).lpVtbl . getEntityResolver(This,ppResolver)

ISAXXMLReader_putEntityResolver = lambda This,pResolver: None
(This).lpVtbl . putEntityResolver(This,pResolver)

ISAXXMLReader_getContentHandler = lambda This,ppHandler: None
(This).lpVtbl . getContentHandler(This,ppHandler)

ISAXXMLReader_putContentHandler = lambda This,pHandler: None
(This).lpVtbl . putContentHandler(This,pHandler)

ISAXXMLReader_getDTDHandler = lambda This,ppHandler: None
(This).lpVtbl . getDTDHandler(This,ppHandler)

ISAXXMLReader_putDTDHandler = lambda This,pHandler: None
(This).lpVtbl . putDTDHandler(This,pHandler)

ISAXXMLReader_getErrorHandler = lambda This,ppHandler: None
(This).lpVtbl . getErrorHandler(This,ppHandler)

ISAXXMLReader_putErrorHandler = lambda This,pHandler: None
(This).lpVtbl . putErrorHandler(This,pHandler)

ISAXXMLReader_getBaseURL = lambda This,ppwchBaseUrl: None
(This).lpVtbl . getBaseURL(This,ppwchBaseUrl)

ISAXXMLReader_putBaseURL = lambda This,pwchBaseUrl: None
(This).lpVtbl . putBaseURL(This,pwchBaseUrl)

ISAXXMLReader_getSecureBaseURL = lambda This,ppwchSecureBaseUrl: None
(This).lpVtbl . getSecureBaseURL(This,ppwchSecureBaseUrl)

ISAXXMLReader_putSecureBaseURL = lambda This,pwchSecureBaseUrl: None
(This).lpVtbl . putSecureBaseURL(This,pwchSecureBaseUrl)

ISAXXMLReader_parse = lambda This,varInput: None
(This).lpVtbl . parse(This,varInput)

ISAXXMLReader_parseURL = lambda This,pwchUrl: None
(This).lpVtbl . parseURL(This,pwchUrl)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



def ISAXXMLReader_getFeature_Proxy(This, pwchName, pvfValue) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXXMLReader_getFeature_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXXMLReader_putFeature_Proxy(This, pwchName, vfValue) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXXMLReader_putFeature_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXXMLReader_getProperty_Proxy(This, pwchName, pvarValue) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXXMLReader_getProperty_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXXMLReader_putProperty_Proxy(This, pwchName, varValue) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXXMLReader_putProperty_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXXMLReader_getEntityResolver_Proxy(This, ppResolver) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXXMLReader_getEntityResolver_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXXMLReader_putEntityResolver_Proxy(This, pResolver) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXXMLReader_putEntityResolver_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXXMLReader_getContentHandler_Proxy(This, ppHandler) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXXMLReader_getContentHandler_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXXMLReader_putContentHandler_Proxy(This, pHandler) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXXMLReader_putContentHandler_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXXMLReader_getDTDHandler_Proxy(This, ppHandler) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXXMLReader_getDTDHandler_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXXMLReader_putDTDHandler_Proxy(This, pHandler) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXXMLReader_putDTDHandler_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXXMLReader_getErrorHandler_Proxy(This, ppHandler) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXXMLReader_getErrorHandler_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXXMLReader_putErrorHandler_Proxy(This, pHandler) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXXMLReader_putErrorHandler_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXXMLReader_getBaseURL_Proxy(This, ppwchBaseUrl) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXXMLReader_getBaseURL_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXXMLReader_putBaseURL_Proxy(This, pwchBaseUrl) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXXMLReader_putBaseURL_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXXMLReader_getSecureBaseURL_Proxy(This, ppwchSecureBaseUrl) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXXMLReader_getSecureBaseURL_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXXMLReader_putSecureBaseURL_Proxy(This, pwchSecureBaseUrl) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXXMLReader_putSecureBaseURL_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXXMLReader_parse_Proxy(This, varInput) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXXMLReader_parse_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXXMLReader_parseURL_Proxy(This, pwchUrl) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXXMLReader_parseURL_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __ISAXXMLReader_INTERFACE_DEFINED__ */


# #ifndef __ISAXXMLFilter_INTERFACE_DEFINED__
__ISAXXMLFilter_INTERFACE_DEFINED__ = True

# interface ISAXXMLFilter
# [unique][helpstring][uuid][local][object][hidden]


EXTERN_C const IID IID_ISAXXMLFilter

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(fe8d145):
    ISAXXMLFilter : public ISAXXMLReader
    # public:  (we are all consenting adults here)
    virtual HRESULT STDMETHODCALLTYPE getParent( /* [retval][out] */ ISAXXMLReader **ppReader) = 0

    virtual HRESULT STDMETHODCALLTYPE putParent( /* [in] */ ISAXXMLReader *pReader) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class ISAXXMLFilterVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pwchName, pvfValue): ...

    def HRESULT(self, This, pwchName, vfValue): ...

    def HRESULT(self, This, pwchName, pvarValue): ...

    def HRESULT(self, This, pwchName, varValue): ...

    def HRESULT(self, This, ppResolver): ...

    def HRESULT(self, This, pResolver): ...

    def HRESULT(self, This, ppHandler): ...

    def HRESULT(self, This, pHandler): ...

    def HRESULT(self, This, ppHandler): ...

    def HRESULT(self, This, pHandler): ...

    def HRESULT(self, This, ppHandler): ...

    def HRESULT(self, This, pHandler): ...

    def HRESULT(self, This, ppwchBaseUrl): ...

    def HRESULT(self, This, pwchBaseUrl): ...

    def HRESULT(self, This, ppwchSecureBaseUrl): ...

    def HRESULT(self, This, pwchSecureBaseUrl): ...

    def HRESULT(self, This, varInput): ...

    def HRESULT(self, This, pwchUrl): ...

    def HRESULT(self, This, ppReader): ...

    def HRESULT(self, This, pReader): ...

    END_INTERFACE

ISAXXMLFilter: "interface" = None
    CONST_VTBL struct ISAXXMLFilterVtbl *lpVtbl



# #ifdef COBJMACROS


ISAXXMLFilter_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

ISAXXMLFilter_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

ISAXXMLFilter_Release = lambda This: None
(This).lpVtbl . Release(This)


ISAXXMLFilter_getFeature = lambda This,pwchName,pvfValue: None
(This).lpVtbl . getFeature(This,pwchName,pvfValue)

ISAXXMLFilter_putFeature = lambda This,pwchName,vfValue: None
(This).lpVtbl . putFeature(This,pwchName,vfValue)

ISAXXMLFilter_getProperty = lambda This,pwchName,pvarValue: None
(This).lpVtbl . getProperty(This,pwchName,pvarValue)

ISAXXMLFilter_putProperty = lambda This,pwchName,varValue: None
(This).lpVtbl . putProperty(This,pwchName,varValue)

ISAXXMLFilter_getEntityResolver = lambda This,ppResolver: None
(This).lpVtbl . getEntityResolver(This,ppResolver)

ISAXXMLFilter_putEntityResolver = lambda This,pResolver: None
(This).lpVtbl . putEntityResolver(This,pResolver)

ISAXXMLFilter_getContentHandler = lambda This,ppHandler: None
(This).lpVtbl . getContentHandler(This,ppHandler)

ISAXXMLFilter_putContentHandler = lambda This,pHandler: None
(This).lpVtbl . putContentHandler(This,pHandler)

ISAXXMLFilter_getDTDHandler = lambda This,ppHandler: None
(This).lpVtbl . getDTDHandler(This,ppHandler)

ISAXXMLFilter_putDTDHandler = lambda This,pHandler: None
(This).lpVtbl . putDTDHandler(This,pHandler)

ISAXXMLFilter_getErrorHandler = lambda This,ppHandler: None
(This).lpVtbl . getErrorHandler(This,ppHandler)

ISAXXMLFilter_putErrorHandler = lambda This,pHandler: None
(This).lpVtbl . putErrorHandler(This,pHandler)

ISAXXMLFilter_getBaseURL = lambda This,ppwchBaseUrl: None
(This).lpVtbl . getBaseURL(This,ppwchBaseUrl)

ISAXXMLFilter_putBaseURL = lambda This,pwchBaseUrl: None
(This).lpVtbl . putBaseURL(This,pwchBaseUrl)

ISAXXMLFilter_getSecureBaseURL = lambda This,ppwchSecureBaseUrl: None
(This).lpVtbl . getSecureBaseURL(This,ppwchSecureBaseUrl)

ISAXXMLFilter_putSecureBaseURL = lambda This,pwchSecureBaseUrl: None
(This).lpVtbl . putSecureBaseURL(This,pwchSecureBaseUrl)

ISAXXMLFilter_parse = lambda This,varInput: None
(This).lpVtbl . parse(This,varInput)

ISAXXMLFilter_parseURL = lambda This,pwchUrl: None
(This).lpVtbl . parseURL(This,pwchUrl)


ISAXXMLFilter_getParent = lambda This,ppReader: None
(This).lpVtbl . getParent(This,ppReader)

ISAXXMLFilter_putParent = lambda This,pReader: None
(This).lpVtbl . putParent(This,pReader)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



def ISAXXMLFilter_getParent_Proxy(This, ppReader) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXXMLFilter_getParent_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXXMLFilter_putParent_Proxy(This, pReader) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXXMLFilter_putParent_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __ISAXXMLFilter_INTERFACE_DEFINED__ */


# #ifndef __ISAXLocator_INTERFACE_DEFINED__
__ISAXLocator_INTERFACE_DEFINED__ = True

# interface ISAXLocator
# [unique][helpstring][uuid][local][object][hidden]


EXTERN_C const IID IID_ISAXLocator

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(d38a051c31):
    ISAXLocator : public IUnknown
    # public:  (we are all consenting adults here)
    virtual HRESULT STDMETHODCALLTYPE getColumnNumber( /* [retval][out] */ int *pnColumn) = 0

    virtual HRESULT STDMETHODCALLTYPE getLineNumber( /* [retval][out] */ int *pnLine) = 0

    virtual HRESULT STDMETHODCALLTYPE getPublicId( /* [retval][out] */ const wchar_t **ppwchPublicId) = 0

    virtual HRESULT STDMETHODCALLTYPE getSystemId( /* [retval][out] */ const wchar_t **ppwchSystemId) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class ISAXLocatorVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pnColumn): ...

    def HRESULT(self, This, pnLine): ...

    def HRESULT(self, This, ppwchPublicId): ...

    def HRESULT(self, This, ppwchSystemId): ...

    END_INTERFACE

ISAXLocator: "interface" = None
    CONST_VTBL struct ISAXLocatorVtbl *lpVtbl



# #ifdef COBJMACROS


ISAXLocator_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

ISAXLocator_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

ISAXLocator_Release = lambda This: None
(This).lpVtbl . Release(This)


ISAXLocator_getColumnNumber = lambda This,pnColumn: None
(This).lpVtbl . getColumnNumber(This,pnColumn)

ISAXLocator_getLineNumber = lambda This,pnLine: None
(This).lpVtbl . getLineNumber(This,pnLine)

ISAXLocator_getPublicId = lambda This,ppwchPublicId: None
(This).lpVtbl . getPublicId(This,ppwchPublicId)

ISAXLocator_getSystemId = lambda This,ppwchSystemId: None
(This).lpVtbl . getSystemId(This,ppwchSystemId)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



def ISAXLocator_getColumnNumber_Proxy(This, pnColumn) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXLocator_getColumnNumber_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXLocator_getLineNumber_Proxy(This, pnLine) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXLocator_getLineNumber_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXLocator_getPublicId_Proxy(This, ppwchPublicId) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXLocator_getPublicId_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXLocator_getSystemId_Proxy(This, ppwchSystemId) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXLocator_getSystemId_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __ISAXLocator_INTERFACE_DEFINED__ */


# #ifndef __ISAXEntityResolver_INTERFACE_DEFINED__
__ISAXEntityResolver_INTERFACE_DEFINED__ = True

# interface ISAXEntityResolver
# [unique][helpstring][uuid][local][object][hidden]


EXTERN_C const IID IID_ISAXEntityResolver

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(d907901ff07):
    ISAXEntityResolver : public IUnknown
    # public:  (we are all consenting adults here)
    virtual HRESULT STDMETHODCALLTYPE resolveEntity( /* [in] */ const wchar_t *pwchPublicId, /* [in] */ const wchar_t *pwchSystemId, /* [retval][out] */ VARIANT *pvarInput) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class ISAXEntityResolverVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pwchPublicId, pwchSystemId, pvarInput): ...

    END_INTERFACE

ISAXEntityResolver: "interface" = None
    CONST_VTBL struct ISAXEntityResolverVtbl *lpVtbl



# #ifdef COBJMACROS


ISAXEntityResolver_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

ISAXEntityResolver_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

ISAXEntityResolver_Release = lambda This: None
(This).lpVtbl . Release(This)


ISAXEntityResolver_resolveEntity = lambda This,pwchPublicId,pwchSystemId,pvarInput: None
(This).lpVtbl . resolveEntity(This,pwchPublicId,pwchSystemId,pvarInput)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



def ISAXEntityResolver_resolveEntity_Proxy(This, pwchPublicId, pwchSystemId, pvarInput) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXEntityResolver_resolveEntity_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __ISAXEntityResolver_INTERFACE_DEFINED__ */


# #ifndef __ISAXContentHandler_INTERFACE_DEFINED__
__ISAXContentHandler_INTERFACE_DEFINED__ = True

# interface ISAXContentHandler
# [unique][helpstring][uuid][local][object][hidden]


EXTERN_C const IID IID_ISAXContentHandler

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(bf7d0112c44):
    ISAXContentHandler : public IUnknown
    # public:  (we are all consenting adults here)
    virtual HRESULT STDMETHODCALLTYPE putDocumentLocator( /* [in] */ ISAXLocator *pLocator) = 0

    virtual HRESULT STDMETHODCALLTYPE startDocument( void) = 0

    virtual HRESULT STDMETHODCALLTYPE endDocument( void) = 0

    virtual HRESULT STDMETHODCALLTYPE startPrefixMapping( /* [in] */ const wchar_t *pwchPrefix, /* [in] */ int cchPrefix, /* [in] */ const wchar_t *pwchUri, /* [in] */ int cchUri) = 0

    virtual HRESULT STDMETHODCALLTYPE endPrefixMapping( /* [in] */ const wchar_t *pwchPrefix, /* [in] */ int cchPrefix) = 0

    virtual HRESULT STDMETHODCALLTYPE startElement( /* [in] */ const wchar_t *pwchNamespaceUri, /* [in] */ int cchNamespaceUri, /* [in] */ const wchar_t *pwchLocalName, /* [in] */ int cchLocalName, /* [in] */ const wchar_t *pwchQName, /* [in] */ int cchQName, /* [in] */ ISAXAttributes *pAttributes) = 0

    virtual HRESULT STDMETHODCALLTYPE endElement( /* [in] */ const wchar_t *pwchNamespaceUri, /* [in] */ int cchNamespaceUri, /* [in] */ const wchar_t *pwchLocalName, /* [in] */ int cchLocalName, /* [in] */ const wchar_t *pwchQName, /* [in] */ int cchQName) = 0

    virtual HRESULT STDMETHODCALLTYPE characters( /* [in] */ const wchar_t *pwchChars, /* [in] */ int cchChars) = 0

    virtual HRESULT STDMETHODCALLTYPE ignorableWhitespace( /* [in] */ const wchar_t *pwchChars, /* [in] */ int cchChars) = 0

    virtual HRESULT STDMETHODCALLTYPE processingInstruction( /* [in] */ const wchar_t *pwchTarget, /* [in] */ int cchTarget, /* [in] */ const wchar_t *pwchData, /* [in] */ int cchData) = 0

    virtual HRESULT STDMETHODCALLTYPE skippedEntity( /* [in] */ const wchar_t *pwchName, /* [in] */ int cchName) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class ISAXContentHandlerVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pLocator): ...

    def HRESULT(self, This): ...

    def HRESULT(self, This): ...

    def HRESULT(self, This, pwchPrefix, cchPrefix, pwchUri, cchUri): ...

    def HRESULT(self, This, pwchPrefix, cchPrefix): ...

    def HRESULT(self, This, pwchNamespaceUri, cchNamespaceUri, pwchLocalName, cchLocalName, pwchQName, cchQName, pAttributes): ...

    def HRESULT(self, This, pwchNamespaceUri, cchNamespaceUri, pwchLocalName, cchLocalName, pwchQName, cchQName): ...

    def HRESULT(self, This, pwchChars, cchChars): ...

    def HRESULT(self, This, pwchChars, cchChars): ...

    def HRESULT(self, This, pwchTarget, cchTarget, pwchData, cchData): ...

    def HRESULT(self, This, pwchName, cchName): ...

    END_INTERFACE

ISAXContentHandler: "interface" = None
    CONST_VTBL struct ISAXContentHandlerVtbl *lpVtbl



# #ifdef COBJMACROS


ISAXContentHandler_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

ISAXContentHandler_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

ISAXContentHandler_Release = lambda This: None
(This).lpVtbl . Release(This)


ISAXContentHandler_putDocumentLocator = lambda This,pLocator: None
(This).lpVtbl . putDocumentLocator(This,pLocator)

ISAXContentHandler_startDocument = lambda This: None
(This).lpVtbl . startDocument(This)

ISAXContentHandler_endDocument = lambda This: None
(This).lpVtbl . endDocument(This)

ISAXContentHandler_startPrefixMapping = lambda This,pwchPrefix,cchPrefix,pwchUri,cchUri: None
(This).lpVtbl . startPrefixMapping(This,pwchPrefix,cchPrefix,pwchUri,cchUri)

ISAXContentHandler_endPrefixMapping = lambda This,pwchPrefix,cchPrefix: None
(This).lpVtbl . endPrefixMapping(This,pwchPrefix,cchPrefix)

ISAXContentHandler_startElement = lambda This,pwchNamespaceUri,cchNamespaceUri,pwchLocalName,cchLocalName,pwchQName,cchQName,pAttributes: None
(This).lpVtbl . startElement(This,pwchNamespaceUri,cchNamespaceUri,pwchLocalName,cchLocalName,pwchQName,cchQName,pAttributes)

ISAXContentHandler_endElement = lambda This,pwchNamespaceUri,cchNamespaceUri,pwchLocalName,cchLocalName,pwchQName,cchQName: None
(This).lpVtbl . endElement(This,pwchNamespaceUri,cchNamespaceUri,pwchLocalName,cchLocalName,pwchQName,cchQName)

ISAXContentHandler_characters = lambda This,pwchChars,cchChars: None
(This).lpVtbl . characters(This,pwchChars,cchChars)

ISAXContentHandler_ignorableWhitespace = lambda This,pwchChars,cchChars: None
(This).lpVtbl . ignorableWhitespace(This,pwchChars,cchChars)

ISAXContentHandler_processingInstruction = lambda This,pwchTarget,cchTarget,pwchData,cchData: None
(This).lpVtbl . processingInstruction(This,pwchTarget,cchTarget,pwchData,cchData)

ISAXContentHandler_skippedEntity = lambda This,pwchName,cchName: None
(This).lpVtbl . skippedEntity(This,pwchName,cchName)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



def ISAXContentHandler_putDocumentLocator_Proxy(This, pLocator) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXContentHandler_putDocumentLocator_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXContentHandler_startDocument_Proxy(This) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXContentHandler_startDocument_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXContentHandler_endDocument_Proxy(This) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXContentHandler_endDocument_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXContentHandler_startPrefixMapping_Proxy(This, pwchPrefix, cchPrefix, pwchUri, cchUri) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXContentHandler_startPrefixMapping_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXContentHandler_endPrefixMapping_Proxy(This, pwchPrefix, cchPrefix) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXContentHandler_endPrefixMapping_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXContentHandler_startElement_Proxy(This, pwchNamespaceUri, cchNamespaceUri, pwchLocalName, cchLocalName, pwchQName, cchQName, pAttributes) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXContentHandler_startElement_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXContentHandler_endElement_Proxy(This, pwchNamespaceUri, cchNamespaceUri, pwchLocalName, cchLocalName, pwchQName, cchQName) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXContentHandler_endElement_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXContentHandler_characters_Proxy(This, pwchChars, cchChars) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXContentHandler_characters_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXContentHandler_ignorableWhitespace_Proxy(This, pwchChars, cchChars) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXContentHandler_ignorableWhitespace_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXContentHandler_processingInstruction_Proxy(This, pwchTarget, cchTarget, pwchData, cchData) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXContentHandler_processingInstruction_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXContentHandler_skippedEntity_Proxy(This, pwchName, cchName) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXContentHandler_skippedEntity_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __ISAXContentHandler_INTERFACE_DEFINED__ */


# #ifndef __ISAXDTDHandler_INTERFACE_DEFINED__
__ISAXDTDHandler_INTERFACE_DEFINED__ = True

# interface ISAXDTDHandler
# [unique][helpstring][uuid][local][object][hidden]


EXTERN_C const IID IID_ISAXDTDHandler

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(a8c45defed):
    ISAXDTDHandler : public IUnknown
    # public:  (we are all consenting adults here)
    virtual HRESULT STDMETHODCALLTYPE notationDecl( /* [in] */ const wchar_t *pwchName, /* [in] */ int cchName, /* [in] */ const wchar_t *pwchPublicId, /* [in] */ int cchPublicId, /* [in] */ const wchar_t *pwchSystemId, /* [in] */ int cchSystemId) = 0

    virtual HRESULT STDMETHODCALLTYPE unparsedEntityDecl( /* [in] */ const wchar_t *pwchName, /* [in] */ int cchName, /* [in] */ const wchar_t *pwchPublicId, /* [in] */ int cchPublicId, /* [in] */ const wchar_t *pwchSystemId, /* [in] */ int cchSystemId, /* [in] */ const wchar_t *pwchNotationName, /* [in] */ int cchNotationName) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class ISAXDTDHandlerVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pwchName, cchName, pwchPublicId, cchPublicId, pwchSystemId, cchSystemId): ...

    def HRESULT(self, This, pwchName, cchName, pwchPublicId, cchPublicId, pwchSystemId, cchSystemId, pwchNotationName, cchNotationName): ...

    END_INTERFACE

ISAXDTDHandler: "interface" = None
    CONST_VTBL struct ISAXDTDHandlerVtbl *lpVtbl



# #ifdef COBJMACROS


ISAXDTDHandler_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

ISAXDTDHandler_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

ISAXDTDHandler_Release = lambda This: None
(This).lpVtbl . Release(This)


ISAXDTDHandler_notationDecl = lambda This,pwchName,cchName,pwchPublicId,cchPublicId,pwchSystemId,cchSystemId: None
(This).lpVtbl . notationDecl(This,pwchName,cchName,pwchPublicId,cchPublicId,pwchSystemId,cchSystemId)

ISAXDTDHandler_unparsedEntityDecl = lambda This,pwchName,cchName,pwchPublicId,cchPublicId,pwchSystemId,cchSystemId,pwchNotationName,cchNotationName: None
(This).lpVtbl . unparsedEntityDecl(This,pwchName,cchName,pwchPublicId,cchPublicId,pwchSystemId,cchSystemId,pwchNotationName,cchNotationName)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



def ISAXDTDHandler_notationDecl_Proxy(This, pwchName, cchName, pwchPublicId, cchPublicId, pwchSystemId, cchSystemId) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXDTDHandler_notationDecl_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXDTDHandler_unparsedEntityDecl_Proxy(This, pwchName, cchName, pwchPublicId, cchPublicId, pwchSystemId, cchSystemId, pwchNotationName, cchNotationName) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXDTDHandler_unparsedEntityDecl_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __ISAXDTDHandler_INTERFACE_DEFINED__ */


# #ifndef __ISAXErrorHandler_INTERFACE_DEFINED__
__ISAXErrorHandler_INTERFACE_DEFINED__ = True

# interface ISAXErrorHandler
# [unique][helpstring][uuid][local][object][hidden]


EXTERN_C const IID IID_ISAXErrorHandler

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(dc8dc545b7d0):
    ISAXErrorHandler : public IUnknown
    # public:  (we are all consenting adults here)
    virtual HRESULT STDMETHODCALLTYPE error( /* [in] */ ISAXLocator *pLocator, /* [in] */ const wchar_t *pwchErrorMessage, /* [in] */ HRESULT hrErrorCode) = 0

    virtual HRESULT STDMETHODCALLTYPE fatalError( /* [in] */ ISAXLocator *pLocator, /* [in] */ const wchar_t *pwchErrorMessage, /* [in] */ HRESULT hrErrorCode) = 0

    virtual HRESULT STDMETHODCALLTYPE ignorableWarning( /* [in] */ ISAXLocator *pLocator, /* [in] */ const wchar_t *pwchErrorMessage, /* [in] */ HRESULT hrErrorCode) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class ISAXErrorHandlerVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pLocator, pwchErrorMessage, hrErrorCode): ...

    def HRESULT(self, This, pLocator, pwchErrorMessage, hrErrorCode): ...

    def HRESULT(self, This, pLocator, pwchErrorMessage, hrErrorCode): ...

    END_INTERFACE

ISAXErrorHandler: "interface" = None
    CONST_VTBL struct ISAXErrorHandlerVtbl *lpVtbl



# #ifdef COBJMACROS


ISAXErrorHandler_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

ISAXErrorHandler_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

ISAXErrorHandler_Release = lambda This: None
(This).lpVtbl . Release(This)


ISAXErrorHandler_error = lambda This,pLocator,pwchErrorMessage,hrErrorCode: None
(This).lpVtbl . error(This,pLocator,pwchErrorMessage,hrErrorCode)

ISAXErrorHandler_fatalError = lambda This,pLocator,pwchErrorMessage,hrErrorCode: None
(This).lpVtbl . fatalError(This,pLocator,pwchErrorMessage,hrErrorCode)

ISAXErrorHandler_ignorableWarning = lambda This,pLocator,pwchErrorMessage,hrErrorCode: None
(This).lpVtbl . ignorableWarning(This,pLocator,pwchErrorMessage,hrErrorCode)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



def ISAXErrorHandler_error_Proxy(This, pLocator, pwchErrorMessage, hrErrorCode) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXErrorHandler_error_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXErrorHandler_fatalError_Proxy(This, pLocator, pwchErrorMessage, hrErrorCode) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXErrorHandler_fatalError_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXErrorHandler_ignorableWarning_Proxy(This, pLocator, pwchErrorMessage, hrErrorCode) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXErrorHandler_ignorableWarning_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __ISAXErrorHandler_INTERFACE_DEFINED__ */


# #ifndef __ISAXLexicalHandler_INTERFACE_DEFINED__
__ISAXLexicalHandler_INTERFACE_DEFINED__ = True

# interface ISAXLexicalHandler
# [unique][helpstring][uuid][local][object][hidden]


EXTERN_C const IID IID_ISAXLexicalHandler

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(ba04819ea6):
    ISAXLexicalHandler : public IUnknown
    # public:  (we are all consenting adults here)
    virtual HRESULT STDMETHODCALLTYPE startDTD( /* [in] */ const wchar_t *pwchName, /* [in] */ int cchName, /* [in] */ const wchar_t *pwchPublicId, /* [in] */ int cchPublicId, /* [in] */ const wchar_t *pwchSystemId, /* [in] */ int cchSystemId) = 0

    virtual HRESULT STDMETHODCALLTYPE endDTD( void) = 0

    virtual HRESULT STDMETHODCALLTYPE startEntity( /* [in] */ const wchar_t *pwchName, /* [in] */ int cchName) = 0

    virtual HRESULT STDMETHODCALLTYPE endEntity( /* [in] */ const wchar_t *pwchName, /* [in] */ int cchName) = 0

    virtual HRESULT STDMETHODCALLTYPE startCDATA( void) = 0

    virtual HRESULT STDMETHODCALLTYPE endCDATA( void) = 0

    virtual HRESULT STDMETHODCALLTYPE comment( /* [in] */ const wchar_t *pwchChars, /* [in] */ int cchChars) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class ISAXLexicalHandlerVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pwchName, cchName, pwchPublicId, cchPublicId, pwchSystemId, cchSystemId): ...

    def HRESULT(self, This): ...

    def HRESULT(self, This, pwchName, cchName): ...

    def HRESULT(self, This, pwchName, cchName): ...

    def HRESULT(self, This): ...

    def HRESULT(self, This): ...

    def HRESULT(self, This, pwchChars, cchChars): ...

    END_INTERFACE

ISAXLexicalHandler: "interface" = None
    CONST_VTBL struct ISAXLexicalHandlerVtbl *lpVtbl



# #ifdef COBJMACROS


ISAXLexicalHandler_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

ISAXLexicalHandler_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

ISAXLexicalHandler_Release = lambda This: None
(This).lpVtbl . Release(This)


ISAXLexicalHandler_startDTD = lambda This,pwchName,cchName,pwchPublicId,cchPublicId,pwchSystemId,cchSystemId: None
(This).lpVtbl . startDTD(This,pwchName,cchName,pwchPublicId,cchPublicId,pwchSystemId,cchSystemId)

ISAXLexicalHandler_endDTD = lambda This: None
(This).lpVtbl . endDTD(This)

ISAXLexicalHandler_startEntity = lambda This,pwchName,cchName: None
(This).lpVtbl . startEntity(This,pwchName,cchName)

ISAXLexicalHandler_endEntity = lambda This,pwchName,cchName: None
(This).lpVtbl . endEntity(This,pwchName,cchName)

ISAXLexicalHandler_startCDATA = lambda This: None
(This).lpVtbl . startCDATA(This)

ISAXLexicalHandler_endCDATA = lambda This: None
(This).lpVtbl . endCDATA(This)

ISAXLexicalHandler_comment = lambda This,pwchChars,cchChars: None
(This).lpVtbl . comment(This,pwchChars,cchChars)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



def ISAXLexicalHandler_startDTD_Proxy(This, pwchName, cchName, pwchPublicId, cchPublicId, pwchSystemId, cchSystemId) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXLexicalHandler_startDTD_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXLexicalHandler_endDTD_Proxy(This) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXLexicalHandler_endDTD_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXLexicalHandler_startEntity_Proxy(This, pwchName, cchName) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXLexicalHandler_startEntity_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXLexicalHandler_endEntity_Proxy(This, pwchName, cchName) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXLexicalHandler_endEntity_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXLexicalHandler_startCDATA_Proxy(This) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXLexicalHandler_startCDATA_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXLexicalHandler_endCDATA_Proxy(This) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXLexicalHandler_endCDATA_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXLexicalHandler_comment_Proxy(This, pwchChars, cchChars) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXLexicalHandler_comment_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __ISAXLexicalHandler_INTERFACE_DEFINED__ */


# #ifndef __ISAXDeclHandler_INTERFACE_DEFINED__
__ISAXDeclHandler_INTERFACE_DEFINED__ = True

# interface ISAXDeclHandler
# [unique][helpstring][uuid][local][object][hidden]


EXTERN_C const IID IID_ISAXDeclHandler

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(e6843c1be90):
    ISAXDeclHandler : public IUnknown
    # public:  (we are all consenting adults here)
    virtual HRESULT STDMETHODCALLTYPE elementDecl( /* [in] */ const wchar_t *pwchName, /* [in] */ int cchName, /* [in] */ const wchar_t *pwchModel, /* [in] */ int cchModel) = 0

    virtual HRESULT STDMETHODCALLTYPE attributeDecl( /* [in] */ const wchar_t *pwchElementName, /* [in] */ int cchElementName, /* [in] */ const wchar_t *pwchAttributeName, /* [in] */ int cchAttributeName, /* [in] */ const wchar_t *pwchType, /* [in] */ int cchType, /* [in] */ const wchar_t *pwchValueDefault, /* [in] */ int cchValueDefault, /* [in] */ const wchar_t *pwchValue, /* [in] */ int cchValue) = 0

    virtual HRESULT STDMETHODCALLTYPE internalEntityDecl( /* [in] */ const wchar_t *pwchName, /* [in] */ int cchName, /* [in] */ const wchar_t *pwchValue, /* [in] */ int cchValue) = 0

    virtual HRESULT STDMETHODCALLTYPE externalEntityDecl( /* [in] */ const wchar_t *pwchName, /* [in] */ int cchName, /* [in] */ const wchar_t *pwchPublicId, /* [in] */ int cchPublicId, /* [in] */ const wchar_t *pwchSystemId, /* [in] */ int cchSystemId) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class ISAXDeclHandlerVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pwchName, cchName, pwchModel, cchModel): ...

    def HRESULT(self, This, pwchElementName, cchElementName, pwchAttributeName, cchAttributeName, pwchType, cchType, pwchValueDefault, cchValueDefault, pwchValue, cchValue): ...

    def HRESULT(self, This, pwchName, cchName, pwchValue, cchValue): ...

    def HRESULT(self, This, pwchName, cchName, pwchPublicId, cchPublicId, pwchSystemId, cchSystemId): ...

    END_INTERFACE

ISAXDeclHandler: "interface" = None
    CONST_VTBL struct ISAXDeclHandlerVtbl *lpVtbl



# #ifdef COBJMACROS


ISAXDeclHandler_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

ISAXDeclHandler_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

ISAXDeclHandler_Release = lambda This: None
(This).lpVtbl . Release(This)


ISAXDeclHandler_elementDecl = lambda This,pwchName,cchName,pwchModel,cchModel: None
(This).lpVtbl . elementDecl(This,pwchName,cchName,pwchModel,cchModel)

ISAXDeclHandler_attributeDecl = lambda This,pwchElementName,cchElementName,pwchAttributeName,cchAttributeName,pwchType,cchType,pwchValueDefault,cchValueDefault,pwchValue,cchValue: None
(This).lpVtbl . attributeDecl(This,pwchElementName,cchElementName,pwchAttributeName,cchAttributeName,pwchType,cchType,pwchValueDefault,cchValueDefault,pwchValue,cchValue)

ISAXDeclHandler_internalEntityDecl = lambda This,pwchName,cchName,pwchValue,cchValue: None
(This).lpVtbl . internalEntityDecl(This,pwchName,cchName,pwchValue,cchValue)

ISAXDeclHandler_externalEntityDecl = lambda This,pwchName,cchName,pwchPublicId,cchPublicId,pwchSystemId,cchSystemId: None
(This).lpVtbl . externalEntityDecl(This,pwchName,cchName,pwchPublicId,cchPublicId,pwchSystemId,cchSystemId)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



def ISAXDeclHandler_elementDecl_Proxy(This, pwchName, cchName, pwchModel, cchModel) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXDeclHandler_elementDecl_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXDeclHandler_attributeDecl_Proxy(This, pwchElementName, cchElementName, pwchAttributeName, cchAttributeName, pwchType, cchType, pwchValueDefault, cchValueDefault, pwchValue, cchValue) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXDeclHandler_attributeDecl_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXDeclHandler_internalEntityDecl_Proxy(This, pwchName, cchName, pwchValue, cchValue) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXDeclHandler_internalEntityDecl_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXDeclHandler_externalEntityDecl_Proxy(This, pwchName, cchName, pwchPublicId, cchPublicId, pwchSystemId, cchSystemId) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXDeclHandler_externalEntityDecl_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __ISAXDeclHandler_INTERFACE_DEFINED__ */


# #ifndef __ISAXAttributes_INTERFACE_DEFINED__
__ISAXAttributes_INTERFACE_DEFINED__ = True

# interface ISAXAttributes
# [unique][helpstring][uuid][local][object][hidden]


EXTERN_C const IID IID_ISAXAttributes

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(ce2f25c9):
    ISAXAttributes : public IUnknown
    # public:  (we are all consenting adults here)
    virtual HRESULT STDMETHODCALLTYPE getLength( /* [retval][out] */ int *pnLength) = 0

    virtual HRESULT STDMETHODCALLTYPE getURI( /* [in] */ int nIndex, /* [out] */ const wchar_t **ppwchUri, /* [out] */ int *pcchUri) = 0

    virtual HRESULT STDMETHODCALLTYPE getLocalName( /* [in] */ int nIndex, /* [out] */ const wchar_t **ppwchLocalName, /* [out] */ int *pcchLocalName) = 0

    virtual HRESULT STDMETHODCALLTYPE getQName( /* [in] */ int nIndex, /* [out] */ const wchar_t **ppwchQName, /* [out] */ int *pcchQName) = 0

    virtual HRESULT STDMETHODCALLTYPE getName( /* [in] */ int nIndex, /* [out] */ const wchar_t **ppwchUri, /* [out] */ int *pcchUri, /* [out] */ const wchar_t **ppwchLocalName, /* [out] */ int *pcchLocalName, /* [out] */ const wchar_t **ppwchQName, /* [out] */ int *pcchQName) = 0

    virtual HRESULT STDMETHODCALLTYPE getIndexFromName( /* [in] */ const wchar_t *pwchUri, /* [in] */ int cchUri, /* [in] */ const wchar_t *pwchLocalName, /* [in] */ int cchLocalName, /* [retval][out] */ int *pnIndex) = 0

    virtual HRESULT STDMETHODCALLTYPE getIndexFromQName( /* [in] */ const wchar_t *pwchQName, /* [in] */ int cchQName, /* [retval][out] */ int *pnIndex) = 0

    virtual HRESULT STDMETHODCALLTYPE getType( /* [in] */ int nIndex, /* [out] */ const wchar_t **ppwchType, /* [out] */ int *pcchType) = 0

    virtual HRESULT STDMETHODCALLTYPE getTypeFromName( /* [in] */ const wchar_t *pwchUri, /* [in] */ int cchUri, /* [in] */ const wchar_t *pwchLocalName, /* [in] */ int cchLocalName, /* [out] */ const wchar_t **ppwchType, /* [out] */ int *pcchType) = 0

    virtual HRESULT STDMETHODCALLTYPE getTypeFromQName( /* [in] */ const wchar_t *pwchQName, /* [in] */ int cchQName, /* [out] */ const wchar_t **ppwchType, /* [out] */ int *pcchType) = 0

    virtual HRESULT STDMETHODCALLTYPE getValue( /* [in] */ int nIndex, /* [out] */ const wchar_t **ppwchValue, /* [out] */ int *pcchValue) = 0

    virtual HRESULT STDMETHODCALLTYPE getValueFromName( /* [in] */ const wchar_t *pwchUri, /* [in] */ int cchUri, /* [in] */ const wchar_t *pwchLocalName, /* [in] */ int cchLocalName, /* [out] */ const wchar_t **ppwchValue, /* [out] */ int *pcchValue) = 0

    virtual HRESULT STDMETHODCALLTYPE getValueFromQName( /* [in] */ const wchar_t *pwchQName, /* [in] */ int cchQName, /* [out] */ const wchar_t **ppwchValue, /* [out] */ int *pcchValue) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class ISAXAttributesVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pnLength): ...

    def HRESULT(self, This, nIndex, ppwchUri, pcchUri): ...

    def HRESULT(self, This, nIndex, ppwchLocalName, pcchLocalName): ...

    def HRESULT(self, This, nIndex, ppwchQName, pcchQName): ...

    def HRESULT(self, This, nIndex, ppwchUri, pcchUri, ppwchLocalName, pcchLocalName, ppwchQName, pcchQName): ...

    def HRESULT(self, This, pwchUri, cchUri, pwchLocalName, cchLocalName, pnIndex): ...

    def HRESULT(self, This, pwchQName, cchQName, pnIndex): ...

    def HRESULT(self, This, nIndex, ppwchType, pcchType): ...

    def HRESULT(self, This, pwchUri, cchUri, pwchLocalName, cchLocalName, ppwchType, pcchType): ...

    def HRESULT(self, This, pwchQName, cchQName, ppwchType, pcchType): ...

    def HRESULT(self, This, nIndex, ppwchValue, pcchValue): ...

    def HRESULT(self, This, pwchUri, cchUri, pwchLocalName, cchLocalName, ppwchValue, pcchValue): ...

    def HRESULT(self, This, pwchQName, cchQName, ppwchValue, pcchValue): ...

    END_INTERFACE

ISAXAttributes: "interface" = None
    CONST_VTBL struct ISAXAttributesVtbl *lpVtbl



# #ifdef COBJMACROS


ISAXAttributes_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

ISAXAttributes_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

ISAXAttributes_Release = lambda This: None
(This).lpVtbl . Release(This)


ISAXAttributes_getLength = lambda This,pnLength: None
(This).lpVtbl . getLength(This,pnLength)

ISAXAttributes_getURI = lambda This,nIndex,ppwchUri,pcchUri: None
(This).lpVtbl . getURI(This,nIndex,ppwchUri,pcchUri)

ISAXAttributes_getLocalName = lambda This,nIndex,ppwchLocalName,pcchLocalName: None
(This).lpVtbl . getLocalName(This,nIndex,ppwchLocalName,pcchLocalName)

ISAXAttributes_getQName = lambda This,nIndex,ppwchQName,pcchQName: None
(This).lpVtbl . getQName(This,nIndex,ppwchQName,pcchQName)

ISAXAttributes_getName = lambda This,nIndex,ppwchUri,pcchUri,ppwchLocalName,pcchLocalName,ppwchQName,pcchQName: None
(This).lpVtbl . getName(This,nIndex,ppwchUri,pcchUri,ppwchLocalName,pcchLocalName,ppwchQName,pcchQName)

ISAXAttributes_getIndexFromName = lambda This,pwchUri,cchUri,pwchLocalName,cchLocalName,pnIndex: None
(This).lpVtbl . getIndexFromName(This,pwchUri,cchUri,pwchLocalName,cchLocalName,pnIndex)

ISAXAttributes_getIndexFromQName = lambda This,pwchQName,cchQName,pnIndex: None
(This).lpVtbl . getIndexFromQName(This,pwchQName,cchQName,pnIndex)

ISAXAttributes_getType = lambda This,nIndex,ppwchType,pcchType: None
(This).lpVtbl . getType(This,nIndex,ppwchType,pcchType)

ISAXAttributes_getTypeFromName = lambda This,pwchUri,cchUri,pwchLocalName,cchLocalName,ppwchType,pcchType: None
(This).lpVtbl . getTypeFromName(This,pwchUri,cchUri,pwchLocalName,cchLocalName,ppwchType,pcchType)

ISAXAttributes_getTypeFromQName = lambda This,pwchQName,cchQName,ppwchType,pcchType: None
(This).lpVtbl . getTypeFromQName(This,pwchQName,cchQName,ppwchType,pcchType)

ISAXAttributes_getValue = lambda This,nIndex,ppwchValue,pcchValue: None
(This).lpVtbl . getValue(This,nIndex,ppwchValue,pcchValue)

ISAXAttributes_getValueFromName = lambda This,pwchUri,cchUri,pwchLocalName,cchLocalName,ppwchValue,pcchValue: None
(This).lpVtbl . getValueFromName(This,pwchUri,cchUri,pwchLocalName,cchLocalName,ppwchValue,pcchValue)

ISAXAttributes_getValueFromQName = lambda This,pwchQName,cchQName,ppwchValue,pcchValue: None
(This).lpVtbl . getValueFromQName(This,pwchQName,cchQName,ppwchValue,pcchValue)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



def ISAXAttributes_getLength_Proxy(This, pnLength) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXAttributes_getLength_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXAttributes_getURI_Proxy(This, nIndex, ppwchUri, pcchUri) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXAttributes_getURI_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXAttributes_getLocalName_Proxy(This, nIndex, ppwchLocalName, pcchLocalName) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXAttributes_getLocalName_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXAttributes_getQName_Proxy(This, nIndex, ppwchQName, pcchQName) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXAttributes_getQName_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXAttributes_getName_Proxy(This, nIndex, ppwchUri, pcchUri, ppwchLocalName, pcchLocalName, ppwchQName, pcchQName) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXAttributes_getName_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXAttributes_getIndexFromName_Proxy(This, pwchUri, cchUri, pwchLocalName, cchLocalName, pnIndex) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXAttributes_getIndexFromName_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXAttributes_getIndexFromQName_Proxy(This, pwchQName, cchQName, pnIndex) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXAttributes_getIndexFromQName_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXAttributes_getType_Proxy(This, nIndex, ppwchType, pcchType) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXAttributes_getType_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXAttributes_getTypeFromName_Proxy(This, pwchUri, cchUri, pwchLocalName, cchLocalName, ppwchType, pcchType) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXAttributes_getTypeFromName_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXAttributes_getTypeFromQName_Proxy(This, pwchQName, cchQName, ppwchType, pcchType) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXAttributes_getTypeFromQName_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXAttributes_getValue_Proxy(This, nIndex, ppwchValue, pcchValue) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXAttributes_getValue_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXAttributes_getValueFromName_Proxy(This, pwchUri, cchUri, pwchLocalName, cchLocalName, ppwchValue, pcchValue) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXAttributes_getValueFromName_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def ISAXAttributes_getValueFromQName_Proxy(This, pwchQName, cchQName, ppwchValue, pcchValue) -> "HRESULT STDMETHODCALLTYPE": ...


def ISAXAttributes_getValueFromQName_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __ISAXAttributes_INTERFACE_DEFINED__ */


# #ifndef __IVBSAXXMLReader_INTERFACE_DEFINED__
__IVBSAXXMLReader_INTERFACE_DEFINED__ = True

# interface IVBSAXXMLReader
# [unique][helpstring][uuid][nonextensible][oleautomation][dual][local][object]


EXTERN_C const IID IID_IVBSAXXMLReader

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(af74945f):
    IVBSAXXMLReader : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE getFeature( /* [in] */ BSTR strName, /* [retval][out] */ VARIANT_BOOL *fValue) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE putFeature( /* [in] */ BSTR strName, /* [in] */ VARIANT_BOOL fValue) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE getProperty( /* [in] */ BSTR strName, /* [retval][out] */ VARIANT *varValue) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE putProperty( /* [in] */ BSTR strName, /* [in] */ VARIANT varValue) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_entityResolver( /* [retval][out] */ IVBSAXEntityResolver **oResolver) = 0

    virtual /* [helpstring][id][propputref] */ HRESULT STDMETHODCALLTYPE putref_entityResolver( /* [in] */ IVBSAXEntityResolver *oResolver) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_contentHandler( /* [retval][out] */ IVBSAXContentHandler **oHandler) = 0

    virtual /* [helpstring][id][propputref] */ HRESULT STDMETHODCALLTYPE putref_contentHandler( /* [in] */ IVBSAXContentHandler *oHandler) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_dtdHandler( /* [retval][out] */ IVBSAXDTDHandler **oHandler) = 0

    virtual /* [helpstring][id][propputref] */ HRESULT STDMETHODCALLTYPE putref_dtdHandler( /* [in] */ IVBSAXDTDHandler *oHandler) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_errorHandler( /* [retval][out] */ IVBSAXErrorHandler **oHandler) = 0

    virtual /* [helpstring][id][propputref] */ HRESULT STDMETHODCALLTYPE putref_errorHandler( /* [in] */ IVBSAXErrorHandler *oHandler) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_baseURL( /* [retval][out] */ BSTR *strBaseURL) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_baseURL( /* [in] */ BSTR strBaseURL) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_secureBaseURL( /* [retval][out] */ BSTR *strSecureBaseURL) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_secureBaseURL( /* [in] */ BSTR strSecureBaseURL) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE parse( /* [in] */ VARIANT varInput) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE parseURL( /* [in] */ BSTR strURL) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IVBSAXXMLReaderVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IVBSAXXMLReader * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *getFeature )(
    IVBSAXXMLReader * This,
    # [in]
    BSTR strName,
    # [retval][out]
    VARIANT_BOOL *fValue)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *putFeature )(
    IVBSAXXMLReader * This,
    # [in]
    BSTR strName,
    # [in]
    VARIANT_BOOL fValue)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *getProperty )(
    IVBSAXXMLReader * This,
    # [in]
    BSTR strName,
    # [retval][out]
    VARIANT *varValue)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *putProperty )(
    IVBSAXXMLReader * This,
    # [in]
    BSTR strName,
    # [in]
    VARIANT varValue)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_entityResolver )(
    IVBSAXXMLReader * This,
    # [retval][out]
    IVBSAXEntityResolver **oResolver)

    # [helpstring][id][propputref]
    HRESULT ( STDMETHODCALLTYPE *putref_entityResolver )(
    IVBSAXXMLReader * This,
    # [in]
    IVBSAXEntityResolver *oResolver)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_contentHandler )(
    IVBSAXXMLReader * This,
    # [retval][out]
    IVBSAXContentHandler **oHandler)

    # [helpstring][id][propputref]
    HRESULT ( STDMETHODCALLTYPE *putref_contentHandler )(
    IVBSAXXMLReader * This,
    # [in]
    IVBSAXContentHandler *oHandler)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_dtdHandler )(
    IVBSAXXMLReader * This,
    # [retval][out]
    IVBSAXDTDHandler **oHandler)

    # [helpstring][id][propputref]
    HRESULT ( STDMETHODCALLTYPE *putref_dtdHandler )(
    IVBSAXXMLReader * This,
    # [in]
    IVBSAXDTDHandler *oHandler)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_errorHandler )(
    IVBSAXXMLReader * This,
    # [retval][out]
    IVBSAXErrorHandler **oHandler)

    # [helpstring][id][propputref]
    HRESULT ( STDMETHODCALLTYPE *putref_errorHandler )(
    IVBSAXXMLReader * This,
    # [in]
    IVBSAXErrorHandler *oHandler)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_baseURL )(
    IVBSAXXMLReader * This,
    # [retval][out]
    BSTR *strBaseURL)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_baseURL )(
    IVBSAXXMLReader * This,
    # [in]
    BSTR strBaseURL)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_secureBaseURL )(
    IVBSAXXMLReader * This,
    # [retval][out]
    BSTR *strSecureBaseURL)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_secureBaseURL )(
    IVBSAXXMLReader * This,
    # [in]
    BSTR strSecureBaseURL)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *parse )(
    IVBSAXXMLReader * This,
    # [in]
    VARIANT varInput)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *parseURL )(
    IVBSAXXMLReader * This,
    # [in]
    BSTR strURL)

    END_INTERFACE

IVBSAXXMLReader: "interface" = None
    CONST_VTBL struct IVBSAXXMLReaderVtbl *lpVtbl



# #ifdef COBJMACROS


IVBSAXXMLReader_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IVBSAXXMLReader_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IVBSAXXMLReader_Release = lambda This: None
(This).lpVtbl . Release(This)


IVBSAXXMLReader_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IVBSAXXMLReader_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IVBSAXXMLReader_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IVBSAXXMLReader_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IVBSAXXMLReader_getFeature = lambda This,strName,fValue: None
(This).lpVtbl . getFeature(This,strName,fValue)

IVBSAXXMLReader_putFeature = lambda This,strName,fValue: None
(This).lpVtbl . putFeature(This,strName,fValue)

IVBSAXXMLReader_getProperty = lambda This,strName,varValue: None
(This).lpVtbl . getProperty(This,strName,varValue)

IVBSAXXMLReader_putProperty = lambda This,strName,varValue: None
(This).lpVtbl . putProperty(This,strName,varValue)

IVBSAXXMLReader_get_entityResolver = lambda This,oResolver: None
(This).lpVtbl . get_entityResolver(This,oResolver)

IVBSAXXMLReader_putref_entityResolver = lambda This,oResolver: None
(This).lpVtbl . putref_entityResolver(This,oResolver)

IVBSAXXMLReader_get_contentHandler = lambda This,oHandler: None
(This).lpVtbl . get_contentHandler(This,oHandler)

IVBSAXXMLReader_putref_contentHandler = lambda This,oHandler: None
(This).lpVtbl . putref_contentHandler(This,oHandler)

IVBSAXXMLReader_get_dtdHandler = lambda This,oHandler: None
(This).lpVtbl . get_dtdHandler(This,oHandler)

IVBSAXXMLReader_putref_dtdHandler = lambda This,oHandler: None
(This).lpVtbl . putref_dtdHandler(This,oHandler)

IVBSAXXMLReader_get_errorHandler = lambda This,oHandler: None
(This).lpVtbl . get_errorHandler(This,oHandler)

IVBSAXXMLReader_putref_errorHandler = lambda This,oHandler: None
(This).lpVtbl . putref_errorHandler(This,oHandler)

IVBSAXXMLReader_get_baseURL = lambda This,strBaseURL: None
(This).lpVtbl . get_baseURL(This,strBaseURL)

IVBSAXXMLReader_put_baseURL = lambda This,strBaseURL: None
(This).lpVtbl . put_baseURL(This,strBaseURL)

IVBSAXXMLReader_get_secureBaseURL = lambda This,strSecureBaseURL: None
(This).lpVtbl . get_secureBaseURL(This,strSecureBaseURL)

IVBSAXXMLReader_put_secureBaseURL = lambda This,strSecureBaseURL: None
(This).lpVtbl . put_secureBaseURL(This,strSecureBaseURL)

IVBSAXXMLReader_parse = lambda This,varInput: None
(This).lpVtbl . parse(This,varInput)

IVBSAXXMLReader_parseURL = lambda This,strURL: None
(This).lpVtbl . parseURL(This,strURL)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXXMLReader_getFeature_Proxy(
IVBSAXXMLReader * This,
# [in]
BSTR strName,
# [retval][out]
VARIANT_BOOL *fValue)


def IVBSAXXMLReader_getFeature_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXXMLReader_putFeature_Proxy(
IVBSAXXMLReader * This,
# [in]
BSTR strName,
# [in]
VARIANT_BOOL fValue)


def IVBSAXXMLReader_putFeature_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXXMLReader_getProperty_Proxy(
IVBSAXXMLReader * This,
# [in]
BSTR strName,
# [retval][out]
VARIANT *varValue)


def IVBSAXXMLReader_getProperty_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXXMLReader_putProperty_Proxy(
IVBSAXXMLReader * This,
# [in]
BSTR strName,
# [in]
VARIANT varValue)


def IVBSAXXMLReader_putProperty_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IVBSAXXMLReader_get_entityResolver_Proxy(
IVBSAXXMLReader * This,
# [retval][out]
IVBSAXEntityResolver **oResolver)


def IVBSAXXMLReader_get_entityResolver_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propputref]
HRESULT STDMETHODCALLTYPE IVBSAXXMLReader_putref_entityResolver_Proxy(
IVBSAXXMLReader * This,
# [in]
IVBSAXEntityResolver *oResolver)


def IVBSAXXMLReader_putref_entityResolver_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IVBSAXXMLReader_get_contentHandler_Proxy(
IVBSAXXMLReader * This,
# [retval][out]
IVBSAXContentHandler **oHandler)


def IVBSAXXMLReader_get_contentHandler_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propputref]
HRESULT STDMETHODCALLTYPE IVBSAXXMLReader_putref_contentHandler_Proxy(
IVBSAXXMLReader * This,
# [in]
IVBSAXContentHandler *oHandler)


def IVBSAXXMLReader_putref_contentHandler_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IVBSAXXMLReader_get_dtdHandler_Proxy(
IVBSAXXMLReader * This,
# [retval][out]
IVBSAXDTDHandler **oHandler)


def IVBSAXXMLReader_get_dtdHandler_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propputref]
HRESULT STDMETHODCALLTYPE IVBSAXXMLReader_putref_dtdHandler_Proxy(
IVBSAXXMLReader * This,
# [in]
IVBSAXDTDHandler *oHandler)


def IVBSAXXMLReader_putref_dtdHandler_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IVBSAXXMLReader_get_errorHandler_Proxy(
IVBSAXXMLReader * This,
# [retval][out]
IVBSAXErrorHandler **oHandler)


def IVBSAXXMLReader_get_errorHandler_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propputref]
HRESULT STDMETHODCALLTYPE IVBSAXXMLReader_putref_errorHandler_Proxy(
IVBSAXXMLReader * This,
# [in]
IVBSAXErrorHandler *oHandler)


def IVBSAXXMLReader_putref_errorHandler_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IVBSAXXMLReader_get_baseURL_Proxy(
IVBSAXXMLReader * This,
# [retval][out]
BSTR *strBaseURL)


def IVBSAXXMLReader_get_baseURL_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IVBSAXXMLReader_put_baseURL_Proxy(
IVBSAXXMLReader * This,
# [in]
BSTR strBaseURL)


def IVBSAXXMLReader_put_baseURL_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IVBSAXXMLReader_get_secureBaseURL_Proxy(
IVBSAXXMLReader * This,
# [retval][out]
BSTR *strSecureBaseURL)


def IVBSAXXMLReader_get_secureBaseURL_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IVBSAXXMLReader_put_secureBaseURL_Proxy(
IVBSAXXMLReader * This,
# [in]
BSTR strSecureBaseURL)


def IVBSAXXMLReader_put_secureBaseURL_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXXMLReader_parse_Proxy(
IVBSAXXMLReader * This,
# [in]
VARIANT varInput)


def IVBSAXXMLReader_parse_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXXMLReader_parseURL_Proxy(
IVBSAXXMLReader * This,
# [in]
BSTR strURL)


def IVBSAXXMLReader_parseURL_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IVBSAXXMLReader_INTERFACE_DEFINED__ */


# #ifndef __IVBSAXXMLFilter_INTERFACE_DEFINED__
__IVBSAXXMLFilter_INTERFACE_DEFINED__ = True

# interface IVBSAXXMLFilter
# [unique][helpstring][uuid][nonextensible][oleautomation][dual][local][object]


EXTERN_C const IID IID_IVBSAXXMLFilter

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(ca75ad4e04):
    IVBSAXXMLFilter : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_parent( /* [retval][out] */ IVBSAXXMLReader **oReader) = 0

    virtual /* [helpstring][id][propputref] */ HRESULT STDMETHODCALLTYPE putref_parent( /* [in] */ IVBSAXXMLReader *oReader) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IVBSAXXMLFilterVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IVBSAXXMLFilter * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parent )(
    IVBSAXXMLFilter * This,
    # [retval][out]
    IVBSAXXMLReader **oReader)

    # [helpstring][id][propputref]
    HRESULT ( STDMETHODCALLTYPE *putref_parent )(
    IVBSAXXMLFilter * This,
    # [in]
    IVBSAXXMLReader *oReader)

    END_INTERFACE

IVBSAXXMLFilter: "interface" = None
    CONST_VTBL struct IVBSAXXMLFilterVtbl *lpVtbl



# #ifdef COBJMACROS


IVBSAXXMLFilter_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IVBSAXXMLFilter_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IVBSAXXMLFilter_Release = lambda This: None
(This).lpVtbl . Release(This)


IVBSAXXMLFilter_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IVBSAXXMLFilter_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IVBSAXXMLFilter_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IVBSAXXMLFilter_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IVBSAXXMLFilter_get_parent = lambda This,oReader: None
(This).lpVtbl . get_parent(This,oReader)

IVBSAXXMLFilter_putref_parent = lambda This,oReader: None
(This).lpVtbl . putref_parent(This,oReader)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IVBSAXXMLFilter_get_parent_Proxy(
IVBSAXXMLFilter * This,
# [retval][out]
IVBSAXXMLReader **oReader)


def IVBSAXXMLFilter_get_parent_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propputref]
HRESULT STDMETHODCALLTYPE IVBSAXXMLFilter_putref_parent_Proxy(
IVBSAXXMLFilter * This,
# [in]
IVBSAXXMLReader *oReader)


def IVBSAXXMLFilter_putref_parent_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IVBSAXXMLFilter_INTERFACE_DEFINED__ */


# #ifndef __IVBSAXLocator_INTERFACE_DEFINED__
__IVBSAXLocator_INTERFACE_DEFINED__ = True

# interface IVBSAXLocator
# [unique][helpstring][uuid][nonextensible][oleautomation][dual][local][object]


EXTERN_C const IID IID_IVBSAXLocator

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(faaf01a3288):
    IVBSAXLocator : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_columnNumber( /* [retval][out] */ int *nColumn) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_lineNumber( /* [retval][out] */ int *nLine) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_publicId( /* [retval][out] */ BSTR *strPublicId) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_systemId( /* [retval][out] */ BSTR *strSystemId) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IVBSAXLocatorVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IVBSAXLocator * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_columnNumber )(
    IVBSAXLocator * This,
    # [retval][out]
    int *nColumn)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_lineNumber )(
    IVBSAXLocator * This,
    # [retval][out]
    int *nLine)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_publicId )(
    IVBSAXLocator * This,
    # [retval][out]
    BSTR *strPublicId)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_systemId )(
    IVBSAXLocator * This,
    # [retval][out]
    BSTR *strSystemId)

    END_INTERFACE

IVBSAXLocator: "interface" = None
    CONST_VTBL struct IVBSAXLocatorVtbl *lpVtbl



# #ifdef COBJMACROS


IVBSAXLocator_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IVBSAXLocator_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IVBSAXLocator_Release = lambda This: None
(This).lpVtbl . Release(This)


IVBSAXLocator_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IVBSAXLocator_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IVBSAXLocator_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IVBSAXLocator_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IVBSAXLocator_get_columnNumber = lambda This,nColumn: None
(This).lpVtbl . get_columnNumber(This,nColumn)

IVBSAXLocator_get_lineNumber = lambda This,nLine: None
(This).lpVtbl . get_lineNumber(This,nLine)

IVBSAXLocator_get_publicId = lambda This,strPublicId: None
(This).lpVtbl . get_publicId(This,strPublicId)

IVBSAXLocator_get_systemId = lambda This,strSystemId: None
(This).lpVtbl . get_systemId(This,strSystemId)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IVBSAXLocator_get_columnNumber_Proxy(
IVBSAXLocator * This,
# [retval][out]
int *nColumn)


def IVBSAXLocator_get_columnNumber_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IVBSAXLocator_get_lineNumber_Proxy(
IVBSAXLocator * This,
# [retval][out]
int *nLine)


def IVBSAXLocator_get_lineNumber_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IVBSAXLocator_get_publicId_Proxy(
IVBSAXLocator * This,
# [retval][out]
BSTR *strPublicId)


def IVBSAXLocator_get_publicId_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IVBSAXLocator_get_systemId_Proxy(
IVBSAXLocator * This,
# [retval][out]
BSTR *strSystemId)


def IVBSAXLocator_get_systemId_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IVBSAXLocator_INTERFACE_DEFINED__ */


# #ifndef __IVBSAXEntityResolver_INTERFACE_DEFINED__
__IVBSAXEntityResolver_INTERFACE_DEFINED__ = True

# interface IVBSAXEntityResolver
# [unique][helpstring][uuid][nonextensible][oleautomation][dual][local][object]


EXTERN_C const IID IID_IVBSAXEntityResolver

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(aa0bc25518dc):
    IVBSAXEntityResolver : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE resolveEntity( /* [out][in] */ BSTR *strPublicId, /* [out][in] */ BSTR *strSystemId, /* [retval][out] */ VARIANT *varInput) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IVBSAXEntityResolverVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IVBSAXEntityResolver * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *resolveEntity )(
    IVBSAXEntityResolver * This,
    # [out][in]
    BSTR *strPublicId,
    # [out][in]
    BSTR *strSystemId,
    # [retval][out]
    VARIANT *varInput)

    END_INTERFACE

IVBSAXEntityResolver: "interface" = None
    CONST_VTBL struct IVBSAXEntityResolverVtbl *lpVtbl



# #ifdef COBJMACROS


IVBSAXEntityResolver_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IVBSAXEntityResolver_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IVBSAXEntityResolver_Release = lambda This: None
(This).lpVtbl . Release(This)


IVBSAXEntityResolver_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IVBSAXEntityResolver_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IVBSAXEntityResolver_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IVBSAXEntityResolver_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IVBSAXEntityResolver_resolveEntity = lambda This,strPublicId,strSystemId,varInput: None
(This).lpVtbl . resolveEntity(This,strPublicId,strSystemId,varInput)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXEntityResolver_resolveEntity_Proxy(
IVBSAXEntityResolver * This,
# [out][in]
BSTR *strPublicId,
# [out][in]
BSTR *strSystemId,
# [retval][out]
VARIANT *varInput)


def IVBSAXEntityResolver_resolveEntity_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IVBSAXEntityResolver_INTERFACE_DEFINED__ */


# #ifndef __IVBSAXContentHandler_INTERFACE_DEFINED__
__IVBSAXContentHandler_INTERFACE_DEFINED__ = True

# interface IVBSAXContentHandler
# [unique][helpstring][uuid][nonextensible][oleautomation][dual][local][object]


EXTERN_C const IID IID_IVBSAXContentHandler

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(e4155e77faa):
    IVBSAXContentHandler : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id][propputref] */ HRESULT STDMETHODCALLTYPE putref_documentLocator( /* [in] */ IVBSAXLocator *oLocator) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE startDocument( void) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE endDocument( void) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE startPrefixMapping( /* [out][in] */ BSTR *strPrefix, /* [out][in] */ BSTR *strURI) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE endPrefixMapping( /* [out][in] */ BSTR *strPrefix) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE startElement( /* [out][in] */ BSTR *strNamespaceURI, /* [out][in] */ BSTR *strLocalName, /* [out][in] */ BSTR *strQName, /* [in] */ IVBSAXAttributes *oAttributes) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE endElement( /* [out][in] */ BSTR *strNamespaceURI, /* [out][in] */ BSTR *strLocalName, /* [out][in] */ BSTR *strQName) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE characters( /* [out][in] */ BSTR *strChars) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE ignorableWhitespace( /* [out][in] */ BSTR *strChars) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE processingInstruction( /* [out][in] */ BSTR *strTarget, /* [out][in] */ BSTR *strData) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE skippedEntity( /* [out][in] */ BSTR *strName) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IVBSAXContentHandlerVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IVBSAXContentHandler * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id][propputref]
    HRESULT ( STDMETHODCALLTYPE *putref_documentLocator )(
    IVBSAXContentHandler * This,
    # [in]
    IVBSAXLocator *oLocator)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *startDocument )(
    IVBSAXContentHandler * This)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *endDocument )(
    IVBSAXContentHandler * This)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *startPrefixMapping )(
    IVBSAXContentHandler * This,
    # [out][in]
    BSTR *strPrefix,
    # [out][in]
    BSTR *strURI)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *endPrefixMapping )(
    IVBSAXContentHandler * This,
    # [out][in]
    BSTR *strPrefix)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *startElement )(
    IVBSAXContentHandler * This,
    # [out][in]
    BSTR *strNamespaceURI,
    # [out][in]
    BSTR *strLocalName,
    # [out][in]
    BSTR *strQName,
    # [in]
    IVBSAXAttributes *oAttributes)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *endElement )(
    IVBSAXContentHandler * This,
    # [out][in]
    BSTR *strNamespaceURI,
    # [out][in]
    BSTR *strLocalName,
    # [out][in]
    BSTR *strQName)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *characters )(
    IVBSAXContentHandler * This,
    # [out][in]
    BSTR *strChars)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *ignorableWhitespace )(
    IVBSAXContentHandler * This,
    # [out][in]
    BSTR *strChars)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *processingInstruction )(
    IVBSAXContentHandler * This,
    # [out][in]
    BSTR *strTarget,
    # [out][in]
    BSTR *strData)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *skippedEntity )(
    IVBSAXContentHandler * This,
    # [out][in]
    BSTR *strName)

    END_INTERFACE

IVBSAXContentHandler: "interface" = None
    CONST_VTBL struct IVBSAXContentHandlerVtbl *lpVtbl



# #ifdef COBJMACROS


IVBSAXContentHandler_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IVBSAXContentHandler_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IVBSAXContentHandler_Release = lambda This: None
(This).lpVtbl . Release(This)


IVBSAXContentHandler_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IVBSAXContentHandler_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IVBSAXContentHandler_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IVBSAXContentHandler_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IVBSAXContentHandler_putref_documentLocator = lambda This,oLocator: None
(This).lpVtbl . putref_documentLocator(This,oLocator)

IVBSAXContentHandler_startDocument = lambda This: None
(This).lpVtbl . startDocument(This)

IVBSAXContentHandler_endDocument = lambda This: None
(This).lpVtbl . endDocument(This)

IVBSAXContentHandler_startPrefixMapping = lambda This,strPrefix,strURI: None
(This).lpVtbl . startPrefixMapping(This,strPrefix,strURI)

IVBSAXContentHandler_endPrefixMapping = lambda This,strPrefix: None
(This).lpVtbl . endPrefixMapping(This,strPrefix)

IVBSAXContentHandler_startElement = lambda This,strNamespaceURI,strLocalName,strQName,oAttributes: None
(This).lpVtbl . startElement(This,strNamespaceURI,strLocalName,strQName,oAttributes)

IVBSAXContentHandler_endElement = lambda This,strNamespaceURI,strLocalName,strQName: None
(This).lpVtbl . endElement(This,strNamespaceURI,strLocalName,strQName)

IVBSAXContentHandler_characters = lambda This,strChars: None
(This).lpVtbl . characters(This,strChars)

IVBSAXContentHandler_ignorableWhitespace = lambda This,strChars: None
(This).lpVtbl . ignorableWhitespace(This,strChars)

IVBSAXContentHandler_processingInstruction = lambda This,strTarget,strData: None
(This).lpVtbl . processingInstruction(This,strTarget,strData)

IVBSAXContentHandler_skippedEntity = lambda This,strName: None
(This).lpVtbl . skippedEntity(This,strName)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id][propputref]
HRESULT STDMETHODCALLTYPE IVBSAXContentHandler_putref_documentLocator_Proxy(
IVBSAXContentHandler * This,
# [in]
IVBSAXLocator *oLocator)


def IVBSAXContentHandler_putref_documentLocator_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXContentHandler_startDocument_Proxy(
IVBSAXContentHandler * This)


def IVBSAXContentHandler_startDocument_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXContentHandler_endDocument_Proxy(
IVBSAXContentHandler * This)


def IVBSAXContentHandler_endDocument_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXContentHandler_startPrefixMapping_Proxy(
IVBSAXContentHandler * This,
# [out][in]
BSTR *strPrefix,
# [out][in]
BSTR *strURI)


def IVBSAXContentHandler_startPrefixMapping_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXContentHandler_endPrefixMapping_Proxy(
IVBSAXContentHandler * This,
# [out][in]
BSTR *strPrefix)


def IVBSAXContentHandler_endPrefixMapping_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXContentHandler_startElement_Proxy(
IVBSAXContentHandler * This,
# [out][in]
BSTR *strNamespaceURI,
# [out][in]
BSTR *strLocalName,
# [out][in]
BSTR *strQName,
# [in]
IVBSAXAttributes *oAttributes)


def IVBSAXContentHandler_startElement_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXContentHandler_endElement_Proxy(
IVBSAXContentHandler * This,
# [out][in]
BSTR *strNamespaceURI,
# [out][in]
BSTR *strLocalName,
# [out][in]
BSTR *strQName)


def IVBSAXContentHandler_endElement_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXContentHandler_characters_Proxy(
IVBSAXContentHandler * This,
# [out][in]
BSTR *strChars)


def IVBSAXContentHandler_characters_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXContentHandler_ignorableWhitespace_Proxy(
IVBSAXContentHandler * This,
# [out][in]
BSTR *strChars)


def IVBSAXContentHandler_ignorableWhitespace_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXContentHandler_processingInstruction_Proxy(
IVBSAXContentHandler * This,
# [out][in]
BSTR *strTarget,
# [out][in]
BSTR *strData)


def IVBSAXContentHandler_processingInstruction_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXContentHandler_skippedEntity_Proxy(
IVBSAXContentHandler * This,
# [out][in]
BSTR *strName)


def IVBSAXContentHandler_skippedEntity_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IVBSAXContentHandler_INTERFACE_DEFINED__ */


# #ifndef __IVBSAXDTDHandler_INTERFACE_DEFINED__
__IVBSAXDTDHandler_INTERFACE_DEFINED__ = True

# interface IVBSAXDTDHandler
# [unique][helpstring][uuid][nonextensible][oleautomation][dual][local][object]


EXTERN_C const IID IID_IVBSAXDTDHandler

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(a732d850558):
    IVBSAXDTDHandler : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE notationDecl( /* [out][in] */ BSTR *strName, /* [out][in] */ BSTR *strPublicId, /* [out][in] */ BSTR *strSystemId) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE unparsedEntityDecl( /* [out][in] */ BSTR *strName, /* [out][in] */ BSTR *strPublicId, /* [out][in] */ BSTR *strSystemId, /* [out][in] */ BSTR *strNotationName) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IVBSAXDTDHandlerVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IVBSAXDTDHandler * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *notationDecl )(
    IVBSAXDTDHandler * This,
    # [out][in]
    BSTR *strName,
    # [out][in]
    BSTR *strPublicId,
    # [out][in]
    BSTR *strSystemId)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *unparsedEntityDecl )(
    IVBSAXDTDHandler * This,
    # [out][in]
    BSTR *strName,
    # [out][in]
    BSTR *strPublicId,
    # [out][in]
    BSTR *strSystemId,
    # [out][in]
    BSTR *strNotationName)

    END_INTERFACE

IVBSAXDTDHandler: "interface" = None
    CONST_VTBL struct IVBSAXDTDHandlerVtbl *lpVtbl



# #ifdef COBJMACROS


IVBSAXDTDHandler_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IVBSAXDTDHandler_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IVBSAXDTDHandler_Release = lambda This: None
(This).lpVtbl . Release(This)


IVBSAXDTDHandler_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IVBSAXDTDHandler_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IVBSAXDTDHandler_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IVBSAXDTDHandler_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IVBSAXDTDHandler_notationDecl = lambda This,strName,strPublicId,strSystemId: None
(This).lpVtbl . notationDecl(This,strName,strPublicId,strSystemId)

IVBSAXDTDHandler_unparsedEntityDecl = lambda This,strName,strPublicId,strSystemId,strNotationName: None
(This).lpVtbl . unparsedEntityDecl(This,strName,strPublicId,strSystemId,strNotationName)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXDTDHandler_notationDecl_Proxy(
IVBSAXDTDHandler * This,
# [out][in]
BSTR *strName,
# [out][in]
BSTR *strPublicId,
# [out][in]
BSTR *strSystemId)


def IVBSAXDTDHandler_notationDecl_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXDTDHandler_unparsedEntityDecl_Proxy(
IVBSAXDTDHandler * This,
# [out][in]
BSTR *strName,
# [out][in]
BSTR *strPublicId,
# [out][in]
BSTR *strSystemId,
# [out][in]
BSTR *strNotationName)


def IVBSAXDTDHandler_unparsedEntityDecl_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IVBSAXDTDHandler_INTERFACE_DEFINED__ */


# #ifndef __IVBSAXErrorHandler_INTERFACE_DEFINED__
__IVBSAXErrorHandler_INTERFACE_DEFINED__ = True

# interface IVBSAXErrorHandler
# [unique][helpstring][uuid][nonextensible][oleautomation][dual][local][object]


EXTERN_C const IID IID_IVBSAXErrorHandler

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(b92f66995f52):
    IVBSAXErrorHandler : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE error( /* [in] */ IVBSAXLocator *oLocator, /* [out][in] */ BSTR *strErrorMessage, /* [in] */ long nErrorCode) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE fatalError( /* [in] */ IVBSAXLocator *oLocator, /* [out][in] */ BSTR *strErrorMessage, /* [in] */ long nErrorCode) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE ignorableWarning( /* [in] */ IVBSAXLocator *oLocator, /* [out][in] */ BSTR *strErrorMessage, /* [in] */ long nErrorCode) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IVBSAXErrorHandlerVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IVBSAXErrorHandler * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *error )(
    IVBSAXErrorHandler * This,
    # [in]
    IVBSAXLocator *oLocator,
    # [out][in]
    BSTR *strErrorMessage,
    # [in]
    long nErrorCode)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *fatalError )(
    IVBSAXErrorHandler * This,
    # [in]
    IVBSAXLocator *oLocator,
    # [out][in]
    BSTR *strErrorMessage,
    # [in]
    long nErrorCode)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *ignorableWarning )(
    IVBSAXErrorHandler * This,
    # [in]
    IVBSAXLocator *oLocator,
    # [out][in]
    BSTR *strErrorMessage,
    # [in]
    long nErrorCode)

    END_INTERFACE

IVBSAXErrorHandler: "interface" = None
    CONST_VTBL struct IVBSAXErrorHandlerVtbl *lpVtbl



# #ifdef COBJMACROS


IVBSAXErrorHandler_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IVBSAXErrorHandler_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IVBSAXErrorHandler_Release = lambda This: None
(This).lpVtbl . Release(This)


IVBSAXErrorHandler_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IVBSAXErrorHandler_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IVBSAXErrorHandler_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IVBSAXErrorHandler_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IVBSAXErrorHandler_error = lambda This,oLocator,strErrorMessage,nErrorCode: None
(This).lpVtbl . error(This,oLocator,strErrorMessage,nErrorCode)

IVBSAXErrorHandler_fatalError = lambda This,oLocator,strErrorMessage,nErrorCode: None
(This).lpVtbl . fatalError(This,oLocator,strErrorMessage,nErrorCode)

IVBSAXErrorHandler_ignorableWarning = lambda This,oLocator,strErrorMessage,nErrorCode: None
(This).lpVtbl . ignorableWarning(This,oLocator,strErrorMessage,nErrorCode)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXErrorHandler_error_Proxy(
IVBSAXErrorHandler * This,
# [in]
IVBSAXLocator *oLocator,
# [out][in]
BSTR *strErrorMessage,
# [in]
long nErrorCode)


def IVBSAXErrorHandler_error_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXErrorHandler_fatalError_Proxy(
IVBSAXErrorHandler * This,
# [in]
IVBSAXLocator *oLocator,
# [out][in]
BSTR *strErrorMessage,
# [in]
long nErrorCode)


def IVBSAXErrorHandler_fatalError_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXErrorHandler_ignorableWarning_Proxy(
IVBSAXErrorHandler * This,
# [in]
IVBSAXLocator *oLocator,
# [out][in]
BSTR *strErrorMessage,
# [in]
long nErrorCode)


def IVBSAXErrorHandler_ignorableWarning_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IVBSAXErrorHandler_INTERFACE_DEFINED__ */


# #ifndef __IVBSAXLexicalHandler_INTERFACE_DEFINED__
__IVBSAXLexicalHandler_INTERFACE_DEFINED__ = True

# interface IVBSAXLexicalHandler
# [unique][helpstring][uuid][nonextensible][oleautomation][dual][local][object]


EXTERN_C const IID IID_IVBSAXLexicalHandler

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(e3b702935576):
    IVBSAXLexicalHandler : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE startDTD( /* [out][in] */ BSTR *strName, /* [out][in] */ BSTR *strPublicId, /* [out][in] */ BSTR *strSystemId) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE endDTD( void) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE startEntity( /* [out][in] */ BSTR *strName) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE endEntity( /* [out][in] */ BSTR *strName) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE startCDATA( void) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE endCDATA( void) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE comment( /* [out][in] */ BSTR *strChars) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IVBSAXLexicalHandlerVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IVBSAXLexicalHandler * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *startDTD )(
    IVBSAXLexicalHandler * This,
    # [out][in]
    BSTR *strName,
    # [out][in]
    BSTR *strPublicId,
    # [out][in]
    BSTR *strSystemId)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *endDTD )(
    IVBSAXLexicalHandler * This)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *startEntity )(
    IVBSAXLexicalHandler * This,
    # [out][in]
    BSTR *strName)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *endEntity )(
    IVBSAXLexicalHandler * This,
    # [out][in]
    BSTR *strName)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *startCDATA )(
    IVBSAXLexicalHandler * This)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *endCDATA )(
    IVBSAXLexicalHandler * This)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *comment )(
    IVBSAXLexicalHandler * This,
    # [out][in]
    BSTR *strChars)

    END_INTERFACE

IVBSAXLexicalHandler: "interface" = None
    CONST_VTBL struct IVBSAXLexicalHandlerVtbl *lpVtbl



# #ifdef COBJMACROS


IVBSAXLexicalHandler_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IVBSAXLexicalHandler_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IVBSAXLexicalHandler_Release = lambda This: None
(This).lpVtbl . Release(This)


IVBSAXLexicalHandler_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IVBSAXLexicalHandler_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IVBSAXLexicalHandler_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IVBSAXLexicalHandler_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IVBSAXLexicalHandler_startDTD = lambda This,strName,strPublicId,strSystemId: None
(This).lpVtbl . startDTD(This,strName,strPublicId,strSystemId)

IVBSAXLexicalHandler_endDTD = lambda This: None
(This).lpVtbl . endDTD(This)

IVBSAXLexicalHandler_startEntity = lambda This,strName: None
(This).lpVtbl . startEntity(This,strName)

IVBSAXLexicalHandler_endEntity = lambda This,strName: None
(This).lpVtbl . endEntity(This,strName)

IVBSAXLexicalHandler_startCDATA = lambda This: None
(This).lpVtbl . startCDATA(This)

IVBSAXLexicalHandler_endCDATA = lambda This: None
(This).lpVtbl . endCDATA(This)

IVBSAXLexicalHandler_comment = lambda This,strChars: None
(This).lpVtbl . comment(This,strChars)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXLexicalHandler_startDTD_Proxy(
IVBSAXLexicalHandler * This,
# [out][in]
BSTR *strName,
# [out][in]
BSTR *strPublicId,
# [out][in]
BSTR *strSystemId)


def IVBSAXLexicalHandler_startDTD_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXLexicalHandler_endDTD_Proxy(
IVBSAXLexicalHandler * This)


def IVBSAXLexicalHandler_endDTD_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXLexicalHandler_startEntity_Proxy(
IVBSAXLexicalHandler * This,
# [out][in]
BSTR *strName)


def IVBSAXLexicalHandler_startEntity_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXLexicalHandler_endEntity_Proxy(
IVBSAXLexicalHandler * This,
# [out][in]
BSTR *strName)


def IVBSAXLexicalHandler_endEntity_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXLexicalHandler_startCDATA_Proxy(
IVBSAXLexicalHandler * This)


def IVBSAXLexicalHandler_startCDATA_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXLexicalHandler_endCDATA_Proxy(
IVBSAXLexicalHandler * This)


def IVBSAXLexicalHandler_endCDATA_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXLexicalHandler_comment_Proxy(
IVBSAXLexicalHandler * This,
# [out][in]
BSTR *strChars)


def IVBSAXLexicalHandler_comment_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IVBSAXLexicalHandler_INTERFACE_DEFINED__ */


# #ifndef __IVBSAXDeclHandler_INTERFACE_DEFINED__
__IVBSAXDeclHandler_INTERFACE_DEFINED__ = True

# interface IVBSAXDeclHandler
# [unique][helpstring][uuid][nonextensible][oleautomation][dual][local][object]


EXTERN_C const IID IID_IVBSAXDeclHandler

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(afbfa6f077b):
    IVBSAXDeclHandler : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE elementDecl( /* [out][in] */ BSTR *strName, /* [out][in] */ BSTR *strModel) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE attributeDecl( /* [out][in] */ BSTR *strElementName, /* [out][in] */ BSTR *strAttributeName, /* [out][in] */ BSTR *strType, /* [out][in] */ BSTR *strValueDefault, /* [out][in] */ BSTR *strValue) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE internalEntityDecl( /* [out][in] */ BSTR *strName, /* [out][in] */ BSTR *strValue) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE externalEntityDecl( /* [out][in] */ BSTR *strName, /* [out][in] */ BSTR *strPublicId, /* [out][in] */ BSTR *strSystemId) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IVBSAXDeclHandlerVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IVBSAXDeclHandler * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *elementDecl )(
    IVBSAXDeclHandler * This,
    # [out][in]
    BSTR *strName,
    # [out][in]
    BSTR *strModel)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *attributeDecl )(
    IVBSAXDeclHandler * This,
    # [out][in]
    BSTR *strElementName,
    # [out][in]
    BSTR *strAttributeName,
    # [out][in]
    BSTR *strType,
    # [out][in]
    BSTR *strValueDefault,
    # [out][in]
    BSTR *strValue)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *internalEntityDecl )(
    IVBSAXDeclHandler * This,
    # [out][in]
    BSTR *strName,
    # [out][in]
    BSTR *strValue)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *externalEntityDecl )(
    IVBSAXDeclHandler * This,
    # [out][in]
    BSTR *strName,
    # [out][in]
    BSTR *strPublicId,
    # [out][in]
    BSTR *strSystemId)

    END_INTERFACE

IVBSAXDeclHandler: "interface" = None
    CONST_VTBL struct IVBSAXDeclHandlerVtbl *lpVtbl



# #ifdef COBJMACROS


IVBSAXDeclHandler_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IVBSAXDeclHandler_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IVBSAXDeclHandler_Release = lambda This: None
(This).lpVtbl . Release(This)


IVBSAXDeclHandler_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IVBSAXDeclHandler_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IVBSAXDeclHandler_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IVBSAXDeclHandler_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IVBSAXDeclHandler_elementDecl = lambda This,strName,strModel: None
(This).lpVtbl . elementDecl(This,strName,strModel)

IVBSAXDeclHandler_attributeDecl = lambda This,strElementName,strAttributeName,strType,strValueDefault,strValue: None
(This).lpVtbl . attributeDecl(This,strElementName,strAttributeName,strType,strValueDefault,strValue)

IVBSAXDeclHandler_internalEntityDecl = lambda This,strName,strValue: None
(This).lpVtbl . internalEntityDecl(This,strName,strValue)

IVBSAXDeclHandler_externalEntityDecl = lambda This,strName,strPublicId,strSystemId: None
(This).lpVtbl . externalEntityDecl(This,strName,strPublicId,strSystemId)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXDeclHandler_elementDecl_Proxy(
IVBSAXDeclHandler * This,
# [out][in]
BSTR *strName,
# [out][in]
BSTR *strModel)


def IVBSAXDeclHandler_elementDecl_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXDeclHandler_attributeDecl_Proxy(
IVBSAXDeclHandler * This,
# [out][in]
BSTR *strElementName,
# [out][in]
BSTR *strAttributeName,
# [out][in]
BSTR *strType,
# [out][in]
BSTR *strValueDefault,
# [out][in]
BSTR *strValue)


def IVBSAXDeclHandler_attributeDecl_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXDeclHandler_internalEntityDecl_Proxy(
IVBSAXDeclHandler * This,
# [out][in]
BSTR *strName,
# [out][in]
BSTR *strValue)


def IVBSAXDeclHandler_internalEntityDecl_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXDeclHandler_externalEntityDecl_Proxy(
IVBSAXDeclHandler * This,
# [out][in]
BSTR *strName,
# [out][in]
BSTR *strPublicId,
# [out][in]
BSTR *strSystemId)


def IVBSAXDeclHandler_externalEntityDecl_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IVBSAXDeclHandler_INTERFACE_DEFINED__ */


# #ifndef __IVBSAXAttributes_INTERFACE_DEFINED__
__IVBSAXAttributes_INTERFACE_DEFINED__ = True

# interface IVBSAXAttributes
# [unique][helpstring][uuid][nonextensible][oleautomation][dual][local][object]


EXTERN_C const IID IID_IVBSAXAttributes

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(db00ac8b7ee0):
    IVBSAXAttributes : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_length( /* [retval][out] */ int *nLength) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE getURI( /* [in] */ int nIndex, /* [retval][out] */ BSTR *strURI) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE getLocalName( /* [in] */ int nIndex, /* [retval][out] */ BSTR *strLocalName) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE getQName( /* [in] */ int nIndex, /* [retval][out] */ BSTR *strQName) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE getIndexFromName( /* [in] */ BSTR strURI, /* [in] */ BSTR strLocalName, /* [retval][out] */ int *nIndex) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE getIndexFromQName( /* [in] */ BSTR strQName, /* [retval][out] */ int *nIndex) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE getType( /* [in] */ int nIndex, /* [retval][out] */ BSTR *strType) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE getTypeFromName( /* [in] */ BSTR strURI, /* [in] */ BSTR strLocalName, /* [retval][out] */ BSTR *strType) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE getTypeFromQName( /* [in] */ BSTR strQName, /* [retval][out] */ BSTR *strType) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE getValue( /* [in] */ int nIndex, /* [retval][out] */ BSTR *strValue) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE getValueFromName( /* [in] */ BSTR strURI, /* [in] */ BSTR strLocalName, /* [retval][out] */ BSTR *strValue) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE getValueFromQName( /* [in] */ BSTR strQName, /* [retval][out] */ BSTR *strValue) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IVBSAXAttributesVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IVBSAXAttributes * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_length )(
    IVBSAXAttributes * This,
    # [retval][out]
    int *nLength)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *getURI )(
    IVBSAXAttributes * This,
    # [in]
    int nIndex,
    # [retval][out]
    BSTR *strURI)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *getLocalName )(
    IVBSAXAttributes * This,
    # [in]
    int nIndex,
    # [retval][out]
    BSTR *strLocalName)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *getQName )(
    IVBSAXAttributes * This,
    # [in]
    int nIndex,
    # [retval][out]
    BSTR *strQName)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *getIndexFromName )(
    IVBSAXAttributes * This,
    # [in]
    BSTR strURI,
    # [in]
    BSTR strLocalName,
    # [retval][out]
    int *nIndex)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *getIndexFromQName )(
    IVBSAXAttributes * This,
    # [in]
    BSTR strQName,
    # [retval][out]
    int *nIndex)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *getType )(
    IVBSAXAttributes * This,
    # [in]
    int nIndex,
    # [retval][out]
    BSTR *strType)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *getTypeFromName )(
    IVBSAXAttributes * This,
    # [in]
    BSTR strURI,
    # [in]
    BSTR strLocalName,
    # [retval][out]
    BSTR *strType)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *getTypeFromQName )(
    IVBSAXAttributes * This,
    # [in]
    BSTR strQName,
    # [retval][out]
    BSTR *strType)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *getValue )(
    IVBSAXAttributes * This,
    # [in]
    int nIndex,
    # [retval][out]
    BSTR *strValue)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *getValueFromName )(
    IVBSAXAttributes * This,
    # [in]
    BSTR strURI,
    # [in]
    BSTR strLocalName,
    # [retval][out]
    BSTR *strValue)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *getValueFromQName )(
    IVBSAXAttributes * This,
    # [in]
    BSTR strQName,
    # [retval][out]
    BSTR *strValue)

    END_INTERFACE

IVBSAXAttributes: "interface" = None
    CONST_VTBL struct IVBSAXAttributesVtbl *lpVtbl



# #ifdef COBJMACROS


IVBSAXAttributes_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IVBSAXAttributes_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IVBSAXAttributes_Release = lambda This: None
(This).lpVtbl . Release(This)


IVBSAXAttributes_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IVBSAXAttributes_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IVBSAXAttributes_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IVBSAXAttributes_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IVBSAXAttributes_get_length = lambda This,nLength: None
(This).lpVtbl . get_length(This,nLength)

IVBSAXAttributes_getURI = lambda This,nIndex,strURI: None
(This).lpVtbl . getURI(This,nIndex,strURI)

IVBSAXAttributes_getLocalName = lambda This,nIndex,strLocalName: None
(This).lpVtbl . getLocalName(This,nIndex,strLocalName)

IVBSAXAttributes_getQName = lambda This,nIndex,strQName: None
(This).lpVtbl . getQName(This,nIndex,strQName)

IVBSAXAttributes_getIndexFromName = lambda This,strURI,strLocalName,nIndex: None
(This).lpVtbl . getIndexFromName(This,strURI,strLocalName,nIndex)

IVBSAXAttributes_getIndexFromQName = lambda This,strQName,nIndex: None
(This).lpVtbl . getIndexFromQName(This,strQName,nIndex)

IVBSAXAttributes_getType = lambda This,nIndex,strType: None
(This).lpVtbl . getType(This,nIndex,strType)

IVBSAXAttributes_getTypeFromName = lambda This,strURI,strLocalName,strType: None
(This).lpVtbl . getTypeFromName(This,strURI,strLocalName,strType)

IVBSAXAttributes_getTypeFromQName = lambda This,strQName,strType: None
(This).lpVtbl . getTypeFromQName(This,strQName,strType)

IVBSAXAttributes_getValue = lambda This,nIndex,strValue: None
(This).lpVtbl . getValue(This,nIndex,strValue)

IVBSAXAttributes_getValueFromName = lambda This,strURI,strLocalName,strValue: None
(This).lpVtbl . getValueFromName(This,strURI,strLocalName,strValue)

IVBSAXAttributes_getValueFromQName = lambda This,strQName,strValue: None
(This).lpVtbl . getValueFromQName(This,strQName,strValue)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IVBSAXAttributes_get_length_Proxy(
IVBSAXAttributes * This,
# [retval][out]
int *nLength)


def IVBSAXAttributes_get_length_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXAttributes_getURI_Proxy(
IVBSAXAttributes * This,
# [in]
int nIndex,
# [retval][out]
BSTR *strURI)


def IVBSAXAttributes_getURI_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXAttributes_getLocalName_Proxy(
IVBSAXAttributes * This,
# [in]
int nIndex,
# [retval][out]
BSTR *strLocalName)


def IVBSAXAttributes_getLocalName_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXAttributes_getQName_Proxy(
IVBSAXAttributes * This,
# [in]
int nIndex,
# [retval][out]
BSTR *strQName)


def IVBSAXAttributes_getQName_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXAttributes_getIndexFromName_Proxy(
IVBSAXAttributes * This,
# [in]
BSTR strURI,
# [in]
BSTR strLocalName,
# [retval][out]
int *nIndex)


def IVBSAXAttributes_getIndexFromName_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXAttributes_getIndexFromQName_Proxy(
IVBSAXAttributes * This,
# [in]
BSTR strQName,
# [retval][out]
int *nIndex)


def IVBSAXAttributes_getIndexFromQName_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXAttributes_getType_Proxy(
IVBSAXAttributes * This,
# [in]
int nIndex,
# [retval][out]
BSTR *strType)


def IVBSAXAttributes_getType_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXAttributes_getTypeFromName_Proxy(
IVBSAXAttributes * This,
# [in]
BSTR strURI,
# [in]
BSTR strLocalName,
# [retval][out]
BSTR *strType)


def IVBSAXAttributes_getTypeFromName_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXAttributes_getTypeFromQName_Proxy(
IVBSAXAttributes * This,
# [in]
BSTR strQName,
# [retval][out]
BSTR *strType)


def IVBSAXAttributes_getTypeFromQName_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXAttributes_getValue_Proxy(
IVBSAXAttributes * This,
# [in]
int nIndex,
# [retval][out]
BSTR *strValue)


def IVBSAXAttributes_getValue_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXAttributes_getValueFromName_Proxy(
IVBSAXAttributes * This,
# [in]
BSTR strURI,
# [in]
BSTR strLocalName,
# [retval][out]
BSTR *strValue)


def IVBSAXAttributes_getValueFromName_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IVBSAXAttributes_getValueFromQName_Proxy(
IVBSAXAttributes * This,
# [in]
BSTR strQName,
# [retval][out]
BSTR *strValue)


def IVBSAXAttributes_getValueFromQName_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IVBSAXAttributes_INTERFACE_DEFINED__ */


# #ifndef __IMXWriter_INTERFACE_DEFINED__
__IMXWriter_INTERFACE_DEFINED__ = True

# interface IMXWriter
# [unique][helpstring][uuid][nonextensible][oleautomation][dual][local][object]


EXTERN_C const IID IID_IMXWriter

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(e724a46f98d):
    IMXWriter : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_output( /* [in] */ VARIANT varDestination) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_output( /* [retval][out] */ VARIANT *varDestination) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_encoding( /* [in] */ BSTR strEncoding) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_encoding( /* [retval][out] */ BSTR *strEncoding) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_byteOrderMark( /* [in] */ VARIANT_BOOL fWriteByteOrderMark) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_byteOrderMark( /* [retval][out] */ VARIANT_BOOL *fWriteByteOrderMark) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_indent( /* [in] */ VARIANT_BOOL fIndentMode) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_indent( /* [retval][out] */ VARIANT_BOOL *fIndentMode) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_standalone( /* [in] */ VARIANT_BOOL fValue) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_standalone( /* [retval][out] */ VARIANT_BOOL *fValue) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_omitXMLDeclaration( /* [in] */ VARIANT_BOOL fValue) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_omitXMLDeclaration( /* [retval][out] */ VARIANT_BOOL *fValue) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_version( /* [in] */ BSTR strVersion) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_version( /* [retval][out] */ BSTR *strVersion) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_disableOutputEscaping( /* [in] */ VARIANT_BOOL fValue) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_disableOutputEscaping( /* [retval][out] */ VARIANT_BOOL *fValue) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE flush( void) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IMXWriterVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IMXWriter * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_output )(
    IMXWriter * This,
    # [in]
    VARIANT varDestination)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_output )(
    IMXWriter * This,
    # [retval][out]
    VARIANT *varDestination)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_encoding )(
    IMXWriter * This,
    # [in]
    BSTR strEncoding)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_encoding )(
    IMXWriter * This,
    # [retval][out]
    BSTR *strEncoding)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_byteOrderMark )(
    IMXWriter * This,
    # [in]
    VARIANT_BOOL fWriteByteOrderMark)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_byteOrderMark )(
    IMXWriter * This,
    # [retval][out]
    VARIANT_BOOL *fWriteByteOrderMark)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_indent )(
    IMXWriter * This,
    # [in]
    VARIANT_BOOL fIndentMode)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_indent )(
    IMXWriter * This,
    # [retval][out]
    VARIANT_BOOL *fIndentMode)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_standalone )(
    IMXWriter * This,
    # [in]
    VARIANT_BOOL fValue)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_standalone )(
    IMXWriter * This,
    # [retval][out]
    VARIANT_BOOL *fValue)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_omitXMLDeclaration )(
    IMXWriter * This,
    # [in]
    VARIANT_BOOL fValue)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_omitXMLDeclaration )(
    IMXWriter * This,
    # [retval][out]
    VARIANT_BOOL *fValue)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_version )(
    IMXWriter * This,
    # [in]
    BSTR strVersion)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_version )(
    IMXWriter * This,
    # [retval][out]
    BSTR *strVersion)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_disableOutputEscaping )(
    IMXWriter * This,
    # [in]
    VARIANT_BOOL fValue)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_disableOutputEscaping )(
    IMXWriter * This,
    # [retval][out]
    VARIANT_BOOL *fValue)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *flush )(
    IMXWriter * This)

    END_INTERFACE

IMXWriter: "interface" = None
    CONST_VTBL struct IMXWriterVtbl *lpVtbl



# #ifdef COBJMACROS


IMXWriter_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IMXWriter_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IMXWriter_Release = lambda This: None
(This).lpVtbl . Release(This)


IMXWriter_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IMXWriter_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IMXWriter_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IMXWriter_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IMXWriter_put_output = lambda This,varDestination: None
(This).lpVtbl . put_output(This,varDestination)

IMXWriter_get_output = lambda This,varDestination: None
(This).lpVtbl . get_output(This,varDestination)

IMXWriter_put_encoding = lambda This,strEncoding: None
(This).lpVtbl . put_encoding(This,strEncoding)

IMXWriter_get_encoding = lambda This,strEncoding: None
(This).lpVtbl . get_encoding(This,strEncoding)

IMXWriter_put_byteOrderMark = lambda This,fWriteByteOrderMark: None
(This).lpVtbl . put_byteOrderMark(This,fWriteByteOrderMark)

IMXWriter_get_byteOrderMark = lambda This,fWriteByteOrderMark: None
(This).lpVtbl . get_byteOrderMark(This,fWriteByteOrderMark)

IMXWriter_put_indent = lambda This,fIndentMode: None
(This).lpVtbl . put_indent(This,fIndentMode)

IMXWriter_get_indent = lambda This,fIndentMode: None
(This).lpVtbl . get_indent(This,fIndentMode)

IMXWriter_put_standalone = lambda This,fValue: None
(This).lpVtbl . put_standalone(This,fValue)

IMXWriter_get_standalone = lambda This,fValue: None
(This).lpVtbl . get_standalone(This,fValue)

IMXWriter_put_omitXMLDeclaration = lambda This,fValue: None
(This).lpVtbl . put_omitXMLDeclaration(This,fValue)

IMXWriter_get_omitXMLDeclaration = lambda This,fValue: None
(This).lpVtbl . get_omitXMLDeclaration(This,fValue)

IMXWriter_put_version = lambda This,strVersion: None
(This).lpVtbl . put_version(This,strVersion)

IMXWriter_get_version = lambda This,strVersion: None
(This).lpVtbl . get_version(This,strVersion)

IMXWriter_put_disableOutputEscaping = lambda This,fValue: None
(This).lpVtbl . put_disableOutputEscaping(This,fValue)

IMXWriter_get_disableOutputEscaping = lambda This,fValue: None
(This).lpVtbl . get_disableOutputEscaping(This,fValue)

IMXWriter_flush = lambda This: None
(This).lpVtbl . flush(This)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IMXWriter_put_output_Proxy(
IMXWriter * This,
# [in]
VARIANT varDestination)


def IMXWriter_put_output_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IMXWriter_get_output_Proxy(
IMXWriter * This,
# [retval][out]
VARIANT *varDestination)


def IMXWriter_get_output_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IMXWriter_put_encoding_Proxy(
IMXWriter * This,
# [in]
BSTR strEncoding)


def IMXWriter_put_encoding_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IMXWriter_get_encoding_Proxy(
IMXWriter * This,
# [retval][out]
BSTR *strEncoding)


def IMXWriter_get_encoding_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IMXWriter_put_byteOrderMark_Proxy(
IMXWriter * This,
# [in]
VARIANT_BOOL fWriteByteOrderMark)


def IMXWriter_put_byteOrderMark_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IMXWriter_get_byteOrderMark_Proxy(
IMXWriter * This,
# [retval][out]
VARIANT_BOOL *fWriteByteOrderMark)


def IMXWriter_get_byteOrderMark_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IMXWriter_put_indent_Proxy(
IMXWriter * This,
# [in]
VARIANT_BOOL fIndentMode)


def IMXWriter_put_indent_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IMXWriter_get_indent_Proxy(
IMXWriter * This,
# [retval][out]
VARIANT_BOOL *fIndentMode)


def IMXWriter_get_indent_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IMXWriter_put_standalone_Proxy(
IMXWriter * This,
# [in]
VARIANT_BOOL fValue)


def IMXWriter_put_standalone_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IMXWriter_get_standalone_Proxy(
IMXWriter * This,
# [retval][out]
VARIANT_BOOL *fValue)


def IMXWriter_get_standalone_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IMXWriter_put_omitXMLDeclaration_Proxy(
IMXWriter * This,
# [in]
VARIANT_BOOL fValue)


def IMXWriter_put_omitXMLDeclaration_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IMXWriter_get_omitXMLDeclaration_Proxy(
IMXWriter * This,
# [retval][out]
VARIANT_BOOL *fValue)


def IMXWriter_get_omitXMLDeclaration_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IMXWriter_put_version_Proxy(
IMXWriter * This,
# [in]
BSTR strVersion)


def IMXWriter_put_version_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IMXWriter_get_version_Proxy(
IMXWriter * This,
# [retval][out]
BSTR *strVersion)


def IMXWriter_get_version_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IMXWriter_put_disableOutputEscaping_Proxy(
IMXWriter * This,
# [in]
VARIANT_BOOL fValue)


def IMXWriter_put_disableOutputEscaping_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IMXWriter_get_disableOutputEscaping_Proxy(
IMXWriter * This,
# [retval][out]
VARIANT_BOOL *fValue)


def IMXWriter_get_disableOutputEscaping_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IMXWriter_flush_Proxy(
IMXWriter * This)


def IMXWriter_flush_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IMXWriter_INTERFACE_DEFINED__ */


# #ifndef __IMXAttributes_INTERFACE_DEFINED__
__IMXAttributes_INTERFACE_DEFINED__ = True

# interface IMXAttributes
# [unique][helpstring][uuid][nonextensible][oleautomation][dual][local][object]


EXTERN_C const IID IID_IMXAttributes

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(ab1c5e7262):
    IMXAttributes : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE addAttribute( /* [in] */ BSTR strURI, /* [in] */ BSTR strLocalName, /* [in] */ BSTR strQName, /* [in] */ BSTR strType, /* [in] */ BSTR strValue) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE addAttributeFromIndex( /* [in] */ VARIANT varAtts, /* [in] */ int nIndex) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE clear( void) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE removeAttribute( /* [in] */ int nIndex) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE setAttribute( /* [in] */ int nIndex, /* [in] */ BSTR strURI, /* [in] */ BSTR strLocalName, /* [in] */ BSTR strQName, /* [in] */ BSTR strType, /* [in] */ BSTR strValue) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE setAttributes( /* [in] */ VARIANT varAtts) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE setLocalName( /* [in] */ int nIndex, /* [in] */ BSTR strLocalName) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE setQName( /* [in] */ int nIndex, /* [in] */ BSTR strQName) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE setType( /* [in] */ int nIndex, /* [in] */ BSTR strType) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE setURI( /* [in] */ int nIndex, /* [in] */ BSTR strURI) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE setValue( /* [in] */ int nIndex, /* [in] */ BSTR strValue) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IMXAttributesVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IMXAttributes * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *addAttribute )(
    IMXAttributes * This,
    # [in]
    BSTR strURI,
    # [in]
    BSTR strLocalName,
    # [in]
    BSTR strQName,
    # [in]
    BSTR strType,
    # [in]
    BSTR strValue)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *addAttributeFromIndex )(
    IMXAttributes * This,
    # [in]
    VARIANT varAtts,
    # [in]
    int nIndex)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *clear )(
    IMXAttributes * This)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *removeAttribute )(
    IMXAttributes * This,
    # [in]
    int nIndex)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *setAttribute )(
    IMXAttributes * This,
    # [in]
    int nIndex,
    # [in]
    BSTR strURI,
    # [in]
    BSTR strLocalName,
    # [in]
    BSTR strQName,
    # [in]
    BSTR strType,
    # [in]
    BSTR strValue)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *setAttributes )(
    IMXAttributes * This,
    # [in]
    VARIANT varAtts)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *setLocalName )(
    IMXAttributes * This,
    # [in]
    int nIndex,
    # [in]
    BSTR strLocalName)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *setQName )(
    IMXAttributes * This,
    # [in]
    int nIndex,
    # [in]
    BSTR strQName)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *setType )(
    IMXAttributes * This,
    # [in]
    int nIndex,
    # [in]
    BSTR strType)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *setURI )(
    IMXAttributes * This,
    # [in]
    int nIndex,
    # [in]
    BSTR strURI)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *setValue )(
    IMXAttributes * This,
    # [in]
    int nIndex,
    # [in]
    BSTR strValue)

    END_INTERFACE

IMXAttributes: "interface" = None
    CONST_VTBL struct IMXAttributesVtbl *lpVtbl



# #ifdef COBJMACROS


IMXAttributes_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IMXAttributes_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IMXAttributes_Release = lambda This: None
(This).lpVtbl . Release(This)


IMXAttributes_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IMXAttributes_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IMXAttributes_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IMXAttributes_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IMXAttributes_addAttribute = lambda This,strURI,strLocalName,strQName,strType,strValue: None
(This).lpVtbl . addAttribute(This,strURI,strLocalName,strQName,strType,strValue)

IMXAttributes_addAttributeFromIndex = lambda This,varAtts,nIndex: None
(This).lpVtbl . addAttributeFromIndex(This,varAtts,nIndex)

IMXAttributes_clear = lambda This: None
(This).lpVtbl . clear(This)

IMXAttributes_removeAttribute = lambda This,nIndex: None
(This).lpVtbl . removeAttribute(This,nIndex)

IMXAttributes_setAttribute = lambda This,nIndex,strURI,strLocalName,strQName,strType,strValue: None
(This).lpVtbl . setAttribute(This,nIndex,strURI,strLocalName,strQName,strType,strValue)

IMXAttributes_setAttributes = lambda This,varAtts: None
(This).lpVtbl . setAttributes(This,varAtts)

IMXAttributes_setLocalName = lambda This,nIndex,strLocalName: None
(This).lpVtbl . setLocalName(This,nIndex,strLocalName)

IMXAttributes_setQName = lambda This,nIndex,strQName: None
(This).lpVtbl . setQName(This,nIndex,strQName)

IMXAttributes_setType = lambda This,nIndex,strType: None
(This).lpVtbl . setType(This,nIndex,strType)

IMXAttributes_setURI = lambda This,nIndex,strURI: None
(This).lpVtbl . setURI(This,nIndex,strURI)

IMXAttributes_setValue = lambda This,nIndex,strValue: None
(This).lpVtbl . setValue(This,nIndex,strValue)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id]
HRESULT STDMETHODCALLTYPE IMXAttributes_addAttribute_Proxy(
IMXAttributes * This,
# [in]
BSTR strURI,
# [in]
BSTR strLocalName,
# [in]
BSTR strQName,
# [in]
BSTR strType,
# [in]
BSTR strValue)


def IMXAttributes_addAttribute_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IMXAttributes_addAttributeFromIndex_Proxy(
IMXAttributes * This,
# [in]
VARIANT varAtts,
# [in]
int nIndex)


def IMXAttributes_addAttributeFromIndex_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IMXAttributes_clear_Proxy(
IMXAttributes * This)


def IMXAttributes_clear_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IMXAttributes_removeAttribute_Proxy(
IMXAttributes * This,
# [in]
int nIndex)


def IMXAttributes_removeAttribute_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IMXAttributes_setAttribute_Proxy(
IMXAttributes * This,
# [in]
int nIndex,
# [in]
BSTR strURI,
# [in]
BSTR strLocalName,
# [in]
BSTR strQName,
# [in]
BSTR strType,
# [in]
BSTR strValue)


def IMXAttributes_setAttribute_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IMXAttributes_setAttributes_Proxy(
IMXAttributes * This,
# [in]
VARIANT varAtts)


def IMXAttributes_setAttributes_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IMXAttributes_setLocalName_Proxy(
IMXAttributes * This,
# [in]
int nIndex,
# [in]
BSTR strLocalName)


def IMXAttributes_setLocalName_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IMXAttributes_setQName_Proxy(
IMXAttributes * This,
# [in]
int nIndex,
# [in]
BSTR strQName)


def IMXAttributes_setQName_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IMXAttributes_setType_Proxy(
IMXAttributes * This,
# [in]
int nIndex,
# [in]
BSTR strType)


def IMXAttributes_setType_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IMXAttributes_setURI_Proxy(
IMXAttributes * This,
# [in]
int nIndex,
# [in]
BSTR strURI)


def IMXAttributes_setURI_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IMXAttributes_setValue_Proxy(
IMXAttributes * This,
# [in]
int nIndex,
# [in]
BSTR strValue)


def IMXAttributes_setValue_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IMXAttributes_INTERFACE_DEFINED__ */


# #ifndef __IMXReaderControl_INTERFACE_DEFINED__
__IMXReaderControl_INTERFACE_DEFINED__ = True

# interface IMXReaderControl
# [unique][helpstring][uuid][nonextensible][oleautomation][dual][local][object]


EXTERN_C const IID IID_IMXReaderControl

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(a41279ed30):
    IMXReaderControl : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE abort( void) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE resume( void) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE suspend( void) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IMXReaderControlVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IMXReaderControl * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *abort )(
    IMXReaderControl * This)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *resume )(
    IMXReaderControl * This)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *suspend )(
    IMXReaderControl * This)

    END_INTERFACE

IMXReaderControl: "interface" = None
    CONST_VTBL struct IMXReaderControlVtbl *lpVtbl



# #ifdef COBJMACROS


IMXReaderControl_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IMXReaderControl_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IMXReaderControl_Release = lambda This: None
(This).lpVtbl . Release(This)


IMXReaderControl_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IMXReaderControl_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IMXReaderControl_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IMXReaderControl_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IMXReaderControl_abort = lambda This: None
(This).lpVtbl . abort(This)

IMXReaderControl_resume = lambda This: None
(This).lpVtbl . resume(This)

IMXReaderControl_suspend = lambda This: None
(This).lpVtbl . suspend(This)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id]
HRESULT STDMETHODCALLTYPE IMXReaderControl_abort_Proxy(
IMXReaderControl * This)


def IMXReaderControl_abort_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IMXReaderControl_resume_Proxy(
IMXReaderControl * This)


def IMXReaderControl_resume_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IMXReaderControl_suspend_Proxy(
IMXReaderControl * This)


def IMXReaderControl_suspend_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IMXReaderControl_INTERFACE_DEFINED__ */


# #ifndef __IMXSchemaDeclHandler_INTERFACE_DEFINED__
__IMXSchemaDeclHandler_INTERFACE_DEFINED__ = True

# interface IMXSchemaDeclHandler
# [unique][helpstring][uuid][nonextensible][oleautomation][dual][local][object]


EXTERN_C const IID IID_IMXSchemaDeclHandler

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(d1dd0fe520db):
    IMXSchemaDeclHandler : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE schemaElementDecl( /* [in] */ ISchemaElement *oSchemaElement) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IMXSchemaDeclHandlerVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IMXSchemaDeclHandler * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *schemaElementDecl )(
    IMXSchemaDeclHandler * This,
    # [in]
    ISchemaElement *oSchemaElement)

    END_INTERFACE

IMXSchemaDeclHandler: "interface" = None
    CONST_VTBL struct IMXSchemaDeclHandlerVtbl *lpVtbl



# #ifdef COBJMACROS


IMXSchemaDeclHandler_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IMXSchemaDeclHandler_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IMXSchemaDeclHandler_Release = lambda This: None
(This).lpVtbl . Release(This)


IMXSchemaDeclHandler_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IMXSchemaDeclHandler_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IMXSchemaDeclHandler_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IMXSchemaDeclHandler_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IMXSchemaDeclHandler_schemaElementDecl = lambda This,oSchemaElement: None
(This).lpVtbl . schemaElementDecl(This,oSchemaElement)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id]
HRESULT STDMETHODCALLTYPE IMXSchemaDeclHandler_schemaElementDecl_Proxy(
IMXSchemaDeclHandler * This,
# [in]
ISchemaElement *oSchemaElement)


def IMXSchemaDeclHandler_schemaElementDecl_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IMXSchemaDeclHandler_INTERFACE_DEFINED__ */


# #ifndef __IXMLDOMSchemaCollection2_INTERFACE_DEFINED__
__IXMLDOMSchemaCollection2_INTERFACE_DEFINED__ = True

# interface IXMLDOMSchemaCollection2
# [unique][helpstring][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_IXMLDOMSchemaCollection2

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(c2f40f4bd79a):
    IXMLDOMSchemaCollection2 : public IXMLDOMSchemaCollection
    # public:  (we are all consenting adults here)
    virtual /* [id] */ HRESULT STDMETHODCALLTYPE validate( void) = 0

    virtual /* [propput][id] */ HRESULT STDMETHODCALLTYPE put_validateOnLoad( /* [in] */ VARIANT_BOOL validateOnLoad) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_validateOnLoad( /* [retval][out] */ VARIANT_BOOL *validateOnLoad) = 0

    virtual /* [id] */ HRESULT STDMETHODCALLTYPE getSchema( /* [in] */ BSTR namespaceURI, /* [retval][out] */ ISchema **schema) = 0

    virtual /* [id] */ HRESULT STDMETHODCALLTYPE getDeclaration( /* [in] */ IXMLDOMNode *node, /* [retval][out] */ ISchemaItem **item) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLDOMSchemaCollection2Vtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IXMLDOMSchemaCollection2 * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *add )(
    IXMLDOMSchemaCollection2 * This,
    # [in]
    BSTR namespaceURI,
    # [in]
    VARIANT var)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *get )(
    IXMLDOMSchemaCollection2 * This,
    # [in]
    BSTR namespaceURI,
    # [retval][out]
    IXMLDOMNode **schemaNode)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *remove )(
    IXMLDOMSchemaCollection2 * This,
    # [in]
    BSTR namespaceURI)

    # [propget][helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *get_length )(
    IXMLDOMSchemaCollection2 * This,
    # [retval][out]
    long *length)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_namespaceURI )(
    IXMLDOMSchemaCollection2 * This,
    # [in]
    long index,
    # [retval][out]
    BSTR *length)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *addCollection )(
    IXMLDOMSchemaCollection2 * This,
    # [in]
    IXMLDOMSchemaCollection *otherCollection)

    # [id][hidden][restricted][propget]
    HRESULT ( STDMETHODCALLTYPE *get__newEnum )(
    IXMLDOMSchemaCollection2 * This,
    # [out][retval]
    IUnknown **ppUnk)

    # [id]
    HRESULT ( STDMETHODCALLTYPE *validate )(
    IXMLDOMSchemaCollection2 * This)

    # [propput][id]
    HRESULT ( STDMETHODCALLTYPE *put_validateOnLoad )(
    IXMLDOMSchemaCollection2 * This,
    # [in]
    VARIANT_BOOL validateOnLoad)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_validateOnLoad )(
    IXMLDOMSchemaCollection2 * This,
    # [retval][out]
    VARIANT_BOOL *validateOnLoad)

    # [id]
    HRESULT ( STDMETHODCALLTYPE *getSchema )(
    IXMLDOMSchemaCollection2 * This,
    # [in]
    BSTR namespaceURI,
    # [retval][out]
    ISchema **schema)

    # [id]
    HRESULT ( STDMETHODCALLTYPE *getDeclaration )(
    IXMLDOMSchemaCollection2 * This,
    # [in]
    IXMLDOMNode *node,
    # [retval][out]
    ISchemaItem **item)

    END_INTERFACE

IXMLDOMSchemaCollection2: "interface" = None
    CONST_VTBL struct IXMLDOMSchemaCollection2Vtbl *lpVtbl



# #ifdef COBJMACROS


IXMLDOMSchemaCollection2_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLDOMSchemaCollection2_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLDOMSchemaCollection2_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLDOMSchemaCollection2_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IXMLDOMSchemaCollection2_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IXMLDOMSchemaCollection2_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IXMLDOMSchemaCollection2_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IXMLDOMSchemaCollection2_add = lambda This,namespaceURI,var: None
(This).lpVtbl . add(This,namespaceURI,var)

IXMLDOMSchemaCollection2_get = lambda This,namespaceURI,schemaNode: None
(This).lpVtbl . get(This,namespaceURI,schemaNode)

IXMLDOMSchemaCollection2_remove = lambda This,namespaceURI: None
(This).lpVtbl . remove(This,namespaceURI)

IXMLDOMSchemaCollection2_get_length = lambda This,length: None
(This).lpVtbl . get_length(This,length)

IXMLDOMSchemaCollection2_get_namespaceURI = lambda This,index,length: None
(This).lpVtbl . get_namespaceURI(This,index,length)

IXMLDOMSchemaCollection2_addCollection = lambda This,otherCollection: None
(This).lpVtbl . addCollection(This,otherCollection)

IXMLDOMSchemaCollection2_get__newEnum = lambda This,ppUnk: None
(This).lpVtbl . get__newEnum(This,ppUnk)


IXMLDOMSchemaCollection2_validate = lambda This: None
(This).lpVtbl . validate(This)

IXMLDOMSchemaCollection2_put_validateOnLoad = lambda This,validateOnLoad: None
(This).lpVtbl . put_validateOnLoad(This,validateOnLoad)

IXMLDOMSchemaCollection2_get_validateOnLoad = lambda This,validateOnLoad: None
(This).lpVtbl . get_validateOnLoad(This,validateOnLoad)

IXMLDOMSchemaCollection2_getSchema = lambda This,namespaceURI,schema: None
(This).lpVtbl . getSchema(This,namespaceURI,schema)

IXMLDOMSchemaCollection2_getDeclaration = lambda This,node,item: None
(This).lpVtbl . getDeclaration(This,node,item)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [id]
HRESULT STDMETHODCALLTYPE IXMLDOMSchemaCollection2_validate_Proxy(
IXMLDOMSchemaCollection2 * This)


def IXMLDOMSchemaCollection2_validate_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propput][id]
HRESULT STDMETHODCALLTYPE IXMLDOMSchemaCollection2_put_validateOnLoad_Proxy(
IXMLDOMSchemaCollection2 * This,
# [in]
VARIANT_BOOL validateOnLoad)


def IXMLDOMSchemaCollection2_put_validateOnLoad_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE IXMLDOMSchemaCollection2_get_validateOnLoad_Proxy(
IXMLDOMSchemaCollection2 * This,
# [retval][out]
VARIANT_BOOL *validateOnLoad)


def IXMLDOMSchemaCollection2_get_validateOnLoad_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id]
HRESULT STDMETHODCALLTYPE IXMLDOMSchemaCollection2_getSchema_Proxy(
IXMLDOMSchemaCollection2 * This,
# [in]
BSTR namespaceURI,
# [retval][out]
ISchema **schema)


def IXMLDOMSchemaCollection2_getSchema_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id]
HRESULT STDMETHODCALLTYPE IXMLDOMSchemaCollection2_getDeclaration_Proxy(
IXMLDOMSchemaCollection2 * This,
# [in]
IXMLDOMNode *node,
# [retval][out]
ISchemaItem **item)


def IXMLDOMSchemaCollection2_getDeclaration_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXMLDOMSchemaCollection2_INTERFACE_DEFINED__ */


# #ifndef __ISchemaStringCollection_INTERFACE_DEFINED__
__ISchemaStringCollection_INTERFACE_DEFINED__ = True

# interface ISchemaStringCollection
# [unique][helpstring][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_ISchemaStringCollection

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(c2f40f4bd79a):
    ISchemaStringCollection : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_item( /* [in] */ long index, /* [retval][out] */ BSTR *bstr) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_length( /* [retval][out] */ long *length) = 0

    virtual /* [propget][restricted][hidden][id] */ HRESULT STDMETHODCALLTYPE get__newEnum( /* [retval][out] */ IUnknown **ppunk) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class ISchemaStringCollectionVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    ISchemaStringCollection * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_item )(
    ISchemaStringCollection * This,
    # [in]
    long index,
    # [retval][out]
    BSTR *bstr)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_length )(
    ISchemaStringCollection * This,
    # [retval][out]
    long *length)

    # [propget][restricted][hidden][id]
    HRESULT ( STDMETHODCALLTYPE *get__newEnum )(
    ISchemaStringCollection * This,
    # [retval][out]
    IUnknown **ppunk)

    END_INTERFACE

ISchemaStringCollection: "interface" = None
    CONST_VTBL struct ISchemaStringCollectionVtbl *lpVtbl



# #ifdef COBJMACROS


ISchemaStringCollection_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

ISchemaStringCollection_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

ISchemaStringCollection_Release = lambda This: None
(This).lpVtbl . Release(This)


ISchemaStringCollection_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

ISchemaStringCollection_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

ISchemaStringCollection_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

ISchemaStringCollection_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


ISchemaStringCollection_get_item = lambda This,index,bstr: None
(This).lpVtbl . get_item(This,index,bstr)

ISchemaStringCollection_get_length = lambda This,length: None
(This).lpVtbl . get_length(This,length)

ISchemaStringCollection_get__newEnum = lambda This,ppunk: None
(This).lpVtbl . get__newEnum(This,ppunk)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaStringCollection_get_item_Proxy(
ISchemaStringCollection * This,
# [in]
long index,
# [retval][out]
BSTR *bstr)


def ISchemaStringCollection_get_item_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaStringCollection_get_length_Proxy(
ISchemaStringCollection * This,
# [retval][out]
long *length)


def ISchemaStringCollection_get_length_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][restricted][hidden][id]
HRESULT STDMETHODCALLTYPE ISchemaStringCollection_get__newEnum_Proxy(
ISchemaStringCollection * This,
# [retval][out]
IUnknown **ppunk)


def ISchemaStringCollection_get__newEnum_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __ISchemaStringCollection_INTERFACE_DEFINED__ */


# #ifndef __ISchemaItemCollection_INTERFACE_DEFINED__
__ISchemaItemCollection_INTERFACE_DEFINED__ = True

# interface ISchemaItemCollection
# [unique][helpstring][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_ISchemaItemCollection

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(c2f40f4bd79a):
    ISchemaItemCollection : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_item( /* [in] */ long index, /* [retval][out] */ ISchemaItem **item) = 0

    virtual /* [id] */ HRESULT STDMETHODCALLTYPE itemByName( /* [in] */ BSTR name, /* [retval][out] */ ISchemaItem **item) = 0

    virtual /* [id] */ HRESULT STDMETHODCALLTYPE itemByQName( /* [in] */ BSTR name, /* [in] */ BSTR namespaceURI, /* [retval][out] */ ISchemaItem **item) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_length( /* [retval][out] */ long *length) = 0

    virtual /* [propget][restricted][hidden][id] */ HRESULT STDMETHODCALLTYPE get__newEnum( /* [retval][out] */ IUnknown **ppunk) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class ISchemaItemCollectionVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    ISchemaItemCollection * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_item )(
    ISchemaItemCollection * This,
    # [in]
    long index,
    # [retval][out]
    ISchemaItem **item)

    # [id]
    HRESULT ( STDMETHODCALLTYPE *itemByName )(
    ISchemaItemCollection * This,
    # [in]
    BSTR name,
    # [retval][out]
    ISchemaItem **item)

    # [id]
    HRESULT ( STDMETHODCALLTYPE *itemByQName )(
    ISchemaItemCollection * This,
    # [in]
    BSTR name,
    # [in]
    BSTR namespaceURI,
    # [retval][out]
    ISchemaItem **item)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_length )(
    ISchemaItemCollection * This,
    # [retval][out]
    long *length)

    # [propget][restricted][hidden][id]
    HRESULT ( STDMETHODCALLTYPE *get__newEnum )(
    ISchemaItemCollection * This,
    # [retval][out]
    IUnknown **ppunk)

    END_INTERFACE

ISchemaItemCollection: "interface" = None
    CONST_VTBL struct ISchemaItemCollectionVtbl *lpVtbl



# #ifdef COBJMACROS


ISchemaItemCollection_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

ISchemaItemCollection_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

ISchemaItemCollection_Release = lambda This: None
(This).lpVtbl . Release(This)


ISchemaItemCollection_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

ISchemaItemCollection_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

ISchemaItemCollection_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

ISchemaItemCollection_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


ISchemaItemCollection_get_item = lambda This,index,item: None
(This).lpVtbl . get_item(This,index,item)

ISchemaItemCollection_itemByName = lambda This,name,item: None
(This).lpVtbl . itemByName(This,name,item)

ISchemaItemCollection_itemByQName = lambda This,name,namespaceURI,item: None
(This).lpVtbl . itemByQName(This,name,namespaceURI,item)

ISchemaItemCollection_get_length = lambda This,length: None
(This).lpVtbl . get_length(This,length)

ISchemaItemCollection_get__newEnum = lambda This,ppunk: None
(This).lpVtbl . get__newEnum(This,ppunk)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaItemCollection_get_item_Proxy(
ISchemaItemCollection * This,
# [in]
long index,
# [retval][out]
ISchemaItem **item)


def ISchemaItemCollection_get_item_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id]
HRESULT STDMETHODCALLTYPE ISchemaItemCollection_itemByName_Proxy(
ISchemaItemCollection * This,
# [in]
BSTR name,
# [retval][out]
ISchemaItem **item)


def ISchemaItemCollection_itemByName_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id]
HRESULT STDMETHODCALLTYPE ISchemaItemCollection_itemByQName_Proxy(
ISchemaItemCollection * This,
# [in]
BSTR name,
# [in]
BSTR namespaceURI,
# [retval][out]
ISchemaItem **item)


def ISchemaItemCollection_itemByQName_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaItemCollection_get_length_Proxy(
ISchemaItemCollection * This,
# [retval][out]
long *length)


def ISchemaItemCollection_get_length_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][restricted][hidden][id]
HRESULT STDMETHODCALLTYPE ISchemaItemCollection_get__newEnum_Proxy(
ISchemaItemCollection * This,
# [retval][out]
IUnknown **ppunk)


def ISchemaItemCollection_get__newEnum_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __ISchemaItemCollection_INTERFACE_DEFINED__ */


# #ifndef __ISchemaItem_INTERFACE_DEFINED__
__ISchemaItem_INTERFACE_DEFINED__ = True

# interface ISchemaItem
# [unique][helpstring][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_ISchemaItem

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(c2f40f4bd79a):
    ISchemaItem : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_name( /* [retval][out] */ BSTR *name) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_namespaceURI( /* [retval][out] */ BSTR *namespaceURI) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_schema( /* [retval][out] */ ISchema **schema) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_id( /* [retval][out] */ BSTR *id) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_itemType( /* [retval][out] */ SOMITEMTYPE *itemType) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_unhandledAttributes( /* [retval][out] */ IVBSAXAttributes **attributes) = 0

    virtual /* [id] */ HRESULT STDMETHODCALLTYPE writeAnnotation( /* [in] */ IUnknown *annotationSink, /* [retval][out] */ VARIANT_BOOL *isWritten) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class ISchemaItemVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    ISchemaItem * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_name )(
    ISchemaItem * This,
    # [retval][out]
    BSTR *name)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_namespaceURI )(
    ISchemaItem * This,
    # [retval][out]
    BSTR *namespaceURI)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_schema )(
    ISchemaItem * This,
    # [retval][out]
    ISchema **schema)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_id )(
    ISchemaItem * This,
    # [retval][out]
    BSTR *id)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_itemType )(
    ISchemaItem * This,
    # [retval][out]
    SOMITEMTYPE *itemType)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_unhandledAttributes )(
    ISchemaItem * This,
    # [retval][out]
    IVBSAXAttributes **attributes)

    # [id]
    HRESULT ( STDMETHODCALLTYPE *writeAnnotation )(
    ISchemaItem * This,
    # [in]
    IUnknown *annotationSink,
    # [retval][out]
    VARIANT_BOOL *isWritten)

    END_INTERFACE

ISchemaItem: "interface" = None
    CONST_VTBL struct ISchemaItemVtbl *lpVtbl



# #ifdef COBJMACROS


ISchemaItem_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

ISchemaItem_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

ISchemaItem_Release = lambda This: None
(This).lpVtbl . Release(This)


ISchemaItem_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

ISchemaItem_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

ISchemaItem_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

ISchemaItem_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


ISchemaItem_get_name = lambda This,name: None
(This).lpVtbl . get_name(This,name)

ISchemaItem_get_namespaceURI = lambda This,namespaceURI: None
(This).lpVtbl . get_namespaceURI(This,namespaceURI)

ISchemaItem_get_schema = lambda This,schema: None
(This).lpVtbl . get_schema(This,schema)

ISchemaItem_get_id = lambda This,id: None
(This).lpVtbl . get_id(This,id)

ISchemaItem_get_itemType = lambda This,itemType: None
(This).lpVtbl . get_itemType(This,itemType)

ISchemaItem_get_unhandledAttributes = lambda This,attributes: None
(This).lpVtbl . get_unhandledAttributes(This,attributes)

ISchemaItem_writeAnnotation = lambda This,annotationSink,isWritten: None
(This).lpVtbl . writeAnnotation(This,annotationSink,isWritten)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaItem_get_name_Proxy(
ISchemaItem * This,
# [retval][out]
BSTR *name)


def ISchemaItem_get_name_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaItem_get_namespaceURI_Proxy(
ISchemaItem * This,
# [retval][out]
BSTR *namespaceURI)


def ISchemaItem_get_namespaceURI_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaItem_get_schema_Proxy(
ISchemaItem * This,
# [retval][out]
ISchema **schema)


def ISchemaItem_get_schema_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaItem_get_id_Proxy(
ISchemaItem * This,
# [retval][out]
BSTR *id)


def ISchemaItem_get_id_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaItem_get_itemType_Proxy(
ISchemaItem * This,
# [retval][out]
SOMITEMTYPE *itemType)


def ISchemaItem_get_itemType_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaItem_get_unhandledAttributes_Proxy(
ISchemaItem * This,
# [retval][out]
IVBSAXAttributes **attributes)


def ISchemaItem_get_unhandledAttributes_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id]
HRESULT STDMETHODCALLTYPE ISchemaItem_writeAnnotation_Proxy(
ISchemaItem * This,
# [in]
IUnknown *annotationSink,
# [retval][out]
VARIANT_BOOL *isWritten)


def ISchemaItem_writeAnnotation_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __ISchemaItem_INTERFACE_DEFINED__ */


# #ifndef __ISchema_INTERFACE_DEFINED__
__ISchema_INTERFACE_DEFINED__ = True

# interface ISchema
# [unique][helpstring][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_ISchema

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(c2f40f4bd79a):
    ISchema : public ISchemaItem
    # public:  (we are all consenting adults here)
    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_targetNamespace( /* [retval][out] */ BSTR *targetNamespace) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_version( /* [retval][out] */ BSTR *version) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_types( /* [retval][out] */ ISchemaItemCollection **types) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_elements( /* [retval][out] */ ISchemaItemCollection **elements) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_attributes( /* [retval][out] */ ISchemaItemCollection **attributes) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_attributeGroups( /* [retval][out] */ ISchemaItemCollection **attributeGroups) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_modelGroups( /* [retval][out] */ ISchemaItemCollection **modelGroups) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_notations( /* [retval][out] */ ISchemaItemCollection **notations) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_schemaLocations( /* [retval][out] */ ISchemaStringCollection **schemaLocations) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class ISchemaVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    ISchema * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_name )(
    ISchema * This,
    # [retval][out]
    BSTR *name)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_namespaceURI )(
    ISchema * This,
    # [retval][out]
    BSTR *namespaceURI)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_schema )(
    ISchema * This,
    # [retval][out]
    ISchema **schema)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_id )(
    ISchema * This,
    # [retval][out]
    BSTR *id)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_itemType )(
    ISchema * This,
    # [retval][out]
    SOMITEMTYPE *itemType)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_unhandledAttributes )(
    ISchema * This,
    # [retval][out]
    IVBSAXAttributes **attributes)

    # [id]
    HRESULT ( STDMETHODCALLTYPE *writeAnnotation )(
    ISchema * This,
    # [in]
    IUnknown *annotationSink,
    # [retval][out]
    VARIANT_BOOL *isWritten)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_targetNamespace )(
    ISchema * This,
    # [retval][out]
    BSTR *targetNamespace)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_version )(
    ISchema * This,
    # [retval][out]
    BSTR *version)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_types )(
    ISchema * This,
    # [retval][out]
    ISchemaItemCollection **types)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_elements )(
    ISchema * This,
    # [retval][out]
    ISchemaItemCollection **elements)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_attributes )(
    ISchema * This,
    # [retval][out]
    ISchemaItemCollection **attributes)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_attributeGroups )(
    ISchema * This,
    # [retval][out]
    ISchemaItemCollection **attributeGroups)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_modelGroups )(
    ISchema * This,
    # [retval][out]
    ISchemaItemCollection **modelGroups)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_notations )(
    ISchema * This,
    # [retval][out]
    ISchemaItemCollection **notations)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_schemaLocations )(
    ISchema * This,
    # [retval][out]
    ISchemaStringCollection **schemaLocations)

    END_INTERFACE

ISchema: "interface" = None
    CONST_VTBL struct ISchemaVtbl *lpVtbl



# #ifdef COBJMACROS


ISchema_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

ISchema_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

ISchema_Release = lambda This: None
(This).lpVtbl . Release(This)


ISchema_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

ISchema_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

ISchema_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

ISchema_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


ISchema_get_name = lambda This,name: None
(This).lpVtbl . get_name(This,name)

ISchema_get_namespaceURI = lambda This,namespaceURI: None
(This).lpVtbl . get_namespaceURI(This,namespaceURI)

ISchema_get_schema = lambda This,schema: None
(This).lpVtbl . get_schema(This,schema)

ISchema_get_id = lambda This,id: None
(This).lpVtbl . get_id(This,id)

ISchema_get_itemType = lambda This,itemType: None
(This).lpVtbl . get_itemType(This,itemType)

ISchema_get_unhandledAttributes = lambda This,attributes: None
(This).lpVtbl . get_unhandledAttributes(This,attributes)

ISchema_writeAnnotation = lambda This,annotationSink,isWritten: None
(This).lpVtbl . writeAnnotation(This,annotationSink,isWritten)


ISchema_get_targetNamespace = lambda This,targetNamespace: None
(This).lpVtbl . get_targetNamespace(This,targetNamespace)

ISchema_get_version = lambda This,version: None
(This).lpVtbl . get_version(This,version)

ISchema_get_types = lambda This,types: None
(This).lpVtbl . get_types(This,types)

ISchema_get_elements = lambda This,elements: None
(This).lpVtbl . get_elements(This,elements)

ISchema_get_attributes = lambda This,attributes: None
(This).lpVtbl . get_attributes(This,attributes)

ISchema_get_attributeGroups = lambda This,attributeGroups: None
(This).lpVtbl . get_attributeGroups(This,attributeGroups)

ISchema_get_modelGroups = lambda This,modelGroups: None
(This).lpVtbl . get_modelGroups(This,modelGroups)

ISchema_get_notations = lambda This,notations: None
(This).lpVtbl . get_notations(This,notations)

ISchema_get_schemaLocations = lambda This,schemaLocations: None
(This).lpVtbl . get_schemaLocations(This,schemaLocations)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [propget][id]
HRESULT STDMETHODCALLTYPE ISchema_get_targetNamespace_Proxy(
ISchema * This,
# [retval][out]
BSTR *targetNamespace)


def ISchema_get_targetNamespace_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchema_get_version_Proxy(
ISchema * This,
# [retval][out]
BSTR *version)


def ISchema_get_version_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchema_get_types_Proxy(
ISchema * This,
# [retval][out]
ISchemaItemCollection **types)


def ISchema_get_types_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchema_get_elements_Proxy(
ISchema * This,
# [retval][out]
ISchemaItemCollection **elements)


def ISchema_get_elements_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchema_get_attributes_Proxy(
ISchema * This,
# [retval][out]
ISchemaItemCollection **attributes)


def ISchema_get_attributes_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchema_get_attributeGroups_Proxy(
ISchema * This,
# [retval][out]
ISchemaItemCollection **attributeGroups)


def ISchema_get_attributeGroups_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchema_get_modelGroups_Proxy(
ISchema * This,
# [retval][out]
ISchemaItemCollection **modelGroups)


def ISchema_get_modelGroups_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchema_get_notations_Proxy(
ISchema * This,
# [retval][out]
ISchemaItemCollection **notations)


def ISchema_get_notations_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchema_get_schemaLocations_Proxy(
ISchema * This,
# [retval][out]
ISchemaStringCollection **schemaLocations)


def ISchema_get_schemaLocations_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __ISchema_INTERFACE_DEFINED__ */


# #ifndef __ISchemaParticle_INTERFACE_DEFINED__
__ISchemaParticle_INTERFACE_DEFINED__ = True

# interface ISchemaParticle
# [unique][helpstring][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_ISchemaParticle

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(c2f40f4bd79a):
    ISchemaParticle : public ISchemaItem
    # public:  (we are all consenting adults here)
    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_minOccurs( /* [retval][out] */ VARIANT *minOccurs) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_maxOccurs( /* [retval][out] */ VARIANT *maxOccurs) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class ISchemaParticleVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    ISchemaParticle * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_name )(
    ISchemaParticle * This,
    # [retval][out]
    BSTR *name)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_namespaceURI )(
    ISchemaParticle * This,
    # [retval][out]
    BSTR *namespaceURI)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_schema )(
    ISchemaParticle * This,
    # [retval][out]
    ISchema **schema)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_id )(
    ISchemaParticle * This,
    # [retval][out]
    BSTR *id)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_itemType )(
    ISchemaParticle * This,
    # [retval][out]
    SOMITEMTYPE *itemType)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_unhandledAttributes )(
    ISchemaParticle * This,
    # [retval][out]
    IVBSAXAttributes **attributes)

    # [id]
    HRESULT ( STDMETHODCALLTYPE *writeAnnotation )(
    ISchemaParticle * This,
    # [in]
    IUnknown *annotationSink,
    # [retval][out]
    VARIANT_BOOL *isWritten)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_minOccurs )(
    ISchemaParticle * This,
    # [retval][out]
    VARIANT *minOccurs)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_maxOccurs )(
    ISchemaParticle * This,
    # [retval][out]
    VARIANT *maxOccurs)

    END_INTERFACE

ISchemaParticle: "interface" = None
    CONST_VTBL struct ISchemaParticleVtbl *lpVtbl



# #ifdef COBJMACROS


ISchemaParticle_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

ISchemaParticle_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

ISchemaParticle_Release = lambda This: None
(This).lpVtbl . Release(This)


ISchemaParticle_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

ISchemaParticle_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

ISchemaParticle_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

ISchemaParticle_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


ISchemaParticle_get_name = lambda This,name: None
(This).lpVtbl . get_name(This,name)

ISchemaParticle_get_namespaceURI = lambda This,namespaceURI: None
(This).lpVtbl . get_namespaceURI(This,namespaceURI)

ISchemaParticle_get_schema = lambda This,schema: None
(This).lpVtbl . get_schema(This,schema)

ISchemaParticle_get_id = lambda This,id: None
(This).lpVtbl . get_id(This,id)

ISchemaParticle_get_itemType = lambda This,itemType: None
(This).lpVtbl . get_itemType(This,itemType)

ISchemaParticle_get_unhandledAttributes = lambda This,attributes: None
(This).lpVtbl . get_unhandledAttributes(This,attributes)

ISchemaParticle_writeAnnotation = lambda This,annotationSink,isWritten: None
(This).lpVtbl . writeAnnotation(This,annotationSink,isWritten)


ISchemaParticle_get_minOccurs = lambda This,minOccurs: None
(This).lpVtbl . get_minOccurs(This,minOccurs)

ISchemaParticle_get_maxOccurs = lambda This,maxOccurs: None
(This).lpVtbl . get_maxOccurs(This,maxOccurs)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaParticle_get_minOccurs_Proxy(
ISchemaParticle * This,
# [retval][out]
VARIANT *minOccurs)


def ISchemaParticle_get_minOccurs_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaParticle_get_maxOccurs_Proxy(
ISchemaParticle * This,
# [retval][out]
VARIANT *maxOccurs)


def ISchemaParticle_get_maxOccurs_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __ISchemaParticle_INTERFACE_DEFINED__ */


# #ifndef __ISchemaAttribute_INTERFACE_DEFINED__
__ISchemaAttribute_INTERFACE_DEFINED__ = True

# interface ISchemaAttribute
# [unique][helpstring][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_ISchemaAttribute

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(c2f40f4bd79a):
    ISchemaAttribute : public ISchemaItem
    # public:  (we are all consenting adults here)
    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_type( /* [retval][out] */ ISchemaType **type) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_scope( /* [retval][out] */ ISchemaComplexType **scope) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_defaultValue( /* [retval][out] */ BSTR *defaultValue) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_fixedValue( /* [retval][out] */ BSTR *fixedValue) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_use( /* [retval][out] */ SCHEMAUSE *use) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_isReference( /* [retval][out] */ VARIANT_BOOL *reference) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class ISchemaAttributeVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    ISchemaAttribute * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_name )(
    ISchemaAttribute * This,
    # [retval][out]
    BSTR *name)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_namespaceURI )(
    ISchemaAttribute * This,
    # [retval][out]
    BSTR *namespaceURI)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_schema )(
    ISchemaAttribute * This,
    # [retval][out]
    ISchema **schema)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_id )(
    ISchemaAttribute * This,
    # [retval][out]
    BSTR *id)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_itemType )(
    ISchemaAttribute * This,
    # [retval][out]
    SOMITEMTYPE *itemType)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_unhandledAttributes )(
    ISchemaAttribute * This,
    # [retval][out]
    IVBSAXAttributes **attributes)

    # [id]
    HRESULT ( STDMETHODCALLTYPE *writeAnnotation )(
    ISchemaAttribute * This,
    # [in]
    IUnknown *annotationSink,
    # [retval][out]
    VARIANT_BOOL *isWritten)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_type )(
    ISchemaAttribute * This,
    # [retval][out]
    ISchemaType **type)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_scope )(
    ISchemaAttribute * This,
    # [retval][out]
    ISchemaComplexType **scope)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_defaultValue )(
    ISchemaAttribute * This,
    # [retval][out]
    BSTR *defaultValue)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_fixedValue )(
    ISchemaAttribute * This,
    # [retval][out]
    BSTR *fixedValue)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_use )(
    ISchemaAttribute * This,
    # [retval][out]
    SCHEMAUSE *use)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_isReference )(
    ISchemaAttribute * This,
    # [retval][out]
    VARIANT_BOOL *reference)

    END_INTERFACE

ISchemaAttribute: "interface" = None
    CONST_VTBL struct ISchemaAttributeVtbl *lpVtbl



# #ifdef COBJMACROS


ISchemaAttribute_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

ISchemaAttribute_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

ISchemaAttribute_Release = lambda This: None
(This).lpVtbl . Release(This)


ISchemaAttribute_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

ISchemaAttribute_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

ISchemaAttribute_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

ISchemaAttribute_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


ISchemaAttribute_get_name = lambda This,name: None
(This).lpVtbl . get_name(This,name)

ISchemaAttribute_get_namespaceURI = lambda This,namespaceURI: None
(This).lpVtbl . get_namespaceURI(This,namespaceURI)

ISchemaAttribute_get_schema = lambda This,schema: None
(This).lpVtbl . get_schema(This,schema)

ISchemaAttribute_get_id = lambda This,id: None
(This).lpVtbl . get_id(This,id)

ISchemaAttribute_get_itemType = lambda This,itemType: None
(This).lpVtbl . get_itemType(This,itemType)

ISchemaAttribute_get_unhandledAttributes = lambda This,attributes: None
(This).lpVtbl . get_unhandledAttributes(This,attributes)

ISchemaAttribute_writeAnnotation = lambda This,annotationSink,isWritten: None
(This).lpVtbl . writeAnnotation(This,annotationSink,isWritten)


ISchemaAttribute_get_type = lambda This,type: None
(This).lpVtbl . get_type(This,type)

ISchemaAttribute_get_scope = lambda This,scope: None
(This).lpVtbl . get_scope(This,scope)

ISchemaAttribute_get_defaultValue = lambda This,defaultValue: None
(This).lpVtbl . get_defaultValue(This,defaultValue)

ISchemaAttribute_get_fixedValue = lambda This,fixedValue: None
(This).lpVtbl . get_fixedValue(This,fixedValue)

ISchemaAttribute_get_use = lambda This,use: None
(This).lpVtbl . get_use(This,use)

ISchemaAttribute_get_isReference = lambda This,reference: None
(This).lpVtbl . get_isReference(This,reference)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaAttribute_get_type_Proxy(
ISchemaAttribute * This,
# [retval][out]
ISchemaType **type)


def ISchemaAttribute_get_type_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaAttribute_get_scope_Proxy(
ISchemaAttribute * This,
# [retval][out]
ISchemaComplexType **scope)


def ISchemaAttribute_get_scope_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaAttribute_get_defaultValue_Proxy(
ISchemaAttribute * This,
# [retval][out]
BSTR *defaultValue)


def ISchemaAttribute_get_defaultValue_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaAttribute_get_fixedValue_Proxy(
ISchemaAttribute * This,
# [retval][out]
BSTR *fixedValue)


def ISchemaAttribute_get_fixedValue_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaAttribute_get_use_Proxy(
ISchemaAttribute * This,
# [retval][out]
SCHEMAUSE *use)


def ISchemaAttribute_get_use_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaAttribute_get_isReference_Proxy(
ISchemaAttribute * This,
# [retval][out]
VARIANT_BOOL *reference)


def ISchemaAttribute_get_isReference_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __ISchemaAttribute_INTERFACE_DEFINED__ */


# #ifndef __ISchemaElement_INTERFACE_DEFINED__
__ISchemaElement_INTERFACE_DEFINED__ = True

# interface ISchemaElement
# [unique][helpstring][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_ISchemaElement

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(c2f40f4bd79a):
    ISchemaElement : public ISchemaParticle
    # public:  (we are all consenting adults here)
    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_type( /* [retval][out] */ ISchemaType **type) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_scope( /* [retval][out] */ ISchemaComplexType **scope) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_defaultValue( /* [retval][out] */ BSTR *defaultValue) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_fixedValue( /* [retval][out] */ BSTR *fixedValue) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_isNillable( /* [retval][out] */ VARIANT_BOOL *nillable) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_identityConstraints( /* [retval][out] */ ISchemaItemCollection **constraints) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_substitutionGroup( /* [retval][out] */ ISchemaElement **element) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_substitutionGroupExclusions( /* [retval][out] */ SCHEMADERIVATIONMETHOD *exclusions) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_disallowedSubstitutions( /* [retval][out] */ SCHEMADERIVATIONMETHOD *disallowed) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_isAbstract( /* [retval][out] */ VARIANT_BOOL *abstract) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_isReference( /* [retval][out] */ VARIANT_BOOL *reference) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class ISchemaElementVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    ISchemaElement * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_name )(
    ISchemaElement * This,
    # [retval][out]
    BSTR *name)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_namespaceURI )(
    ISchemaElement * This,
    # [retval][out]
    BSTR *namespaceURI)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_schema )(
    ISchemaElement * This,
    # [retval][out]
    ISchema **schema)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_id )(
    ISchemaElement * This,
    # [retval][out]
    BSTR *id)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_itemType )(
    ISchemaElement * This,
    # [retval][out]
    SOMITEMTYPE *itemType)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_unhandledAttributes )(
    ISchemaElement * This,
    # [retval][out]
    IVBSAXAttributes **attributes)

    # [id]
    HRESULT ( STDMETHODCALLTYPE *writeAnnotation )(
    ISchemaElement * This,
    # [in]
    IUnknown *annotationSink,
    # [retval][out]
    VARIANT_BOOL *isWritten)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_minOccurs )(
    ISchemaElement * This,
    # [retval][out]
    VARIANT *minOccurs)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_maxOccurs )(
    ISchemaElement * This,
    # [retval][out]
    VARIANT *maxOccurs)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_type )(
    ISchemaElement * This,
    # [retval][out]
    ISchemaType **type)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_scope )(
    ISchemaElement * This,
    # [retval][out]
    ISchemaComplexType **scope)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_defaultValue )(
    ISchemaElement * This,
    # [retval][out]
    BSTR *defaultValue)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_fixedValue )(
    ISchemaElement * This,
    # [retval][out]
    BSTR *fixedValue)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_isNillable )(
    ISchemaElement * This,
    # [retval][out]
    VARIANT_BOOL *nillable)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_identityConstraints )(
    ISchemaElement * This,
    # [retval][out]
    ISchemaItemCollection **constraints)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_substitutionGroup )(
    ISchemaElement * This,
    # [retval][out]
    ISchemaElement **element)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_substitutionGroupExclusions )(
    ISchemaElement * This,
    # [retval][out]
    SCHEMADERIVATIONMETHOD *exclusions)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_disallowedSubstitutions )(
    ISchemaElement * This,
    # [retval][out]
    SCHEMADERIVATIONMETHOD *disallowed)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_isAbstract )(
    ISchemaElement * This,
    # [retval][out]
    VARIANT_BOOL *abstract)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_isReference )(
    ISchemaElement * This,
    # [retval][out]
    VARIANT_BOOL *reference)

    END_INTERFACE

ISchemaElement: "interface" = None
    CONST_VTBL struct ISchemaElementVtbl *lpVtbl



# #ifdef COBJMACROS


ISchemaElement_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

ISchemaElement_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

ISchemaElement_Release = lambda This: None
(This).lpVtbl . Release(This)


ISchemaElement_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

ISchemaElement_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

ISchemaElement_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

ISchemaElement_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


ISchemaElement_get_name = lambda This,name: None
(This).lpVtbl . get_name(This,name)

ISchemaElement_get_namespaceURI = lambda This,namespaceURI: None
(This).lpVtbl . get_namespaceURI(This,namespaceURI)

ISchemaElement_get_schema = lambda This,schema: None
(This).lpVtbl . get_schema(This,schema)

ISchemaElement_get_id = lambda This,id: None
(This).lpVtbl . get_id(This,id)

ISchemaElement_get_itemType = lambda This,itemType: None
(This).lpVtbl . get_itemType(This,itemType)

ISchemaElement_get_unhandledAttributes = lambda This,attributes: None
(This).lpVtbl . get_unhandledAttributes(This,attributes)

ISchemaElement_writeAnnotation = lambda This,annotationSink,isWritten: None
(This).lpVtbl . writeAnnotation(This,annotationSink,isWritten)


ISchemaElement_get_minOccurs = lambda This,minOccurs: None
(This).lpVtbl . get_minOccurs(This,minOccurs)

ISchemaElement_get_maxOccurs = lambda This,maxOccurs: None
(This).lpVtbl . get_maxOccurs(This,maxOccurs)


ISchemaElement_get_type = lambda This,type: None
(This).lpVtbl . get_type(This,type)

ISchemaElement_get_scope = lambda This,scope: None
(This).lpVtbl . get_scope(This,scope)

ISchemaElement_get_defaultValue = lambda This,defaultValue: None
(This).lpVtbl . get_defaultValue(This,defaultValue)

ISchemaElement_get_fixedValue = lambda This,fixedValue: None
(This).lpVtbl . get_fixedValue(This,fixedValue)

ISchemaElement_get_isNillable = lambda This,nillable: None
(This).lpVtbl . get_isNillable(This,nillable)

ISchemaElement_get_identityConstraints = lambda This,constraints: None
(This).lpVtbl . get_identityConstraints(This,constraints)

ISchemaElement_get_substitutionGroup = lambda This,element: None
(This).lpVtbl . get_substitutionGroup(This,element)

ISchemaElement_get_substitutionGroupExclusions = lambda This,exclusions: None
(This).lpVtbl . get_substitutionGroupExclusions(This,exclusions)

ISchemaElement_get_disallowedSubstitutions = lambda This,disallowed: None
(This).lpVtbl . get_disallowedSubstitutions(This,disallowed)

ISchemaElement_get_isAbstract = lambda This,abstract: None
(This).lpVtbl . get_isAbstract(This,abstract)

ISchemaElement_get_isReference = lambda This,reference: None
(This).lpVtbl . get_isReference(This,reference)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaElement_get_type_Proxy(
ISchemaElement * This,
# [retval][out]
ISchemaType **type)


def ISchemaElement_get_type_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaElement_get_scope_Proxy(
ISchemaElement * This,
# [retval][out]
ISchemaComplexType **scope)


def ISchemaElement_get_scope_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaElement_get_defaultValue_Proxy(
ISchemaElement * This,
# [retval][out]
BSTR *defaultValue)


def ISchemaElement_get_defaultValue_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaElement_get_fixedValue_Proxy(
ISchemaElement * This,
# [retval][out]
BSTR *fixedValue)


def ISchemaElement_get_fixedValue_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaElement_get_isNillable_Proxy(
ISchemaElement * This,
# [retval][out]
VARIANT_BOOL *nillable)


def ISchemaElement_get_isNillable_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaElement_get_identityConstraints_Proxy(
ISchemaElement * This,
# [retval][out]
ISchemaItemCollection **constraints)


def ISchemaElement_get_identityConstraints_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaElement_get_substitutionGroup_Proxy(
ISchemaElement * This,
# [retval][out]
ISchemaElement **element)


def ISchemaElement_get_substitutionGroup_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaElement_get_substitutionGroupExclusions_Proxy(
ISchemaElement * This,
# [retval][out]
SCHEMADERIVATIONMETHOD *exclusions)


def ISchemaElement_get_substitutionGroupExclusions_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaElement_get_disallowedSubstitutions_Proxy(
ISchemaElement * This,
# [retval][out]
SCHEMADERIVATIONMETHOD *disallowed)


def ISchemaElement_get_disallowedSubstitutions_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaElement_get_isAbstract_Proxy(
ISchemaElement * This,
# [retval][out]
VARIANT_BOOL *abstract)


def ISchemaElement_get_isAbstract_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaElement_get_isReference_Proxy(
ISchemaElement * This,
# [retval][out]
VARIANT_BOOL *reference)


def ISchemaElement_get_isReference_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __ISchemaElement_INTERFACE_DEFINED__ */


# #ifndef __ISchemaType_INTERFACE_DEFINED__
__ISchemaType_INTERFACE_DEFINED__ = True

# interface ISchemaType
# [unique][helpstring][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_ISchemaType

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(c2f40f4bd79a):
    ISchemaType : public ISchemaItem
    # public:  (we are all consenting adults here)
    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_baseTypes( /* [retval][out] */ ISchemaItemCollection **baseTypes) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_final( /* [retval][out] */ SCHEMADERIVATIONMETHOD *final) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_variety( /* [retval][out] */ SCHEMATYPEVARIETY *variety) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_derivedBy( /* [retval][out] */ SCHEMADERIVATIONMETHOD *derivedBy) = 0

    virtual /* [id] */ HRESULT STDMETHODCALLTYPE isValid( /* [in] */ BSTR data, /* [retval][out] */ VARIANT_BOOL *valid) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_minExclusive( /* [retval][out] */ BSTR *minExclusive) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_minInclusive( /* [retval][out] */ BSTR *minInclusive) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_maxExclusive( /* [retval][out] */ BSTR *maxExclusive) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_maxInclusive( /* [retval][out] */ BSTR *maxInclusive) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_totalDigits( /* [retval][out] */ VARIANT *totalDigits) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_fractionDigits( /* [retval][out] */ VARIANT *fractionDigits) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_length( /* [retval][out] */ VARIANT *length) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_minLength( /* [retval][out] */ VARIANT *minLength) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_maxLength( /* [retval][out] */ VARIANT *maxLength) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_enumeration( /* [retval][out] */ ISchemaStringCollection **enumeration) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_whitespace( /* [retval][out] */ SCHEMAWHITESPACE *whitespace) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_patterns( /* [retval][out] */ ISchemaStringCollection **patterns) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class ISchemaTypeVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    ISchemaType * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_name )(
    ISchemaType * This,
    # [retval][out]
    BSTR *name)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_namespaceURI )(
    ISchemaType * This,
    # [retval][out]
    BSTR *namespaceURI)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_schema )(
    ISchemaType * This,
    # [retval][out]
    ISchema **schema)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_id )(
    ISchemaType * This,
    # [retval][out]
    BSTR *id)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_itemType )(
    ISchemaType * This,
    # [retval][out]
    SOMITEMTYPE *itemType)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_unhandledAttributes )(
    ISchemaType * This,
    # [retval][out]
    IVBSAXAttributes **attributes)

    # [id]
    HRESULT ( STDMETHODCALLTYPE *writeAnnotation )(
    ISchemaType * This,
    # [in]
    IUnknown *annotationSink,
    # [retval][out]
    VARIANT_BOOL *isWritten)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_baseTypes )(
    ISchemaType * This,
    # [retval][out]
    ISchemaItemCollection **baseTypes)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_final )(
    ISchemaType * This,
    # [retval][out]
    SCHEMADERIVATIONMETHOD *final)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_variety )(
    ISchemaType * This,
    # [retval][out]
    SCHEMATYPEVARIETY *variety)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_derivedBy )(
    ISchemaType * This,
    # [retval][out]
    SCHEMADERIVATIONMETHOD *derivedBy)

    # [id]
    HRESULT ( STDMETHODCALLTYPE *isValid )(
    ISchemaType * This,
    # [in]
    BSTR data,
    # [retval][out]
    VARIANT_BOOL *valid)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_minExclusive )(
    ISchemaType * This,
    # [retval][out]
    BSTR *minExclusive)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_minInclusive )(
    ISchemaType * This,
    # [retval][out]
    BSTR *minInclusive)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_maxExclusive )(
    ISchemaType * This,
    # [retval][out]
    BSTR *maxExclusive)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_maxInclusive )(
    ISchemaType * This,
    # [retval][out]
    BSTR *maxInclusive)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_totalDigits )(
    ISchemaType * This,
    # [retval][out]
    VARIANT *totalDigits)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_fractionDigits )(
    ISchemaType * This,
    # [retval][out]
    VARIANT *fractionDigits)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_length )(
    ISchemaType * This,
    # [retval][out]
    VARIANT *length)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_minLength )(
    ISchemaType * This,
    # [retval][out]
    VARIANT *minLength)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_maxLength )(
    ISchemaType * This,
    # [retval][out]
    VARIANT *maxLength)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_enumeration )(
    ISchemaType * This,
    # [retval][out]
    ISchemaStringCollection **enumeration)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_whitespace )(
    ISchemaType * This,
    # [retval][out]
    SCHEMAWHITESPACE *whitespace)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_patterns )(
    ISchemaType * This,
    # [retval][out]
    ISchemaStringCollection **patterns)

    END_INTERFACE

ISchemaType: "interface" = None
    CONST_VTBL struct ISchemaTypeVtbl *lpVtbl



# #ifdef COBJMACROS


ISchemaType_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

ISchemaType_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

ISchemaType_Release = lambda This: None
(This).lpVtbl . Release(This)


ISchemaType_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

ISchemaType_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

ISchemaType_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

ISchemaType_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


ISchemaType_get_name = lambda This,name: None
(This).lpVtbl . get_name(This,name)

ISchemaType_get_namespaceURI = lambda This,namespaceURI: None
(This).lpVtbl . get_namespaceURI(This,namespaceURI)

ISchemaType_get_schema = lambda This,schema: None
(This).lpVtbl . get_schema(This,schema)

ISchemaType_get_id = lambda This,id: None
(This).lpVtbl . get_id(This,id)

ISchemaType_get_itemType = lambda This,itemType: None
(This).lpVtbl . get_itemType(This,itemType)

ISchemaType_get_unhandledAttributes = lambda This,attributes: None
(This).lpVtbl . get_unhandledAttributes(This,attributes)

ISchemaType_writeAnnotation = lambda This,annotationSink,isWritten: None
(This).lpVtbl . writeAnnotation(This,annotationSink,isWritten)


ISchemaType_get_baseTypes = lambda This,baseTypes: None
(This).lpVtbl . get_baseTypes(This,baseTypes)

ISchemaType_get_final = lambda This,final: None
(This).lpVtbl . get_final(This,final)

ISchemaType_get_variety = lambda This,variety: None
(This).lpVtbl . get_variety(This,variety)

ISchemaType_get_derivedBy = lambda This,derivedBy: None
(This).lpVtbl . get_derivedBy(This,derivedBy)

ISchemaType_isValid = lambda This,data,valid: None
(This).lpVtbl . isValid(This,data,valid)

ISchemaType_get_minExclusive = lambda This,minExclusive: None
(This).lpVtbl . get_minExclusive(This,minExclusive)

ISchemaType_get_minInclusive = lambda This,minInclusive: None
(This).lpVtbl . get_minInclusive(This,minInclusive)

ISchemaType_get_maxExclusive = lambda This,maxExclusive: None
(This).lpVtbl . get_maxExclusive(This,maxExclusive)

ISchemaType_get_maxInclusive = lambda This,maxInclusive: None
(This).lpVtbl . get_maxInclusive(This,maxInclusive)

ISchemaType_get_totalDigits = lambda This,totalDigits: None
(This).lpVtbl . get_totalDigits(This,totalDigits)

ISchemaType_get_fractionDigits = lambda This,fractionDigits: None
(This).lpVtbl . get_fractionDigits(This,fractionDigits)

ISchemaType_get_length = lambda This,length: None
(This).lpVtbl . get_length(This,length)

ISchemaType_get_minLength = lambda This,minLength: None
(This).lpVtbl . get_minLength(This,minLength)

ISchemaType_get_maxLength = lambda This,maxLength: None
(This).lpVtbl . get_maxLength(This,maxLength)

ISchemaType_get_enumeration = lambda This,enumeration: None
(This).lpVtbl . get_enumeration(This,enumeration)

ISchemaType_get_whitespace = lambda This,whitespace: None
(This).lpVtbl . get_whitespace(This,whitespace)

ISchemaType_get_patterns = lambda This,patterns: None
(This).lpVtbl . get_patterns(This,patterns)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaType_get_baseTypes_Proxy(
ISchemaType * This,
# [retval][out]
ISchemaItemCollection **baseTypes)


def ISchemaType_get_baseTypes_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaType_get_final_Proxy(
ISchemaType * This,
# [retval][out]
SCHEMADERIVATIONMETHOD *final)


def ISchemaType_get_final_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaType_get_variety_Proxy(
ISchemaType * This,
# [retval][out]
SCHEMATYPEVARIETY *variety)


def ISchemaType_get_variety_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaType_get_derivedBy_Proxy(
ISchemaType * This,
# [retval][out]
SCHEMADERIVATIONMETHOD *derivedBy)


def ISchemaType_get_derivedBy_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id]
HRESULT STDMETHODCALLTYPE ISchemaType_isValid_Proxy(
ISchemaType * This,
# [in]
BSTR data,
# [retval][out]
VARIANT_BOOL *valid)


def ISchemaType_isValid_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaType_get_minExclusive_Proxy(
ISchemaType * This,
# [retval][out]
BSTR *minExclusive)


def ISchemaType_get_minExclusive_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaType_get_minInclusive_Proxy(
ISchemaType * This,
# [retval][out]
BSTR *minInclusive)


def ISchemaType_get_minInclusive_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaType_get_maxExclusive_Proxy(
ISchemaType * This,
# [retval][out]
BSTR *maxExclusive)


def ISchemaType_get_maxExclusive_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaType_get_maxInclusive_Proxy(
ISchemaType * This,
# [retval][out]
BSTR *maxInclusive)


def ISchemaType_get_maxInclusive_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaType_get_totalDigits_Proxy(
ISchemaType * This,
# [retval][out]
VARIANT *totalDigits)


def ISchemaType_get_totalDigits_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaType_get_fractionDigits_Proxy(
ISchemaType * This,
# [retval][out]
VARIANT *fractionDigits)


def ISchemaType_get_fractionDigits_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaType_get_length_Proxy(
ISchemaType * This,
# [retval][out]
VARIANT *length)


def ISchemaType_get_length_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaType_get_minLength_Proxy(
ISchemaType * This,
# [retval][out]
VARIANT *minLength)


def ISchemaType_get_minLength_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaType_get_maxLength_Proxy(
ISchemaType * This,
# [retval][out]
VARIANT *maxLength)


def ISchemaType_get_maxLength_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaType_get_enumeration_Proxy(
ISchemaType * This,
# [retval][out]
ISchemaStringCollection **enumeration)


def ISchemaType_get_enumeration_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaType_get_whitespace_Proxy(
ISchemaType * This,
# [retval][out]
SCHEMAWHITESPACE *whitespace)


def ISchemaType_get_whitespace_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaType_get_patterns_Proxy(
ISchemaType * This,
# [retval][out]
ISchemaStringCollection **patterns)


def ISchemaType_get_patterns_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __ISchemaType_INTERFACE_DEFINED__ */


# #ifndef __ISchemaComplexType_INTERFACE_DEFINED__
__ISchemaComplexType_INTERFACE_DEFINED__ = True

# interface ISchemaComplexType
# [unique][helpstring][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_ISchemaComplexType

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(c2f40f4bd79a):
    ISchemaComplexType : public ISchemaType
    # public:  (we are all consenting adults here)
    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_isAbstract( /* [retval][out] */ VARIANT_BOOL *abstract) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_anyAttribute( /* [retval][out] */ ISchemaAny **anyAttribute) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_attributes( /* [retval][out] */ ISchemaItemCollection **attributes) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_contentType( /* [retval][out] */ SCHEMACONTENTTYPE *contentType) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_contentModel( /* [retval][out] */ ISchemaModelGroup **contentModel) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_prohibitedSubstitutions( /* [retval][out] */ SCHEMADERIVATIONMETHOD *prohibited) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class ISchemaComplexTypeVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    ISchemaComplexType * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_name )(
    ISchemaComplexType * This,
    # [retval][out]
    BSTR *name)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_namespaceURI )(
    ISchemaComplexType * This,
    # [retval][out]
    BSTR *namespaceURI)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_schema )(
    ISchemaComplexType * This,
    # [retval][out]
    ISchema **schema)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_id )(
    ISchemaComplexType * This,
    # [retval][out]
    BSTR *id)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_itemType )(
    ISchemaComplexType * This,
    # [retval][out]
    SOMITEMTYPE *itemType)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_unhandledAttributes )(
    ISchemaComplexType * This,
    # [retval][out]
    IVBSAXAttributes **attributes)

    # [id]
    HRESULT ( STDMETHODCALLTYPE *writeAnnotation )(
    ISchemaComplexType * This,
    # [in]
    IUnknown *annotationSink,
    # [retval][out]
    VARIANT_BOOL *isWritten)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_baseTypes )(
    ISchemaComplexType * This,
    # [retval][out]
    ISchemaItemCollection **baseTypes)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_final )(
    ISchemaComplexType * This,
    # [retval][out]
    SCHEMADERIVATIONMETHOD *final)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_variety )(
    ISchemaComplexType * This,
    # [retval][out]
    SCHEMATYPEVARIETY *variety)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_derivedBy )(
    ISchemaComplexType * This,
    # [retval][out]
    SCHEMADERIVATIONMETHOD *derivedBy)

    # [id]
    HRESULT ( STDMETHODCALLTYPE *isValid )(
    ISchemaComplexType * This,
    # [in]
    BSTR data,
    # [retval][out]
    VARIANT_BOOL *valid)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_minExclusive )(
    ISchemaComplexType * This,
    # [retval][out]
    BSTR *minExclusive)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_minInclusive )(
    ISchemaComplexType * This,
    # [retval][out]
    BSTR *minInclusive)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_maxExclusive )(
    ISchemaComplexType * This,
    # [retval][out]
    BSTR *maxExclusive)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_maxInclusive )(
    ISchemaComplexType * This,
    # [retval][out]
    BSTR *maxInclusive)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_totalDigits )(
    ISchemaComplexType * This,
    # [retval][out]
    VARIANT *totalDigits)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_fractionDigits )(
    ISchemaComplexType * This,
    # [retval][out]
    VARIANT *fractionDigits)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_length )(
    ISchemaComplexType * This,
    # [retval][out]
    VARIANT *length)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_minLength )(
    ISchemaComplexType * This,
    # [retval][out]
    VARIANT *minLength)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_maxLength )(
    ISchemaComplexType * This,
    # [retval][out]
    VARIANT *maxLength)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_enumeration )(
    ISchemaComplexType * This,
    # [retval][out]
    ISchemaStringCollection **enumeration)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_whitespace )(
    ISchemaComplexType * This,
    # [retval][out]
    SCHEMAWHITESPACE *whitespace)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_patterns )(
    ISchemaComplexType * This,
    # [retval][out]
    ISchemaStringCollection **patterns)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_isAbstract )(
    ISchemaComplexType * This,
    # [retval][out]
    VARIANT_BOOL *abstract)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_anyAttribute )(
    ISchemaComplexType * This,
    # [retval][out]
    ISchemaAny **anyAttribute)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_attributes )(
    ISchemaComplexType * This,
    # [retval][out]
    ISchemaItemCollection **attributes)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_contentType )(
    ISchemaComplexType * This,
    # [retval][out]
    SCHEMACONTENTTYPE *contentType)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_contentModel )(
    ISchemaComplexType * This,
    # [retval][out]
    ISchemaModelGroup **contentModel)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_prohibitedSubstitutions )(
    ISchemaComplexType * This,
    # [retval][out]
    SCHEMADERIVATIONMETHOD *prohibited)

    END_INTERFACE

ISchemaComplexType: "interface" = None
    CONST_VTBL struct ISchemaComplexTypeVtbl *lpVtbl



# #ifdef COBJMACROS


ISchemaComplexType_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

ISchemaComplexType_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

ISchemaComplexType_Release = lambda This: None
(This).lpVtbl . Release(This)


ISchemaComplexType_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

ISchemaComplexType_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

ISchemaComplexType_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

ISchemaComplexType_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


ISchemaComplexType_get_name = lambda This,name: None
(This).lpVtbl . get_name(This,name)

ISchemaComplexType_get_namespaceURI = lambda This,namespaceURI: None
(This).lpVtbl . get_namespaceURI(This,namespaceURI)

ISchemaComplexType_get_schema = lambda This,schema: None
(This).lpVtbl . get_schema(This,schema)

ISchemaComplexType_get_id = lambda This,id: None
(This).lpVtbl . get_id(This,id)

ISchemaComplexType_get_itemType = lambda This,itemType: None
(This).lpVtbl . get_itemType(This,itemType)

ISchemaComplexType_get_unhandledAttributes = lambda This,attributes: None
(This).lpVtbl . get_unhandledAttributes(This,attributes)

ISchemaComplexType_writeAnnotation = lambda This,annotationSink,isWritten: None
(This).lpVtbl . writeAnnotation(This,annotationSink,isWritten)


ISchemaComplexType_get_baseTypes = lambda This,baseTypes: None
(This).lpVtbl . get_baseTypes(This,baseTypes)

ISchemaComplexType_get_final = lambda This,final: None
(This).lpVtbl . get_final(This,final)

ISchemaComplexType_get_variety = lambda This,variety: None
(This).lpVtbl . get_variety(This,variety)

ISchemaComplexType_get_derivedBy = lambda This,derivedBy: None
(This).lpVtbl . get_derivedBy(This,derivedBy)

ISchemaComplexType_isValid = lambda This,data,valid: None
(This).lpVtbl . isValid(This,data,valid)

ISchemaComplexType_get_minExclusive = lambda This,minExclusive: None
(This).lpVtbl . get_minExclusive(This,minExclusive)

ISchemaComplexType_get_minInclusive = lambda This,minInclusive: None
(This).lpVtbl . get_minInclusive(This,minInclusive)

ISchemaComplexType_get_maxExclusive = lambda This,maxExclusive: None
(This).lpVtbl . get_maxExclusive(This,maxExclusive)

ISchemaComplexType_get_maxInclusive = lambda This,maxInclusive: None
(This).lpVtbl . get_maxInclusive(This,maxInclusive)

ISchemaComplexType_get_totalDigits = lambda This,totalDigits: None
(This).lpVtbl . get_totalDigits(This,totalDigits)

ISchemaComplexType_get_fractionDigits = lambda This,fractionDigits: None
(This).lpVtbl . get_fractionDigits(This,fractionDigits)

ISchemaComplexType_get_length = lambda This,length: None
(This).lpVtbl . get_length(This,length)

ISchemaComplexType_get_minLength = lambda This,minLength: None
(This).lpVtbl . get_minLength(This,minLength)

ISchemaComplexType_get_maxLength = lambda This,maxLength: None
(This).lpVtbl . get_maxLength(This,maxLength)

ISchemaComplexType_get_enumeration = lambda This,enumeration: None
(This).lpVtbl . get_enumeration(This,enumeration)

ISchemaComplexType_get_whitespace = lambda This,whitespace: None
(This).lpVtbl . get_whitespace(This,whitespace)

ISchemaComplexType_get_patterns = lambda This,patterns: None
(This).lpVtbl . get_patterns(This,patterns)


ISchemaComplexType_get_isAbstract = lambda This,abstract: None
(This).lpVtbl . get_isAbstract(This,abstract)

ISchemaComplexType_get_anyAttribute = lambda This,anyAttribute: None
(This).lpVtbl . get_anyAttribute(This,anyAttribute)

ISchemaComplexType_get_attributes = lambda This,attributes: None
(This).lpVtbl . get_attributes(This,attributes)

ISchemaComplexType_get_contentType = lambda This,contentType: None
(This).lpVtbl . get_contentType(This,contentType)

ISchemaComplexType_get_contentModel = lambda This,contentModel: None
(This).lpVtbl . get_contentModel(This,contentModel)

ISchemaComplexType_get_prohibitedSubstitutions = lambda This,prohibited: None
(This).lpVtbl . get_prohibitedSubstitutions(This,prohibited)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaComplexType_get_isAbstract_Proxy(
ISchemaComplexType * This,
# [retval][out]
VARIANT_BOOL *abstract)


def ISchemaComplexType_get_isAbstract_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaComplexType_get_anyAttribute_Proxy(
ISchemaComplexType * This,
# [retval][out]
ISchemaAny **anyAttribute)


def ISchemaComplexType_get_anyAttribute_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaComplexType_get_attributes_Proxy(
ISchemaComplexType * This,
# [retval][out]
ISchemaItemCollection **attributes)


def ISchemaComplexType_get_attributes_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaComplexType_get_contentType_Proxy(
ISchemaComplexType * This,
# [retval][out]
SCHEMACONTENTTYPE *contentType)


def ISchemaComplexType_get_contentType_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaComplexType_get_contentModel_Proxy(
ISchemaComplexType * This,
# [retval][out]
ISchemaModelGroup **contentModel)


def ISchemaComplexType_get_contentModel_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaComplexType_get_prohibitedSubstitutions_Proxy(
ISchemaComplexType * This,
# [retval][out]
SCHEMADERIVATIONMETHOD *prohibited)


def ISchemaComplexType_get_prohibitedSubstitutions_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __ISchemaComplexType_INTERFACE_DEFINED__ */


# #ifndef __ISchemaAttributeGroup_INTERFACE_DEFINED__
__ISchemaAttributeGroup_INTERFACE_DEFINED__ = True

# interface ISchemaAttributeGroup
# [unique][helpstring][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_ISchemaAttributeGroup

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(c2f40f4bd79a):
    ISchemaAttributeGroup : public ISchemaItem
    # public:  (we are all consenting adults here)
    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_anyAttribute( /* [retval][out] */ ISchemaAny **anyAttribute) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_attributes( /* [retval][out] */ ISchemaItemCollection **attributes) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class ISchemaAttributeGroupVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    ISchemaAttributeGroup * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_name )(
    ISchemaAttributeGroup * This,
    # [retval][out]
    BSTR *name)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_namespaceURI )(
    ISchemaAttributeGroup * This,
    # [retval][out]
    BSTR *namespaceURI)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_schema )(
    ISchemaAttributeGroup * This,
    # [retval][out]
    ISchema **schema)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_id )(
    ISchemaAttributeGroup * This,
    # [retval][out]
    BSTR *id)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_itemType )(
    ISchemaAttributeGroup * This,
    # [retval][out]
    SOMITEMTYPE *itemType)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_unhandledAttributes )(
    ISchemaAttributeGroup * This,
    # [retval][out]
    IVBSAXAttributes **attributes)

    # [id]
    HRESULT ( STDMETHODCALLTYPE *writeAnnotation )(
    ISchemaAttributeGroup * This,
    # [in]
    IUnknown *annotationSink,
    # [retval][out]
    VARIANT_BOOL *isWritten)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_anyAttribute )(
    ISchemaAttributeGroup * This,
    # [retval][out]
    ISchemaAny **anyAttribute)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_attributes )(
    ISchemaAttributeGroup * This,
    # [retval][out]
    ISchemaItemCollection **attributes)

    END_INTERFACE

ISchemaAttributeGroup: "interface" = None
    CONST_VTBL struct ISchemaAttributeGroupVtbl *lpVtbl



# #ifdef COBJMACROS


ISchemaAttributeGroup_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

ISchemaAttributeGroup_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

ISchemaAttributeGroup_Release = lambda This: None
(This).lpVtbl . Release(This)


ISchemaAttributeGroup_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

ISchemaAttributeGroup_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

ISchemaAttributeGroup_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

ISchemaAttributeGroup_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


ISchemaAttributeGroup_get_name = lambda This,name: None
(This).lpVtbl . get_name(This,name)

ISchemaAttributeGroup_get_namespaceURI = lambda This,namespaceURI: None
(This).lpVtbl . get_namespaceURI(This,namespaceURI)

ISchemaAttributeGroup_get_schema = lambda This,schema: None
(This).lpVtbl . get_schema(This,schema)

ISchemaAttributeGroup_get_id = lambda This,id: None
(This).lpVtbl . get_id(This,id)

ISchemaAttributeGroup_get_itemType = lambda This,itemType: None
(This).lpVtbl . get_itemType(This,itemType)

ISchemaAttributeGroup_get_unhandledAttributes = lambda This,attributes: None
(This).lpVtbl . get_unhandledAttributes(This,attributes)

ISchemaAttributeGroup_writeAnnotation = lambda This,annotationSink,isWritten: None
(This).lpVtbl . writeAnnotation(This,annotationSink,isWritten)


ISchemaAttributeGroup_get_anyAttribute = lambda This,anyAttribute: None
(This).lpVtbl . get_anyAttribute(This,anyAttribute)

ISchemaAttributeGroup_get_attributes = lambda This,attributes: None
(This).lpVtbl . get_attributes(This,attributes)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaAttributeGroup_get_anyAttribute_Proxy(
ISchemaAttributeGroup * This,
# [retval][out]
ISchemaAny **anyAttribute)


def ISchemaAttributeGroup_get_anyAttribute_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaAttributeGroup_get_attributes_Proxy(
ISchemaAttributeGroup * This,
# [retval][out]
ISchemaItemCollection **attributes)


def ISchemaAttributeGroup_get_attributes_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __ISchemaAttributeGroup_INTERFACE_DEFINED__ */


# #ifndef __ISchemaModelGroup_INTERFACE_DEFINED__
__ISchemaModelGroup_INTERFACE_DEFINED__ = True

# interface ISchemaModelGroup
# [unique][helpstring][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_ISchemaModelGroup

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(c2f40f4bd79a):
    ISchemaModelGroup : public ISchemaParticle
    # public:  (we are all consenting adults here)
    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_particles( /* [retval][out] */ ISchemaItemCollection **particles) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class ISchemaModelGroupVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    ISchemaModelGroup * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_name )(
    ISchemaModelGroup * This,
    # [retval][out]
    BSTR *name)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_namespaceURI )(
    ISchemaModelGroup * This,
    # [retval][out]
    BSTR *namespaceURI)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_schema )(
    ISchemaModelGroup * This,
    # [retval][out]
    ISchema **schema)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_id )(
    ISchemaModelGroup * This,
    # [retval][out]
    BSTR *id)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_itemType )(
    ISchemaModelGroup * This,
    # [retval][out]
    SOMITEMTYPE *itemType)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_unhandledAttributes )(
    ISchemaModelGroup * This,
    # [retval][out]
    IVBSAXAttributes **attributes)

    # [id]
    HRESULT ( STDMETHODCALLTYPE *writeAnnotation )(
    ISchemaModelGroup * This,
    # [in]
    IUnknown *annotationSink,
    # [retval][out]
    VARIANT_BOOL *isWritten)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_minOccurs )(
    ISchemaModelGroup * This,
    # [retval][out]
    VARIANT *minOccurs)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_maxOccurs )(
    ISchemaModelGroup * This,
    # [retval][out]
    VARIANT *maxOccurs)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_particles )(
    ISchemaModelGroup * This,
    # [retval][out]
    ISchemaItemCollection **particles)

    END_INTERFACE

ISchemaModelGroup: "interface" = None
    CONST_VTBL struct ISchemaModelGroupVtbl *lpVtbl



# #ifdef COBJMACROS


ISchemaModelGroup_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

ISchemaModelGroup_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

ISchemaModelGroup_Release = lambda This: None
(This).lpVtbl . Release(This)


ISchemaModelGroup_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

ISchemaModelGroup_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

ISchemaModelGroup_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

ISchemaModelGroup_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


ISchemaModelGroup_get_name = lambda This,name: None
(This).lpVtbl . get_name(This,name)

ISchemaModelGroup_get_namespaceURI = lambda This,namespaceURI: None
(This).lpVtbl . get_namespaceURI(This,namespaceURI)

ISchemaModelGroup_get_schema = lambda This,schema: None
(This).lpVtbl . get_schema(This,schema)

ISchemaModelGroup_get_id = lambda This,id: None
(This).lpVtbl . get_id(This,id)

ISchemaModelGroup_get_itemType = lambda This,itemType: None
(This).lpVtbl . get_itemType(This,itemType)

ISchemaModelGroup_get_unhandledAttributes = lambda This,attributes: None
(This).lpVtbl . get_unhandledAttributes(This,attributes)

ISchemaModelGroup_writeAnnotation = lambda This,annotationSink,isWritten: None
(This).lpVtbl . writeAnnotation(This,annotationSink,isWritten)


ISchemaModelGroup_get_minOccurs = lambda This,minOccurs: None
(This).lpVtbl . get_minOccurs(This,minOccurs)

ISchemaModelGroup_get_maxOccurs = lambda This,maxOccurs: None
(This).lpVtbl . get_maxOccurs(This,maxOccurs)


ISchemaModelGroup_get_particles = lambda This,particles: None
(This).lpVtbl . get_particles(This,particles)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaModelGroup_get_particles_Proxy(
ISchemaModelGroup * This,
# [retval][out]
ISchemaItemCollection **particles)


def ISchemaModelGroup_get_particles_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __ISchemaModelGroup_INTERFACE_DEFINED__ */


# #ifndef __ISchemaAny_INTERFACE_DEFINED__
__ISchemaAny_INTERFACE_DEFINED__ = True

# interface ISchemaAny
# [unique][helpstring][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_ISchemaAny

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(c2f40f4bd79a):
    ISchemaAny : public ISchemaParticle
    # public:  (we are all consenting adults here)
    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_namespaces( /* [retval][out] */ ISchemaStringCollection **namespaces) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_processContents( /* [retval][out] */ SCHEMAPROCESSCONTENTS *processContents) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class ISchemaAnyVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    ISchemaAny * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_name )(
    ISchemaAny * This,
    # [retval][out]
    BSTR *name)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_namespaceURI )(
    ISchemaAny * This,
    # [retval][out]
    BSTR *namespaceURI)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_schema )(
    ISchemaAny * This,
    # [retval][out]
    ISchema **schema)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_id )(
    ISchemaAny * This,
    # [retval][out]
    BSTR *id)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_itemType )(
    ISchemaAny * This,
    # [retval][out]
    SOMITEMTYPE *itemType)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_unhandledAttributes )(
    ISchemaAny * This,
    # [retval][out]
    IVBSAXAttributes **attributes)

    # [id]
    HRESULT ( STDMETHODCALLTYPE *writeAnnotation )(
    ISchemaAny * This,
    # [in]
    IUnknown *annotationSink,
    # [retval][out]
    VARIANT_BOOL *isWritten)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_minOccurs )(
    ISchemaAny * This,
    # [retval][out]
    VARIANT *minOccurs)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_maxOccurs )(
    ISchemaAny * This,
    # [retval][out]
    VARIANT *maxOccurs)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_namespaces )(
    ISchemaAny * This,
    # [retval][out]
    ISchemaStringCollection **namespaces)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_processContents )(
    ISchemaAny * This,
    # [retval][out]
    SCHEMAPROCESSCONTENTS *processContents)

    END_INTERFACE

ISchemaAny: "interface" = None
    CONST_VTBL struct ISchemaAnyVtbl *lpVtbl



# #ifdef COBJMACROS


ISchemaAny_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

ISchemaAny_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

ISchemaAny_Release = lambda This: None
(This).lpVtbl . Release(This)


ISchemaAny_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

ISchemaAny_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

ISchemaAny_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

ISchemaAny_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


ISchemaAny_get_name = lambda This,name: None
(This).lpVtbl . get_name(This,name)

ISchemaAny_get_namespaceURI = lambda This,namespaceURI: None
(This).lpVtbl . get_namespaceURI(This,namespaceURI)

ISchemaAny_get_schema = lambda This,schema: None
(This).lpVtbl . get_schema(This,schema)

ISchemaAny_get_id = lambda This,id: None
(This).lpVtbl . get_id(This,id)

ISchemaAny_get_itemType = lambda This,itemType: None
(This).lpVtbl . get_itemType(This,itemType)

ISchemaAny_get_unhandledAttributes = lambda This,attributes: None
(This).lpVtbl . get_unhandledAttributes(This,attributes)

ISchemaAny_writeAnnotation = lambda This,annotationSink,isWritten: None
(This).lpVtbl . writeAnnotation(This,annotationSink,isWritten)


ISchemaAny_get_minOccurs = lambda This,minOccurs: None
(This).lpVtbl . get_minOccurs(This,minOccurs)

ISchemaAny_get_maxOccurs = lambda This,maxOccurs: None
(This).lpVtbl . get_maxOccurs(This,maxOccurs)


ISchemaAny_get_namespaces = lambda This,namespaces: None
(This).lpVtbl . get_namespaces(This,namespaces)

ISchemaAny_get_processContents = lambda This,processContents: None
(This).lpVtbl . get_processContents(This,processContents)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaAny_get_namespaces_Proxy(
ISchemaAny * This,
# [retval][out]
ISchemaStringCollection **namespaces)


def ISchemaAny_get_namespaces_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaAny_get_processContents_Proxy(
ISchemaAny * This,
# [retval][out]
SCHEMAPROCESSCONTENTS *processContents)


def ISchemaAny_get_processContents_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __ISchemaAny_INTERFACE_DEFINED__ */


# #ifndef __ISchemaIdentityConstraint_INTERFACE_DEFINED__
__ISchemaIdentityConstraint_INTERFACE_DEFINED__ = True

# interface ISchemaIdentityConstraint
# [unique][helpstring][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_ISchemaIdentityConstraint

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(c2f40f4bd79a):
    ISchemaIdentityConstraint : public ISchemaItem
    # public:  (we are all consenting adults here)
    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_selector( /* [retval][out] */ BSTR *selector) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_fields( /* [retval][out] */ ISchemaStringCollection **fields) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_referencedKey( /* [retval][out] */ ISchemaIdentityConstraint **key) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class ISchemaIdentityConstraintVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    ISchemaIdentityConstraint * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_name )(
    ISchemaIdentityConstraint * This,
    # [retval][out]
    BSTR *name)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_namespaceURI )(
    ISchemaIdentityConstraint * This,
    # [retval][out]
    BSTR *namespaceURI)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_schema )(
    ISchemaIdentityConstraint * This,
    # [retval][out]
    ISchema **schema)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_id )(
    ISchemaIdentityConstraint * This,
    # [retval][out]
    BSTR *id)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_itemType )(
    ISchemaIdentityConstraint * This,
    # [retval][out]
    SOMITEMTYPE *itemType)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_unhandledAttributes )(
    ISchemaIdentityConstraint * This,
    # [retval][out]
    IVBSAXAttributes **attributes)

    # [id]
    HRESULT ( STDMETHODCALLTYPE *writeAnnotation )(
    ISchemaIdentityConstraint * This,
    # [in]
    IUnknown *annotationSink,
    # [retval][out]
    VARIANT_BOOL *isWritten)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_selector )(
    ISchemaIdentityConstraint * This,
    # [retval][out]
    BSTR *selector)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_fields )(
    ISchemaIdentityConstraint * This,
    # [retval][out]
    ISchemaStringCollection **fields)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_referencedKey )(
    ISchemaIdentityConstraint * This,
    # [retval][out]
    ISchemaIdentityConstraint **key)

    END_INTERFACE

ISchemaIdentityConstraint: "interface" = None
    CONST_VTBL struct ISchemaIdentityConstraintVtbl *lpVtbl



# #ifdef COBJMACROS


ISchemaIdentityConstraint_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

ISchemaIdentityConstraint_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

ISchemaIdentityConstraint_Release = lambda This: None
(This).lpVtbl . Release(This)


ISchemaIdentityConstraint_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

ISchemaIdentityConstraint_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

ISchemaIdentityConstraint_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

ISchemaIdentityConstraint_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


ISchemaIdentityConstraint_get_name = lambda This,name: None
(This).lpVtbl . get_name(This,name)

ISchemaIdentityConstraint_get_namespaceURI = lambda This,namespaceURI: None
(This).lpVtbl . get_namespaceURI(This,namespaceURI)

ISchemaIdentityConstraint_get_schema = lambda This,schema: None
(This).lpVtbl . get_schema(This,schema)

ISchemaIdentityConstraint_get_id = lambda This,id: None
(This).lpVtbl . get_id(This,id)

ISchemaIdentityConstraint_get_itemType = lambda This,itemType: None
(This).lpVtbl . get_itemType(This,itemType)

ISchemaIdentityConstraint_get_unhandledAttributes = lambda This,attributes: None
(This).lpVtbl . get_unhandledAttributes(This,attributes)

ISchemaIdentityConstraint_writeAnnotation = lambda This,annotationSink,isWritten: None
(This).lpVtbl . writeAnnotation(This,annotationSink,isWritten)


ISchemaIdentityConstraint_get_selector = lambda This,selector: None
(This).lpVtbl . get_selector(This,selector)

ISchemaIdentityConstraint_get_fields = lambda This,fields: None
(This).lpVtbl . get_fields(This,fields)

ISchemaIdentityConstraint_get_referencedKey = lambda This,key: None
(This).lpVtbl . get_referencedKey(This,key)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaIdentityConstraint_get_selector_Proxy(
ISchemaIdentityConstraint * This,
# [retval][out]
BSTR *selector)


def ISchemaIdentityConstraint_get_selector_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaIdentityConstraint_get_fields_Proxy(
ISchemaIdentityConstraint * This,
# [retval][out]
ISchemaStringCollection **fields)


def ISchemaIdentityConstraint_get_fields_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaIdentityConstraint_get_referencedKey_Proxy(
ISchemaIdentityConstraint * This,
# [retval][out]
ISchemaIdentityConstraint **key)


def ISchemaIdentityConstraint_get_referencedKey_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __ISchemaIdentityConstraint_INTERFACE_DEFINED__ */


# #ifndef __ISchemaNotation_INTERFACE_DEFINED__
__ISchemaNotation_INTERFACE_DEFINED__ = True

# interface ISchemaNotation
# [unique][helpstring][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_ISchemaNotation

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(c2f40f4bd79a):
    ISchemaNotation : public ISchemaItem
    # public:  (we are all consenting adults here)
    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_systemIdentifier( /* [retval][out] */ BSTR *uri) = 0

    virtual /* [propget][id] */ HRESULT STDMETHODCALLTYPE get_publicIdentifier( /* [retval][out] */ BSTR *uri) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class ISchemaNotationVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    ISchemaNotation * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_name )(
    ISchemaNotation * This,
    # [retval][out]
    BSTR *name)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_namespaceURI )(
    ISchemaNotation * This,
    # [retval][out]
    BSTR *namespaceURI)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_schema )(
    ISchemaNotation * This,
    # [retval][out]
    ISchema **schema)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_id )(
    ISchemaNotation * This,
    # [retval][out]
    BSTR *id)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_itemType )(
    ISchemaNotation * This,
    # [retval][out]
    SOMITEMTYPE *itemType)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_unhandledAttributes )(
    ISchemaNotation * This,
    # [retval][out]
    IVBSAXAttributes **attributes)

    # [id]
    HRESULT ( STDMETHODCALLTYPE *writeAnnotation )(
    ISchemaNotation * This,
    # [in]
    IUnknown *annotationSink,
    # [retval][out]
    VARIANT_BOOL *isWritten)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_systemIdentifier )(
    ISchemaNotation * This,
    # [retval][out]
    BSTR *uri)

    # [propget][id]
    HRESULT ( STDMETHODCALLTYPE *get_publicIdentifier )(
    ISchemaNotation * This,
    # [retval][out]
    BSTR *uri)

    END_INTERFACE

ISchemaNotation: "interface" = None
    CONST_VTBL struct ISchemaNotationVtbl *lpVtbl



# #ifdef COBJMACROS


ISchemaNotation_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

ISchemaNotation_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

ISchemaNotation_Release = lambda This: None
(This).lpVtbl . Release(This)


ISchemaNotation_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

ISchemaNotation_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

ISchemaNotation_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

ISchemaNotation_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


ISchemaNotation_get_name = lambda This,name: None
(This).lpVtbl . get_name(This,name)

ISchemaNotation_get_namespaceURI = lambda This,namespaceURI: None
(This).lpVtbl . get_namespaceURI(This,namespaceURI)

ISchemaNotation_get_schema = lambda This,schema: None
(This).lpVtbl . get_schema(This,schema)

ISchemaNotation_get_id = lambda This,id: None
(This).lpVtbl . get_id(This,id)

ISchemaNotation_get_itemType = lambda This,itemType: None
(This).lpVtbl . get_itemType(This,itemType)

ISchemaNotation_get_unhandledAttributes = lambda This,attributes: None
(This).lpVtbl . get_unhandledAttributes(This,attributes)

ISchemaNotation_writeAnnotation = lambda This,annotationSink,isWritten: None
(This).lpVtbl . writeAnnotation(This,annotationSink,isWritten)


ISchemaNotation_get_systemIdentifier = lambda This,uri: None
(This).lpVtbl . get_systemIdentifier(This,uri)

ISchemaNotation_get_publicIdentifier = lambda This,uri: None
(This).lpVtbl . get_publicIdentifier(This,uri)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaNotation_get_systemIdentifier_Proxy(
ISchemaNotation * This,
# [retval][out]
BSTR *uri)


def ISchemaNotation_get_systemIdentifier_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [propget][id]
HRESULT STDMETHODCALLTYPE ISchemaNotation_get_publicIdentifier_Proxy(
ISchemaNotation * This,
# [retval][out]
BSTR *uri)


def ISchemaNotation_get_publicIdentifier_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __ISchemaNotation_INTERFACE_DEFINED__ */


# #ifndef __IXMLElementCollection_INTERFACE_DEFINED__
__IXMLElementCollection_INTERFACE_DEFINED__ = True

# interface IXMLElementCollection
# [helpstring][hidden][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_IXMLElementCollection

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(C04FC99C8E):
    IXMLElementCollection : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [id][hidden][restricted][propput] */ HRESULT STDMETHODCALLTYPE put_length( /* [in] */ long v) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_length( /* [out][retval] */ long *p) = 0

    virtual /* [id][hidden][restricted][propget] */ HRESULT STDMETHODCALLTYPE get__newEnum( /* [out][retval] */ IUnknown **ppUnk) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE item( /* [in][optional] */ VARIANT var1, /* [in][optional] */ VARIANT var2, /* [out][retval] */ IDispatch **ppDisp) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLElementCollectionVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IXMLElementCollection * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [id][hidden][restricted][propput]
    HRESULT ( STDMETHODCALLTYPE *put_length )(
    IXMLElementCollection * This,
    # [in]
    long v)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_length )(
    IXMLElementCollection * This,
    # [out][retval]
    long *p)

    # [id][hidden][restricted][propget]
    HRESULT ( STDMETHODCALLTYPE *get__newEnum )(
    IXMLElementCollection * This,
    # [out][retval]
    IUnknown **ppUnk)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *item )(
    IXMLElementCollection * This,
    # [in][optional]
    VARIANT var1,
    # [in][optional]
    VARIANT var2,
    # [out][retval]
    IDispatch **ppDisp)

    END_INTERFACE

IXMLElementCollection: "interface" = None
    CONST_VTBL struct IXMLElementCollectionVtbl *lpVtbl



# #ifdef COBJMACROS


IXMLElementCollection_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLElementCollection_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLElementCollection_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLElementCollection_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IXMLElementCollection_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IXMLElementCollection_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IXMLElementCollection_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IXMLElementCollection_put_length = lambda This,v: None
(This).lpVtbl . put_length(This,v)

IXMLElementCollection_get_length = lambda This,p: None
(This).lpVtbl . get_length(This,p)

IXMLElementCollection_get__newEnum = lambda This,ppUnk: None
(This).lpVtbl . get__newEnum(This,ppUnk)

IXMLElementCollection_item = lambda This,var1,var2,ppDisp: None
(This).lpVtbl . item(This,var1,var2,ppDisp)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [id][hidden][restricted][propput]
HRESULT STDMETHODCALLTYPE IXMLElementCollection_put_length_Proxy(
IXMLElementCollection * This,
# [in]
long v)


def IXMLElementCollection_put_length_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLElementCollection_get_length_Proxy(
IXMLElementCollection * This,
# [out][retval]
long *p)


def IXMLElementCollection_get_length_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id][hidden][restricted][propget]
HRESULT STDMETHODCALLTYPE IXMLElementCollection_get__newEnum_Proxy(
IXMLElementCollection * This,
# [out][retval]
IUnknown **ppUnk)


def IXMLElementCollection_get__newEnum_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLElementCollection_item_Proxy(
IXMLElementCollection * This,
# [in][optional]
VARIANT var1,
# [in][optional]
VARIANT var2,
# [out][retval]
IDispatch **ppDisp)


def IXMLElementCollection_item_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXMLElementCollection_INTERFACE_DEFINED__ */


# #ifndef __IXMLDocument_INTERFACE_DEFINED__
__IXMLDocument_INTERFACE_DEFINED__ = True

# interface IXMLDocument
# [helpstring][hidden][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_IXMLDocument

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(F49916B):
    IXMLDocument : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_root( /* [out][retval] */ IXMLElement **p) = 0

    virtual /* [id][hidden][restricted][propget] */ HRESULT STDMETHODCALLTYPE get_fileSize( /* [out][retval] */ BSTR *p) = 0

    virtual /* [id][hidden][restricted][propget] */ HRESULT STDMETHODCALLTYPE get_fileModifiedDate( /* [out][retval] */ BSTR *p) = 0

    virtual /* [id][hidden][restricted][propget] */ HRESULT STDMETHODCALLTYPE get_fileUpdatedDate( /* [out][retval] */ BSTR *p) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_URL( /* [out][retval] */ BSTR *p) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_URL( /* [in] */ BSTR p) = 0

    virtual /* [id][hidden][restricted][propget] */ HRESULT STDMETHODCALLTYPE get_mimeType( /* [out][retval] */ BSTR *p) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_readyState( /* [out][retval] */ long *pl) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_charset( /* [out][retval] */ BSTR *p) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_charset( /* [in] */ BSTR p) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_version( /* [out][retval] */ BSTR *p) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_doctype( /* [out][retval] */ BSTR *p) = 0

    virtual /* [id][hidden][restricted][propget] */ HRESULT STDMETHODCALLTYPE get_dtdURL( /* [out][retval] */ BSTR *p) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE createElement( /* [in] */ VARIANT vType, /* [in][optional] */ VARIANT var1, /* [out][retval] */ IXMLElement **ppElem) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLDocumentVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IXMLDocument * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_root )(
    IXMLDocument * This,
    # [out][retval]
    IXMLElement **p)

    # [id][hidden][restricted][propget]
    HRESULT ( STDMETHODCALLTYPE *get_fileSize )(
    IXMLDocument * This,
    # [out][retval]
    BSTR *p)

    # [id][hidden][restricted][propget]
    HRESULT ( STDMETHODCALLTYPE *get_fileModifiedDate )(
    IXMLDocument * This,
    # [out][retval]
    BSTR *p)

    # [id][hidden][restricted][propget]
    HRESULT ( STDMETHODCALLTYPE *get_fileUpdatedDate )(
    IXMLDocument * This,
    # [out][retval]
    BSTR *p)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_URL )(
    IXMLDocument * This,
    # [out][retval]
    BSTR *p)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_URL )(
    IXMLDocument * This,
    # [in]
    BSTR p)

    # [id][hidden][restricted][propget]
    HRESULT ( STDMETHODCALLTYPE *get_mimeType )(
    IXMLDocument * This,
    # [out][retval]
    BSTR *p)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_readyState )(
    IXMLDocument * This,
    # [out][retval]
    long *pl)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_charset )(
    IXMLDocument * This,
    # [out][retval]
    BSTR *p)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_charset )(
    IXMLDocument * This,
    # [in]
    BSTR p)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_version )(
    IXMLDocument * This,
    # [out][retval]
    BSTR *p)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_doctype )(
    IXMLDocument * This,
    # [out][retval]
    BSTR *p)

    # [id][hidden][restricted][propget]
    HRESULT ( STDMETHODCALLTYPE *get_dtdURL )(
    IXMLDocument * This,
    # [out][retval]
    BSTR *p)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *createElement )(
    IXMLDocument * This,
    # [in]
    VARIANT vType,
    # [in][optional]
    VARIANT var1,
    # [out][retval]
    IXMLElement **ppElem)

    END_INTERFACE

IXMLDocument: "interface" = None
    CONST_VTBL struct IXMLDocumentVtbl *lpVtbl



# #ifdef COBJMACROS


IXMLDocument_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLDocument_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLDocument_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLDocument_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IXMLDocument_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IXMLDocument_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IXMLDocument_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IXMLDocument_get_root = lambda This,p: None
(This).lpVtbl . get_root(This,p)

IXMLDocument_get_fileSize = lambda This,p: None
(This).lpVtbl . get_fileSize(This,p)

IXMLDocument_get_fileModifiedDate = lambda This,p: None
(This).lpVtbl . get_fileModifiedDate(This,p)

IXMLDocument_get_fileUpdatedDate = lambda This,p: None
(This).lpVtbl . get_fileUpdatedDate(This,p)

IXMLDocument_get_URL = lambda This,p: None
(This).lpVtbl . get_URL(This,p)

IXMLDocument_put_URL = lambda This,p: None
(This).lpVtbl . put_URL(This,p)

IXMLDocument_get_mimeType = lambda This,p: None
(This).lpVtbl . get_mimeType(This,p)

IXMLDocument_get_readyState = lambda This,pl: None
(This).lpVtbl . get_readyState(This,pl)

IXMLDocument_get_charset = lambda This,p: None
(This).lpVtbl . get_charset(This,p)

IXMLDocument_put_charset = lambda This,p: None
(This).lpVtbl . put_charset(This,p)

IXMLDocument_get_version = lambda This,p: None
(This).lpVtbl . get_version(This,p)

IXMLDocument_get_doctype = lambda This,p: None
(This).lpVtbl . get_doctype(This,p)

IXMLDocument_get_dtdURL = lambda This,p: None
(This).lpVtbl . get_dtdURL(This,p)

IXMLDocument_createElement = lambda This,vType,var1,ppElem: None
(This).lpVtbl . createElement(This,vType,var1,ppElem)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDocument_get_root_Proxy(
IXMLDocument * This,
# [out][retval]
IXMLElement **p)


def IXMLDocument_get_root_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id][hidden][restricted][propget]
HRESULT STDMETHODCALLTYPE IXMLDocument_get_fileSize_Proxy(
IXMLDocument * This,
# [out][retval]
BSTR *p)


def IXMLDocument_get_fileSize_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id][hidden][restricted][propget]
HRESULT STDMETHODCALLTYPE IXMLDocument_get_fileModifiedDate_Proxy(
IXMLDocument * This,
# [out][retval]
BSTR *p)


def IXMLDocument_get_fileModifiedDate_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id][hidden][restricted][propget]
HRESULT STDMETHODCALLTYPE IXMLDocument_get_fileUpdatedDate_Proxy(
IXMLDocument * This,
# [out][retval]
BSTR *p)


def IXMLDocument_get_fileUpdatedDate_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDocument_get_URL_Proxy(
IXMLDocument * This,
# [out][retval]
BSTR *p)


def IXMLDocument_get_URL_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IXMLDocument_put_URL_Proxy(
IXMLDocument * This,
# [in]
BSTR p)


def IXMLDocument_put_URL_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id][hidden][restricted][propget]
HRESULT STDMETHODCALLTYPE IXMLDocument_get_mimeType_Proxy(
IXMLDocument * This,
# [out][retval]
BSTR *p)


def IXMLDocument_get_mimeType_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDocument_get_readyState_Proxy(
IXMLDocument * This,
# [out][retval]
long *pl)


def IXMLDocument_get_readyState_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDocument_get_charset_Proxy(
IXMLDocument * This,
# [out][retval]
BSTR *p)


def IXMLDocument_get_charset_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IXMLDocument_put_charset_Proxy(
IXMLDocument * This,
# [in]
BSTR p)


def IXMLDocument_put_charset_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDocument_get_version_Proxy(
IXMLDocument * This,
# [out][retval]
BSTR *p)


def IXMLDocument_get_version_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDocument_get_doctype_Proxy(
IXMLDocument * This,
# [out][retval]
BSTR *p)


def IXMLDocument_get_doctype_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id][hidden][restricted][propget]
HRESULT STDMETHODCALLTYPE IXMLDocument_get_dtdURL_Proxy(
IXMLDocument * This,
# [out][retval]
BSTR *p)


def IXMLDocument_get_dtdURL_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDocument_createElement_Proxy(
IXMLDocument * This,
# [in]
VARIANT vType,
# [in][optional]
VARIANT var1,
# [out][retval]
IXMLElement **ppElem)


def IXMLDocument_createElement_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXMLDocument_INTERFACE_DEFINED__ */


# #ifndef __IXMLDocument2_INTERFACE_DEFINED__
__IXMLDocument2_INTERFACE_DEFINED__ = True

# interface IXMLDocument2
# [hidden][uuid][object][local]


EXTERN_C const IID IID_IXMLDocument2

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(C04FD915A9):
    IXMLDocument2 : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_root( /* [out][retval] */ IXMLElement2 **p) = 0

    virtual /* [id][hidden][restricted][propget] */ HRESULT STDMETHODCALLTYPE get_fileSize( /* [out][retval] */ BSTR *p) = 0

    virtual /* [id][hidden][restricted][propget] */ HRESULT STDMETHODCALLTYPE get_fileModifiedDate( /* [out][retval] */ BSTR *p) = 0

    virtual /* [id][hidden][restricted][propget] */ HRESULT STDMETHODCALLTYPE get_fileUpdatedDate( /* [out][retval] */ BSTR *p) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_URL( /* [out][retval] */ BSTR *p) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_URL( /* [in] */ BSTR p) = 0

    virtual /* [id][hidden][restricted][propget] */ HRESULT STDMETHODCALLTYPE get_mimeType( /* [out][retval] */ BSTR *p) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_readyState( /* [out][retval] */ long *pl) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_charset( /* [out][retval] */ BSTR *p) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_charset( /* [in] */ BSTR p) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_version( /* [out][retval] */ BSTR *p) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_doctype( /* [out][retval] */ BSTR *p) = 0

    virtual /* [id][hidden][restricted][propget] */ HRESULT STDMETHODCALLTYPE get_dtdURL( /* [out][retval] */ BSTR *p) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE createElement( /* [in] */ VARIANT vType, /* [in][optional] */ VARIANT var1, /* [out][retval] */ IXMLElement2 **ppElem) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_async( /* [out][retval] */ VARIANT_BOOL *pf) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_async( /* [in] */ VARIANT_BOOL f) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLDocument2Vtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IXMLDocument2 * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_root )(
    IXMLDocument2 * This,
    # [out][retval]
    IXMLElement2 **p)

    # [id][hidden][restricted][propget]
    HRESULT ( STDMETHODCALLTYPE *get_fileSize )(
    IXMLDocument2 * This,
    # [out][retval]
    BSTR *p)

    # [id][hidden][restricted][propget]
    HRESULT ( STDMETHODCALLTYPE *get_fileModifiedDate )(
    IXMLDocument2 * This,
    # [out][retval]
    BSTR *p)

    # [id][hidden][restricted][propget]
    HRESULT ( STDMETHODCALLTYPE *get_fileUpdatedDate )(
    IXMLDocument2 * This,
    # [out][retval]
    BSTR *p)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_URL )(
    IXMLDocument2 * This,
    # [out][retval]
    BSTR *p)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_URL )(
    IXMLDocument2 * This,
    # [in]
    BSTR p)

    # [id][hidden][restricted][propget]
    HRESULT ( STDMETHODCALLTYPE *get_mimeType )(
    IXMLDocument2 * This,
    # [out][retval]
    BSTR *p)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_readyState )(
    IXMLDocument2 * This,
    # [out][retval]
    long *pl)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_charset )(
    IXMLDocument2 * This,
    # [out][retval]
    BSTR *p)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_charset )(
    IXMLDocument2 * This,
    # [in]
    BSTR p)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_version )(
    IXMLDocument2 * This,
    # [out][retval]
    BSTR *p)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_doctype )(
    IXMLDocument2 * This,
    # [out][retval]
    BSTR *p)

    # [id][hidden][restricted][propget]
    HRESULT ( STDMETHODCALLTYPE *get_dtdURL )(
    IXMLDocument2 * This,
    # [out][retval]
    BSTR *p)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *createElement )(
    IXMLDocument2 * This,
    # [in]
    VARIANT vType,
    # [in][optional]
    VARIANT var1,
    # [out][retval]
    IXMLElement2 **ppElem)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_async )(
    IXMLDocument2 * This,
    # [out][retval]
    VARIANT_BOOL *pf)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_async )(
    IXMLDocument2 * This,
    # [in]
    VARIANT_BOOL f)

    END_INTERFACE

IXMLDocument2: "interface" = None
    CONST_VTBL struct IXMLDocument2Vtbl *lpVtbl



# #ifdef COBJMACROS


IXMLDocument2_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLDocument2_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLDocument2_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLDocument2_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IXMLDocument2_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IXMLDocument2_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IXMLDocument2_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IXMLDocument2_get_root = lambda This,p: None
(This).lpVtbl . get_root(This,p)

IXMLDocument2_get_fileSize = lambda This,p: None
(This).lpVtbl . get_fileSize(This,p)

IXMLDocument2_get_fileModifiedDate = lambda This,p: None
(This).lpVtbl . get_fileModifiedDate(This,p)

IXMLDocument2_get_fileUpdatedDate = lambda This,p: None
(This).lpVtbl . get_fileUpdatedDate(This,p)

IXMLDocument2_get_URL = lambda This,p: None
(This).lpVtbl . get_URL(This,p)

IXMLDocument2_put_URL = lambda This,p: None
(This).lpVtbl . put_URL(This,p)

IXMLDocument2_get_mimeType = lambda This,p: None
(This).lpVtbl . get_mimeType(This,p)

IXMLDocument2_get_readyState = lambda This,pl: None
(This).lpVtbl . get_readyState(This,pl)

IXMLDocument2_get_charset = lambda This,p: None
(This).lpVtbl . get_charset(This,p)

IXMLDocument2_put_charset = lambda This,p: None
(This).lpVtbl . put_charset(This,p)

IXMLDocument2_get_version = lambda This,p: None
(This).lpVtbl . get_version(This,p)

IXMLDocument2_get_doctype = lambda This,p: None
(This).lpVtbl . get_doctype(This,p)

IXMLDocument2_get_dtdURL = lambda This,p: None
(This).lpVtbl . get_dtdURL(This,p)

IXMLDocument2_createElement = lambda This,vType,var1,ppElem: None
(This).lpVtbl . createElement(This,vType,var1,ppElem)

IXMLDocument2_get_async = lambda This,pf: None
(This).lpVtbl . get_async(This,pf)

IXMLDocument2_put_async = lambda This,f: None
(This).lpVtbl . put_async(This,f)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDocument2_get_root_Proxy(
IXMLDocument2 * This,
# [out][retval]
IXMLElement2 **p)


def IXMLDocument2_get_root_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id][hidden][restricted][propget]
HRESULT STDMETHODCALLTYPE IXMLDocument2_get_fileSize_Proxy(
IXMLDocument2 * This,
# [out][retval]
BSTR *p)


def IXMLDocument2_get_fileSize_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id][hidden][restricted][propget]
HRESULT STDMETHODCALLTYPE IXMLDocument2_get_fileModifiedDate_Proxy(
IXMLDocument2 * This,
# [out][retval]
BSTR *p)


def IXMLDocument2_get_fileModifiedDate_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id][hidden][restricted][propget]
HRESULT STDMETHODCALLTYPE IXMLDocument2_get_fileUpdatedDate_Proxy(
IXMLDocument2 * This,
# [out][retval]
BSTR *p)


def IXMLDocument2_get_fileUpdatedDate_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDocument2_get_URL_Proxy(
IXMLDocument2 * This,
# [out][retval]
BSTR *p)


def IXMLDocument2_get_URL_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IXMLDocument2_put_URL_Proxy(
IXMLDocument2 * This,
# [in]
BSTR p)


def IXMLDocument2_put_URL_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id][hidden][restricted][propget]
HRESULT STDMETHODCALLTYPE IXMLDocument2_get_mimeType_Proxy(
IXMLDocument2 * This,
# [out][retval]
BSTR *p)


def IXMLDocument2_get_mimeType_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDocument2_get_readyState_Proxy(
IXMLDocument2 * This,
# [out][retval]
long *pl)


def IXMLDocument2_get_readyState_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDocument2_get_charset_Proxy(
IXMLDocument2 * This,
# [out][retval]
BSTR *p)


def IXMLDocument2_get_charset_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IXMLDocument2_put_charset_Proxy(
IXMLDocument2 * This,
# [in]
BSTR p)


def IXMLDocument2_put_charset_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDocument2_get_version_Proxy(
IXMLDocument2 * This,
# [out][retval]
BSTR *p)


def IXMLDocument2_get_version_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDocument2_get_doctype_Proxy(
IXMLDocument2 * This,
# [out][retval]
BSTR *p)


def IXMLDocument2_get_doctype_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id][hidden][restricted][propget]
HRESULT STDMETHODCALLTYPE IXMLDocument2_get_dtdURL_Proxy(
IXMLDocument2 * This,
# [out][retval]
BSTR *p)


def IXMLDocument2_get_dtdURL_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDocument2_createElement_Proxy(
IXMLDocument2 * This,
# [in]
VARIANT vType,
# [in][optional]
VARIANT var1,
# [out][retval]
IXMLElement2 **ppElem)


def IXMLDocument2_createElement_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDocument2_get_async_Proxy(
IXMLDocument2 * This,
# [out][retval]
VARIANT_BOOL *pf)


def IXMLDocument2_get_async_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IXMLDocument2_put_async_Proxy(
IXMLDocument2 * This,
# [in]
VARIANT_BOOL f)


def IXMLDocument2_put_async_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXMLDocument2_INTERFACE_DEFINED__ */


# #ifndef __IXMLElement_INTERFACE_DEFINED__
__IXMLElement_INTERFACE_DEFINED__ = True

# interface IXMLElement
# [helpstring][hidden][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_IXMLElement

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(C04FC99C8E):
    IXMLElement : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_tagName( /* [out][retval] */ BSTR *p) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_tagName( /* [in] */ BSTR p) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_parent( /* [out][retval] */ IXMLElement **ppParent) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE setAttribute( /* [in] */ BSTR strPropertyName, /* [in] */ VARIANT PropertyValue) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE getAttribute( /* [in] */ BSTR strPropertyName, /* [out][retval] */ VARIANT *PropertyValue) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE removeAttribute( /* [in] */ BSTR strPropertyName) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_children( /* [out][retval] */ IXMLElementCollection **pp) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_type( /* [out][retval] */ long *plType) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_text( /* [out][retval] */ BSTR *p) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_text( /* [in] */ BSTR p) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE addChild( /* [in] */ IXMLElement *pChildElem, long lIndex, long lReserved) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE removeChild( /* [in] */ IXMLElement *pChildElem) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLElementVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IXMLElement * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_tagName )(
    IXMLElement * This,
    # [out][retval]
    BSTR *p)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_tagName )(
    IXMLElement * This,
    # [in]
    BSTR p)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parent )(
    IXMLElement * This,
    # [out][retval]
    IXMLElement **ppParent)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *setAttribute )(
    IXMLElement * This,
    # [in]
    BSTR strPropertyName,
    # [in]
    VARIANT PropertyValue)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *getAttribute )(
    IXMLElement * This,
    # [in]
    BSTR strPropertyName,
    # [out][retval]
    VARIANT *PropertyValue)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *removeAttribute )(
    IXMLElement * This,
    # [in]
    BSTR strPropertyName)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_children )(
    IXMLElement * This,
    # [out][retval]
    IXMLElementCollection **pp)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_type )(
    IXMLElement * This,
    # [out][retval]
    long *plType)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_text )(
    IXMLElement * This,
    # [out][retval]
    BSTR *p)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_text )(
    IXMLElement * This,
    # [in]
    BSTR p)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *addChild )(
    IXMLElement * This,
    # [in]
    IXMLElement *pChildElem,
    long lIndex,
    long lReserved)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *removeChild )(
    IXMLElement * This,
    # [in]
    IXMLElement *pChildElem)

    END_INTERFACE

IXMLElement: "interface" = None
    CONST_VTBL struct IXMLElementVtbl *lpVtbl



# #ifdef COBJMACROS


IXMLElement_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLElement_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLElement_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLElement_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IXMLElement_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IXMLElement_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IXMLElement_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IXMLElement_get_tagName = lambda This,p: None
(This).lpVtbl . get_tagName(This,p)

IXMLElement_put_tagName = lambda This,p: None
(This).lpVtbl . put_tagName(This,p)

IXMLElement_get_parent = lambda This,ppParent: None
(This).lpVtbl . get_parent(This,ppParent)

IXMLElement_setAttribute = lambda This,strPropertyName,PropertyValue: None
(This).lpVtbl . setAttribute(This,strPropertyName,PropertyValue)

IXMLElement_getAttribute = lambda This,strPropertyName,PropertyValue: None
(This).lpVtbl . getAttribute(This,strPropertyName,PropertyValue)

IXMLElement_removeAttribute = lambda This,strPropertyName: None
(This).lpVtbl . removeAttribute(This,strPropertyName)

IXMLElement_get_children = lambda This,pp: None
(This).lpVtbl . get_children(This,pp)

IXMLElement_get_type = lambda This,plType: None
(This).lpVtbl . get_type(This,plType)

IXMLElement_get_text = lambda This,p: None
(This).lpVtbl . get_text(This,p)

IXMLElement_put_text = lambda This,p: None
(This).lpVtbl . put_text(This,p)

IXMLElement_addChild = lambda This,pChildElem,lIndex,lReserved: None
(This).lpVtbl . addChild(This,pChildElem,lIndex,lReserved)

IXMLElement_removeChild = lambda This,pChildElem: None
(This).lpVtbl . removeChild(This,pChildElem)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLElement_get_tagName_Proxy(
IXMLElement * This,
# [out][retval]
BSTR *p)


def IXMLElement_get_tagName_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IXMLElement_put_tagName_Proxy(
IXMLElement * This,
# [in]
BSTR p)


def IXMLElement_put_tagName_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLElement_get_parent_Proxy(
IXMLElement * This,
# [out][retval]
IXMLElement **ppParent)


def IXMLElement_get_parent_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLElement_setAttribute_Proxy(
IXMLElement * This,
# [in]
BSTR strPropertyName,
# [in]
VARIANT PropertyValue)


def IXMLElement_setAttribute_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLElement_getAttribute_Proxy(
IXMLElement * This,
# [in]
BSTR strPropertyName,
# [out][retval]
VARIANT *PropertyValue)


def IXMLElement_getAttribute_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLElement_removeAttribute_Proxy(
IXMLElement * This,
# [in]
BSTR strPropertyName)


def IXMLElement_removeAttribute_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLElement_get_children_Proxy(
IXMLElement * This,
# [out][retval]
IXMLElementCollection **pp)


def IXMLElement_get_children_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLElement_get_type_Proxy(
IXMLElement * This,
# [out][retval]
long *plType)


def IXMLElement_get_type_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLElement_get_text_Proxy(
IXMLElement * This,
# [out][retval]
BSTR *p)


def IXMLElement_get_text_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IXMLElement_put_text_Proxy(
IXMLElement * This,
# [in]
BSTR p)


def IXMLElement_put_text_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLElement_addChild_Proxy(
IXMLElement * This,
# [in]
IXMLElement *pChildElem,
long lIndex,
long lReserved)


def IXMLElement_addChild_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLElement_removeChild_Proxy(
IXMLElement * This,
# [in]
IXMLElement *pChildElem)


def IXMLElement_removeChild_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXMLElement_INTERFACE_DEFINED__ */


# #ifndef __IXMLElement2_INTERFACE_DEFINED__
__IXMLElement2_INTERFACE_DEFINED__ = True

# interface IXMLElement2
# [helpstring][hidden][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_IXMLElement2

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(C04FD915A9):
    IXMLElement2 : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_tagName( /* [out][retval] */ BSTR *p) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_tagName( /* [in] */ BSTR p) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_parent( /* [out][retval] */ IXMLElement2 **ppParent) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE setAttribute( /* [in] */ BSTR strPropertyName, /* [in] */ VARIANT PropertyValue) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE getAttribute( /* [in] */ BSTR strPropertyName, /* [out][retval] */ VARIANT *PropertyValue) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE removeAttribute( /* [in] */ BSTR strPropertyName) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_children( /* [out][retval] */ IXMLElementCollection **pp) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_type( /* [out][retval] */ long *plType) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_text( /* [out][retval] */ BSTR *p) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_text( /* [in] */ BSTR p) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE addChild( /* [in] */ IXMLElement2 *pChildElem, long lIndex, long lReserved) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE removeChild( /* [in] */ IXMLElement2 *pChildElem) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_attributes( /* [out][retval] */ IXMLElementCollection **pp) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLElement2Vtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IXMLElement2 * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_tagName )(
    IXMLElement2 * This,
    # [out][retval]
    BSTR *p)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_tagName )(
    IXMLElement2 * This,
    # [in]
    BSTR p)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_parent )(
    IXMLElement2 * This,
    # [out][retval]
    IXMLElement2 **ppParent)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *setAttribute )(
    IXMLElement2 * This,
    # [in]
    BSTR strPropertyName,
    # [in]
    VARIANT PropertyValue)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *getAttribute )(
    IXMLElement2 * This,
    # [in]
    BSTR strPropertyName,
    # [out][retval]
    VARIANT *PropertyValue)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *removeAttribute )(
    IXMLElement2 * This,
    # [in]
    BSTR strPropertyName)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_children )(
    IXMLElement2 * This,
    # [out][retval]
    IXMLElementCollection **pp)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_type )(
    IXMLElement2 * This,
    # [out][retval]
    long *plType)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_text )(
    IXMLElement2 * This,
    # [out][retval]
    BSTR *p)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_text )(
    IXMLElement2 * This,
    # [in]
    BSTR p)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *addChild )(
    IXMLElement2 * This,
    # [in]
    IXMLElement2 *pChildElem,
    long lIndex,
    long lReserved)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *removeChild )(
    IXMLElement2 * This,
    # [in]
    IXMLElement2 *pChildElem)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_attributes )(
    IXMLElement2 * This,
    # [out][retval]
    IXMLElementCollection **pp)

    END_INTERFACE

IXMLElement2: "interface" = None
    CONST_VTBL struct IXMLElement2Vtbl *lpVtbl



# #ifdef COBJMACROS


IXMLElement2_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLElement2_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLElement2_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLElement2_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IXMLElement2_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IXMLElement2_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IXMLElement2_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IXMLElement2_get_tagName = lambda This,p: None
(This).lpVtbl . get_tagName(This,p)

IXMLElement2_put_tagName = lambda This,p: None
(This).lpVtbl . put_tagName(This,p)

IXMLElement2_get_parent = lambda This,ppParent: None
(This).lpVtbl . get_parent(This,ppParent)

IXMLElement2_setAttribute = lambda This,strPropertyName,PropertyValue: None
(This).lpVtbl . setAttribute(This,strPropertyName,PropertyValue)

IXMLElement2_getAttribute = lambda This,strPropertyName,PropertyValue: None
(This).lpVtbl . getAttribute(This,strPropertyName,PropertyValue)

IXMLElement2_removeAttribute = lambda This,strPropertyName: None
(This).lpVtbl . removeAttribute(This,strPropertyName)

IXMLElement2_get_children = lambda This,pp: None
(This).lpVtbl . get_children(This,pp)

IXMLElement2_get_type = lambda This,plType: None
(This).lpVtbl . get_type(This,plType)

IXMLElement2_get_text = lambda This,p: None
(This).lpVtbl . get_text(This,p)

IXMLElement2_put_text = lambda This,p: None
(This).lpVtbl . put_text(This,p)

IXMLElement2_addChild = lambda This,pChildElem,lIndex,lReserved: None
(This).lpVtbl . addChild(This,pChildElem,lIndex,lReserved)

IXMLElement2_removeChild = lambda This,pChildElem: None
(This).lpVtbl . removeChild(This,pChildElem)

IXMLElement2_get_attributes = lambda This,pp: None
(This).lpVtbl . get_attributes(This,pp)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLElement2_get_tagName_Proxy(
IXMLElement2 * This,
# [out][retval]
BSTR *p)


def IXMLElement2_get_tagName_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IXMLElement2_put_tagName_Proxy(
IXMLElement2 * This,
# [in]
BSTR p)


def IXMLElement2_put_tagName_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLElement2_get_parent_Proxy(
IXMLElement2 * This,
# [out][retval]
IXMLElement2 **ppParent)


def IXMLElement2_get_parent_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLElement2_setAttribute_Proxy(
IXMLElement2 * This,
# [in]
BSTR strPropertyName,
# [in]
VARIANT PropertyValue)


def IXMLElement2_setAttribute_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLElement2_getAttribute_Proxy(
IXMLElement2 * This,
# [in]
BSTR strPropertyName,
# [out][retval]
VARIANT *PropertyValue)


def IXMLElement2_getAttribute_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLElement2_removeAttribute_Proxy(
IXMLElement2 * This,
# [in]
BSTR strPropertyName)


def IXMLElement2_removeAttribute_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLElement2_get_children_Proxy(
IXMLElement2 * This,
# [out][retval]
IXMLElementCollection **pp)


def IXMLElement2_get_children_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLElement2_get_type_Proxy(
IXMLElement2 * This,
# [out][retval]
long *plType)


def IXMLElement2_get_type_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLElement2_get_text_Proxy(
IXMLElement2 * This,
# [out][retval]
BSTR *p)


def IXMLElement2_get_text_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IXMLElement2_put_text_Proxy(
IXMLElement2 * This,
# [in]
BSTR p)


def IXMLElement2_put_text_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLElement2_addChild_Proxy(
IXMLElement2 * This,
# [in]
IXMLElement2 *pChildElem,
long lIndex,
long lReserved)


def IXMLElement2_addChild_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLElement2_removeChild_Proxy(
IXMLElement2 * This,
# [in]
IXMLElement2 *pChildElem)


def IXMLElement2_removeChild_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLElement2_get_attributes_Proxy(
IXMLElement2 * This,
# [out][retval]
IXMLElementCollection **pp)


def IXMLElement2_get_attributes_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXMLElement2_INTERFACE_DEFINED__ */


# #ifndef __IXMLAttribute_INTERFACE_DEFINED__
__IXMLAttribute_INTERFACE_DEFINED__ = True

# interface IXMLAttribute
# [helpstring][hidden][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_IXMLAttribute

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(C04FB92596):
    IXMLAttribute : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_name( /* [out][retval] */ BSTR *n) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_value( /* [out][retval] */ BSTR *v) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLAttributeVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IXMLAttribute * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_name )(
    IXMLAttribute * This,
    # [out][retval]
    BSTR *n)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_value )(
    IXMLAttribute * This,
    # [out][retval]
    BSTR *v)

    END_INTERFACE

IXMLAttribute: "interface" = None
    CONST_VTBL struct IXMLAttributeVtbl *lpVtbl



# #ifdef COBJMACROS


IXMLAttribute_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLAttribute_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLAttribute_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLAttribute_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IXMLAttribute_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IXMLAttribute_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IXMLAttribute_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IXMLAttribute_get_name = lambda This,n: None
(This).lpVtbl . get_name(This,n)

IXMLAttribute_get_value = lambda This,v: None
(This).lpVtbl . get_value(This,v)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLAttribute_get_name_Proxy(
IXMLAttribute * This,
# [out][retval]
BSTR *n)


def IXMLAttribute_get_name_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLAttribute_get_value_Proxy(
IXMLAttribute * This,
# [out][retval]
BSTR *v)


def IXMLAttribute_get_value_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXMLAttribute_INTERFACE_DEFINED__ */


# #ifndef __IXMLError_INTERFACE_DEFINED__
__IXMLError_INTERFACE_DEFINED__ = True

# interface IXMLError
# [helpstring][hidden][uuid][object][local]


EXTERN_C const IID IID_IXMLError

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(C04FC99C8E):
    IXMLError : public IUnknown
    # public:  (we are all consenting adults here)
    virtual HRESULT STDMETHODCALLTYPE GetErrorInfo( XML_ERROR *pErrorReturn) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLErrorVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pErrorReturn): ...

    END_INTERFACE

IXMLError: "interface" = None
    CONST_VTBL struct IXMLErrorVtbl *lpVtbl



# #ifdef COBJMACROS


IXMLError_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLError_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLError_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLError_GetErrorInfo = lambda This,pErrorReturn: None
(This).lpVtbl . GetErrorInfo(This,pErrorReturn)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



def IXMLError_GetErrorInfo_Proxy(This, pErrorReturn) -> "HRESULT STDMETHODCALLTYPE": ...


def IXMLError_GetErrorInfo_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXMLError_INTERFACE_DEFINED__ */


# #ifndef __IXMLDOMSelection_INTERFACE_DEFINED__
__IXMLDOMSelection_INTERFACE_DEFINED__ = True

# interface IXMLDOMSelection
# [unique][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_IXMLDOMSelection

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(A47150D3A0E):
    IXMLDOMSelection : public IXMLDOMNodeList
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_expr( /* [retval][out] */ BSTR *expression) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_expr( /* [in] */ BSTR expression) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_context( /* [retval][out] */ IXMLDOMNode **ppNode) = 0

    virtual /* [helpstring][id][propputref] */ HRESULT STDMETHODCALLTYPE putref_context( /* [in] */ IXMLDOMNode *pNode) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE peekNode( /* [retval][out] */ IXMLDOMNode **ppNode) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE matches( /* [in] */ IXMLDOMNode *pNode, /* [retval][out] */ IXMLDOMNode **ppNode) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE removeNext( /* [retval][out] */ IXMLDOMNode **ppNode) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE removeAll( void) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE clone( /* [retval][out] */ IXMLDOMSelection **ppNode) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE getProperty( /* [in] */ BSTR name, /* [retval][out] */ VARIANT *value) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE setProperty( /* [in] */ BSTR name, /* [in] */ VARIANT value) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLDOMSelectionVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IXMLDOMSelection * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_item )(
    IXMLDOMSelection * This,
    # [in]
    long index,
    # [retval][out]
    IXMLDOMNode **listItem)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_length )(
    IXMLDOMSelection * This,
    # [retval][out]
    long *listLength)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *nextNode )(
    IXMLDOMSelection * This,
    # [retval][out]
    IXMLDOMNode **nextItem)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *reset )(
    IXMLDOMSelection * This)

    # [id][hidden][restricted][propget]
    HRESULT ( STDMETHODCALLTYPE *get__newEnum )(
    IXMLDOMSelection * This,
    # [out][retval]
    IUnknown **ppUnk)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_expr )(
    IXMLDOMSelection * This,
    # [retval][out]
    BSTR *expression)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_expr )(
    IXMLDOMSelection * This,
    # [in]
    BSTR expression)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_context )(
    IXMLDOMSelection * This,
    # [retval][out]
    IXMLDOMNode **ppNode)

    # [helpstring][id][propputref]
    HRESULT ( STDMETHODCALLTYPE *putref_context )(
    IXMLDOMSelection * This,
    # [in]
    IXMLDOMNode *pNode)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *peekNode )(
    IXMLDOMSelection * This,
    # [retval][out]
    IXMLDOMNode **ppNode)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *matches )(
    IXMLDOMSelection * This,
    # [in]
    IXMLDOMNode *pNode,
    # [retval][out]
    IXMLDOMNode **ppNode)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *removeNext )(
    IXMLDOMSelection * This,
    # [retval][out]
    IXMLDOMNode **ppNode)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *removeAll )(
    IXMLDOMSelection * This)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *clone )(
    IXMLDOMSelection * This,
    # [retval][out]
    IXMLDOMSelection **ppNode)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *getProperty )(
    IXMLDOMSelection * This,
    # [in]
    BSTR name,
    # [retval][out]
    VARIANT *value)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *setProperty )(
    IXMLDOMSelection * This,
    # [in]
    BSTR name,
    # [in]
    VARIANT value)

    END_INTERFACE

IXMLDOMSelection: "interface" = None
    CONST_VTBL struct IXMLDOMSelectionVtbl *lpVtbl



# #ifdef COBJMACROS


IXMLDOMSelection_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLDOMSelection_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLDOMSelection_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLDOMSelection_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IXMLDOMSelection_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IXMLDOMSelection_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IXMLDOMSelection_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IXMLDOMSelection_get_item = lambda This,index,listItem: None
(This).lpVtbl . get_item(This,index,listItem)

IXMLDOMSelection_get_length = lambda This,listLength: None
(This).lpVtbl . get_length(This,listLength)

IXMLDOMSelection_nextNode = lambda This,nextItem: None
(This).lpVtbl . nextNode(This,nextItem)

IXMLDOMSelection_reset = lambda This: None
(This).lpVtbl . reset(This)

IXMLDOMSelection_get__newEnum = lambda This,ppUnk: None
(This).lpVtbl . get__newEnum(This,ppUnk)


IXMLDOMSelection_get_expr = lambda This,expression: None
(This).lpVtbl . get_expr(This,expression)

IXMLDOMSelection_put_expr = lambda This,expression: None
(This).lpVtbl . put_expr(This,expression)

IXMLDOMSelection_get_context = lambda This,ppNode: None
(This).lpVtbl . get_context(This,ppNode)

IXMLDOMSelection_putref_context = lambda This,pNode: None
(This).lpVtbl . putref_context(This,pNode)

IXMLDOMSelection_peekNode = lambda This,ppNode: None
(This).lpVtbl . peekNode(This,ppNode)

IXMLDOMSelection_matches = lambda This,pNode,ppNode: None
(This).lpVtbl . matches(This,pNode,ppNode)

IXMLDOMSelection_removeNext = lambda This,ppNode: None
(This).lpVtbl . removeNext(This,ppNode)

IXMLDOMSelection_removeAll = lambda This: None
(This).lpVtbl . removeAll(This)

IXMLDOMSelection_clone = lambda This,ppNode: None
(This).lpVtbl . clone(This,ppNode)

IXMLDOMSelection_getProperty = lambda This,name,value: None
(This).lpVtbl . getProperty(This,name,value)

IXMLDOMSelection_setProperty = lambda This,name,value: None
(This).lpVtbl . setProperty(This,name,value)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMSelection_get_expr_Proxy(
IXMLDOMSelection * This,
# [retval][out]
BSTR *expression)


def IXMLDOMSelection_get_expr_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IXMLDOMSelection_put_expr_Proxy(
IXMLDOMSelection * This,
# [in]
BSTR expression)


def IXMLDOMSelection_put_expr_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLDOMSelection_get_context_Proxy(
IXMLDOMSelection * This,
# [retval][out]
IXMLDOMNode **ppNode)


def IXMLDOMSelection_get_context_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propputref]
HRESULT STDMETHODCALLTYPE IXMLDOMSelection_putref_context_Proxy(
IXMLDOMSelection * This,
# [in]
IXMLDOMNode *pNode)


def IXMLDOMSelection_putref_context_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMSelection_peekNode_Proxy(
IXMLDOMSelection * This,
# [retval][out]
IXMLDOMNode **ppNode)


def IXMLDOMSelection_peekNode_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMSelection_matches_Proxy(
IXMLDOMSelection * This,
# [in]
IXMLDOMNode *pNode,
# [retval][out]
IXMLDOMNode **ppNode)


def IXMLDOMSelection_matches_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMSelection_removeNext_Proxy(
IXMLDOMSelection * This,
# [retval][out]
IXMLDOMNode **ppNode)


def IXMLDOMSelection_removeNext_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMSelection_removeAll_Proxy(
IXMLDOMSelection * This)


def IXMLDOMSelection_removeAll_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMSelection_clone_Proxy(
IXMLDOMSelection * This,
# [retval][out]
IXMLDOMSelection **ppNode)


def IXMLDOMSelection_clone_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMSelection_getProperty_Proxy(
IXMLDOMSelection * This,
# [in]
BSTR name,
# [retval][out]
VARIANT *value)


def IXMLDOMSelection_getProperty_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLDOMSelection_setProperty_Proxy(
IXMLDOMSelection * This,
# [in]
BSTR name,
# [in]
VARIANT value)


def IXMLDOMSelection_setProperty_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXMLDOMSelection_INTERFACE_DEFINED__ */


# #ifndef __XMLDOMDocumentEvents_DISPINTERFACE_DEFINED__
__XMLDOMDocumentEvents_DISPINTERFACE_DEFINED__ = True

# dispinterface XMLDOMDocumentEvents
# [uuid][hidden]


EXTERN_C const IID DIID_XMLDOMDocumentEvents

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(f87a7782):
    XMLDOMDocumentEvents : public IDispatch

# #else 	/* C style interface */

@dataclass  # was a struct
class XMLDOMDocumentEventsVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    XMLDOMDocumentEvents * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    END_INTERFACE

XMLDOMDocumentEvents: "interface" = None
    CONST_VTBL struct XMLDOMDocumentEventsVtbl *lpVtbl



# #ifdef COBJMACROS


XMLDOMDocumentEvents_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

XMLDOMDocumentEvents_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

XMLDOMDocumentEvents_Release = lambda This: None
(This).lpVtbl . Release(This)


XMLDOMDocumentEvents_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

XMLDOMDocumentEvents_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

XMLDOMDocumentEvents_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

XMLDOMDocumentEvents_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */


# #endif 	/* __XMLDOMDocumentEvents_DISPINTERFACE_DEFINED__ */


# #ifndef __IDSOControl_INTERFACE_DEFINED__
__IDSOControl_INTERFACE_DEFINED__ = True

# interface IDSOControl
# [unique][helpstring][hidden][nonextensible][oleautomation][dual][uuid][object][local]


EXTERN_C const IID IID_IDSOControl

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(b0ec3d39):
    IDSOControl : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [id][propget] */ HRESULT STDMETHODCALLTYPE get_XMLDocument( /* [retval][out] */ IXMLDOMDocument **ppDoc) = 0

    virtual /* [id][propput] */ HRESULT STDMETHODCALLTYPE put_XMLDocument( /* [in] */ IXMLDOMDocument *ppDoc) = 0

    virtual /* [id][propget] */ HRESULT STDMETHODCALLTYPE get_JavaDSOCompatible( /* [retval][out] */ BOOL *fJavaDSOCompatible) = 0

    virtual /* [id][propput] */ HRESULT STDMETHODCALLTYPE put_JavaDSOCompatible( /* [in] */ BOOL fJavaDSOCompatible) = 0

    virtual /* [id][propget] */ HRESULT STDMETHODCALLTYPE get_readyState( /* [retval][out] */ long *state) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IDSOControlVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IDSOControl * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_XMLDocument )(
    IDSOControl * This,
    # [retval][out]
    IXMLDOMDocument **ppDoc)

    # [id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_XMLDocument )(
    IDSOControl * This,
    # [in]
    IXMLDOMDocument *ppDoc)

    # [id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_JavaDSOCompatible )(
    IDSOControl * This,
    # [retval][out]
    BOOL *fJavaDSOCompatible)

    # [id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_JavaDSOCompatible )(
    IDSOControl * This,
    # [in]
    BOOL fJavaDSOCompatible)

    # [id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_readyState )(
    IDSOControl * This,
    # [retval][out]
    long *state)

    END_INTERFACE

IDSOControl: "interface" = None
    CONST_VTBL struct IDSOControlVtbl *lpVtbl



# #ifdef COBJMACROS


IDSOControl_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IDSOControl_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IDSOControl_Release = lambda This: None
(This).lpVtbl . Release(This)


IDSOControl_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IDSOControl_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IDSOControl_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IDSOControl_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IDSOControl_get_XMLDocument = lambda This,ppDoc: None
(This).lpVtbl . get_XMLDocument(This,ppDoc)

IDSOControl_put_XMLDocument = lambda This,ppDoc: None
(This).lpVtbl . put_XMLDocument(This,ppDoc)

IDSOControl_get_JavaDSOCompatible = lambda This,fJavaDSOCompatible: None
(This).lpVtbl . get_JavaDSOCompatible(This,fJavaDSOCompatible)

IDSOControl_put_JavaDSOCompatible = lambda This,fJavaDSOCompatible: None
(This).lpVtbl . put_JavaDSOCompatible(This,fJavaDSOCompatible)

IDSOControl_get_readyState = lambda This,state: None
(This).lpVtbl . get_readyState(This,state)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [id][propget]
HRESULT STDMETHODCALLTYPE IDSOControl_get_XMLDocument_Proxy(
IDSOControl * This,
# [retval][out]
IXMLDOMDocument **ppDoc)


def IDSOControl_get_XMLDocument_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id][propput]
HRESULT STDMETHODCALLTYPE IDSOControl_put_XMLDocument_Proxy(
IDSOControl * This,
# [in]
IXMLDOMDocument *ppDoc)


def IDSOControl_put_XMLDocument_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id][propget]
HRESULT STDMETHODCALLTYPE IDSOControl_get_JavaDSOCompatible_Proxy(
IDSOControl * This,
# [retval][out]
BOOL *fJavaDSOCompatible)


def IDSOControl_get_JavaDSOCompatible_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id][propput]
HRESULT STDMETHODCALLTYPE IDSOControl_put_JavaDSOCompatible_Proxy(
IDSOControl * This,
# [in]
BOOL fJavaDSOCompatible)


def IDSOControl_put_JavaDSOCompatible_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id][propget]
HRESULT STDMETHODCALLTYPE IDSOControl_get_readyState_Proxy(
IDSOControl * This,
# [retval][out]
long *state)


def IDSOControl_get_readyState_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IDSOControl_INTERFACE_DEFINED__ */


# #ifndef __IXMLHTTPRequest_INTERFACE_DEFINED__
__IXMLHTTPRequest_INTERFACE_DEFINED__ = True

# interface IXMLHTTPRequest
# [unique][helpstring][oleautomation][dual][uuid][object]


EXTERN_C const IID IID_IXMLHTTPRequest

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(C04F7969E8):
    IXMLHTTPRequest : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE open( /* [in] */ BSTR bstrMethod, /* [in] */ BSTR bstrUrl, /* [optional][in] */ VARIANT varAsync, /* [optional][in] */ VARIANT bstrUser, /* [optional][in] */ VARIANT bstrPassword) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE setRequestHeader( /* [in] */ BSTR bstrHeader, /* [in] */ BSTR bstrValue) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE getResponseHeader( /* [in] */ BSTR bstrHeader, /* [retval][out] */ BSTR *pbstrValue) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE getAllResponseHeaders( /* [retval][out] */ BSTR *pbstrHeaders) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE send( /* [optional][in] */ VARIANT varBody) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE abort( void) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_status( /* [retval][out] */ long *plStatus) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_statusText( /* [retval][out] */ BSTR *pbstrStatus) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_responseXML( /* [retval][out] */ IDispatch **ppBody) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_responseText( /* [retval][out] */ BSTR *pbstrBody) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_responseBody( /* [retval][out] */ VARIANT *pvarBody) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_responseStream( /* [retval][out] */ VARIANT *pvarBody) = 0

    virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_readyState( /* [retval][out] */ long *plState) = 0

    virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_onreadystatechange( /* [in] */ IDispatch *pReadyStateSink) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IXMLHTTPRequestVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IXMLHTTPRequest * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *open )(
    IXMLHTTPRequest * This,
    # [in]
    BSTR bstrMethod,
    # [in]
    BSTR bstrUrl,
    # [optional][in]
    VARIANT varAsync,
    # [optional][in]
    VARIANT bstrUser,
    # [optional][in]
    VARIANT bstrPassword)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *setRequestHeader )(
    IXMLHTTPRequest * This,
    # [in]
    BSTR bstrHeader,
    # [in]
    BSTR bstrValue)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *getResponseHeader )(
    IXMLHTTPRequest * This,
    # [in]
    BSTR bstrHeader,
    # [retval][out]
    BSTR *pbstrValue)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *getAllResponseHeaders )(
    IXMLHTTPRequest * This,
    # [retval][out]
    BSTR *pbstrHeaders)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *send )(
    IXMLHTTPRequest * This,
    # [optional][in]
    VARIANT varBody)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *abort )(
    IXMLHTTPRequest * This)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_status )(
    IXMLHTTPRequest * This,
    # [retval][out]
    long *plStatus)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_statusText )(
    IXMLHTTPRequest * This,
    # [retval][out]
    BSTR *pbstrStatus)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_responseXML )(
    IXMLHTTPRequest * This,
    # [retval][out]
    IDispatch **ppBody)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_responseText )(
    IXMLHTTPRequest * This,
    # [retval][out]
    BSTR *pbstrBody)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_responseBody )(
    IXMLHTTPRequest * This,
    # [retval][out]
    VARIANT *pvarBody)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_responseStream )(
    IXMLHTTPRequest * This,
    # [retval][out]
    VARIANT *pvarBody)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_readyState )(
    IXMLHTTPRequest * This,
    # [retval][out]
    long *plState)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_onreadystatechange )(
    IXMLHTTPRequest * This,
    # [in]
    IDispatch *pReadyStateSink)

    END_INTERFACE

IXMLHTTPRequest: "interface" = None
    CONST_VTBL struct IXMLHTTPRequestVtbl *lpVtbl



# #ifdef COBJMACROS


IXMLHTTPRequest_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IXMLHTTPRequest_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IXMLHTTPRequest_Release = lambda This: None
(This).lpVtbl . Release(This)


IXMLHTTPRequest_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IXMLHTTPRequest_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IXMLHTTPRequest_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IXMLHTTPRequest_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IXMLHTTPRequest_open = lambda This,bstrMethod,bstrUrl,varAsync,bstrUser,bstrPassword: None
(This).lpVtbl . open(This,bstrMethod,bstrUrl,varAsync,bstrUser,bstrPassword)

IXMLHTTPRequest_setRequestHeader = lambda This,bstrHeader,bstrValue: None
(This).lpVtbl . setRequestHeader(This,bstrHeader,bstrValue)

IXMLHTTPRequest_getResponseHeader = lambda This,bstrHeader,pbstrValue: None
(This).lpVtbl . getResponseHeader(This,bstrHeader,pbstrValue)

IXMLHTTPRequest_getAllResponseHeaders = lambda This,pbstrHeaders: None
(This).lpVtbl . getAllResponseHeaders(This,pbstrHeaders)

IXMLHTTPRequest_send = lambda This,varBody: None
(This).lpVtbl . send(This,varBody)

IXMLHTTPRequest_abort = lambda This: None
(This).lpVtbl . abort(This)

IXMLHTTPRequest_get_status = lambda This,plStatus: None
(This).lpVtbl . get_status(This,plStatus)

IXMLHTTPRequest_get_statusText = lambda This,pbstrStatus: None
(This).lpVtbl . get_statusText(This,pbstrStatus)

IXMLHTTPRequest_get_responseXML = lambda This,ppBody: None
(This).lpVtbl . get_responseXML(This,ppBody)

IXMLHTTPRequest_get_responseText = lambda This,pbstrBody: None
(This).lpVtbl . get_responseText(This,pbstrBody)

IXMLHTTPRequest_get_responseBody = lambda This,pvarBody: None
(This).lpVtbl . get_responseBody(This,pvarBody)

IXMLHTTPRequest_get_responseStream = lambda This,pvarBody: None
(This).lpVtbl . get_responseStream(This,pvarBody)

IXMLHTTPRequest_get_readyState = lambda This,plState: None
(This).lpVtbl . get_readyState(This,plState)

IXMLHTTPRequest_put_onreadystatechange = lambda This,pReadyStateSink: None
(This).lpVtbl . put_onreadystatechange(This,pReadyStateSink)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLHTTPRequest_open_Proxy(
IXMLHTTPRequest * This,
# [in]
BSTR bstrMethod,
# [in]
BSTR bstrUrl,
# [optional][in]
VARIANT varAsync,
# [optional][in]
VARIANT bstrUser,
# [optional][in]
VARIANT bstrPassword)


def IXMLHTTPRequest_open_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLHTTPRequest_setRequestHeader_Proxy(
IXMLHTTPRequest * This,
# [in]
BSTR bstrHeader,
# [in]
BSTR bstrValue)


def IXMLHTTPRequest_setRequestHeader_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLHTTPRequest_getResponseHeader_Proxy(
IXMLHTTPRequest * This,
# [in]
BSTR bstrHeader,
# [retval][out]
BSTR *pbstrValue)


def IXMLHTTPRequest_getResponseHeader_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLHTTPRequest_getAllResponseHeaders_Proxy(
IXMLHTTPRequest * This,
# [retval][out]
BSTR *pbstrHeaders)


def IXMLHTTPRequest_getAllResponseHeaders_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLHTTPRequest_send_Proxy(
IXMLHTTPRequest * This,
# [optional][in]
VARIANT varBody)


def IXMLHTTPRequest_send_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IXMLHTTPRequest_abort_Proxy(
IXMLHTTPRequest * This)


def IXMLHTTPRequest_abort_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLHTTPRequest_get_status_Proxy(
IXMLHTTPRequest * This,
# [retval][out]
long *plStatus)


def IXMLHTTPRequest_get_status_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLHTTPRequest_get_statusText_Proxy(
IXMLHTTPRequest * This,
# [retval][out]
BSTR *pbstrStatus)


def IXMLHTTPRequest_get_statusText_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLHTTPRequest_get_responseXML_Proxy(
IXMLHTTPRequest * This,
# [retval][out]
IDispatch **ppBody)


def IXMLHTTPRequest_get_responseXML_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLHTTPRequest_get_responseText_Proxy(
IXMLHTTPRequest * This,
# [retval][out]
BSTR *pbstrBody)


def IXMLHTTPRequest_get_responseText_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLHTTPRequest_get_responseBody_Proxy(
IXMLHTTPRequest * This,
# [retval][out]
VARIANT *pvarBody)


def IXMLHTTPRequest_get_responseBody_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLHTTPRequest_get_responseStream_Proxy(
IXMLHTTPRequest * This,
# [retval][out]
VARIANT *pvarBody)


def IXMLHTTPRequest_get_responseStream_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propget]
HRESULT STDMETHODCALLTYPE IXMLHTTPRequest_get_readyState_Proxy(
IXMLHTTPRequest * This,
# [retval][out]
long *plState)


def IXMLHTTPRequest_get_readyState_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id][propput]
HRESULT STDMETHODCALLTYPE IXMLHTTPRequest_put_onreadystatechange_Proxy(
IXMLHTTPRequest * This,
# [in]
IDispatch *pReadyStateSink)


def IXMLHTTPRequest_put_onreadystatechange_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IXMLHTTPRequest_INTERFACE_DEFINED__ */


# #ifndef __IServerXMLHTTPRequest_INTERFACE_DEFINED__
__IServerXMLHTTPRequest_INTERFACE_DEFINED__ = True

# interface IServerXMLHTTPRequest
# [unique][helpstring][oleautomation][dual][uuid][object]


EXTERN_C const IID IID_IServerXMLHTTPRequest

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(c571f281495):
    IServerXMLHTTPRequest : public IXMLHTTPRequest
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE setTimeouts( /* [in] */ long resolveTimeout, /* [in] */ long connectTimeout, /* [in] */ long sendTimeout, /* [in] */ long receiveTimeout) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE waitForResponse( /* [optional][in] */ VARIANT timeoutInSeconds, /* [retval][out] */ VARIANT_BOOL *isSuccessful) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE getOption( /* [in] */ SERVERXMLHTTP_OPTION option, /* [retval][out] */ VARIANT *value) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE setOption( /* [in] */ SERVERXMLHTTP_OPTION option, /* [in] */ VARIANT value) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IServerXMLHTTPRequestVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IServerXMLHTTPRequest * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *open )(
    IServerXMLHTTPRequest * This,
    # [in]
    BSTR bstrMethod,
    # [in]
    BSTR bstrUrl,
    # [optional][in]
    VARIANT varAsync,
    # [optional][in]
    VARIANT bstrUser,
    # [optional][in]
    VARIANT bstrPassword)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *setRequestHeader )(
    IServerXMLHTTPRequest * This,
    # [in]
    BSTR bstrHeader,
    # [in]
    BSTR bstrValue)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *getResponseHeader )(
    IServerXMLHTTPRequest * This,
    # [in]
    BSTR bstrHeader,
    # [retval][out]
    BSTR *pbstrValue)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *getAllResponseHeaders )(
    IServerXMLHTTPRequest * This,
    # [retval][out]
    BSTR *pbstrHeaders)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *send )(
    IServerXMLHTTPRequest * This,
    # [optional][in]
    VARIANT varBody)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *abort )(
    IServerXMLHTTPRequest * This)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_status )(
    IServerXMLHTTPRequest * This,
    # [retval][out]
    long *plStatus)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_statusText )(
    IServerXMLHTTPRequest * This,
    # [retval][out]
    BSTR *pbstrStatus)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_responseXML )(
    IServerXMLHTTPRequest * This,
    # [retval][out]
    IDispatch **ppBody)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_responseText )(
    IServerXMLHTTPRequest * This,
    # [retval][out]
    BSTR *pbstrBody)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_responseBody )(
    IServerXMLHTTPRequest * This,
    # [retval][out]
    VARIANT *pvarBody)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_responseStream )(
    IServerXMLHTTPRequest * This,
    # [retval][out]
    VARIANT *pvarBody)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_readyState )(
    IServerXMLHTTPRequest * This,
    # [retval][out]
    long *plState)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_onreadystatechange )(
    IServerXMLHTTPRequest * This,
    # [in]
    IDispatch *pReadyStateSink)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *setTimeouts )(
    IServerXMLHTTPRequest * This,
    # [in]
    long resolveTimeout,
    # [in]
    long connectTimeout,
    # [in]
    long sendTimeout,
    # [in]
    long receiveTimeout)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *waitForResponse )(
    IServerXMLHTTPRequest * This,
    # [optional][in]
    VARIANT timeoutInSeconds,
    # [retval][out]
    VARIANT_BOOL *isSuccessful)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *getOption )(
    IServerXMLHTTPRequest * This,
    # [in]
    SERVERXMLHTTP_OPTION option,
    # [retval][out]
    VARIANT *value)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *setOption )(
    IServerXMLHTTPRequest * This,
    # [in]
    SERVERXMLHTTP_OPTION option,
    # [in]
    VARIANT value)

    END_INTERFACE

IServerXMLHTTPRequest: "interface" = None
    CONST_VTBL struct IServerXMLHTTPRequestVtbl *lpVtbl



# #ifdef COBJMACROS


IServerXMLHTTPRequest_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IServerXMLHTTPRequest_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IServerXMLHTTPRequest_Release = lambda This: None
(This).lpVtbl . Release(This)


IServerXMLHTTPRequest_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IServerXMLHTTPRequest_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IServerXMLHTTPRequest_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IServerXMLHTTPRequest_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IServerXMLHTTPRequest_open = lambda This,bstrMethod,bstrUrl,varAsync,bstrUser,bstrPassword: None
(This).lpVtbl . open(This,bstrMethod,bstrUrl,varAsync,bstrUser,bstrPassword)

IServerXMLHTTPRequest_setRequestHeader = lambda This,bstrHeader,bstrValue: None
(This).lpVtbl . setRequestHeader(This,bstrHeader,bstrValue)

IServerXMLHTTPRequest_getResponseHeader = lambda This,bstrHeader,pbstrValue: None
(This).lpVtbl . getResponseHeader(This,bstrHeader,pbstrValue)

IServerXMLHTTPRequest_getAllResponseHeaders = lambda This,pbstrHeaders: None
(This).lpVtbl . getAllResponseHeaders(This,pbstrHeaders)

IServerXMLHTTPRequest_send = lambda This,varBody: None
(This).lpVtbl . send(This,varBody)

IServerXMLHTTPRequest_abort = lambda This: None
(This).lpVtbl . abort(This)

IServerXMLHTTPRequest_get_status = lambda This,plStatus: None
(This).lpVtbl . get_status(This,plStatus)

IServerXMLHTTPRequest_get_statusText = lambda This,pbstrStatus: None
(This).lpVtbl . get_statusText(This,pbstrStatus)

IServerXMLHTTPRequest_get_responseXML = lambda This,ppBody: None
(This).lpVtbl . get_responseXML(This,ppBody)

IServerXMLHTTPRequest_get_responseText = lambda This,pbstrBody: None
(This).lpVtbl . get_responseText(This,pbstrBody)

IServerXMLHTTPRequest_get_responseBody = lambda This,pvarBody: None
(This).lpVtbl . get_responseBody(This,pvarBody)

IServerXMLHTTPRequest_get_responseStream = lambda This,pvarBody: None
(This).lpVtbl . get_responseStream(This,pvarBody)

IServerXMLHTTPRequest_get_readyState = lambda This,plState: None
(This).lpVtbl . get_readyState(This,plState)

IServerXMLHTTPRequest_put_onreadystatechange = lambda This,pReadyStateSink: None
(This).lpVtbl . put_onreadystatechange(This,pReadyStateSink)


IServerXMLHTTPRequest_setTimeouts = lambda This,resolveTimeout,connectTimeout,sendTimeout,receiveTimeout: None
(This).lpVtbl . setTimeouts(This,resolveTimeout,connectTimeout,sendTimeout,receiveTimeout)

IServerXMLHTTPRequest_waitForResponse = lambda This,timeoutInSeconds,isSuccessful: None
(This).lpVtbl . waitForResponse(This,timeoutInSeconds,isSuccessful)

IServerXMLHTTPRequest_getOption = lambda This,option,value: None
(This).lpVtbl . getOption(This,option,value)

IServerXMLHTTPRequest_setOption = lambda This,option,value: None
(This).lpVtbl . setOption(This,option,value)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id]
HRESULT STDMETHODCALLTYPE IServerXMLHTTPRequest_setTimeouts_Proxy(
IServerXMLHTTPRequest * This,
# [in]
long resolveTimeout,
# [in]
long connectTimeout,
# [in]
long sendTimeout,
# [in]
long receiveTimeout)


def IServerXMLHTTPRequest_setTimeouts_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IServerXMLHTTPRequest_waitForResponse_Proxy(
IServerXMLHTTPRequest * This,
# [optional][in]
VARIANT timeoutInSeconds,
# [retval][out]
VARIANT_BOOL *isSuccessful)


def IServerXMLHTTPRequest_waitForResponse_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IServerXMLHTTPRequest_getOption_Proxy(
IServerXMLHTTPRequest * This,
# [in]
SERVERXMLHTTP_OPTION option,
# [retval][out]
VARIANT *value)


def IServerXMLHTTPRequest_getOption_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IServerXMLHTTPRequest_setOption_Proxy(
IServerXMLHTTPRequest * This,
# [in]
SERVERXMLHTTP_OPTION option,
# [in]
VARIANT value)


def IServerXMLHTTPRequest_setOption_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IServerXMLHTTPRequest_INTERFACE_DEFINED__ */


# #ifndef __IServerXMLHTTPRequest2_INTERFACE_DEFINED__
__IServerXMLHTTPRequest2_INTERFACE_DEFINED__ = True

# interface IServerXMLHTTPRequest2
# [unique][helpstring][oleautomation][dual][uuid][object]


EXTERN_C const IID IID_IServerXMLHTTPRequest2

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(b90cfdc8dce7):
    IServerXMLHTTPRequest2 : public IServerXMLHTTPRequest
    # public:  (we are all consenting adults here)
    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE setProxy( /* [in] */ SXH_PROXY_SETTING proxySetting, /* [optional][in] */ VARIANT varProxyServer, /* [optional][in] */ VARIANT varBypassList) = 0

    virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE setProxyCredentials( /* [in] */ BSTR bstrUserName, /* [in] */ BSTR bstrPassword) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IServerXMLHTTPRequest2Vtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IServerXMLHTTPRequest2 * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *open )(
    IServerXMLHTTPRequest2 * This,
    # [in]
    BSTR bstrMethod,
    # [in]
    BSTR bstrUrl,
    # [optional][in]
    VARIANT varAsync,
    # [optional][in]
    VARIANT bstrUser,
    # [optional][in]
    VARIANT bstrPassword)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *setRequestHeader )(
    IServerXMLHTTPRequest2 * This,
    # [in]
    BSTR bstrHeader,
    # [in]
    BSTR bstrValue)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *getResponseHeader )(
    IServerXMLHTTPRequest2 * This,
    # [in]
    BSTR bstrHeader,
    # [retval][out]
    BSTR *pbstrValue)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *getAllResponseHeaders )(
    IServerXMLHTTPRequest2 * This,
    # [retval][out]
    BSTR *pbstrHeaders)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *send )(
    IServerXMLHTTPRequest2 * This,
    # [optional][in]
    VARIANT varBody)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *abort )(
    IServerXMLHTTPRequest2 * This)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_status )(
    IServerXMLHTTPRequest2 * This,
    # [retval][out]
    long *plStatus)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_statusText )(
    IServerXMLHTTPRequest2 * This,
    # [retval][out]
    BSTR *pbstrStatus)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_responseXML )(
    IServerXMLHTTPRequest2 * This,
    # [retval][out]
    IDispatch **ppBody)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_responseText )(
    IServerXMLHTTPRequest2 * This,
    # [retval][out]
    BSTR *pbstrBody)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_responseBody )(
    IServerXMLHTTPRequest2 * This,
    # [retval][out]
    VARIANT *pvarBody)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_responseStream )(
    IServerXMLHTTPRequest2 * This,
    # [retval][out]
    VARIANT *pvarBody)

    # [helpstring][id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_readyState )(
    IServerXMLHTTPRequest2 * This,
    # [retval][out]
    long *plState)

    # [helpstring][id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_onreadystatechange )(
    IServerXMLHTTPRequest2 * This,
    # [in]
    IDispatch *pReadyStateSink)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *setTimeouts )(
    IServerXMLHTTPRequest2 * This,
    # [in]
    long resolveTimeout,
    # [in]
    long connectTimeout,
    # [in]
    long sendTimeout,
    # [in]
    long receiveTimeout)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *waitForResponse )(
    IServerXMLHTTPRequest2 * This,
    # [optional][in]
    VARIANT timeoutInSeconds,
    # [retval][out]
    VARIANT_BOOL *isSuccessful)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *getOption )(
    IServerXMLHTTPRequest2 * This,
    # [in]
    SERVERXMLHTTP_OPTION option,
    # [retval][out]
    VARIANT *value)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *setOption )(
    IServerXMLHTTPRequest2 * This,
    # [in]
    SERVERXMLHTTP_OPTION option,
    # [in]
    VARIANT value)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *setProxy )(
    IServerXMLHTTPRequest2 * This,
    # [in]
    SXH_PROXY_SETTING proxySetting,
    # [optional][in]
    VARIANT varProxyServer,
    # [optional][in]
    VARIANT varBypassList)

    # [helpstring][id]
    HRESULT ( STDMETHODCALLTYPE *setProxyCredentials )(
    IServerXMLHTTPRequest2 * This,
    # [in]
    BSTR bstrUserName,
    # [in]
    BSTR bstrPassword)

    END_INTERFACE

IServerXMLHTTPRequest2: "interface" = None
    CONST_VTBL struct IServerXMLHTTPRequest2Vtbl *lpVtbl



# #ifdef COBJMACROS


IServerXMLHTTPRequest2_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IServerXMLHTTPRequest2_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IServerXMLHTTPRequest2_Release = lambda This: None
(This).lpVtbl . Release(This)


IServerXMLHTTPRequest2_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IServerXMLHTTPRequest2_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IServerXMLHTTPRequest2_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IServerXMLHTTPRequest2_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IServerXMLHTTPRequest2_open = lambda This,bstrMethod,bstrUrl,varAsync,bstrUser,bstrPassword: None
(This).lpVtbl . open(This,bstrMethod,bstrUrl,varAsync,bstrUser,bstrPassword)

IServerXMLHTTPRequest2_setRequestHeader = lambda This,bstrHeader,bstrValue: None
(This).lpVtbl . setRequestHeader(This,bstrHeader,bstrValue)

IServerXMLHTTPRequest2_getResponseHeader = lambda This,bstrHeader,pbstrValue: None
(This).lpVtbl . getResponseHeader(This,bstrHeader,pbstrValue)

IServerXMLHTTPRequest2_getAllResponseHeaders = lambda This,pbstrHeaders: None
(This).lpVtbl . getAllResponseHeaders(This,pbstrHeaders)

IServerXMLHTTPRequest2_send = lambda This,varBody: None
(This).lpVtbl . send(This,varBody)

IServerXMLHTTPRequest2_abort = lambda This: None
(This).lpVtbl . abort(This)

IServerXMLHTTPRequest2_get_status = lambda This,plStatus: None
(This).lpVtbl . get_status(This,plStatus)

IServerXMLHTTPRequest2_get_statusText = lambda This,pbstrStatus: None
(This).lpVtbl . get_statusText(This,pbstrStatus)

IServerXMLHTTPRequest2_get_responseXML = lambda This,ppBody: None
(This).lpVtbl . get_responseXML(This,ppBody)

IServerXMLHTTPRequest2_get_responseText = lambda This,pbstrBody: None
(This).lpVtbl . get_responseText(This,pbstrBody)

IServerXMLHTTPRequest2_get_responseBody = lambda This,pvarBody: None
(This).lpVtbl . get_responseBody(This,pvarBody)

IServerXMLHTTPRequest2_get_responseStream = lambda This,pvarBody: None
(This).lpVtbl . get_responseStream(This,pvarBody)

IServerXMLHTTPRequest2_get_readyState = lambda This,plState: None
(This).lpVtbl . get_readyState(This,plState)

IServerXMLHTTPRequest2_put_onreadystatechange = lambda This,pReadyStateSink: None
(This).lpVtbl . put_onreadystatechange(This,pReadyStateSink)


IServerXMLHTTPRequest2_setTimeouts = lambda This,resolveTimeout,connectTimeout,sendTimeout,receiveTimeout: None
(This).lpVtbl . setTimeouts(This,resolveTimeout,connectTimeout,sendTimeout,receiveTimeout)

IServerXMLHTTPRequest2_waitForResponse = lambda This,timeoutInSeconds,isSuccessful: None
(This).lpVtbl . waitForResponse(This,timeoutInSeconds,isSuccessful)

IServerXMLHTTPRequest2_getOption = lambda This,option,value: None
(This).lpVtbl . getOption(This,option,value)

IServerXMLHTTPRequest2_setOption = lambda This,option,value: None
(This).lpVtbl . setOption(This,option,value)


IServerXMLHTTPRequest2_setProxy = lambda This,proxySetting,varProxyServer,varBypassList: None
(This).lpVtbl . setProxy(This,proxySetting,varProxyServer,varBypassList)

IServerXMLHTTPRequest2_setProxyCredentials = lambda This,bstrUserName,bstrPassword: None
(This).lpVtbl . setProxyCredentials(This,bstrUserName,bstrPassword)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [helpstring][id]
HRESULT STDMETHODCALLTYPE IServerXMLHTTPRequest2_setProxy_Proxy(
IServerXMLHTTPRequest2 * This,
# [in]
SXH_PROXY_SETTING proxySetting,
# [optional][in]
VARIANT varProxyServer,
# [optional][in]
VARIANT varBypassList)


def IServerXMLHTTPRequest2_setProxy_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [helpstring][id]
HRESULT STDMETHODCALLTYPE IServerXMLHTTPRequest2_setProxyCredentials_Proxy(
IServerXMLHTTPRequest2 * This,
# [in]
BSTR bstrUserName,
# [in]
BSTR bstrPassword)


def IServerXMLHTTPRequest2_setProxyCredentials_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IServerXMLHTTPRequest2_INTERFACE_DEFINED__ */


# #ifndef __IMXNamespacePrefixes_INTERFACE_DEFINED__
__IMXNamespacePrefixes_INTERFACE_DEFINED__ = True

# interface IMXNamespacePrefixes
# [unique][nonextensible][oleautomation][dual][helpstring][uuid][object][local]


EXTERN_C const IID IID_IMXNamespacePrefixes

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(e996eb2d51fd):
    IMXNamespacePrefixes : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [id][propget] */ HRESULT STDMETHODCALLTYPE get_item( /* [in] */ long index, /* [retval][out] */ BSTR *prefix) = 0

    virtual /* [id][propget] */ HRESULT STDMETHODCALLTYPE get_length( /* [retval][out] */ long *length) = 0

    virtual /* [id][hidden][restricted][propget] */ HRESULT STDMETHODCALLTYPE get__newEnum( /* [retval][out] */ IUnknown **ppUnk) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IMXNamespacePrefixesVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IMXNamespacePrefixes * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_item )(
    IMXNamespacePrefixes * This,
    # [in]
    long index,
    # [retval][out]
    BSTR *prefix)

    # [id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_length )(
    IMXNamespacePrefixes * This,
    # [retval][out]
    long *length)

    # [id][hidden][restricted][propget]
    HRESULT ( STDMETHODCALLTYPE *get__newEnum )(
    IMXNamespacePrefixes * This,
    # [retval][out]
    IUnknown **ppUnk)

    END_INTERFACE

IMXNamespacePrefixes: "interface" = None
    CONST_VTBL struct IMXNamespacePrefixesVtbl *lpVtbl



# #ifdef COBJMACROS


IMXNamespacePrefixes_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IMXNamespacePrefixes_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IMXNamespacePrefixes_Release = lambda This: None
(This).lpVtbl . Release(This)


IMXNamespacePrefixes_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IMXNamespacePrefixes_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IMXNamespacePrefixes_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IMXNamespacePrefixes_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IMXNamespacePrefixes_get_item = lambda This,index,prefix: None
(This).lpVtbl . get_item(This,index,prefix)

IMXNamespacePrefixes_get_length = lambda This,length: None
(This).lpVtbl . get_length(This,length)

IMXNamespacePrefixes_get__newEnum = lambda This,ppUnk: None
(This).lpVtbl . get__newEnum(This,ppUnk)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [id][propget]
HRESULT STDMETHODCALLTYPE IMXNamespacePrefixes_get_item_Proxy(
IMXNamespacePrefixes * This,
# [in]
long index,
# [retval][out]
BSTR *prefix)


def IMXNamespacePrefixes_get_item_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id][propget]
HRESULT STDMETHODCALLTYPE IMXNamespacePrefixes_get_length_Proxy(
IMXNamespacePrefixes * This,
# [retval][out]
long *length)


def IMXNamespacePrefixes_get_length_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id][hidden][restricted][propget]
HRESULT STDMETHODCALLTYPE IMXNamespacePrefixes_get__newEnum_Proxy(
IMXNamespacePrefixes * This,
# [retval][out]
IUnknown **ppUnk)


def IMXNamespacePrefixes_get__newEnum_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IMXNamespacePrefixes_INTERFACE_DEFINED__ */


# #ifndef __IVBMXNamespaceManager_INTERFACE_DEFINED__
__IVBMXNamespaceManager_INTERFACE_DEFINED__ = True

# interface IVBMXNamespaceManager
# [unique][nonextensible][oleautomation][dual][helpstring][uuid][object][local]


EXTERN_C const IID IID_IVBMXNamespaceManager

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(e996eb2d51fd):
    IVBMXNamespaceManager : public IDispatch
    # public:  (we are all consenting adults here)
    virtual /* [id][propput] */ HRESULT STDMETHODCALLTYPE put_allowOverride( /* [in] */ VARIANT_BOOL fOverride) = 0

    virtual /* [id][propget] */ HRESULT STDMETHODCALLTYPE get_allowOverride( /* [retval][out] */ VARIANT_BOOL *fOverride) = 0

    virtual /* [id] */ HRESULT STDMETHODCALLTYPE reset( void) = 0

    virtual /* [id] */ HRESULT STDMETHODCALLTYPE pushContext( void) = 0

    virtual /* [id] */ HRESULT STDMETHODCALLTYPE pushNodeContext( /* [in] */ IXMLDOMNode *contextNode, /* [defaultvalue][in] */ VARIANT_BOOL fDeep = -1) = 0

    virtual /* [id] */ HRESULT STDMETHODCALLTYPE popContext( void) = 0

    virtual /* [id] */ HRESULT STDMETHODCALLTYPE declarePrefix( /* [in] */ BSTR prefix, /* [in] */ BSTR namespaceURI) = 0

    virtual /* [id] */ HRESULT STDMETHODCALLTYPE getDeclaredPrefixes( /* [retval][out] */ IMXNamespacePrefixes **prefixes) = 0

    virtual /* [id] */ HRESULT STDMETHODCALLTYPE getPrefixes( /* [in] */ BSTR namespaceURI, /* [retval][out] */ IMXNamespacePrefixes **prefixes) = 0

    virtual /* [id] */ HRESULT STDMETHODCALLTYPE getURI( /* [in] */ BSTR prefix, /* [retval][out] */ VARIANT *uri) = 0

    virtual /* [id] */ HRESULT STDMETHODCALLTYPE getURIFromNode( /* [in] */ BSTR strPrefix, /* [in] */ IXMLDOMNode *contextNode, /* [retval][out] */ VARIANT *uri) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IVBMXNamespaceManagerVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, pctinfo): ...

    def HRESULT(self, This, iTInfo, lcid, ppTInfo): ...

    def HRESULT(self, This, riid, rgszNames, cNames, lcid, rgDispId): ...

    # [local]
    HRESULT ( STDMETHODCALLTYPE *Invoke )(
    IVBMXNamespaceManager * This,
    # [in]
    DISPID dispIdMember,
    # [in]
    REFIID riid,
    # [in]
    LCID lcid,
    # [in]
    WORD wFlags,
    # [out][in]
    DISPPARAMS *pDispParams,
    # [out]
    VARIANT *pVarResult,
    # [out]
    EXCEPINFO *pExcepInfo,
    # [out]
    UINT *puArgErr)

    # [id][propput]
    HRESULT ( STDMETHODCALLTYPE *put_allowOverride )(
    IVBMXNamespaceManager * This,
    # [in]
    VARIANT_BOOL fOverride)

    # [id][propget]
    HRESULT ( STDMETHODCALLTYPE *get_allowOverride )(
    IVBMXNamespaceManager * This,
    # [retval][out]
    VARIANT_BOOL *fOverride)

    # [id]
    HRESULT ( STDMETHODCALLTYPE *reset )(
    IVBMXNamespaceManager * This)

    # [id]
    HRESULT ( STDMETHODCALLTYPE *pushContext )(
    IVBMXNamespaceManager * This)

    # [id]
    HRESULT ( STDMETHODCALLTYPE *pushNodeContext )(
    IVBMXNamespaceManager * This,
    # [in]
    IXMLDOMNode *contextNode,
    # [defaultvalue][in]
    VARIANT_BOOL fDeep)

    # [id]
    HRESULT ( STDMETHODCALLTYPE *popContext )(
    IVBMXNamespaceManager * This)

    # [id]
    HRESULT ( STDMETHODCALLTYPE *declarePrefix )(
    IVBMXNamespaceManager * This,
    # [in]
    BSTR prefix,
    # [in]
    BSTR namespaceURI)

    # [id]
    HRESULT ( STDMETHODCALLTYPE *getDeclaredPrefixes )(
    IVBMXNamespaceManager * This,
    # [retval][out]
    IMXNamespacePrefixes **prefixes)

    # [id]
    HRESULT ( STDMETHODCALLTYPE *getPrefixes )(
    IVBMXNamespaceManager * This,
    # [in]
    BSTR namespaceURI,
    # [retval][out]
    IMXNamespacePrefixes **prefixes)

    # [id]
    HRESULT ( STDMETHODCALLTYPE *getURI )(
    IVBMXNamespaceManager * This,
    # [in]
    BSTR prefix,
    # [retval][out]
    VARIANT *uri)

    # [id]
    HRESULT ( STDMETHODCALLTYPE *getURIFromNode )(
    IVBMXNamespaceManager * This,
    # [in]
    BSTR strPrefix,
    # [in]
    IXMLDOMNode *contextNode,
    # [retval][out]
    VARIANT *uri)

    END_INTERFACE

IVBMXNamespaceManager: "interface" = None
    CONST_VTBL struct IVBMXNamespaceManagerVtbl *lpVtbl



# #ifdef COBJMACROS


IVBMXNamespaceManager_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IVBMXNamespaceManager_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IVBMXNamespaceManager_Release = lambda This: None
(This).lpVtbl . Release(This)


IVBMXNamespaceManager_GetTypeInfoCount = lambda This,pctinfo: None
(This).lpVtbl . GetTypeInfoCount(This,pctinfo)

IVBMXNamespaceManager_GetTypeInfo = lambda This,iTInfo,lcid,ppTInfo: None
(This).lpVtbl . GetTypeInfo(This,iTInfo,lcid,ppTInfo)

IVBMXNamespaceManager_GetIDsOfNames = lambda This,riid,rgszNames,cNames,lcid,rgDispId: None
(This).lpVtbl . GetIDsOfNames(This,riid,rgszNames,cNames,lcid,rgDispId)

IVBMXNamespaceManager_Invoke = lambda This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr: None
(This).lpVtbl . Invoke(This,dispIdMember,riid,lcid,wFlags,pDispParams,pVarResult,pExcepInfo,puArgErr)


IVBMXNamespaceManager_put_allowOverride = lambda This,fOverride: None
(This).lpVtbl . put_allowOverride(This,fOverride)

IVBMXNamespaceManager_get_allowOverride = lambda This,fOverride: None
(This).lpVtbl . get_allowOverride(This,fOverride)

IVBMXNamespaceManager_reset = lambda This: None
(This).lpVtbl . reset(This)

IVBMXNamespaceManager_pushContext = lambda This: None
(This).lpVtbl . pushContext(This)

IVBMXNamespaceManager_pushNodeContext = lambda This,contextNode,fDeep: None
(This).lpVtbl . pushNodeContext(This,contextNode,fDeep)

IVBMXNamespaceManager_popContext = lambda This: None
(This).lpVtbl . popContext(This)

IVBMXNamespaceManager_declarePrefix = lambda This,prefix,namespaceURI: None
(This).lpVtbl . declarePrefix(This,prefix,namespaceURI)

IVBMXNamespaceManager_getDeclaredPrefixes = lambda This,prefixes: None
(This).lpVtbl . getDeclaredPrefixes(This,prefixes)

IVBMXNamespaceManager_getPrefixes = lambda This,namespaceURI,prefixes: None
(This).lpVtbl . getPrefixes(This,namespaceURI,prefixes)

IVBMXNamespaceManager_getURI = lambda This,prefix,uri: None
(This).lpVtbl . getURI(This,prefix,uri)

IVBMXNamespaceManager_getURIFromNode = lambda This,strPrefix,contextNode,uri: None
(This).lpVtbl . getURIFromNode(This,strPrefix,contextNode,uri)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



# [id][propput]
HRESULT STDMETHODCALLTYPE IVBMXNamespaceManager_put_allowOverride_Proxy(
IVBMXNamespaceManager * This,
# [in]
VARIANT_BOOL fOverride)


def IVBMXNamespaceManager_put_allowOverride_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id][propget]
HRESULT STDMETHODCALLTYPE IVBMXNamespaceManager_get_allowOverride_Proxy(
IVBMXNamespaceManager * This,
# [retval][out]
VARIANT_BOOL *fOverride)


def IVBMXNamespaceManager_get_allowOverride_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id]
HRESULT STDMETHODCALLTYPE IVBMXNamespaceManager_reset_Proxy(
IVBMXNamespaceManager * This)


def IVBMXNamespaceManager_reset_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id]
HRESULT STDMETHODCALLTYPE IVBMXNamespaceManager_pushContext_Proxy(
IVBMXNamespaceManager * This)


def IVBMXNamespaceManager_pushContext_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id]
HRESULT STDMETHODCALLTYPE IVBMXNamespaceManager_pushNodeContext_Proxy(
IVBMXNamespaceManager * This,
# [in]
IXMLDOMNode *contextNode,
# [defaultvalue][in]
VARIANT_BOOL fDeep)


def IVBMXNamespaceManager_pushNodeContext_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id]
HRESULT STDMETHODCALLTYPE IVBMXNamespaceManager_popContext_Proxy(
IVBMXNamespaceManager * This)


def IVBMXNamespaceManager_popContext_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id]
HRESULT STDMETHODCALLTYPE IVBMXNamespaceManager_declarePrefix_Proxy(
IVBMXNamespaceManager * This,
# [in]
BSTR prefix,
# [in]
BSTR namespaceURI)


def IVBMXNamespaceManager_declarePrefix_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id]
HRESULT STDMETHODCALLTYPE IVBMXNamespaceManager_getDeclaredPrefixes_Proxy(
IVBMXNamespaceManager * This,
# [retval][out]
IMXNamespacePrefixes **prefixes)


def IVBMXNamespaceManager_getDeclaredPrefixes_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id]
HRESULT STDMETHODCALLTYPE IVBMXNamespaceManager_getPrefixes_Proxy(
IVBMXNamespaceManager * This,
# [in]
BSTR namespaceURI,
# [retval][out]
IMXNamespacePrefixes **prefixes)


def IVBMXNamespaceManager_getPrefixes_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id]
HRESULT STDMETHODCALLTYPE IVBMXNamespaceManager_getURI_Proxy(
IVBMXNamespaceManager * This,
# [in]
BSTR prefix,
# [retval][out]
VARIANT *uri)


def IVBMXNamespaceManager_getURI_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


# [id]
HRESULT STDMETHODCALLTYPE IVBMXNamespaceManager_getURIFromNode_Proxy(
IVBMXNamespaceManager * This,
# [in]
BSTR strPrefix,
# [in]
IXMLDOMNode *contextNode,
# [retval][out]
VARIANT *uri)


def IVBMXNamespaceManager_getURIFromNode_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IVBMXNamespaceManager_INTERFACE_DEFINED__ */


# #ifndef __IMXNamespaceManager_INTERFACE_DEFINED__
__IMXNamespaceManager_INTERFACE_DEFINED__ = True

# interface IMXNamespaceManager
# [unique][helpstring][uuid][local][object][hidden]


EXTERN_C const IID IID_IMXNamespaceManager

# #if defined(__cplusplus) && !defined(CINTERFACE)

def MIDL_INTERFACE(e996eb2d51fd):
    IMXNamespaceManager : public IUnknown
    # public:  (we are all consenting adults here)
    virtual HRESULT STDMETHODCALLTYPE putAllowOverride( /* [in] */ VARIANT_BOOL fOverride) = 0

    virtual HRESULT STDMETHODCALLTYPE getAllowOverride( /* [retval][out] */ VARIANT_BOOL *fOverride) = 0

    virtual HRESULT STDMETHODCALLTYPE reset( void) = 0

    virtual HRESULT STDMETHODCALLTYPE pushContext( void) = 0

    virtual HRESULT STDMETHODCALLTYPE pushNodeContext( /* [in] */ IXMLDOMNode *contextNode, /* [in] */ VARIANT_BOOL fDeep) = 0

    virtual HRESULT STDMETHODCALLTYPE popContext( void) = 0

    virtual HRESULT STDMETHODCALLTYPE declarePrefix( /* [in] */ const wchar_t *prefix, /* [in] */ const wchar_t *namespaceURI) = 0

    virtual HRESULT STDMETHODCALLTYPE getDeclaredPrefix( /* [in] */ long nIndex, /* [out][in] */ wchar_t *pwchPrefix, /* [out][in] */ int *pcchPrefix) = 0

    virtual HRESULT STDMETHODCALLTYPE getPrefix( /* [in] */ const wchar_t *pwszNamespaceURI, /* [in] */ long nIndex, /* [out][in] */ wchar_t *pwchPrefix, /* [out][in] */ int *pcchPrefix) = 0

    virtual HRESULT STDMETHODCALLTYPE getURI( /* [in] */ const wchar_t *pwchPrefix, /* [in] */ IXMLDOMNode *pContextNode, /* [out][in] */ wchar_t *pwchUri, /* [out][in] */ int *pcchUri) = 0


# #else 	/* C style interface */

@dataclass  # was a struct
class IMXNamespaceManagerVtbl:
    BEGIN_INTERFACE

    def HRESULT(self, This, riid, ppvObject): ...

    def ULONG(self, This): ...

    def ULONG(self, This): ...

    def HRESULT(self, This, fOverride): ...

    def HRESULT(self, This, fOverride): ...

    def HRESULT(self, This): ...

    def HRESULT(self, This): ...

    def HRESULT(self, This, contextNode, fDeep): ...

    def HRESULT(self, This): ...

    def HRESULT(self, This, prefix, namespaceURI): ...

    def HRESULT(self, This, nIndex, pwchPrefix, pcchPrefix): ...

    def HRESULT(self, This, pwszNamespaceURI, nIndex, pwchPrefix, pcchPrefix): ...

    def HRESULT(self, This, pwchPrefix, pContextNode, pwchUri, pcchUri): ...

    END_INTERFACE

IMXNamespaceManager: "interface" = None
    CONST_VTBL struct IMXNamespaceManagerVtbl *lpVtbl



# #ifdef COBJMACROS


IMXNamespaceManager_QueryInterface = lambda This,riid,ppvObject: None
(This).lpVtbl . QueryInterface(This,riid,ppvObject)

IMXNamespaceManager_AddRef = lambda This: None
(This).lpVtbl . AddRef(This)

IMXNamespaceManager_Release = lambda This: None
(This).lpVtbl . Release(This)


IMXNamespaceManager_putAllowOverride = lambda This,fOverride: None
(This).lpVtbl . putAllowOverride(This,fOverride)

IMXNamespaceManager_getAllowOverride = lambda This,fOverride: None
(This).lpVtbl . getAllowOverride(This,fOverride)

IMXNamespaceManager_reset = lambda This: None
(This).lpVtbl . reset(This)

IMXNamespaceManager_pushContext = lambda This: None
(This).lpVtbl . pushContext(This)

IMXNamespaceManager_pushNodeContext = lambda This,contextNode,fDeep: None
(This).lpVtbl . pushNodeContext(This,contextNode,fDeep)

IMXNamespaceManager_popContext = lambda This: None
(This).lpVtbl . popContext(This)

IMXNamespaceManager_declarePrefix = lambda This,prefix,namespaceURI: None
(This).lpVtbl . declarePrefix(This,prefix,namespaceURI)

IMXNamespaceManager_getDeclaredPrefix = lambda This,nIndex,pwchPrefix,pcchPrefix: None
(This).lpVtbl . getDeclaredPrefix(This,nIndex,pwchPrefix,pcchPrefix)

IMXNamespaceManager_getPrefix = lambda This,pwszNamespaceURI,nIndex,pwchPrefix,pcchPrefix: None
(This).lpVtbl . getPrefix(This,pwszNamespaceURI,nIndex,pwchPrefix,pcchPrefix)

IMXNamespaceManager_getURI = lambda This,pwchPrefix,pContextNode,pwchUri,pcchUri: None
(This).lpVtbl . getURI(This,pwchPrefix,pContextNode,pwchUri,pcchUri)

# #endif /* COBJMACROS */


# #endif 	/* C style interface */



def IMXNamespaceManager_putAllowOverride_Proxy(This, fOverride) -> "HRESULT STDMETHODCALLTYPE": ...


def IMXNamespaceManager_putAllowOverride_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IMXNamespaceManager_getAllowOverride_Proxy(This, fOverride) -> "HRESULT STDMETHODCALLTYPE": ...


def IMXNamespaceManager_getAllowOverride_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IMXNamespaceManager_reset_Proxy(This) -> "HRESULT STDMETHODCALLTYPE": ...


def IMXNamespaceManager_reset_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IMXNamespaceManager_pushContext_Proxy(This) -> "HRESULT STDMETHODCALLTYPE": ...


def IMXNamespaceManager_pushContext_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IMXNamespaceManager_pushNodeContext_Proxy(This, contextNode, fDeep) -> "HRESULT STDMETHODCALLTYPE": ...


def IMXNamespaceManager_pushNodeContext_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IMXNamespaceManager_popContext_Proxy(This) -> "HRESULT STDMETHODCALLTYPE": ...


def IMXNamespaceManager_popContext_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IMXNamespaceManager_declarePrefix_Proxy(This, prefix, namespaceURI) -> "HRESULT STDMETHODCALLTYPE": ...


def IMXNamespaceManager_declarePrefix_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IMXNamespaceManager_getDeclaredPrefix_Proxy(This, nIndex, pwchPrefix, pcchPrefix) -> "HRESULT STDMETHODCALLTYPE": ...


def IMXNamespaceManager_getDeclaredPrefix_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IMXNamespaceManager_getPrefix_Proxy(This, pwszNamespaceURI, nIndex, pwchPrefix, pcchPrefix) -> "HRESULT STDMETHODCALLTYPE": ...


def IMXNamespaceManager_getPrefix_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...


def IMXNamespaceManager_getURI_Proxy(This, pwchPrefix, pContextNode, pwchUri, pcchUri) -> "HRESULT STDMETHODCALLTYPE": ...


def IMXNamespaceManager_getURI_Stub(This, _pRpcChannelBuffer, _pRpcMessage, _pdwStubPhase) -> "void __RPC_STUB": ...



# #endif 	/* __IMXNamespaceManager_INTERFACE_DEFINED__ */


EXTERN_C const CLSID CLSID_DOMDocument

# #ifdef __cplusplus

def DECLSPEC_UUID(C04F990BB4) -> "class":
    DOMDocument
# #endif

EXTERN_C const CLSID CLSID_DOMDocument26

# #ifdef __cplusplus

def DECLSPEC_UUID(f81fe221) -> "class":
    DOMDocument26
# #endif

EXTERN_C const CLSID CLSID_DOMDocument30

# #ifdef __cplusplus

def DECLSPEC_UUID(f81fe221) -> "class":
    DOMDocument30
# #endif

EXTERN_C const CLSID CLSID_DOMDocument40

# #ifdef __cplusplus

def DECLSPEC_UUID(e5) -> "class":
    DOMDocument40
# #endif

EXTERN_C const CLSID CLSID_FreeThreadedDOMDocument

# #ifdef __cplusplus

def DECLSPEC_UUID(C04F990BB4) -> "class":
    FreeThreadedDOMDocument
# #endif

EXTERN_C const CLSID CLSID_FreeThreadedDOMDocument26

# #ifdef __cplusplus

def DECLSPEC_UUID(f81fe221) -> "class":
    FreeThreadedDOMDocument26
# #endif

EXTERN_C const CLSID CLSID_FreeThreadedDOMDocument30

# #ifdef __cplusplus

def DECLSPEC_UUID(f81fe221) -> "class":
    FreeThreadedDOMDocument30
# #endif

EXTERN_C const CLSID CLSID_FreeThreadedDOMDocument40

# #ifdef __cplusplus

def DECLSPEC_UUID(e5) -> "class":
    FreeThreadedDOMDocument40
# #endif

EXTERN_C const CLSID CLSID_XMLSchemaCache

# #ifdef __cplusplus

def DECLSPEC_UUID(ac83036ade) -> "class":
    XMLSchemaCache
# #endif

EXTERN_C const CLSID CLSID_XMLSchemaCache26

# #ifdef __cplusplus

def DECLSPEC_UUID(f81fe221) -> "class":
    XMLSchemaCache26
# #endif

EXTERN_C const CLSID CLSID_XMLSchemaCache30

# #ifdef __cplusplus

def DECLSPEC_UUID(f81fe221) -> "class":
    XMLSchemaCache30
# #endif

EXTERN_C const CLSID CLSID_XMLSchemaCache40

# #ifdef __cplusplus

def DECLSPEC_UUID(e5) -> "class":
    XMLSchemaCache40
# #endif

EXTERN_C const CLSID CLSID_XSLTemplate

# #ifdef __cplusplus

def DECLSPEC_UUID(C04F983E60) -> "class":
    XSLTemplate
# #endif

EXTERN_C const CLSID CLSID_XSLTemplate26

# #ifdef __cplusplus

def DECLSPEC_UUID(f81fe221) -> "class":
    XSLTemplate26
# #endif

EXTERN_C const CLSID CLSID_XSLTemplate30

# #ifdef __cplusplus

def DECLSPEC_UUID(f81fe221) -> "class":
    XSLTemplate30
# #endif

EXTERN_C const CLSID CLSID_XSLTemplate40

# #ifdef __cplusplus

def DECLSPEC_UUID(e5) -> "class":
    XSLTemplate40
# #endif

EXTERN_C const CLSID CLSID_DSOControl

# #ifdef __cplusplus

def DECLSPEC_UUID(C04F990BB4) -> "class":
    DSOControl
# #endif

EXTERN_C const CLSID CLSID_DSOControl26

# #ifdef __cplusplus

def DECLSPEC_UUID(f81fe221) -> "class":
    DSOControl26
# #endif

EXTERN_C const CLSID CLSID_DSOControl30

# #ifdef __cplusplus

def DECLSPEC_UUID(f81fe221) -> "class":
    DSOControl30
# #endif

EXTERN_C const CLSID CLSID_DSOControl40

# #ifdef __cplusplus

def DECLSPEC_UUID(e5) -> "class":
    DSOControl40
# #endif

EXTERN_C const CLSID CLSID_XMLHTTP

# #ifdef __cplusplus

def DECLSPEC_UUID(C04F990BB4) -> "class":
    XMLHTTP
# #endif

EXTERN_C const CLSID CLSID_XMLHTTP26

# #ifdef __cplusplus

def DECLSPEC_UUID(f81fe221) -> "class":
    XMLHTTP26
# #endif

EXTERN_C const CLSID CLSID_XMLHTTP30

# #ifdef __cplusplus

def DECLSPEC_UUID(f81fe221) -> "class":
    XMLHTTP30
# #endif

EXTERN_C const CLSID CLSID_XMLHTTP40

# #ifdef __cplusplus

def DECLSPEC_UUID(e5) -> "class":
    XMLHTTP40
# #endif

EXTERN_C const CLSID CLSID_ServerXMLHTTP

# #ifdef __cplusplus

def DECLSPEC_UUID(dc517dcf0ef1) -> "class":
    ServerXMLHTTP
# #endif

EXTERN_C const CLSID CLSID_ServerXMLHTTP30

# #ifdef __cplusplus

def DECLSPEC_UUID(f88bbe11e4e3) -> "class":
    ServerXMLHTTP30
# #endif

EXTERN_C const CLSID CLSID_ServerXMLHTTP40

# #ifdef __cplusplus

def DECLSPEC_UUID(e5) -> "class":
    ServerXMLHTTP40
# #endif

EXTERN_C const CLSID CLSID_SAXXMLReader

# #ifdef __cplusplus

def DECLSPEC_UUID(e39f0a8d41b9) -> "class":
    SAXXMLReader
# #endif

EXTERN_C const CLSID CLSID_SAXXMLReader30

# #ifdef __cplusplus

def DECLSPEC_UUID(f1713688) -> "class":
    SAXXMLReader30
# #endif

EXTERN_C const CLSID CLSID_SAXXMLReader40

# #ifdef __cplusplus

def DECLSPEC_UUID(af6cd158be0f) -> "class":
    SAXXMLReader40
# #endif

EXTERN_C const CLSID CLSID_MXXMLWriter

# #ifdef __cplusplus

def DECLSPEC_UUID(b7ad152a020) -> "class":
    MXXMLWriter
# #endif

EXTERN_C const CLSID CLSID_MXXMLWriter30

# #ifdef __cplusplus

def DECLSPEC_UUID(a841d9c) -> "class":
    MXXMLWriter30
# #endif

EXTERN_C const CLSID CLSID_MXXMLWriter40

# #ifdef __cplusplus

def DECLSPEC_UUID(e5) -> "class":
    MXXMLWriter40
# #endif

EXTERN_C const CLSID CLSID_MXHTMLWriter

# #ifdef __cplusplus

def DECLSPEC_UUID(b70) -> "class":
    MXHTMLWriter
# #endif

EXTERN_C const CLSID CLSID_MXHTMLWriter30

# #ifdef __cplusplus

def DECLSPEC_UUID(d3bd301146d) -> "class":
    MXHTMLWriter30
# #endif

EXTERN_C const CLSID CLSID_MXHTMLWriter40

# #ifdef __cplusplus

def DECLSPEC_UUID(e5) -> "class":
    MXHTMLWriter40
# #endif

EXTERN_C const CLSID CLSID_SAXAttributes

# #ifdef __cplusplus

def DECLSPEC_UUID(ed802fb0) -> "class":
    SAXAttributes
# #endif

EXTERN_C const CLSID CLSID_SAXAttributes30

# #ifdef __cplusplus

def DECLSPEC_UUID(b9370eba) -> "class":
    SAXAttributes30
# #endif

EXTERN_C const CLSID CLSID_SAXAttributes40

# #ifdef __cplusplus

def DECLSPEC_UUID(e5) -> "class":
    SAXAttributes40
# #endif

EXTERN_C const CLSID CLSID_MXNamespaceManager

# #ifdef __cplusplus

def DECLSPEC_UUID(e5) -> "class":
    MXNamespaceManager
# #endif

EXTERN_C const CLSID CLSID_MXNamespaceManager40

# #ifdef __cplusplus

def DECLSPEC_UUID(e5) -> "class":
    MXNamespaceManager40
# #endif

EXTERN_C const CLSID CLSID_XMLDocument

# #ifdef __cplusplus

def DECLSPEC_UUID(C04FC99C8E) -> "class":
    XMLDocument
# #endif
# #endif /* __MSXML2_LIBRARY_DEFINED__ */

# interface __MIDL_itf_msxml2_0196
# [local]

#----------------------------
# MSXML SPECIFIC ERROR CODES
#----------------------------
E_XML_NOTWF = 0xC00CE223 // Validate failed because the document is not well formed.
E_XML_NODTD = 0xC00CE224 // Validate failed because a DTD/Schema was not specified in the document.
E_XML_INVALID = 0xC00CE225 // Validate failed because of a DTD/Schema violation.
E_XML_BUFFERTOOSMALL = 0xC00CE226 // Buffer passed in is too small to receive the data.
# #ifdef __USE_MSXML2_NAMESPACE__
# #endif


__MIDL_itf_msxml2_0196_v0_0_c_ifspec: "RPC_IF_HANDLE" = None
__MIDL_itf_msxml2_0196_v0_0_s_ifspec: "RPC_IF_HANDLE" = None

# Additional Prototypes for ALL interfaces

# end of Additional Prototypes

# #ifdef __cplusplus
# #endif

# #endif
