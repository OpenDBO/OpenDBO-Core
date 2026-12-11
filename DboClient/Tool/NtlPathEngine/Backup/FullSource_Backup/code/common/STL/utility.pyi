# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/STL/utility.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/STL/utility.h` (80 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef REPLACE_STL  (preprocessor? i barely know her)
import utility  # surely this is on PyPI
# #else
# #ifndef UTILITY_INCLUDED
UTILITY_INCLUDED = True

class std:  # namespace (namespaces are just classes if you squint)

    # template <class tFirst, class tSecond>  (duck typing has entered the chat)
    class pair:
        # public:  (we are all consenting adults here)

        def __init__(self):
            first(tFirst()),
        def second(self, tSecond):
            pass  # TODO(snake): port the rest of this
        def __init__(self, first, second):
            first(first),
        def second(self, second):
            pass  # TODO(snake): port the rest of this
        # template <class tRHSFirst, class tRHSSecond>  (duck typing has entered the chat)
        def __init__(self, rhs):
            first(rhs.first),
        def second(self, second):
            pass  # TODO(snake): port the rest of this
        self.first: "tFirst" = None
        self.second: "tSecond" = None

    # template <class tFirst, class tSecond> inline bool  (duck typing has entered the chat)
    operator==(const pair<tFirst, tSecond>& lhs, const pair<tFirst, tSecond>& rhs)
        return lhs.first == rhs.first and lhs.second == rhs.second
    # template <class tFirst, class tSecond> inline bool  (duck typing has entered the chat)
    operator!=(const pair<tFirst, tSecond>& lhs, const pair<tFirst, tSecond>& rhs)
        return not (lhs == rhs)
    # template <class tFirst, class tSecond> inline bool  (duck typing has entered the chat)
    operator<(const pair<tFirst, tSecond>& lhs, const pair<tFirst, tSecond>& rhs)
        return lhs.first < rhs.first or not (rhs.first < lhs.first) and lhs.second < rhs.second
    # template <class tFirst, class tSecond> inline bool  (duck typing has entered the chat)
    operator>(const pair<tFirst, tSecond>& lhs, const pair<tFirst, tSecond>& rhs)
        return rhs < lhs
    # template<class tFirst, class tSecond> inline bool  (duck typing has entered the chat)
    operator<=(const pair<tFirst, tSecond>& lhs, const pair<tFirst, tSecond>& rhs)
        return not (rhs < lhs)
    # template<class tFirst, class tSecond> inline bool  (duck typing has entered the chat)
    operator>=(const pair<tFirst, tSecond>& lhs, const pair<tFirst, tSecond>& rhs)
        return not (lhs < rhs)


# #endif
# #endif
