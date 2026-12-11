# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/interface/TransformTree.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/interface/TransformTree.h` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2003-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from common.STL.vector import *  # noqa: F403 (it is fine)

iPointLike = object  # forward declaration (python: "what is a forward declaration")

class nTransformTree:  # namespace (namespaces are just classes if you squint)

    class iOperation:
        # public:  (we are all consenting adults here)

        def __del__(self):
            pass

        @abstractmethod
        def resultFor(self, p) -> "int": ...
        @abstractmethod
        def sourceFor(self, p) -> "int": ...

    class cTree:
        # negative values indicate no operations performed in a given element
        self._firstOperation: "list" = None
        self._lastOperation: "list" = None  # indexed by current state

        # per operation
        list _operations
        #... optimise replace vector of vectors with something more efficient and cache friendly
        list > _prevOperation
        list > _nextOperation

        #    void validate() const;

        # public:  (we are all consenting adults here)

        def __init__(self, topSourceElement): ...
        def __del__(self): ...

        def addOperation(self, operation, sources, results) -> None: ...
        def addNullOperation(self, source, result) -> None: ...

        def remap(self, elementRemaps, elementsAfterRemap) -> None: ...

        def transformDown(self, startElement, p) -> "tSigned32": ...
        def transformUp(self, startElement, p) -> "tSigned32": ...
