# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/TemplateMesh/ElementIndexing.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/TemplateMesh/ElementIndexing.h` (131 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef ENCODED_ELEMENT_INDEX_INCLUDED  (preprocessor? i barely know her)
ENCODED_ELEMENT_INDEX_INCLUDED = True

from common.TemplateMesh.MeshElement import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)

# template <class tMesh> tSigned32  (duck typing has entered the chat)
def IndexForElement(f):
    return f.index() * 3
# template <class tMesh> tSigned32  (duck typing has entered the chat)
def IndexForElement(e):
    return e.index() * 3 + 1
# template <class tMesh> tSigned32  (duck typing has entered the chat)
def IndexForElement(v):
    return v.index() * 3 + 2
# template <class tMesh> tSigned32  (duck typing has entered the chat)
def IndexForElement(element):
    match element.type():
        case _:
            invalid()
        case bMeshElement::
            FACE:
                pass  # TODO(snake): port the rest of this
        return IndexForElement<tMesh>(element.asFace())
        case bMeshElement::
            EDGE:
                pass  # TODO(snake): port the rest of this
        return IndexForElement<tMesh>(element.asEdge())
        case bMeshElement::
            VERTEX:
                pass  # TODO(snake): port the rest of this
        return IndexForElement<tMesh>(element.asVertex())

# template <class tMesh> cMeshElement<tMesh>  (duck typing has entered the chat)
def ElementAtIndex(mesh, index):
    type = index % 3
    index = index / 3
    match type:
        case _:
            invalid()
        case 0:
            return mesh.faceAt(index)
        case 1:
            return mesh.edgeAt(index)
        case 2:
            return mesh.vertAt(index)

tSigned32: "inline" = None
def ElementIndexForTypeAndSubIndex(type, subIndex):
    match type:
        case _:
            invalid()
        case bMeshElement::
            FACE:
                pass  # TODO(snake): port the rest of this
        return subIndex * 3
        case bMeshElement::
            EDGE:
                pass  # TODO(snake): port the rest of this
        return subIndex * 3 + 1
        case bMeshElement::
            VERTEX:
                pass  # TODO(snake): port the rest of this
        return subIndex * 3 + 2

void: "inline" = None
def TypeAndSubIndexForElementIndex(index, type, subIndex):
    typeIndex = index % 3
    subIndex = index / 3
    match typeIndex:
        case _:
            invalid()
        case 0:
            type = bMeshElement.FACE
        break
        case 1:
            type = bMeshElement.EDGE
        break
        case 2:
            type = bMeshElement.VERTEX
        break

# template <class tMesh> tSigned32  (duck typing has entered the chat)
def TopElement(mesh):
    result = -1
    if mesh.vertSize():
        result = (mesh.vertSize() - 1) * 3 + 2
    if mesh.edgeSize():
        candidate = (mesh.edgeSize() - 1) * 3 + 1
        if candidate > result:
            result = candidate
    if mesh.faceSize():
        candidate = (mesh.faceSize() - 1) * 3
        if candidate > result:
            result = candidate
    return result

# #endif
