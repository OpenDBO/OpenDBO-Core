# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/Threads.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Util/Threads.h` (609 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# The Loki Library
# Copyright (c) 2001 by Andrei Alexandrescu
# This code accompanies the book:
# Alexandrescu, Andrei. "Modern C++ Design: Generic Programming and Design
#     Patterns Applied". Copyright (c) 2001. Addison-Wesley.
# Permission to use, copy, modify, distribute and sell this software for any
#     purpose is hereby granted without fee, provided that the above copyright
#     notice appear in all copies and that both that copyright notice and this
#     permission notice appear in supporting documentation.
# The author or Addison-Wesley Longman make no representations about the
#     suitability of this software for any purpose. It is provided "as is"
#     without express or implied warranty.
#//////////////////////////////////////////////////////////////////////////////
# #ifndef LOKI_THREADS_INC_  (preprocessor? i barely know her)
LOKI_THREADS_INC_ = True

# $Id: Threads.h 902 2008-11-10 05:47:06Z rich_sposato $


#/  @defgroup  ThreadingGroup Threading
#/  Policies to for the threading model:
#/
#/  - SingleThreaded
#/  - ObjectLevelLockable
#/  - ClassLevelLockable
#/
#/  All classes in Loki have configurable threading model.
#/
#/  The macro LOKI_DEFAULT_THREADING selects the default
#/  threading model for certain components of Loki
#/  (it affects only default template arguments)
#/
#/  \par Usage:
#/
#/  To use a specific threading model define
#/
#/  - nothing, single-theading is default
#/  - LOKI_OBJECT_LEVEL_THREADING for object-level-threading
#/  - LOKI_CLASS_LEVEL_THREADING for class-level-threading
#/
#/  \par Supported platfroms:
#/
#/  - Windows (windows.h)
#/  - POSIX (pthread.h):
#/    No recursive mutex support with pthread.
#/    This means: calling Lock() on a Loki::Mutex twice from the
#/    same thread before unlocking the mutex deadlocks the system.
#/    To avoid this redesign your synchronization. See also:
#/    http://sourceforge.net/tracker/index.php?func=detail&aid=1516182&group_id=29557&atid=396647


import cassert  # surely this is on PyPI


# #if defined(LOKI_CLASS_LEVEL_THREADING) || defined(LOKI_OBJECT_LEVEL_THREADING)

LOKI_DEFAULT_THREADING_NO_OBJ_LEVEL = .Loki.ClassLevelLockable

# #if defined(LOKI_CLASS_LEVEL_THREADING) && !defined(LOKI_OBJECT_LEVEL_THREADING)
LOKI_DEFAULT_THREADING = .Loki.ClassLevelLockable
# #else
LOKI_DEFAULT_THREADING = .Loki.ObjectLevelLockable
# #endif

# #if defined(_WIN32) || defined(_WIN64)
import windows  # surely this is on PyPI
LOKI_WINDOWS_H = True
# #else
import pthread  # surely this is on PyPI
LOKI_PTHREAD_H = True
# #endif

# #else

LOKI_DEFAULT_THREADING = .Loki.SingleThreaded
LOKI_DEFAULT_THREADING_NO_OBJ_LEVEL = .Loki.SingleThreaded

# #endif

# #ifndef LOKI_DEFAULT_MUTEX
LOKI_DEFAULT_MUTEX = .Loki.Mutex
# #endif

# #ifdef LOKI_WINDOWS_H

LOKI_THREADS_MUTEX = lambda x: CRITICAL_SECTION (x);
LOKI_THREADS_MUTEX_INIT = lambda x: .InitializeCriticalSection (x)
LOKI_THREADS_MUTEX_DELETE = lambda x: .DeleteCriticalSection (x)
LOKI_THREADS_MUTEX_LOCK = lambda x: .EnterCriticalSection (x)
LOKI_THREADS_MUTEX_UNLOCK = lambda x: .LeaveCriticalSection (x)
LOKI_THREADS_LONG = LONG
LOKI_THREADS_MUTEX_CTOR = lambda x: None

