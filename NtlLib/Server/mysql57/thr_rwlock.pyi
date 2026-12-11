# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/thr_rwlock.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/thr_rwlock.h` (215 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef THR_RWLOCK_INCLUDED  (preprocessor? i barely know her)
THR_RWLOCK_INCLUDED = True

# Copyright (c) 2014, 2016, Oracle and/or its affiliates. All rights reserved.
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
# along with this program; if not, write to the Free Software
# Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA

#
# MySQL rwlock implementation.
#
# There are two "layers":
# 1) native_rw_*()
# Functions that map directly down to OS primitives.
# Windows    - SRWLock
# Other OSes - pthread
# 2) mysql_rw*()
# Functions that include Performance Schema instrumentation.
# See include/mysql/psi/mysql_thread.h
#
# This file also includes rw_pr_*(), which implements a special
# version of rwlocks that prefer readers. The P_S version of these
# are mysql_prlock_*() - see include/mysql/psi/mysql_thread.h

from my_global import *  # noqa: F403 (it is fine)
from my_thread import *  # noqa: F403 (it is fine)
from thr_cond import *  # noqa: F403 (it is fine)

C_MODE_START

# #ifdef _WIN32
@dataclass  # was a struct
class st_my_rw_lock_t:
    self.srwlock: "SRWLOCK" = None
    /* native reader writer lock */
    self.have_exclusive_srwlock: "BOOL" = None
    /* used for unlock */
# #else
native_rw_lock_t = pthread_rwlock_t
# #endif

def native_rw_init(rwp) -> "int":
    # #ifdef _WIN32
    InitializeSRWLock(rwp.srwlock)
    rwp.have_exclusive_srwlock = False
    return 0
    # #else
    # pthread_rwlockattr_t is not used in MySQL
    return pthread_rwlock_init(rwp, None)
    # #endif

def native_rw_destroy(rwp) -> "int":
    # #ifdef _WIN32
    return 0
    /* no destroy function */
    # #else
    return pthread_rwlock_destroy(rwp)
    # #endif

def native_rw_rdlock(rwp) -> "int":
    # #ifdef _WIN32
    AcquireSRWLockShared(rwp.srwlock)
    return 0
    # #else
    return pthread_rwlock_rdlock(rwp)
    # #endif

def native_rw_tryrdlock(rwp) -> "int":
    # #ifdef _WIN32
    if not TryAcquireSRWLockShared(rwp.srwlock):
        return EBUSY
    return 0
    # #else
    return pthread_rwlock_tryrdlock(rwp)
    # #endif

def native_rw_wrlock(rwp) -> "int":
    # #ifdef _WIN32
    AcquireSRWLockExclusive(rwp.srwlock)
    rwp.have_exclusive_srwlock= True
    return 0
    # #else
    return pthread_rwlock_wrlock(rwp)
    # #endif

def native_rw_trywrlock(rwp) -> "int":
    # #ifdef _WIN32
    if not TryAcquireSRWLockExclusive(rwp.srwlock):
        return EBUSY
    rwp.have_exclusive_srwlock= True
    return 0
    # #else
    return pthread_rwlock_trywrlock(rwp)
    # #endif

def native_rw_unlock(rwp) -> "int":
    # #ifdef _WIN32
    if rwp.have_exclusive_srwlock:
        rwp.have_exclusive_srwlock= False
        ReleaseSRWLockExclusive(rwp.srwlock)
    else:
        ReleaseSRWLockShared(rwp.srwlock)
    return 0
    # #else
    return pthread_rwlock_unlock(rwp)
    # #endif


#
# Portable implementation of special type of read-write locks.
#
# These locks have two properties which are unusual for rwlocks:
# 1) They "prefer readers" in the sense that they do not allow
# situations in which rwlock is rd-locked and there is a
# pending rd-lock which is blocked (e.g. due to pending request for wr-lock).
# This is a stronger guarantee than one which is provided for
# PTHREAD_RWLOCK_PREFER_READER_NP rwlocks in Linux.
# MDL subsystem deadlock detector relies on this property for
# its correctness.
# 2) They are optimized for uncontended wr-lock/unlock case.
# This is scenario in which they are most oftenly used
# within MDL subsystem. Optimizing for it gives significant
# performance improvements in some of tests involving many
# connections.
#
# Another important requirement imposed on this type of rwlock
# by the MDL subsystem is that it should be OK to destroy rwlock
# object which is in unlocked state even though some threads might
# have not yet fully left unlock operation for it (of course there is an external guarantee that no thread will try to lock rwlock which is destroyed).
# Putting it another way the unlock operation should not access
# rwlock data after changing its state to unlocked.
#
# TODO/FIXME: We should consider alleviating this requirement as
# it blocks us from doing certain performance optimizations.

@dataclass  # was a struct
class st_rw_pr_lock_t:
    #
    # Lock which protects the structure.
    # Also held for the duration of wr-lock.
    self.lock: "native_mutex_t" = None
    #
    # Condition variable which is used to wake-up
    # writers waiting for readers to go away.
    self.no_active_readers: "native_cond_t" = None
    # Number of active readers.
    self.active_readers: "uint" = None
    # Number of writers waiting for readers to go away.
    self.writers_waiting_readers: "uint" = None
    # Indicates whether there is an active writer.
    self.active_writer: "my_bool" = None
    # #ifdef SAFE_MUTEX
    # Thread holding wr-lock (for debug purposes only).
    self.writer_thread: "my_thread_t" = None
    # #endif

def rw_pr_init(rw_pr_lock_t) -> "int": ...
def rw_pr_rdlock(rw_pr_lock_t) -> "int": ...
def rw_pr_wrlock(rw_pr_lock_t) -> "int": ...
def rw_pr_unlock(rw_pr_lock_t) -> "int": ...
def rw_pr_destroy(rw_pr_lock_t) -> "int": ...

void: "inline" = None
rw_pr_lock_assert_write_owner(const rw_pr_lock_t *rwlock MY_ATTRIBUTE((unused)))
    # #ifdef SAFE_MUTEX
    DBUG_ASSERT(rwlock.active_writer and my_thread_equal(my_thread_self(), rwlock.writer_thread))
    # #endif

void: "inline" = None
rw_pr_lock_assert_not_write_owner(const rw_pr_lock_t *rwlock MY_ATTRIBUTE((unused)))
    # #ifdef SAFE_MUTEX
    DBUG_ASSERT(not rwlock.active_writer or not my_thread_equal(my_thread_self(), rwlock.writer_thread))
    # #endif

C_MODE_END

# #endif /* THR_RWLOCK_INCLUDED */
