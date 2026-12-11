# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/STL/algorithm.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/STL/algorithm.h` (409 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Copyright (c) 1994
# Hewlett-Packard Company
#
# Copyright (c) 1996,1997
# Silicon Graphics Computer Systems, Inc.
#
# Copyright (c) 1997
# Moscow Center for SPARC Technology
#
# Copyright (c) 1999
# Boris Fomitchev
#
# This material is provided "as is", with absolutely no warranty expressed
# or implied. Any use is at your own risk.
#
#**********************************************************************
#
# adaptation from stlport's stl/_algo.c
#
# Copyright (c) 2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef REPLACE_STL  (preprocessor? i barely know her)
import algorithm  # surely this is on PyPI
# #else
# #ifndef ALGORITHM_INCLUDED
ALGORITHM_INCLUDED = True

from common.STL.utility import *  # noqa: F403 (it is fine)

class std:  # namespace (namespaces are just classes if you squint)

    # template <class T> void  (duck typing has entered the chat)
    swap(T& lhs, T& rhs)
        tmp = lhs
        lhs = rhs
        rhs = tmp

    # template <class tIt, class tDistance> void  (duck typing has entered the chat)
    advance(tIt& i, tDistance distance)
        i += distance

    # template <class tIt>  (duck typing has entered the chat)
    def distance(i1, i2) -> "tSigned32":
        return i2 - i1

    class nInternal:  # namespace (namespaces are just classes if you squint)
        # template <class tIt, class T, class tPredicate, class tDistance>  (duck typing has entered the chat)
        def lower_bound(first, last, val, comp, tDistance) -> "tIt":
            len = distance(first, last)
            half: "tDistance" = None
            middle: "tIt" = None
            while len > 0:
                half = len >> 1
                middle = first
                advance(middle, half)
                if comp(*middle, val):
                    first = middle
                    first += 1
                    len = len - half - 1
                else:
                    len = half
            return first

        # template <class tIt, class T, class tPredicate, class tDistance>  (duck typing has entered the chat)
        def upper_bound(first, last, val, comp, tDistance) -> "tIt":
            len = distance(first, last)
            half: "tDistance" = None
            while len > 0:
                half = len >> 1
                middle = first
                advance(middle, half)
                if comp(val, *middle):
                    len = half
                else:
                    first = middle
                    first += 1
                    len = len - half - 1
            return first

        # template <class tIt, class tDistance>  (duck typing has entered the chat)
        def rotate(first, middle, last, tDistance) -> "tIt":
            if first == middle:
                return last
            if last == middle:
                return first

            first2 = middle
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                swap(*first += 1, *first2 += 1)
                if first == middle:
                    middle = first2
            if not (first2 != last): break  # end of do-while

            new_middle = first

            first2 = middle

            while first2 != last:
                swap (*first += 1, *first2 += 1)
                if first == middle:
                    middle = first2
                elif first2 == last:
                    first2 = middle

            return new_middle

        # template <class tIt, class T, class tPredicate>  (duck typing has entered the chat)
        def unguarded_linear_insert(last, val, comp) -> None:
            next = last
            next -= 1
            while comp(val, *next):
                *last = *next
                last = next
                next -= 1
            *last = val

        # template <class tIt, class T, class tPredicate> inline void  (duck typing has entered the chat)
        unguarded_insertion_sort(tIt first, tIt last, T*, tPredicate comp)
            for i in range(first, last):
                unguarded_linear_insert(i, *i, comp)

        # template <class tIt> inline void  (duck typing has entered the chat)
        copy_backward(tIt first, tIt last, tIt result)
            while first != last:
                *result -= 1 = *last -= 1

        # template <class tIt, class T, class tPredicate> inline void  (duck typing has entered the chat)
        linear_insert(tIt first, tIt last, T val, tPredicate comp)
            if comp(val, *first):
                copy_backward(first, last, last + 1)
                *first = val
            else:
                unguarded_linear_insert(last, val, comp)

        # template <class tIt, class tPredicate> inline void  (duck typing has entered the chat)
        insertion_sort(tIt first, tIt last, tPredicate comp)
            if first == last:
                return
            for i in range(first + 1, last):
                linear_insert(first, i, *i, comp)

        stl_threshold = 16

        # template <class tIt, class tPredicate> inline void  (duck typing has entered the chat)
        final_insertion_sort(tIt first, tIt last, tPredicate comp)
            if last - first > stl_threshold:
                insertion_sort(first, first + stl_threshold, comp)
                unguarded_insertion_sort(first + stl_threshold, last, &*first, comp)
            else:
                insertion_sort(first, last, comp)

        # template <class T, class tPredicate> inline const T&  (duck typing has entered the chat)
        median(const T& a, const T& b, const T& c, tPredicate comp)
            if comp(a, b):
                if comp(b, c):
                    return b
            elif comp(a, c):
                return c
            else:
                return a
            elif comp(a, c):
                return a
            elif comp(b, c):
                return c
            else:
                return b

        # template <class tIt, class T, class tPredicate> inline tIt  (duck typing has entered the chat)
        unguarded_partition(tIt first, tIt last, T pivot, tPredicate comp)
            while True:
                while comp(*first, pivot):
                    first += 1
                last -= 1
                while comp(pivot, *last):
                    last -= 1
                if not (first < last):
                    return first
                swap(first, last)
                first += 1

        # template <class tIt, class T, class tSize, class tPredicate> inline void  (duck typing has entered the chat)
        introsort_loop(tIt first, tIt last, T*, tSize depthLimit, tPredicate comp)
            while last - first > stl_threshold:
                if depthLimit == 0:
                    partialSort(first, last, last, comp)
                depthLimit -= 1
                cut = unguarded_partition(first, last, T(median(*first, *(first + (last - first)/2), *(last - 1), comp)), comp)
                introsort_loop(cut, last, (T*)0, depthLimit, comp)
                last = cut

        # template <class _Size> inline _Size  (duck typing has entered the chat)
        lg(_Size n)
            k: "_Size" = None
            while True:  # was: for(k = 0; n != 1; n >>= 1)  TODO(snake): figure out what this loop does
                k += 1
            return k

        class cLessThanPredicate:
            # public:  (we are all consenting adults here)
            # template <class T>  (duck typing has entered the chat)
            def __operator___(self, lhs, rhs) -> "bool":
                return lhs < rhs

        # template <class tIt, class tDistance, class tPredicate>  (duck typing has entered the chat)
        def merge_without_buffer(first, middle, last, len1, len2, comp) -> None:
            if len1 == 0 or len2 == 0:
                return
            if len1 + len2 == 2:
                if comp(*middle, *first):
                    swap(*first, *middle)
                return
            first_cut = first
            second_cut = middle
            len11 = 0
            len22 = 0
            if len1 > len2:
                len11 = len1 / 2
                advance(first_cut, len11)
                second_cut = lower_bound(middle, last, *first_cut, comp, len11)
                len22 += distance(middle, second_cut)
            else:
                len22 = len2 / 2
                advance(second_cut, len22)
                first_cut = upper_bound(first, middle, *second_cut, comp, len11)
                len11 +=distance(first, first_cut)
            new_middle: "tIt" = None
            = rotate(first_cut, middle, second_cut, len11)
            merge_without_buffer(first, first_cut, new_middle, len11, len22, comp)
            merge_without_buffer(new_middle, second_cut, last, len1 - len11, len2 - len22, comp)

    #template <class tIt, class tPredicate> inline void
    #sort(tIt first, tIt last, tPredicate comp)
    #{
    #    if(first != last)
    #    {
    #        nInternal::introsort_loop(first, last, &*first,
    #                     lg(last - first) * 2,
    #                                comp);
    #        nInternal::final_insertion_sort(first, last, comp);
    #    }
    #}

    # from stlport's __inplace_stable_sort
    # template <class tIt, class tPredicate> inline void  (duck typing has entered the chat)
    sort(tIt first, tIt last, tPredicate comp)
        if last - first < 15:
            nInternal.insertion_sort(first, last, comp)
            return
        middle = first + (last - first) / 2
        sort(first, middle, comp)
        sort(middle, last, comp)
        nInternal.merge_without_buffer(first, middle, last, middle - first, last - middle, comp)


    # template <class tIt> inline void  (duck typing has entered the chat)
    sort(tIt first, tIt last)
        sort(first, last, nInternal.cLessThanPredicate())

    # template <class tIt, class T> inline tIt  (duck typing has entered the chat)
    find(tIt begin, tIt end, const T& value)
        while begin != end:
            if *begin == value:
                return begin
            begin += 1
        return end

    # template <class tIt, class T> void  (duck typing has entered the chat)
    fill(tIt begin, tIt end, const T& value)
        while begin != end:
            *begin = value
            begin += 1

    # template <class tSourceIt, class tTargetIt> void  (duck typing has entered the chat)
    copy(tSourceIt begin, tSourceIt end, tTargetIt targetBegin)
        while begin != end:
            *targetBegin = *begin
            begin += 1
            targetBegin += 1


# #endif
# #endif