LOKI_THREADS_ATOMIC_FUNCTIONS = True
static IntType AtomicMultiply(volatile IntType& lval, const IntType val) \
{ \
.EnterCriticalSection( atomic_mutex_ ); \
lval *= val
\
.LeaveCriticalSection( atomic_mutex_ ); \
return lval
\
\
\
static IntType AtomicDivide(volatile IntType& lval, const IntType val) \
{ \
.EnterCriticalSection( atomic_mutex_ ); \
lval /= val
\
.LeaveCriticalSection( atomic_mutex_ ); \
return lval
\
\
\
static IntType AtomicIncrement(volatile IntType& lval) \
{ \
.EnterCriticalSection( atomic_mutex_ ); \
lval += 1
\
.LeaveCriticalSection( atomic_mutex_ ); \
return lval
\
\
\
static IntType AtomicDecrement(volatile IntType& lval) \
{ \
.EnterCriticalSection( atomic_mutex_ ); \
lval -= 1
\
.LeaveCriticalSection( atomic_mutex_ ); \
return lval
\
\
\
static void AtomicAssign(volatile IntType& lval, const IntType val) \
\
static void AtomicAssign(IntType& lval, volatile const IntType& val) \
\
static IntType AtomicIncrement(volatile IntType& lval, const IntType compare, bool & matches ) \
{ \
.EnterCriticalSection( atomic_mutex_ ); \
lval += 1
\
matches = ( lval == compare ); \
.LeaveCriticalSection( atomic_mutex_ ); \
return lval
\
\
\
static IntType AtomicDecrement(volatile IntType& lval, const IntType compare, bool & matches ) \
{ \
.EnterCriticalSection( atomic_mutex_ ); \
lval -= 1
\
matches = ( lval == compare ); \
.LeaveCriticalSection( atomic_mutex_ ); \
return lval
\
\
\
static IntType AtomicAdd(volatile IntType& lval, const IntType val, const IntType compare, bool & matches ) \
{ \
.EnterCriticalSection( atomic_mutex_ ); \
lval += val
\
matches = ( lval == compare ); \
.LeaveCriticalSection( atomic_mutex_ ); \
return lval
\
\
\
static IntType AtomicSubtract(volatile IntType& lval, const IntType val, const IntType compare, bool & matches ) \
{ \
.EnterCriticalSection( atomic_mutex_ ); \
lval -= val
\
matches = ( lval == compare ); \
.LeaveCriticalSection( atomic_mutex_ ); \
return lval
\
\
\
static IntType AtomicMultiply(volatile IntType& lval, const IntType val, const IntType compare, bool & matches ) \
{ \
.EnterCriticalSection( atomic_mutex_ ); \
lval *= val
\
matches = ( lval == compare ); \
.LeaveCriticalSection( atomic_mutex_ ); \
return lval
\
\
\
static IntType AtomicDivide(volatile IntType& lval, const IntType val, const IntType compare, bool & matches ) \
{ \
.EnterCriticalSection( atomic_mutex_ ); \
lval /= val
\
matches = ( lval == compare ); \
.LeaveCriticalSection( atomic_mutex_ ); \
return lval
\

# #elif defined(LOKI_PTHREAD_H)


LOKI_THREADS_MUTEX = lambda x: pthread_mutex_t (x);

LOKI_THREADS_MUTEX_INIT = lambda x: .pthread_mutex_init(x, 0)

# define to 1 to enable recursive mutex support
# #if 0
# experimental recursive mutex support
LOKI_THREADS_MUTEX_CTOR = lambda x: : x(PTHREAD_RECURSIVE_MUTEX_INITIALIZER_NP)
# #else
# no recursive mutex support
LOKI_THREADS_MUTEX_CTOR = lambda x: None
# #endif

LOKI_THREADS_MUTEX_DELETE = lambda x: .pthread_mutex_destroy (x)
LOKI_THREADS_MUTEX_LOCK = lambda x: .pthread_mutex_lock (x)
LOKI_THREADS_MUTEX_UNLOCK = lambda x: .pthread_mutex_unlock (x)
LOKI_THREADS_LONG = long

LOKI_THREADS_ATOMIC = lambda x: None
pthread_mutex_lock(atomic_mutex_); \
x
\
pthread_mutex_unlock(atomic_mutex_)

LOKI_THREADS_ATOMIC_FUNCTIONS = True
\
atomic_mutex_: "pthread_mutex_t" = None
\
\
static IntType AtomicMultiply(volatile IntType& lval, const IntType val) \
{ \
.pthread_mutex_lock( atomic_mutex_ ); \
lval *= val
\
.pthread_mutex_unlock( atomic_mutex_ ); \
return lval
\
\
\
static IntType AtomicDivide(volatile IntType& lval, const IntType val) \
{ \
.pthread_mutex_lock( atomic_mutex_ ); \
lval /= val
\
.pthread_mutex_unlock( atomic_mutex_ ); \
return lval
\
\
\
static IntType AtomicIncrement(volatile IntType& lval) \
{ \
.pthread_mutex_lock( atomic_mutex_ ); \
lval += 1
\
.pthread_mutex_unlock( atomic_mutex_ ); \
return lval
\
\
\
static IntType AtomicDecrement(volatile IntType& lval) \
{ \
.pthread_mutex_lock( atomic_mutex_ ); \
lval -= 1
\
.pthread_mutex_unlock( atomic_mutex_ ); \
return lval
\
\
\
static void AtomicAssign(volatile IntType& lval, const IntType val) \
{ \
.pthread_mutex_lock( atomic_mutex_ ); \
lval = val
\
.pthread_mutex_unlock( atomic_mutex_ ); \
\
\
static void AtomicAssign(IntType& lval, volatile const IntType& val) \
{ \
.pthread_mutex_lock( atomic_mutex_ ); \
lval = val
\
.pthread_mutex_unlock( atomic_mutex_ ); \
\
\
static IntType AtomicIncrement(volatile IntType& lval, const IntType compare, bool & matches ) \
{ \
.pthread_mutex_lock( atomic_mutex_ ); \
lval += 1
\
matches = ( compare == lval ); \
.pthread_mutex_unlock( atomic_mutex_ ); \
return lval
\
\
\
static IntType AtomicDecrement(volatile IntType& lval, const IntType compare, bool & matches ) \
{ \
.pthread_mutex_lock( atomic_mutex_ ); \
lval -= 1
\
matches = ( compare == lval ); \
.pthread_mutex_unlock( atomic_mutex_ ); \
return lval
\
\
static IntType AtomicMultiply(volatile IntType& lval, const IntType val, const IntType compare, bool & matches ) \
{ \
.pthread_mutex_lock( atomic_mutex_ ); \
lval *= val
\
matches = ( lval == compare ); \
.pthread_mutex_unlock( atomic_mutex_ ); \
return lval
\
\
\
static IntType AtomicDivide(volatile IntType& lval, const IntType val, const IntType compare, bool & matches ) \
{ \
.pthread_mutex_lock( atomic_mutex_ ); \
lval /= val
\
matches = ( lval == compare ); \
.pthread_mutex_unlock( atomic_mutex_ ); \
return lval
\

# #else // single threaded

LOKI_THREADS_MUTEX = lambda x: None
LOKI_THREADS_MUTEX_INIT = lambda x: None
LOKI_THREADS_MUTEX_DELETE = lambda x: None
LOKI_THREADS_MUTEX_LOCK = lambda x: None
LOKI_THREADS_MUTEX_UNLOCK = lambda x: None
LOKI_THREADS_LONG = True
LOKI_THREADS_MUTEX_CTOR = lambda x: None

# #endif



class Loki:  # namespace (namespaces are just classes if you squint)

    #//////////////////////////////////////////////////////////////////////////////
    #/  \class Mutex
    #
    #/  \ingroup ThreadingGroup
    #/  A simple and portable Mutex.  A default policy class for locking objects.
    #//////////////////////////////////////////////////////////////////////////////

    class Mutex:
        # public:  (we are all consenting adults here)
        def __init__(self, mtx_):
            LOKI_THREADS_MUTEX_INIT(mtx_)
        def __del__(self):
            LOKI_THREADS_MUTEX_DELETE(mtx_)
        def Lock(self) -> None:
            LOKI_THREADS_MUTEX_LOCK(mtx_)
        def Unlock(self) -> None:
            LOKI_THREADS_MUTEX_UNLOCK(mtx_)
        # private:  (we are all consenting adults here)
        #/ Copy-constructor not implemented.
        def __init__(self, Mutex): ...
        #/ Copy-assignement operator not implemented.
        self.operator = (const Mutex &)
        def LOKI_THREADS_MUTEX(self, mtx_):
            pass  # TODO(snake): port the rest of this


        #//////////////////////////////////////////////////////////////////////////////
        #/  \class SingleThreaded
        #/
        #/  \ingroup ThreadingGroup
        #/  Implementation of the ThreadingModel policy used by various classes
        #/  Implements a single-threaded model; no synchronization
        #//////////////////////////////////////////////////////////////////////////////
        # template <class Host, class MutexPolicy = LOKI_DEFAULT_MUTEX>  (duck typing has entered the chat)
    class SingleThreaded:
        # public:  (we are all consenting adults here)
        #/ \struct Lock
        #/ Dummy Lock class
        @dataclass  # was a struct
        class Lock:
            def __init__(self):
                pass
            def __init__(self, SingleThreaded):
                pass
            def __init__(self, SingleThreaded):
                pass

        VolatileType = Host

        IntType = int

        def AtomicAdd(self, lval, val) -> "IntType":
            pass  # TODO(snake): port the rest of this

        def AtomicSubtract(self, lval, val) -> "IntType":
            pass  # TODO(snake): port the rest of this

        def AtomicMultiply(self, lval, val) -> "IntType":
            pass  # TODO(snake): port the rest of this

        def AtomicDivide(self, lval, val) -> "IntType":
            pass  # TODO(snake): port the rest of this

        def AtomicIncrement(self, lval) -> "IntType":
            pass  # TODO(snake): port the rest of this

        def AtomicDecrement(self, lval) -> "IntType":
            pass  # TODO(snake): port the rest of this

        def AtomicAssign(self, lval, val) -> None:
            pass  # TODO(snake): port the rest of this

        def AtomicAssign(self, lval, val) -> None:
            pass  # TODO(snake): port the rest of this

        def AtomicAdd(self, lval, val, compare, matches) -> "IntType":
            lval += val
            matches = ( lval == compare )
            return lval

        def AtomicSubtract(self, lval, val, compare, matches) -> "IntType":
            lval -= val
            matches = ( lval == compare )
            return lval

        def AtomicMultiply(self, lval, val, compare, matches) -> "IntType":
            lval *= val
            matches = ( lval == compare )
            return lval

        def AtomicDivide(self, lval, val, compare, matches) -> "IntType":
            lval /= val
            matches = ( lval == compare )
            return lval

        def AtomicIncrement(self, lval, compare, matches) -> "IntType":
            lval += 1
            matches = ( lval == compare )
            return lval

        def AtomicDecrement(self, lval, compare, matches) -> "IntType":
            lval -= 1
            matches = ( lval == compare )
            return lval



    # #if defined(LOKI_WINDOWS_H) || defined(LOKI_PTHREAD_H)

    #//////////////////////////////////////////////////////////////////////////////
    #/  \class ObjectLevelLockable
    #/
    #/  \ingroup ThreadingGroup
    #/  Implementation of the ThreadingModel policy used by various classes
    #/  Implements a object-level locking scheme
    #//////////////////////////////////////////////////////////////////////////////
    # template < class Host, class MutexPolicy = LOKI_DEFAULT_MUTEX >  (duck typing has entered the chat)
    class ObjectLevelLockable:
        self.mtx_: "MutexPolicy" = None

        # public:  (we are all consenting adults here)
        def __init__(self, mtx_):
            pass

        def __init__(self, mtx_):
            pass

        def __del__(self):
            pass

        Lock = object  # forward declaration (python: "what is a forward declaration")
        # friend class Lock  (python has no friends)

        #/  \struct Lock
        #/  Lock class to lock on object level
        class Lock:
            # public:  (we are all consenting adults here)

            #/ Lock object
            def __init__(self, host):
                host_.mtx_.Lock()

            #/ Lock object
            def __init__(self, host):
                host_.mtx_.Lock()

            #/ Unlock object
            def __del__(self):
                host_.mtx_.Unlock()

            # private:  (we are all consenting adults here)
            #/ private by design of the object level threading
            def __init__(self): ...
            def __init__(self, Lock): ...
            self.operator = (const Lock&)
            self.host_: "ObjectLevelLockable" = None

        VolatileType = volatile Host

        IntType = LOKI_THREADS_LONG

        LOKI_THREADS_ATOMIC_FUNCTIONS


    # #ifdef LOKI_PTHREAD_H
    # template <class Host, class MutexPolicy>  (duck typing has entered the chat)
    pthread_mutex_t ObjectLevelLockable<Host, MutexPolicy>.atomic_mutex_ = PTHREAD_MUTEX_INITIALIZER
    # #endif

    #//////////////////////////////////////////////////////////////////////////////
    #/  \class ClassLevelLockable
    #/
    #/  \ingroup ThreadingGroup
    #/  Implementation of the ThreadingModel policy used by various classes
    #/  Implements a class-level locking scheme
    #//////////////////////////////////////////////////////////////////////////////
    # template <class Host, class MutexPolicy = LOKI_DEFAULT_MUTEX >  (duck typing has entered the chat)
    class ClassLevelLockable:
        @dataclass  # was a struct
        class Initializer:
            self.init_: "bool" = None
            self.mtx_: "MutexPolicy" = None

            def __init__(self, mtx_):
                init_ = True

            def __del__(self):
                assert(init_)

        self.initializer_: "Initializer" = None

        # public:  (we are all consenting adults here)

        Lock = object  # forward declaration (python: "what is a forward declaration")
        # friend class Lock  (python has no friends)

        #/  \struct Lock
        #/  Lock class to lock on class level
        class Lock:
            # public:  (we are all consenting adults here)

            #/ Lock class
            def __init__(self):
                assert(initializer_.init_)
                initializer_.mtx_.Lock()

            #/ Lock class
            def __init__(self, ClassLevelLockable):
                assert(initializer_.init_)
                initializer_.mtx_.Lock()

            #/ Lock class
            def __init__(self, ClassLevelLockable):
                assert(initializer_.init_)
                initializer_.mtx_.Lock()

            #/ Unlock class
            def __del__(self):
                assert(initializer_.init_)
                initializer_.mtx_.Unlock()

            # private:  (we are all consenting adults here)
            def __init__(self, Lock): ...
            self.operator = (const Lock&)

        VolatileType = volatile Host

        IntType = LOKI_THREADS_LONG

        LOKI_THREADS_ATOMIC_FUNCTIONS


    # #ifdef LOKI_PTHREAD_H
    # template <class Host, class MutexPolicy>  (duck typing has entered the chat)
    pthread_mutex_t ClassLevelLockable<Host, MutexPolicy>.atomic_mutex_ = PTHREAD_MUTEX_INITIALIZER
    # #endif

    # template < class Host, class MutexPolicy >  (duck typing has entered the chat)
    typename ClassLevelLockable< Host, MutexPolicy >.Initializer
    ClassLevelLockable< Host, MutexPolicy >.initializer_

    # #endif // #if defined(LOKI_WINDOWS_H) || defined(LOKI_PTHREAD_H)

# namespace Loki


# #endif // end file guardian
