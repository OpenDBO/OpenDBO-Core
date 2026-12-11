# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/mysql/psi/mysql_thread.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/mysql/psi/mysql_thread.h` (1324 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2008, 2016, Oracle and/or its affiliates. All rights reserved.
#
# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation; version 2 of the License.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program; if not, write to the Free Software Foundation,
# 51 Franklin Street, Suite 500, Boston, MA 02110-1335 USA

# #ifndef MYSQL_THREAD_H  (preprocessor? i barely know her)
MYSQL_THREAD_H = True

#
# @file mysql/psi/mysql_thread.h
# Instrumentation helpers for mysys threads, mutexes,
# read write locks and conditions.
# This header file provides the necessary declarations
# to use the mysys thread API with the performance schema instrumentation.
# In some compilers (SunStudio), 'static inline' functions, when declared
# but not used, are not optimized away (because they are unused) by default,
# so that including a static inline function from a header file does
# create unwanted dependencies, causing unresolved symbols at link time.
# Other compilers, like gcc, optimize these dependencies by default.
#
# Since the instrumented APIs declared here are wrapper on top
# of my_thread / safemutex / etc APIs,
# including mysql/psi/mysql_thread.h assumes that
# the dependency on my_thread and safemutex already exists.
#
# Note: there are several orthogonal dimensions here.
#
# Dimension 1: Instrumentation
# HAVE_PSI_INTERFACE is defined when the instrumentation is compiled in.
# This may happen both in debug or production builds.
#
# Dimension 2: Debug
# SAFE_MUTEX is defined when debug is compiled in.
# This may happen both with and without instrumentation.
#
# Dimension 3: Platform
# Mutexes are implemented with one of:
# - the pthread library
# - fast mutexes
# - window apis
# This is implemented by various macro definitions in my_thread.h
#
# This causes complexity with '#ifdef'-ery that can't be avoided.

from my_thread import *  # noqa: F403 (it is fine)
from my_thread_local import *  # noqa: F403 (it is fine)
from thr_mutex import *  # noqa: F403 (it is fine)
from thr_rwlock import *  # noqa: F403 (it is fine)
from mysql.psi.psi import *  # noqa: F403 (it is fine)
# #ifdef MYSQL_SERVER
# #ifndef MYSQL_DYNAMIC_PLUGIN
from pfs_thread_provider import *  # noqa: F403 (it is fine)
# #endif
# #endif

# #ifndef PSI_MUTEX_CALL
PSI_MUTEX_CALL = lambda M: PSI_DYNAMIC_CALL(M)
# #endif

# #ifndef PSI_RWLOCK_CALL
PSI_RWLOCK_CALL = lambda M: PSI_DYNAMIC_CALL(M)
# #endif

# #ifndef PSI_COND_CALL
PSI_COND_CALL = lambda M: PSI_DYNAMIC_CALL(M)
# #endif

# #ifndef PSI_THREAD_CALL
PSI_THREAD_CALL = lambda M: PSI_DYNAMIC_CALL(M)
# #endif

#
# @defgroup Thread_instrumentation Thread Instrumentation
# @ingroup Instrumentation_interface
# @{

#
# An instrumented mutex structure.
# @sa mysql_mutex_t
@dataclass  # was a struct
class st_mysql_mutex:
    # The real mutex.
    self.m_mutex: "my_mutex_t" = None
    #
    # The instrumentation hook.
    # Note that this hook is not conditionally defined,
    # for binary compatibility of the @c mysql_mutex_t interface.
    struct PSI_mutex *m_psi

#
# Type of an instrumented mutex.
# @c mysql_mutex_t is a drop-in replacement for @c my_mutex_t.
# @sa mysql_mutex_assert_owner
# @sa mysql_mutex_assert_not_owner
# @sa mysql_mutex_init
# @sa mysql_mutex_lock
# @sa mysql_mutex_unlock
# @sa mysql_mutex_destroy
mysql_mutex_t = struct st_mysql_mutex

#
# An instrumented rwlock structure.
# @sa mysql_rwlock_t
@dataclass  # was a struct
class st_mysql_rwlock:
    # The real rwlock
    self.m_rwlock: "native_rw_lock_t" = None
    #
    # The instrumentation hook.
    # Note that this hook is not conditionally defined,
    # for binary compatibility of the @c mysql_rwlock_t interface.
    struct PSI_rwlock *m_psi

#
# An instrumented prlock structure.
# @sa mysql_prlock_t
@dataclass  # was a struct
class st_mysql_prlock:
    # The real prlock
    self.m_prlock: "rw_pr_lock_t" = None
    #
    # The instrumentation hook.
    # Note that this hook is not conditionally defined,
    # for binary compatibility of the @c mysql_rwlock_t interface.
    struct PSI_rwlock *m_psi

