# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/Containers/ListSort.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/Containers/ListSort.h` (130 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# template<class predicate, class T>  (duck typing has entered the chat)
def ListMerge(thislist, _X, _Pr) -> None:
    if &_X != thislist:
        typename T.iterator _F1 = thislist.begin(), _L1 = thislist.end()
        typename T.iterator _F2 = _X.begin(), _L2 = _X.end()
        while _F1 != _L1 and _F2 != _L2:
            if _Pr(*_F2, *_F1):
                typename T.iterator _Mid2 = _F2
                thislist.splice(_F1, _X, _F2, _Mid2 += 1)
                _F2 = _Mid2
            else:
                _F1 += 1
        if _F2 != _L2:
            thislist.splice(_L1, _X, _F2, _L2)

#template<class tPredicate, class T>
#void ListMerge(T& target, T& to_merge, tPredicate predicate)
#{
#    typedef typename T::iterator iterator;
#    assertD(&to_merge != &target);
#    iterator target_begin = target.begin();
#    iterator target_end = target.end();
#    iterator to_merge_begin = to_merge.begin();
#    iterator to_merge_end = to_merge.end();
#    while(target_begin != target_end && to_merge_begin != to_merge_end)
#    {
#        if(predicate(*to_merge_begin, *target_begin))
#        {
#            iterator i = to_merge_begin;
#            target.splice(target_begin, to_merge, to_merge_begin, ++i);
#            to_merge_begin = i;
#        }
#        else
#        {
#            ++target_begin;
#        }
#    }
#    if(to_merge_begin != to_merge_end)
#    {
#        target.splice(target_end, to_merge, to_merge_begin, to_merge_end);
#    }
#}

#template<class tPredicate, class T>
#void ListSort(T& to_sort, tPredicate predicate)
#{
#    if(2 <= to_sort.size())
#    {
#        const size_t BUFFER_SIZE = 10;
#        T temp;
#        T buffer[BUFFER_SIZE + 1];
#        size_t position = 0;
#        while (!to_sort.empty())
#        {
#            temp.splice(temp.begin(), to_sort, to_sort.begin());
#            size_t i;
#            for(i = 0; i < position && !buffer[i].empty(); ++i)
#            {
#                ListMerge(buffer[i], temp, predicate);
#                buffer[i].swap(temp);
#            }
#            if(i == BUFFER_SIZE)
#            {
#                ListMerge(buffer[i], temp, predicate);
#            }
#            else
#            {
#                buffer[i].swap(temp);
#                if(i == position)
#                {
#                    ++position;
#                }
#            }
#        }
#        while (0 < position)
#        {
#            ListMerge(to_sort, buffer[--position], predicate);
#        }
#    }
#}
# template<class predicate, class T>  (duck typing has entered the chat)
def ListSort(thislist, _Pr) -> None:
    if 2 <= thislist.size():
        maxN = 15
        _X: "T" = None
        _A = [None] * maxN + 1  # was T[maxN + 1]
        _N = 0
        while not thislist.empty():
            _X.splice(_X.begin(), thislist, thislist.begin())
            _I: "tSigned32" = None
            for _I in range(0, _N and not _A[_I].empty()):
                ListMerge(_A[_I],_X, _Pr)
                _A[_I].swap(_X)
            if _I == maxN:
                ListMerge(_A[_I],_X, _Pr)
            else:
                _A[_I].swap(_X)
                if _I == _N:
                    _N += 1
        while 0 < _N:
            ListMerge(thislist,_A[_N -= 1], _Pr)
