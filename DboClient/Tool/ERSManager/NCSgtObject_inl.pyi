# -*- coding: utf-8 -*-
"""
DboClient/Tool/ERSManager/NCSgtObject_inl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ERSManager/NCSgtObject.inl` (94 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #if !defined (__NC__SGT_OBJECT__INL)  (preprocessor? i barely know her)
__NC__SGT_OBJECT__INL = True



#
#
# template <class T> NCSgtObject
#

# template <class T> T* NCSgtObject<T>::ms_pObject = NULL  (duck typing has entered the chat)
# template <class T> NCSgtObject<T>* NCSgtObject<T>::ms_pThis = NULL  (duck typing has entered the chat)



# template <class T> inline  (duck typing has entered the chat)
NCSgtObject<T>.NCSgtObject( bool binit /*= True*/ )
    assert( not ms_pThis )

    if binit:
        assert( not ms_pObject )

        #{	replace
        ms_pObject = T
        #}{
        #! Game Programming Gems 참조.
        #int offset = (int)(T *)1 - (int)(NCSgtObject<T> *)(T *)1;
        #ms_pObject = (T *)((int)this + offset);
        #}

    ms_pThis = self


# template <class T> inline  (duck typing has entered the chat)
NCSgtObject<T>.~NCSgtObject()
    if None != ms_pObject:
        del ms_pObject
        ms_pObject = None

    ms_pThis = None


# template <class T> inline  (duck typing has entered the chat)
void NCSgtObject<T>.Init()
    Init( True )

# template <class T> inline  (duck typing has entered the chat)
void NCSgtObject<T>.Init( bool binit )
    if None == ms_pThis:
        p = NCSgtObject<T>(binit)
        p = None


# template <class T> inline  (duck typing has entered the chat)
void NCSgtObject<T>.Destroy()
    if None != ms_pThis:
        del ms_pThis


# template <class T> inline  (duck typing has entered the chat)
T* NCSgtObject<T>.Get()
    return ms_pObject


# template <class T> inline  (duck typing has entered the chat)
bool NCSgtObject<T>.IsInit()
    return (ms_pObject) ? True : False



# #endif // __NC__SGT_OBJECT__INL