#
# Type of an instrumented rwlock.
# @c mysql_rwlock_t is a drop-in replacement for @c pthread_rwlock_t.
# @sa mysql_rwlock_init
# @sa mysql_rwlock_rdlock
# @sa mysql_rwlock_tryrdlock
# @sa mysql_rwlock_wrlock
# @sa mysql_rwlock_trywrlock
# @sa mysql_rwlock_unlock
# @sa mysql_rwlock_destroy
mysql_rwlock_t = struct st_mysql_rwlock

#
# Type of an instrumented prlock.
# A prlock is a read write lock that 'prefers readers' (pr).
# @c mysql_prlock_t is a drop-in replacement for @c rw_pr_lock_t.
# @sa mysql_prlock_init
# @sa mysql_prlock_rdlock
# @sa mysql_prlock_wrlock
# @sa mysql_prlock_unlock
# @sa mysql_prlock_destroy
mysql_prlock_t = struct st_mysql_prlock

#
# An instrumented cond structure.
# @sa mysql_cond_t
@dataclass  # was a struct
class st_mysql_cond:
    # The real condition
    self.m_cond: "native_cond_t" = None
    #
    # The instrumentation hook.
    # Note that this hook is not conditionally defined,
    # for binary compatibility of the @c mysql_cond_t interface.
    struct PSI_cond *m_psi

#
# Type of an instrumented condition.
# @c mysql_cond_t is a drop-in replacement for @c native_cond_t.
# @sa mysql_cond_init
# @sa mysql_cond_wait
# @sa mysql_cond_timedwait
# @sa mysql_cond_signal
# @sa mysql_cond_broadcast
# @sa mysql_cond_destroy
mysql_cond_t = struct st_mysql_cond

#
# Consider the following code:
# static inline void foo() { bar(); }
# when foo() is never called.
#
# With gcc, foo() is a local static function, so the dependencies
# are optimized away at compile time, and there is no dependency on bar().
# With other compilers (HP, Sun Studio), the function foo() implementation
# is compiled, and bar() needs to be present to link.
#
# Due to the existing header dependencies in MySQL code, this header file
# is sometime used when it is not needed, which in turn cause link failures
# on some platforms.
# The proper fix would be to cut these extra dependencies in the calling code.
# DISABLE_MYSQL_THREAD_H is a work around to limit dependencies.
# DISABLE_MYSQL_PRLOCK_H is similar, and is used to disable specifically
# the prlock wrappers.
# #ifndef DISABLE_MYSQL_THREAD_H

#
# @def mysql_mutex_assert_owner(M)
# Wrapper, to use safe_mutex_assert_owner with instrumented mutexes.
# @c mysql_mutex_assert_owner is a drop-in replacement
# for @c safe_mutex_assert_owner.
# #ifdef SAFE_MUTEX
mysql_mutex_assert_owner = lambda M: None
safe_mutex_assert_owner(&(M).m_mutex)
# #else
mysql_mutex_assert_owner = lambda M: { }
# #endif

#
# @def mysql_mutex_assert_not_owner(M)
# Wrapper, to use safe_mutex_assert_not_owner with instrumented mutexes.
# @c mysql_mutex_assert_not_owner is a drop-in replacement
# for @c safe_mutex_assert_not_owner.
# #ifdef SAFE_MUTEX
mysql_mutex_assert_not_owner = lambda M: None
safe_mutex_assert_not_owner(&(M).m_mutex)
# #else
mysql_mutex_assert_not_owner = lambda M: { }
# #endif

#
# @def mysql_prlock_assert_write_owner(M)
# Drop-in replacement
# for @c rw_pr_lock_assert_write_owner.
mysql_prlock_assert_write_owner = lambda M: None
rw_pr_lock_assert_write_owner(&(M).m_prlock)

#
# @def mysql_prlock_assert_not_write_owner(M)
# Drop-in replacement
# for @c rw_pr_lock_assert_not_write_owner.
mysql_prlock_assert_not_write_owner = lambda M: None
rw_pr_lock_assert_not_write_owner(&(M).m_prlock)

#
# @def mysql_mutex_register(P1, P2, P3)
# Mutex registration.
mysql_mutex_register = lambda P1, P2, P3: None
inline_mysql_mutex_register(P1, P2, P3)

#
# @def mysql_mutex_init(K, M, A)
# Instrumented mutex_init.
# @c mysql_mutex_init is a replacement for @c pthread_mutex_init.
# @param K The PSI_mutex_key for this instrumented mutex
# @param M The mutex to initialize
# @param A Mutex attributes

