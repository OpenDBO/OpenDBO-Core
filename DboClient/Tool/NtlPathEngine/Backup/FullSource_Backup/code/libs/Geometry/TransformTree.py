# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/TransformTree.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/TransformTree.cpp` (218 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.TransformTree import *  # noqa: F403 (it is fine)
from libs.Instrumentation.interface.MemoryReport import *  # noqa: F403 (it is fine)
from common.STL_Helpers import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.Containers.Array import *  # noqa: F403 (it is fine)

using list

class nTransformTree:  # namespace (namespaces are just classes if you squint)

    def __init__(self, topSourceElement):
        _firstOperation.resize(topSourceElement + 1)
        _lastOperation.resize(topSourceElement + 1)
        i: "tSigned32" = None
        for i in range(0, topSourceElement + 1):
            _firstOperation[i] = -2 - i
            _lastOperation[i] = -2 - i

    def __del__(self):
        # #ifdef MEMORY_REPORTS_ON  (preprocessor? i barely know her)
        if True:  # scoped block (python does not have those, so here is an if)
            MEMORY_REPORT_SCOPE("transform tree: sources and results")
            CompletelyClear(_prevOperation)
            CompletelyClear(_nextOperation)
        # #endif
        if True:  # scoped block (python does not have those, so here is an if)
            MEMORY_REPORT_SCOPE("transform tree: allocated operations")
            i: "tSigned32" = None
            for i in range(0, SizeL(_operations)):
                del _operations[i]
        # #ifdef MEMORY_REPORTS_ON
        if True:  # scoped block (python does not have those, so here is an if)
            MEMORY_REPORT_SCOPE("transform tree: other vectors")
            CompletelyClear(_firstOperation)
            CompletelyClear(_lastOperation)
            CompletelyClear(_operations)
        # #endif

    #void
    #cTree::validate() const
    #{
    #    assertD(_transformDown.size() == _transformUp.size());
    #    assertD(_operations.size() == _sources.size());
    #    assertD(_operations.size() == _results.size());
    #    cArray<char> elementUsedAsSource(SizeL(_transformDown), false);
    #    cArray<char> elementUsedAsResult(SizeL(_transformDown), false);
    #    tSigned32 elements = static_cast<tSigned32>(SizeL(_transformDown));
    #    tSigned32 i;
    #    for(i = 0; i < SizeL(_operations); i++)
    #    {
    #        tSigned32 j;
    #        for(j = 0; j < SizeL(_sources[i]); j++)
    #        {
    #            tSigned32 element = _sources[i][j];
    #            assertD(element >= 0);
    #            assertD(element < elements);
    #            elementUsedAsSource[element] = true;
    #            assertD(_transformDown[element] == i + 1);
    #        }
    #        for(j = 0; j < SizeL(_results[i]); j++)
    #        {
    #            tSigned32 element = _results[i][j];
    #            assertD(element >= 0);
    #            assertD(element < elements);
    #            elementUsedAsResult[element] = true;
    #            assertD(_transformUp[element] == i + 1);
    #        }
    #    }
    #    for(i = 0; i < SizeL(_transformDown); i++)
    #    {
    #        if(!elementUsedAsSource[i])
    #        {
    #            assertD(_transformDown[i] == 0);
    #        }
    #        if(!elementUsedAsResult[i])
    #        {
    #            assertD(_transformUp[i] == 0);
    #        }
    #    }
    #}

    void
    def addOperation(self, operation, sources, results):
        newOperation = SizeL(_operations)
        _operations.push_back(operation)
        _prevOperation.push_back(vector<tSigned32>())
        _prevOperation.back().resize(sources.size())
        _nextOperation.push_back(vector<tSigned32>())
        _nextOperation.back().resize(results.size())
        i: "tSigned32" = None
        for i in range(0, SizeL(sources)):
            source = sources[i]
            lastOperation = _lastOperation[source]
            if lastOperation < 0:
                # no operations yet on this source element
                _firstOperation[source] = newOperation
            else:
                # update results of the last operation on this element to point to the new operation
                for j in range(0, SizeL(_nextOperation[lastOperation])):
                    if _nextOperation[lastOperation][j] == -2 - source:
                        _nextOperation[lastOperation][j] = newOperation
            _prevOperation.back()[i] = lastOperation
        for i in range(0, SizeL(results)):
            result = results[i]
            if result >= SizeL(_lastOperation):
                _lastOperation.resize(result + 1, -1)
            _lastOperation[result] = newOperation
            _nextOperation.back()[i] = -2 - result

    void
    def remap(self, elementRemaps, elementsAfterRemap):
        i: "tSigned32" = None
        for i in range(0, SizeL(_firstOperation)):
            if _firstOperation[i] >= 0:
                continue
            assertD(_firstOperation[i] != -1)
            beforeRemap = -2 - _firstOperation[i]
            afterRemap = elementRemaps[beforeRemap]
            _firstOperation[i] = -2 - afterRemap
        assertD(elementRemaps.size() == _lastOperation.size())
            list remapped_lastOperation(elementsAfterRemap)
            for i in range(0, SizeL(elementRemaps)):
                if elementRemaps[i] == -1:
                    continue
                remapped_lastOperation[elementRemaps[i]] = _lastOperation[i]
            _lastOperation.swap(remapped_lastOperation)
        for i in range(0, SizeL(_nextOperation)):
            for j in range(0, SizeL(_nextOperation[i])):
                if _nextOperation[i][j] < 0:
                    assertD(_nextOperation[i][j] != -1)
                    beforeRemap = -2 - _nextOperation[i][j]
                    afterRemap = elementRemaps[beforeRemap]
                    _nextOperation[i][j] = -2 - afterRemap

    tSigned32
    def transformDown(self, element, p):
        operation = _firstOperation[element]
        while operation >= 0:
            result = _operations[operation].resultFor(p)
            operation = _nextOperation[operation][result]
        assertD(operation != -1)
        return -2 - operation
    tSigned32
    def transformUp(self, element, p):
        operation = _lastOperation[element]
        while operation >= 0:
            source = _operations[operation].sourceFor(p)
            operation = _prevOperation[operation][source]
        assertD(operation != -1)
        return -2 - operation
