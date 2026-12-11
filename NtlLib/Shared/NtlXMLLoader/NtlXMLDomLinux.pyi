# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlXMLLoader/NtlXMLDomLinux.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlXMLLoader/NtlXMLDomLinux.h` (142 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# NtlXMLDomLinux.h - the small part of the MSXML DOM the server uses, on pugixml
#
# Linux only. On Windows NtlXMLDoc.h keeps using MSXML (COM) exactly as before.
#
# Callers of CNtlXMLDoc use raw IXMLDOMNode* / IXMLDOMNodeList* pointers with
# COM rules (every returned pointer is released by the caller with Release()).
# These classes keep that contract so the shared code compiles unchanged:
#   IXMLDOMNode:     get_nodeName, get_nodeType, get_text, get_childNodes,
#                    get_firstChild, get_lastChild, get_nextSibling,
#                    get_previousSibling, get_parentNode, selectSingleNode,
#                    selectNodes, AddRef, Release
#   IXMLDOMNodeList: get_length, get_item, nextNode, reset, AddRef, Release
# HRESULTs follow MSXML: S_OK, S_FALSE (+ NULL) when there is nothing to return,
# E_INVALIDARG / E_POINTER / E_FAIL on bad input.
#
# Node selection follows MSXML 3.0 (DOMDocument30), whose default selection
# language is XSL Patterns, not XPath: "[n]" is a ZERO-based child index
# (the tables read "/dataroot/<sheet>[0]" as the header row). Simple paths
# (a/b/c, /a/b[3]) are evaluated directly; anything else goes to pugixml's
# XPath engine with numeric predicates shifted to one-based.
#
# Nodes keep their document alive (shared reference), like COM nodes do, so a
# node released after CNtlXMLDoc::Destroy() is still valid.
#
# See docs/LINUX-SERVER.md and NtlXMLDocLinux.cpp.
#*****************************************************************************
# #ifndef _NTL_XML_DOM_LINUX_H_  (preprocessor? i barely know her)
_NTL_XML_DOM_LINUX_H_ = True

# #if !defined(_WIN32)

from ...NtlPlatform.NtlPlatform import *  # noqa: F403 (it is fine)
import atomic  # surely this is on PyPI
import vector  # surely this is on PyPI

class pugi:  # namespace (namespaces are just classes if you squint)
    xml_node_struct: "struct" = None
sNtlXmlDocState = object  # forward declaration (python: "what is a forward declaration")  # pugixml document + shared reference count (NtlXMLDocLinux.cpp)

# #ifndef E_POINTER
E_POINTER = ((HRESULT)0x80004003)
# #endif
# #ifndef E_INVALIDARG
E_INVALIDARG = ((HRESULT)0x80070057)
# #endif

class tagDOMNodeType(IntEnum):
    NODE_INVALID = 0
    NODE_ELEMENT = 1
    NODE_ATTRIBUTE = 2
    NODE_TEXT = 3
    NODE_CDATA_SECTION = 4
    NODE_ENTITY_REFERENCE = 5
    NODE_ENTITY = 6
    NODE_PROCESSING_INSTRUCTION = 7
    NODE_COMMENT = 8
    NODE_DOCUMENT = 9
    NODE_DOCUMENT_TYPE = 10
    NODE_DOCUMENT_FRAGMENT = 11
    NODE_NOTATION = 12

IXMLDOMNodeList = object  # forward declaration (python: "what is a forward declaration")

class IXMLDOMNode:
    # public:  (we are all consenting adults here)
    # Internal: created by NtlXMLDocLinux.cpp only (starts with one reference).
    def __init__(self, pDoc, pNode): ...

    def AddRef(self) -> "ULONG": ...
    def Release(self) -> "ULONG": ...

    def get_nodeName(self, pName) -> "HRESULT": ...
    def get_nodeType(self, pType) -> "HRESULT": ...
    def get_text(self, pText) -> "HRESULT": ...  # descendants' text, leading/trailing white space trimmed (preserveWhiteSpace = false)
    def get_childNodes(self, ppList) -> "HRESULT": ...
    def get_firstChild(self, ppNode) -> "HRESULT": ...
    def get_lastChild(self, ppNode) -> "HRESULT": ...
    def get_nextSibling(self, ppNode) -> "HRESULT": ...
    def get_previousSibling(self, ppNode) -> "HRESULT": ...
    def get_parentNode(self, ppNode) -> "HRESULT": ...
    def selectSingleNode(self, pwszPattern, ppNode) -> "HRESULT": ...
    def selectNodes(self, pwszPattern, ppList) -> "HRESULT": ...

    # Linux-only helper used by CNtlXMLDoc::GetTextWithAttributeName (MSXML goes through
    # get_attributes()->getNamedItem()->get_nodeValue()). S_FALSE + NULL when missing.
    def GetAttributeValueLinux(self, pwszName, pValue) -> "HRESULT": ...

    def GetPugiNodeLinux(self) -> "pugi.xml_node_struct":
        return m_pNode
    def GetDocStateLinux(self) -> "sNtlXmlDocState":
        return m_pDoc

    # protected:  (we are all consenting adults here)
    def __del__(self): ...

    # private:  (we are all consenting adults here)
    IXMLDOMNode( const IXMLDOMNode& ) = delete
    self.operator = ( const IXMLDOMNode& ) = delete

    self.m_refs: "std.atomic<ULONG>" = None
    self.m_pDoc: "sNtlXmlDocState" = None
    self.m_pNode: "pugi.xml_node_struct" = None

# The document node (CNtlXMLDoc::GetDocument()).
class IXMLDOMDocument(IXMLDOMNode):
    # public:  (we are all consenting adults here)
    def __init__(self, pDoc, pDoc, pNode):
        pass

class IXMLDOMNodeList:
    # public:  (we are all consenting adults here)
    # Internal: created by NtlXMLDocLinux.cpp only (starts with one reference).
    def __init__(self, pDoc, nodes): ...

    def AddRef(self) -> "ULONG": ...
    def Release(self) -> "ULONG": ...

    def get_length(self, pLength) -> "HRESULT": ...
    def get_length(self, pLength) -> "HRESULT": ...  # MSXML takes long*; on Windows LONG is long, callers use both
    def get_item(self, index, ppNode) -> "HRESULT": ...  # S_FALSE + NULL when out of range
    def nextNode(self, ppNode) -> "HRESULT": ...
    def reset(self) -> "HRESULT": ...

    # private:  (we are all consenting adults here)
    def __del__(self): ...
    IXMLDOMNodeList( const IXMLDOMNodeList& ) = delete
    self.operator = ( const IXMLDOMNodeList& ) = delete

    self.m_refs: "std.atomic<ULONG>" = None
    self.m_pDoc: "sNtlXmlDocState" = None
    list m_nodes
    self.m_cursor: "size_t" = None

# #endif // !_WIN32

# #endif // _NTL_XML_DOM_LINUX_H_