# #ifdef HAVE_PSI_MUTEX_INTERFACE
# #ifdef SAFE_MUTEX
mysql_mutex_init = lambda K, M, A: None
inline_mysql_mutex_init(K, M, A, __FILE__, __LINE__)
# #else
mysql_mutex_init = lambda K, M, A: None
inline_mysql_mutex_init(K, M, A)
# #endif
# #else
# #ifdef SAFE_MUTEX
mysql_mutex_init = lambda K, M, A: None
inline_mysql_mutex_init(M, A, __FILE__, __LINE__)
# #else
mysql_mutex_init = lambda K, M, A: None
inline_mysql_mutex_init(M, A)
# #endif
# #endif

#
# @def mysql_mutex_destroy(M)
# Instrumented mutex_destroy.
# @c mysql_mutex_destroy is a drop-in replacement
# for @c pthread_mutex_destroy.
# #ifdef SAFE_MUTEX
mysql_mutex_destroy = lambda M: None
inline_mysql_mutex_destroy(M, __FILE__, __LINE__)
# #else
mysql_mutex_destroy = lambda M: None
inline_mysql_mutex_destroy(M)
# #endif

#
# @def mysql_mutex_lock(M)
# Instrumented mutex_lock.
# @c mysql_mutex_lock is a drop-in replacement for @c pthread_mutex_lock.
# @param M The mutex to lock

# #if defined(SAFE_MUTEX) || defined (HAVE_PSI_MUTEX_INTERFACE)
mysql_mutex_lock = lambda M: None
inline_mysql_mutex_lock(M, __FILE__, __LINE__)
# #else
mysql_mutex_lock = lambda M: None
inline_mysql_mutex_lock(M)
# #endif

#
# @def mysql_mutex_trylock(M)
# Instrumented mutex_lock.
# @c mysql_mutex_trylock is a drop-in replacement
# for @c my_mutex_trylock.

# #if defined(SAFE_MUTEX) || defined (HAVE_PSI_MUTEX_INTERFACE)
mysql_mutex_trylock = lambda M: None
inline_mysql_mutex_trylock(M, __FILE__, __LINE__)
# #else
mysql_mutex_trylock = lambda M: None
inline_mysql_mutex_trylock(M)
# #endif

#
# @def mysql_mutex_unlock(M)
# Instrumented mutex_unlock.
# @c mysql_mutex_unlock is a drop-in replacement for @c pthread_mutex_unlock.
# #ifdef SAFE_MUTEX
mysql_mutex_unlock = lambda M: None
inline_mysql_mutex_unlock(M, __FILE__, __LINE__)
# #else
mysql_mutex_unlock = lambda M: None
inline_mysql_mutex_unlock(M)
# #endif

#
# @def mysql_rwlock_register(P1, P2, P3)
# Rwlock registration.
mysql_rwlock_register = lambda P1, P2, P3: None
inline_mysql_rwlock_register(P1, P2, P3)

#
# @def mysql_rwlock_init(K, RW)
# Instrumented rwlock_init.
# @c mysql_rwlock_init is a replacement for @c pthread_rwlock_init.
# Note that pthread_rwlockattr_t is not supported in MySQL.
# @param K The PSI_rwlock_key for this instrumented rwlock
# @param RW The rwlock to initialize
# #ifdef HAVE_PSI_RWLOCK_INTERFACE
mysql_rwlock_init = lambda K, RW: inline_mysql_rwlock_init(K, RW)
# #else
mysql_rwlock_init = lambda K, RW: inline_mysql_rwlock_init(RW)
# #endif

#
# @def mysql_prlock_init(K, RW)
# Instrumented rw_pr_init.
# @c mysql_prlock_init is a replacement for @c rw_pr_init.
# @param K The PSI_rwlock_key for this instrumented prlock
# @param RW The prlock to initialize
# #ifdef HAVE_PSI_RWLOCK_INTERFACE
mysql_prlock_init = lambda K, RW: inline_mysql_prlock_init(K, RW)
# #else
mysql_prlock_init = lambda K, RW: inline_mysql_prlock_init(RW)
# #endif

#
# @def mysql_rwlock_destroy(RW)
# Instrumented rwlock_destroy.
# @c mysql_rwlock_destroy is a drop-in replacement
# for @c pthread_rwlock_destroy.
mysql_rwlock_destroy = lambda RW: inline_mysql_rwlock_destroy(RW)

#
# @def mysql_prlock_destroy(RW)
# Instrumented rw_pr_destroy.
# @c mysql_prlock_destroy is a drop-in replacement
# for @c rw_pr_destroy.
mysql_prlock_destroy = lambda RW: inline_mysql_prlock_destroy(RW)

#
# @def mysql_rwlock_rdlock(RW)
# Instrumented rwlock_rdlock.
# @c mysql_rwlock_rdlock is a drop-in replacement
# for @c pthread_rwlock_rdlock.
# #ifdef HAVE_PSI_RWLOCK_INTERFACE
mysql_rwlock_rdlock = lambda RW: None
inline_mysql_rwlock_rdlock(RW, __FILE__, __LINE__)
# #else
mysql_rwlock_rdlock = lambda RW: None
inline_mysql_rwlock_rdlock(RW)
# #endif

#
# @def mysql_prlock_rdlock(RW)
# Instrumented rw_pr_rdlock.
# @c mysql_prlock_rdlock is a drop-in replacement
# for @c rw_pr_rdlock.
# #ifdef HAVE_PSI_RWLOCK_INTERFACE
mysql_prlock_rdlock = lambda RW: None
inline_mysql_prlock_rdlock(RW, __FILE__, __LINE__)
# #else
mysql_prlock_rdlock = lambda RW: None
inline_mysql_prlock_rdlock(RW)
# #endif

#
# @def mysql_rwlock_wrlock(RW)
# Instrumented rwlock_wrlock.
# @c mysql_rwlock_wrlock is a drop-in replacement
# for @c pthread_rwlock_wrlock.
# #ifdef HAVE_PSI_RWLOCK_INTERFACE
mysql_rwlock_wrlock = lambda RW: None
inline_mysql_rwlock_wrlock(RW, __FILE__, __LINE__)
# #else
mysql_rwlock_wrlock = lambda RW: None
inline_mysql_rwlock_wrlock(RW)
# #endif

#
# @def mysql_prlock_wrlock(RW)
# Instrumented rw_pr_wrlock.
# @c mysql_prlock_wrlock is a drop-in replacement
# for @c rw_pr_wrlock.
# #ifdef HAVE_PSI_RWLOCK_INTERFACE
mysql_prlock_wrlock = lambda RW: None
inline_mysql_prlock_wrlock(RW, __FILE__, __LINE__)
# #else
mysql_prlock_wrlock = lambda RW: None
inline_mysql_prlock_wrlock(RW)
# #endif

#
# @def mysql_rwlock_tryrdlock(RW)
# Instrumented rwlock_tryrdlock.
# @c mysql_rwlock_tryrdlock is a drop-in replacement
# for @c pthread_rwlock_tryrdlock.
# #ifdef HAVE_PSI_RWLOCK_INTERFACE
mysql_rwlock_tryrdlock = lambda RW: None
inline_mysql_rwlock_tryrdlock(RW, __FILE__, __LINE__)
# #else
mysql_rwlock_tryrdlock = lambda RW: None
inline_mysql_rwlock_tryrdlock(RW)
# #endif

#
# @def mysql_rwlock_trywrlock(RW)
# Instrumented rwlock_trywrlock.
# @c mysql_rwlock_trywrlock is a drop-in replacement
# for @c pthread_rwlock_trywrlock.
# #ifdef HAVE_PSI_RWLOCK_INTERFACE
mysql_rwlock_trywrlock = lambda RW: None
inline_mysql_rwlock_trywrlock(RW, __FILE__, __LINE__)
# #else
mysql_rwlock_trywrlock = lambda RW: None
inline_mysql_rwlock_trywrlock(RW)
# #endif

#
# @def mysql_rwlock_unlock(RW)
# Instrumented rwlock_unlock.
# @c mysql_rwlock_unlock is a drop-in replacement
# for @c pthread_rwlock_unlock.
mysql_rwlock_unlock = lambda RW: inline_mysql_rwlock_unlock(RW)

#
# @def mysql_prlock_unlock(RW)
# Instrumented rw_pr_unlock.
# @c mysql_prlock_unlock is a drop-in replacement
# for @c rw_pr_unlock.
mysql_prlock_unlock = lambda RW: inline_mysql_prlock_unlock(RW)

#
# @def mysql_cond_register(P1, P2, P3)
# Cond registration.
mysql_cond_register = lambda P1, P2, P3: None
inline_mysql_cond_register(P1, P2, P3)

#
# @def mysql_cond_init(K, C)
# Instrumented cond_init.
# @c mysql_cond_init is a replacement for @c pthread_cond_init.
# Note that pthread_condattr_t is not supported in MySQL.
# @param C The cond to initialize
# @param K The PSI_cond_key for this instrumented cond
#
# #ifdef HAVE_PSI_COND_INTERFACE
mysql_cond_init = lambda K, C: inline_mysql_cond_init(K, C)
# #else
mysql_cond_init = lambda K, C: inline_mysql_cond_init(C)
# #endif

#
# @def mysql_cond_destroy(C)
# Instrumented cond_destroy.
# @c mysql_cond_destroy is a drop-in replacement for @c pthread_cond_destroy.
mysql_cond_destroy = lambda C: inline_mysql_cond_destroy(C)

#
# @def mysql_cond_wait(C)
# Instrumented cond_wait.
# @c mysql_cond_wait is a drop-in replacement for @c native_cond_wait.
# #if defined(SAFE_MUTEX) || defined(HAVE_PSI_COND_INTERFACE)
mysql_cond_wait = lambda C, M: None
inline_mysql_cond_wait(C, M, __FILE__, __LINE__)
# #else
mysql_cond_wait = lambda C, M: None
inline_mysql_cond_wait(C, M)
# #endif

#
# @def mysql_cond_timedwait(C, M, W)
# Instrumented cond_timedwait.
# @c mysql_cond_timedwait is a drop-in replacement
# for @c native_cond_timedwait.
# #if defined(SAFE_MUTEX) || defined(HAVE_PSI_COND_INTERFACE)
mysql_cond_timedwait = lambda C, M, W: None
inline_mysql_cond_timedwait(C, M, W, __FILE__, __LINE__)
# #else
mysql_cond_timedwait = lambda C, M, W: None
inline_mysql_cond_timedwait(C, M, W)
# #endif

#
# @def mysql_cond_signal(C)
# Instrumented cond_signal.
# @c mysql_cond_signal is a drop-in replacement for @c pthread_cond_signal.
mysql_cond_signal = lambda C: inline_mysql_cond_signal(C)

#
# @def mysql_cond_broadcast(C)
# Instrumented cond_broadcast.
# @c mysql_cond_broadcast is a drop-in replacement
# for @c pthread_cond_broadcast.
mysql_cond_broadcast = lambda C: inline_mysql_cond_broadcast(C)

#
# @def mysql_thread_register(P1, P2, P3)
# Thread registration.
mysql_thread_register = lambda P1, P2, P3: None
inline_mysql_thread_register(P1, P2, P3)

#
# @def mysql_thread_create(K, P1, P2, P3, P4)
# Instrumented my_thread_create.
# This function creates both the thread instrumentation and a thread.
# @c mysql_thread_create is a replacement for @c my_thread_create.
# The parameter P4 (or, if it is NULL, P1) will be used as the
# instrumented thread "indentity".
# Providing a P1 / P4 parameter with a different value for each call
# will on average improve performances, since this thread identity value
# is used internally to randomize access to data and prevent contention.
# This is optional, and the improvement is not guaranteed, only statistical.
# @param K The PSI_thread_key for this instrumented thread
# @param P1 my_thread_create parameter 1
# @param P2 my_thread_create parameter 2
# @param P3 my_thread_create parameter 3
# @param P4 my_thread_create parameter 4
# #ifdef HAVE_PSI_THREAD_INTERFACE
mysql_thread_create = lambda K, P1, P2, P3, P4: None
inline_mysql_thread_create(K, P1, P2, P3, P4)
# #else
mysql_thread_create = lambda K, P1, P2, P3, P4: None
my_thread_create(P1, P2, P3, P4)
# #endif

#
# @def mysql_thread_set_psi_id(I)
# Set the thread identifier for the instrumentation.
# @param I The thread identifier
# #ifdef HAVE_PSI_THREAD_INTERFACE
mysql_thread_set_psi_id = lambda I: inline_mysql_thread_set_psi_id(I)
# #else
mysql_thread_set_psi_id = lambda I: do {} while (0)
# #endif

#
# @def mysql_thread_set_psi_THD(T)
# Set the thread sql session for the instrumentation.
# @param I The thread identifier
# #ifdef HAVE_PSI_THREAD_INTERFACE
mysql_thread_set_psi_THD = lambda T: inline_mysql_thread_set_psi_THD(T)
# #else
mysql_thread_set_psi_THD = lambda T: do {} while (0)
# #endif

def inline_mysql_mutex_register(category, info, unused, unused, endif) -> None:
    # #ifdef HAVE_PSI_MUTEX_INTERFACE
    PSI_MUTEX_CALL(category, info, count)
    # #endif

def inline_mysql_mutex_init(key, that, SAFE_MUTEX, src_file, endif) -> "int":
    # #ifdef HAVE_PSI_MUTEX_INTERFACE
    that.m_psi= PSI_MUTEX_CALL(key, that.m_mutex)
    # #else
    that.m_psi= None
    # #endif
    return my_mutex_init(that.m_mutex, attr #ifdef SAFE_MUTEX , src_file, src_line #endif )

def inline_mysql_mutex_destroy(SAFE_MUTEX, src_file, endif) -> "int":
    # #ifdef HAVE_PSI_MUTEX_INTERFACE
    if that.m_psi != None:
        PSI_MUTEX_CALL(that.m_psi)
        that.m_psi= None
    # #endif
    return my_mutex_destroy(that.m_mutex #ifdef SAFE_MUTEX , src_file, src_line #endif )

def inline_mysql_mutex_lock(HAVE_PSI_MUTEX_INTERFACE, src_file, endif) -> "int":
    result: "int" = None

    # #ifdef HAVE_PSI_MUTEX_INTERFACE
    if that.m_psi != None:
        # Instrumentation start
        locker: "PSI_mutex_locker" = None
        state: "PSI_mutex_locker_state" = None
        locker= PSI_MUTEX_CALL(state, that.m_psi, PSI_MUTEX_LOCK, src_file, src_line)

        # Instrumented code
        result= my_mutex_lock(that.m_mutex #ifdef SAFE_MUTEX , src_file, src_line #endif )

        # Instrumentation end
        if locker != None:
            PSI_MUTEX_CALL(locker, result)

        return result
    # #endif

    # Non instrumented code
    result= my_mutex_lock(that.m_mutex #ifdef SAFE_MUTEX , src_file, src_line #endif )

    return result

def inline_mysql_mutex_trylock(HAVE_PSI_MUTEX_INTERFACE, src_file, endif) -> "int":
    result: "int" = None

    # #ifdef HAVE_PSI_MUTEX_INTERFACE
    if that.m_psi != None:
        # Instrumentation start
        locker: "PSI_mutex_locker" = None
        state: "PSI_mutex_locker_state" = None
        locker= PSI_MUTEX_CALL(state, that.m_psi, PSI_MUTEX_TRYLOCK, src_file, src_line)

        # Instrumented code
        result= my_mutex_trylock(that.m_mutex #ifdef SAFE_MUTEX , src_file, src_line #endif )

        # Instrumentation end
        if locker != None:
            PSI_MUTEX_CALL(locker, result)

        return result
    # #endif

    # Non instrumented code
    result= my_mutex_trylock(that.m_mutex #ifdef SAFE_MUTEX , src_file, src_line #endif )

    return result

def inline_mysql_mutex_unlock(SAFE_MUTEX, src_file, endif) -> "int":
    result: "int" = None

    # #ifdef HAVE_PSI_MUTEX_INTERFACE
    if that.m_psi != None:
        PSI_MUTEX_CALL(that.m_psi)
    # #endif

    result= my_mutex_unlock(that.m_mutex #ifdef SAFE_MUTEX , src_file, src_line #endif )

    return result

def inline_mysql_rwlock_register(category, info, unused, unused, endif) -> None:
    # #ifdef HAVE_PSI_RWLOCK_INTERFACE
    PSI_RWLOCK_CALL(category, info, count)
    # #endif

def inline_mysql_rwlock_init(key, that) -> "int":
    # #ifdef HAVE_PSI_RWLOCK_INTERFACE
    that.m_psi= PSI_RWLOCK_CALL(key, that.m_rwlock)
    # #else
    that.m_psi= None
    # #endif
    return native_rw_init(that.m_rwlock)

# #ifndef DISABLE_MYSQL_PRLOCK_H
def inline_mysql_prlock_init(key, that) -> "int":
    # #ifdef HAVE_PSI_RWLOCK_INTERFACE
    that.m_psi= PSI_RWLOCK_CALL(key, that.m_prlock)
    # #else
    that.m_psi= None
    # #endif
    return rw_pr_init(that.m_prlock)
# #endif

def inline_mysql_rwlock_destroy(that) -> "int":
    # #ifdef HAVE_PSI_RWLOCK_INTERFACE
    if that.m_psi != None:
        PSI_RWLOCK_CALL(that.m_psi)
        that.m_psi= None
    # #endif
    return native_rw_destroy(that.m_rwlock)

# #ifndef DISABLE_MYSQL_PRLOCK_H
def inline_mysql_prlock_destroy(that) -> "int":
    # #ifdef HAVE_PSI_RWLOCK_INTERFACE
    if that.m_psi != None:
        PSI_RWLOCK_CALL(that.m_psi)
        that.m_psi= None
    # #endif
    return rw_pr_destroy(that.m_prlock)
# #endif

def inline_mysql_rwlock_rdlock(HAVE_PSI_RWLOCK_INTERFACE, src_file, endif) -> "int":
    result: "int" = None

    # #ifdef HAVE_PSI_RWLOCK_INTERFACE
    if that.m_psi != None:
        # Instrumentation start
        locker: "PSI_rwlock_locker" = None
        state: "PSI_rwlock_locker_state" = None
        locker= PSI_RWLOCK_CALL(state, that.m_psi, PSI_RWLOCK_READLOCK, src_file, src_line)

        # Instrumented code
        result= native_rw_rdlock(that.m_rwlock)

        # Instrumentation end
        if locker != None:
            PSI_RWLOCK_CALL(locker, result)

        return result
    # #endif

    # Non instrumented code
    result= native_rw_rdlock(that.m_rwlock)

    return result

# #ifndef DISABLE_MYSQL_PRLOCK_H
def inline_mysql_prlock_rdlock(HAVE_PSI_RWLOCK_INTERFACE, src_file, endif) -> "int":
    result: "int" = None

    # #ifdef HAVE_PSI_RWLOCK_INTERFACE
    if that.m_psi != None:
        # Instrumentation start
        locker: "PSI_rwlock_locker" = None
        state: "PSI_rwlock_locker_state" = None
        locker= PSI_RWLOCK_CALL(state, that.m_psi, PSI_RWLOCK_READLOCK, src_file, src_line)

        # Instrumented code
        result= rw_pr_rdlock(that.m_prlock)

        # Instrumentation end
        if locker != None:
            PSI_RWLOCK_CALL(locker, result)

        return result
    # #endif

    # Non instrumented code
    result= rw_pr_rdlock(that.m_prlock)

    return result
# #endif

def inline_mysql_rwlock_wrlock(HAVE_PSI_RWLOCK_INTERFACE, src_file, endif) -> "int":
    result: "int" = None

    # #ifdef HAVE_PSI_RWLOCK_INTERFACE
    if that.m_psi != None:
        # Instrumentation start
        locker: "PSI_rwlock_locker" = None
        state: "PSI_rwlock_locker_state" = None
        locker= PSI_RWLOCK_CALL(state, that.m_psi, PSI_RWLOCK_WRITELOCK, src_file, src_line)

        # Instrumented code
        result= native_rw_wrlock(that.m_rwlock)

        # Instrumentation end
        if locker != None:
            PSI_RWLOCK_CALL(locker, result)

        return result
    # #endif

    # Non instrumented code
    result= native_rw_wrlock(that.m_rwlock)

    return result

# #ifndef DISABLE_MYSQL_PRLOCK_H
def inline_mysql_prlock_wrlock(HAVE_PSI_RWLOCK_INTERFACE, src_file, endif) -> "int":
    result: "int" = None

    # #ifdef HAVE_PSI_RWLOCK_INTERFACE
    if that.m_psi != None:
        # Instrumentation start
        locker: "PSI_rwlock_locker" = None
        state: "PSI_rwlock_locker_state" = None
        locker= PSI_RWLOCK_CALL(state, that.m_psi, PSI_RWLOCK_WRITELOCK, src_file, src_line)

        # Instrumented code
        result= rw_pr_wrlock(that.m_prlock)

        # Instrumentation end
        if locker != None:
            PSI_RWLOCK_CALL(locker, result)

        return result
    # #endif

    # Non instrumented code
    result= rw_pr_wrlock(that.m_prlock)

    return result
# #endif

def inline_mysql_rwlock_tryrdlock(HAVE_PSI_RWLOCK_INTERFACE, src_file, endif) -> "int":
    result: "int" = None

    # #ifdef HAVE_PSI_RWLOCK_INTERFACE
    if that.m_psi != None:
        # Instrumentation start
        locker: "PSI_rwlock_locker" = None
        state: "PSI_rwlock_locker_state" = None
        locker= PSI_RWLOCK_CALL(state, that.m_psi, PSI_RWLOCK_TRYREADLOCK, src_file, src_line)

        # Instrumented code
        result= native_rw_tryrdlock(that.m_rwlock)

        # Instrumentation end
        if locker != None:
            PSI_RWLOCK_CALL(locker, result)

        return result
    # #endif

    # Non instrumented code
    result= native_rw_tryrdlock(that.m_rwlock)

    return result

def inline_mysql_rwlock_trywrlock(HAVE_PSI_RWLOCK_INTERFACE, src_file, endif) -> "int":
    result: "int" = None

    # #ifdef HAVE_PSI_RWLOCK_INTERFACE
    if that.m_psi != None:
        # Instrumentation start
        locker: "PSI_rwlock_locker" = None
        state: "PSI_rwlock_locker_state" = None
        locker= PSI_RWLOCK_CALL(state, that.m_psi, PSI_RWLOCK_TRYWRITELOCK, src_file, src_line)

        # Instrumented code
        result= native_rw_trywrlock(that.m_rwlock)

        # Instrumentation end
        if locker != None:
            PSI_RWLOCK_CALL(locker, result)

        return result
    # #endif

    # Non instrumented code
    result= native_rw_trywrlock(that.m_rwlock)

    return result

def inline_mysql_rwlock_unlock(that) -> "int":
    result: "int" = None
    # #ifdef HAVE_PSI_RWLOCK_INTERFACE
    if that.m_psi != None:
        PSI_RWLOCK_CALL(that.m_psi)
    # #endif
    result= native_rw_unlock(that.m_rwlock)
    return result

# #ifndef DISABLE_MYSQL_PRLOCK_H
def inline_mysql_prlock_unlock(that) -> "int":
    result: "int" = None
    # #ifdef HAVE_PSI_RWLOCK_INTERFACE
    if that.m_psi != None:
        PSI_RWLOCK_CALL(that.m_psi)
    # #endif
    result= rw_pr_unlock(that.m_prlock)
    return result
# #endif

def inline_mysql_cond_register(category, info, unused, unused, endif) -> None:
    # #ifdef HAVE_PSI_COND_INTERFACE
    PSI_COND_CALL(category, info, count)
    # #endif

def inline_mysql_cond_init(key, that) -> "int":
    # #ifdef HAVE_PSI_COND_INTERFACE
    that.m_psi= PSI_COND_CALL(key, that.m_cond)
    # #else
    that.m_psi= None
    # #endif
    return native_cond_init(that.m_cond)

def inline_mysql_cond_destroy(that) -> "int":
    # #ifdef HAVE_PSI_COND_INTERFACE
    if that.m_psi != None:
        PSI_COND_CALL(that.m_psi)
        that.m_psi= None
    # #endif
    return native_cond_destroy(that.m_cond)

def inline_mysql_cond_wait(that, HAVE_PSI_COND_INTERFACE, src_file, endif) -> "int":
    result: "int" = None

    # #ifdef HAVE_PSI_COND_INTERFACE
    if that.m_psi != None:
        # Instrumentation start
        locker: "PSI_cond_locker" = None
        state: "PSI_cond_locker_state" = None
        locker= PSI_COND_CALL(state, that.m_psi, mutex.m_psi, PSI_COND_WAIT, src_file, src_line)

        # Instrumented code
        result= my_cond_wait(that.m_cond, mutex.m_mutex #ifdef SAFE_MUTEX , src_file, src_line #endif )

        # Instrumentation end
        if locker != None:
            PSI_COND_CALL(locker, result)

        return result
    # #endif

    # Non instrumented code
    result= my_cond_wait(that.m_cond, mutex.m_mutex #ifdef SAFE_MUTEX , src_file, src_line #endif )

    return result

def inline_mysql_cond_timedwait(that, mutex, HAVE_PSI_COND_INTERFACE, src_file, endif) -> "int":
    result: "int" = None

    # #ifdef HAVE_PSI_COND_INTERFACE
    if that.m_psi != None:
        # Instrumentation start
        locker: "PSI_cond_locker" = None
        state: "PSI_cond_locker_state" = None
        locker= PSI_COND_CALL(state, that.m_psi, mutex.m_psi, PSI_COND_TIMEDWAIT, src_file, src_line)

        # Instrumented code
        result= my_cond_timedwait(that.m_cond, mutex.m_mutex, abstime #ifdef SAFE_MUTEX , src_file, src_line #endif )

        # Instrumentation end
        if locker != None:
            PSI_COND_CALL(locker, result)

        return result
    # #endif

    # Non instrumented code
    result= my_cond_timedwait(that.m_cond, mutex.m_mutex, abstime #ifdef SAFE_MUTEX , src_file, src_line #endif )

    return result

def inline_mysql_cond_signal(that) -> "int":
    result: "int" = None
    # #ifdef HAVE_PSI_COND_INTERFACE
    if that.m_psi != None:
        PSI_COND_CALL(that.m_psi)
    # #endif
    result= native_cond_signal(that.m_cond)
    return result

def inline_mysql_cond_broadcast(that) -> "int":
    result: "int" = None
    # #ifdef HAVE_PSI_COND_INTERFACE
    if that.m_psi != None:
        PSI_COND_CALL(that.m_psi)
    # #endif
    result= native_cond_broadcast(that.m_cond)
    return result

def inline_mysql_thread_register(category, info, unused, unused, endif) -> None:
    # #ifdef HAVE_PSI_THREAD_INTERFACE
    PSI_THREAD_CALL(category, info, count)
    # #endif

# #ifdef HAVE_PSI_THREAD_INTERFACE
def inline_mysql_thread_create(key, thread, attr, start_routine, arg) -> "int":
    result: "int" = None
    result= PSI_THREAD_CALL(key, thread, attr, start_routine, arg)
    return result

def inline_mysql_thread_set_psi_id(id) -> None:
    struct PSI_thread *psi= PSI_THREAD_CALL()
    PSI_THREAD_CALL(psi, id)

# #ifdef __cplusplus
THD = object  # forward declaration (python: "what is a forward declaration")
def inline_mysql_thread_set_psi_THD(thd) -> None:
    struct PSI_thread *psi= PSI_THREAD_CALL()
    PSI_THREAD_CALL(psi, thd)
# #endif /* __cplusplus */

# #endif

# #endif /* DISABLE_MYSQL_THREAD_H */

# @} (end of group Thread_instrumentation)

# #endif
