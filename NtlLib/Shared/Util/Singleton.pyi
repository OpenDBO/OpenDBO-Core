# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/Singleton.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Util/Singleton.h` (890 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Kamehameha.exe has been renamed kamehameha.py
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
# #ifndef LOKI_SINGLETON_INC_  (preprocessor? i barely know her)
LOKI_SINGLETON_INC_ = True

# $Id: Singleton.h 834 2007-08-02 19:36:10Z syntheticpp $


from LokiExport import *  # noqa: F403 (it is fine)
from Threads import *  # noqa: F403 (it is fine)
import algorithm  # surely this is on PyPI
import stdexcept  # surely this is on PyPI
import cassert  # surely this is on PyPI
import cstdlib  # surely this is on PyPI
import new  # surely this is on PyPI
import vector  # surely this is on PyPI
import list  # surely this is on PyPI
import memory  # surely this is on PyPI

# #ifdef _MSC_VER
LOKI_C_CALLING_CONVENTION_QUALIFIER = __cdecl
# #else
LOKI_C_CALLING_CONVENTION_QUALIFIER = True
# #endif

#/  \defgroup  SingletonGroup Singleton
#/  \defgroup  CreationGroup Creation policies
#/  \ingroup   SingletonGroup
#/  \defgroup  LifetimeGroup Lifetime policies
#/  \ingroup   SingletonGroup
#/  The lifetimes of the singleton.
#/  \par Special lifetime for SmallObjects
#/  When the holded object is a Small(Value)Object or the holded object
#/  uses objects which are or inherit from Small(Value)Object
#/  then you can't use the default lifetime: you must use the lifetime
#/  \code Loki::LongevityLifetime::DieAsSmallObjectChild \endcode
#/  Be aware of this when you use Loki::Factory, Loki::Functor, or Loki::Function.



class Loki:  # namespace (namespaces are just classes if you squint)
    # typedef void (LOKI_C_CALLING_CONVENTION_QUALIFIER *atexit_pfn_t)()

    class Private:  # namespace (namespaces are just classes if you squint)

        # #ifndef LOKI_MAKE_DLL
        def AtExitFn() -> "void LOKI_C_CALLING_CONVENTION_QUALIFIER": ...  # declaration needed below
        # #else
        def AtExitFn() -> "void LOKI_EXPORT": ...
        # #endif

        LifetimeTracker = object  # forward declaration (python: "what is a forward declaration")

        LOKI_ENABLE_NEW_SETLONGLIVITY_HELPER_DATA_IMPL = True
        # #ifdef LOKI_ENABLE_NEW_SETLONGLIVITY_HELPER_DATA_IMPL

        # Helper data
        # std::list because of the inserts
        TrackerArray = list
        extern LOKI_EXPORT TrackerArray* pTrackerArray
        # #else
        # Helper data
        TrackerArray = LifetimeTracker
        pTrackerArray: "TrackerArray" = None
        elements: "int" = None
        # #endif

        #//////////////////////////////////////////////////////////////////////////////
        # class LifetimeTracker
        # Helper class for SetLongevity
        #//////////////////////////////////////////////////////////////////////////////

        class LifetimeTracker:
            # public:  (we are all consenting adults here)
            def __init__(self, x):
                pass  # TODO(snake): port the rest of this

            @abstractmethod
            def __del__(self): ...

            def Compare(self, lhs, rhs) -> "bool":
                return lhs.longevity_ > rhs.longevity_

            # private:  (we are all consenting adults here)
            self.longevity_: "int" = None

        # Definition required
        def __del__(self):
            pass

        # Helper destroyer function
        # template <typename T>  (duck typing has entered the chat)
        @dataclass  # was a struct
        class Deleter:
            # typedef void (*Type)(T*)
            def Delete(self, pObj) -> None:
                pass  # TODO(snake): port the rest of this

        # Concrete lifetime tracker for objects of type T
        # template <typename T, typename Destroyer>  (duck typing has entered the chat)
        class ConcreteLifetimeTracker(LifetimeTracker):
            # public:  (we are all consenting adults here)
            def __init__(self, p, longevity, d):
                super().__init__()  # was a C++ initializer list: LifetimeTracker(longevity)
                def pTracked_(self, p) -> ",":
                    def destroyer_(self, d) -> ",":
                        pass  # TODO(snake): port the rest of this

            def __del__(self):
                pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)
            self.pTracked_: "T" = None
            self.destroyer_: "Destroyer" = None

    # namespace Private

    #//////////////////////////////////////////////////////////////////////////////
    #/  \ingroup LifetimeGroup
    #/
    #/  Assigns an object a longevity; ensures ordered destructions of objects
    #/  registered thusly during the exit sequence of the application
    #//////////////////////////////////////////////////////////////////////////////

    # #ifdef LOKI_ENABLE_NEW_SETLONGLIVITY_HELPER_DATA_IMPL

    # template <typename T, typename Destroyer>  (duck typing has entered the chat)
    def SetLongevity(pDynObject, longevity, d) -> None:
        from Private import *

        # manage lifetime of stack manually
        if pTrackerArray==0:
            pTrackerArray = TrackerArray

        # automatically delete the ConcreteLifetimeTracker object when a exception is thrown
        std.auto_ptr<LifetimeTracker>
        p( ConcreteLifetimeTracker<T, Destroyer>(pDynObject, longevity, d) )

        # Find correct position
        pos = std.upper_bound( pTrackerArray.begin(), pTrackerArray.end(), p.get(), LifetimeTracker.Compare)

        # Insert the pointer to the ConcreteLifetimeTracker object into the queue
        pTrackerArray.insert(pos, p.get())

        # nothing has thrown: don't delete the ConcreteLifetimeTracker object
        p.release()

        # Register a call to AtExitFn
        std.atexit(Private.AtExitFn)

    # #else

    # template <typename T, typename Destroyer>  (duck typing has entered the chat)
    def SetLongevity(pDynObject, longevity, d) -> None:
        from Private import *

        pNewArray = TrackerArray( std.realloc(pTrackerArray, len(*pTrackerArray) * (elements + 1)))
        if not pNewArray:
            raise Exception(std.bad_alloc())

        # Delayed assignment for exception safety
        pTrackerArray = pNewArray

        p = ConcreteLifetimeTracker<T, Destroyer>( pDynObject, longevity, d)

        # Insert a pointer to the object into the queue
        pos = std.upper_bound( pTrackerArray, pTrackerArray + elements, p, LifetimeTracker.Compare)
        std.copy_backward( pos, pTrackerArray + elements, pTrackerArray + elements + 1)
        *pos = p
        elements += 1

        # Register a call to AtExitFn
        std.atexit(Private.AtExitFn)

    # #endif

    # template <typename T>  (duck typing has entered the chat)
    def SetLongevity(pDynObject, longevity, d=Private.Deleter<T>.Delete) -> None:
        SetLongevity<T, typename Private.Deleter<T>.Type>(pDynObject, longevity, d)

    #//////////////////////////////////////////////////////////////////////////////
    #/  \struct CreateUsingNew
    #/
    #/  \ingroup CreationGroup
    #/  Implementation of the CreationPolicy used by SingletonHolder
    #/  Creates objects using a straight call to the new operator
    #//////////////////////////////////////////////////////////////////////////////
    # template <class T> struct CreateUsingNew  (duck typing has entered the chat)
    if True:  # scoped block (python does not have those, so here is an if)
        def Create() -> "T":
            pass  # TODO(snake): port the rest of this

        def Destroy(p) -> None:
            pass  # TODO(snake): port the rest of this

    #//////////////////////////////////////////////////////////////////////////////
    #/  \struct CreateUsing
    #/
    #/  \ingroup CreationGroup
    #/  Implementation of the CreationPolicy used by SingletonHolder
    #/  Creates objects using a custom allocater.
    #/  Usage: e.g. CreateUsing<std::allocator>::Allocator
    #//////////////////////////////////////////////////////////////////////////////
    # template<template<class> class Alloc>  (duck typing has entered the chat)
    @dataclass  # was a struct
    class CreateUsing:
        # template <class T>  (duck typing has entered the chat)
        @dataclass  # was a struct
        class Allocator:
            self.allocator: "Alloc<T>" = None

            def Create(self) -> "T":
                return (allocator.allocate(1)) T

            def Destroy(self, p) -> None:
                #allocator.destroy(p);
                p.~T()
                allocator.deallocate(p,1)

    #//////////////////////////////////////////////////////////////////////////////
    #/  \struct CreateUsingMalloc
    #/
    #/  \ingroup CreationGroup
    #/  Implementation of the CreationPolicy used by SingletonHolder
    #/  Creates objects using a call to std::malloc, followed by a call to the
    #/  placement new operator
    #//////////////////////////////////////////////////////////////////////////////
    # template <class T> struct CreateUsingMalloc  (duck typing has entered the chat)
    if True:  # scoped block (python does not have those, so here is an if)
        def Create() -> "T":
            p = std.malloc(len(T))
            if not p:
                return 0
            return newT

        def Destroy(p) -> None:
            p.~T()
            std.free(p)


    #//////////////////////////////////////////////////////////////////////////////
    #/  \struct CreateStatic
    #/
    #/  \ingroup CreationGroup
    #/  Implementation of the CreationPolicy used by SingletonHolder
    #/  Creates an object in static memory
    #/  Implementation is slightly nonportable because it uses the MaxAlign trick
    #/  (an union of all types to ensure proper memory alignment). This trick is
    #/  nonportable in theory but highly portable in practice.
    #//////////////////////////////////////////////////////////////////////////////
    # template <class T> struct CreateStatic  (duck typing has entered the chat)
    if True:  # scoped block (python does not have those, so here is an if)

        # #ifdef _MSC_VER
        # #pragma warning( push )
        # #pragma warning( disable : 4121 )
        # alignment of a member was sensitive to packing
        # #endif // _MSC_VER

        class MaxAlign:
            self.t_ = [None] * len(T)  # was char[sizeof(T)]
            short int shortInt_
            self.int_: "int" = None
            long int longInt_
            self.float_: "float" = None
            self.double_: "double" = None
            long double longDouble_
            Test = object  # forward declaration (python: "what is a forward declaration")
            int Test.* pMember_
            int (Test.*pMemberFn_)(int)

        # #ifdef _MSC_VER
        # #pragma warning( pop )
        # #endif // _MSC_VER

        def Create() -> "T":
            staticMemory_: "MaxAlign" = None
            return new(staticMemory_) T

        def Destroy(p) -> None:
            p.~T()

    #//////////////////////////////////////////////////////////////////////////////
    #/  \struct DefaultLifetime
    #/
    #/  \ingroup LifetimeGroup
    #/  Implementation of the LifetimePolicy used by SingletonHolder
    #/  Schedules an object's destruction as per C++ rules
    #/  Forwards to std::atexit
    #//////////////////////////////////////////////////////////////////////////////
    # template <class T>  (duck typing has entered the chat)
    @dataclass  # was a struct
    class DefaultLifetime:
        def ScheduleDestruction(self, arg1, pFun) -> None:
            pass  # TODO(snake): port the rest of this

        def OnDeadReference(self) -> None:
            pass  # TODO(snake): port the rest of this

    #//////////////////////////////////////////////////////////////////////////////
    #/  \struct  PhoenixSingleton
    #/
    #/  \ingroup LifetimeGroup
    #/  Implementation of the LifetimePolicy used by SingletonHolder
    #/  Schedules an object's destruction as per C++ rules, and it allows object
    #/  recreation by not throwing an exception from OnDeadReference
    #//////////////////////////////////////////////////////////////////////////////
    # template <class T>  (duck typing has entered the chat)
    class PhoenixSingleton:
        # public:  (we are all consenting adults here)
        def ScheduleDestruction(self, arg1, pFun) -> None:
            # #ifndef ATEXIT_FIXED
            if not destroyedOnce_:
                # #endif
                std.atexit(pFun)

        def OnDeadReference(self) -> None:
            # #ifndef ATEXIT_FIXED
            destroyedOnce_ = True
            # #endif

        # private:  (we are all consenting adults here)
        # #ifndef ATEXIT_FIXED
        self.destroyedOnce_: "bool" = None
        # #endif

    # #ifndef ATEXIT_FIXED
    # template <class T> bool PhoenixSingleton<T>::destroyedOnce_ = false  (duck typing has entered the chat)
    # #endif

    #//////////////////////////////////////////////////////////////////////////////
    # Copyright (c) 2004 by Curtis Krauskopf - curtis@decompile.com
    #/
    #/  \struct  DeletableSingleton
    #/
    #/  \ingroup LifetimeGroup
    #/
    #/  A DeletableSingleton allows the instantiated singleton to be
    #/  destroyed at any time. The singleton can be reinstantiated at
    #/  any time, even during program termination.
    #/  If the singleton exists when the program terminates, it will
    #/  be automatically deleted.
    #/
    #/  \par Usage:
    #/  The singleton can be deleted manually:
    #/
    #/  DeletableSingleton<MyClass>::GracefulDelete();
    #//////////////////////////////////////////////////////////////////////////////
    # template <class T>  (duck typing has entered the chat)
    class DeletableSingleton:
        # public:  (we are all consenting adults here)

        def ScheduleDestruction(self, arg1, pFun) -> None:
            firstPass = True
            isDead = False
            deleter = pFun
            if firstPass or needCallback:
                std.atexit(atexitCallback)
                firstPass = False
                needCallback = False

        def OnDeadReference(self) -> None:
            pass  # TODO(snake): port the rest of this
        #/  delete singleton object manually
        def GracefulDelete(self) -> None:
            if isDead:
                return
            isDead = True
            deleter()

        # protected:  (we are all consenting adults here)
        self.deleter: "atexit_pfn_t" = None
        self.isDead: "bool" = None
        self.needCallback: "bool" = None

        def atexitCallback(self) -> None:
            # #ifdef ATEXIT_FIXED
            needCallback = True
            # #else
            needCallback = False
            # #endif
            GracefulDelete()

    # template <class T>  (duck typing has entered the chat)
    atexit_pfn_t DeletableSingleton<T>.deleter = 0

    # template <class T>  (duck typing has entered the chat)
    bool DeletableSingleton<T>.isDead = True

    # template <class T>  (duck typing has entered the chat)
    bool DeletableSingleton<T>.needCallback = True

    #//////////////////////////////////////////////////////////////////////////////
    # class template Adapter
    # Helper for SingletonWithLongevity below
    #//////////////////////////////////////////////////////////////////////////////

    class Private:  # namespace (namespaces are just classes if you squint)
        # template <class T>  (duck typing has entered the chat)
        @dataclass  # was a struct
        class Adapter:
            def __operator___(self, arg1) -> None:
                return pFun_()
            self.pFun_: "atexit_pfn_t" = None

    #//////////////////////////////////////////////////////////////////////////////
    #/  \struct SingletonWithLongevity
    #/
    #/  \ingroup LifetimeGroup
    #/  Implementation of the LifetimePolicy used by SingletonHolder
    #/  Schedules an object's destruction in order of their longevities
    #/  Assumes a visible function GetLongevity(T*) that returns the longevity of the
    #/  object.
    #//////////////////////////////////////////////////////////////////////////////
    # template <class T>  (duck typing has entered the chat)
    class SingletonWithLongevity:
        # public:  (we are all consenting adults here)
        def ScheduleDestruction(self, pObj, pFun) -> None:
            adapter = [ pFun ]
            SetLongevity(pObj, GetLongevity(pObj), adapter)

        def OnDeadReference(self) -> None:
            pass  # TODO(snake): port the rest of this

    #//////////////////////////////////////////////////////////////////////////////
    #/  \struct NoDestroy
    #/
    #/  \ingroup LifetimeGroup
    #/  Implementation of the LifetimePolicy used by SingletonHolder
    #/  Never destroys the object
    #//////////////////////////////////////////////////////////////////////////////
    # template <class T>  (duck typing has entered the chat)
    @dataclass  # was a struct
    class NoDestroy:
        def ScheduleDestruction(self, arg1, atexit_pfn_t) -> None:
            pass  # TODO(snake): port the rest of this

        def OnDeadReference(self) -> None:
            pass  # TODO(snake): port the rest of this


    #//////////////////////////////////////////////////////////////////////////////
    #/  \defgroup LongevityLifetimeGroup LongevityLifetime
    #/  \ingroup LifetimeGroup
    #/
    #/  \namespace LongevityLifetime
    #/
    #/  \ingroup LongevityLifetimeGroup
    #/  \brief  In this namespace are special lifetime policies to manage lifetime
    #/  dependencies.
    #//////////////////////////////////////////////////////////////////////////////
    class LongevityLifetime:  # namespace (namespaces are just classes if you squint)
        #//////////////////////////////////////////////////////////////////////////////
        #/  \struct  SingletonFixedLongevity
        #/
        #/  \ingroup LongevityLifetimeGroup
        #/  Add your own lifetimes into the namespace 'LongevityLifetime'
        #/  with your prefered lifetime by adding a struct like this:
        #/
        #/  template<class T>
        #/  struct MyLifetime  : SingletonFixedLongevity< MyLifetimeNumber ,T> {}
        #//////////////////////////////////////////////////////////////////////////////
        # template <unsigned int Longevity, class T>  (duck typing has entered the chat)
        class SingletonFixedLongevity:
            # public:  (we are all consenting adults here)
            def __del__(self):
                pass

            def ScheduleDestruction(self, pObj, pFun) -> None:
                adapter = [ pFun ]
                SetLongevity(pObj, Longevity , adapter)

            def OnDeadReference(self) -> None:
                pass  # TODO(snake): port the rest of this

        #/  \struct DieLast
        #/  \ingroup LongevityLifetimeGroup
        #/  \brief  Longest possible SingletonWithLongevity lifetime: 0xFFFFFFFF
        # template <class T>  (duck typing has entered the chat)
        @dataclass  # was a struct
        class DieLast(SingletonFixedLongevity<0xFFFFFFFF, T>):
            pass  # TODO(snake): port the rest of this

        #/  \struct DieDirectlyBeforeLast
        #/  \ingroup LongevityLifetimeGroup
        #/  \brief  Lifetime is a one less than DieLast: 0xFFFFFFFF-1
        # template <class T>  (duck typing has entered the chat)
        @dataclass  # was a struct
        class DieDirectlyBeforeLast(SingletonFixedLongevity<0xFFFFFFFF-1, T>):
            pass  # TODO(snake): port the rest of this

        #/  \struct DieFirst
        #/  \ingroup LongevityLifetimeGroup
        #/  \brief  Shortest possible SingletonWithLongevity lifetime: 0
        # template <class T>  (duck typing has entered the chat)
        @dataclass  # was a struct
        class DieFirst(SingletonFixedLongevity<0, T>):
            pass  # TODO(snake): port the rest of this

    #namespace LongevityLifetime

    #//////////////////////////////////////////////////////////////////////////////
    #/  \class FollowIntoDeath
    #/
    #/  \ingroup LifetimeGroup
    #/
    #/  Lifetime policyfor the SingletonHolder tempalte.
    #/  Followers will die after the master dies Followers will not die, if
    #/    - master never dies (NoDestroy policy)
    #/    - master never created
    #/    - master dies not in the function registered with atexit
    #/    - master dies not by a call of a the atexit registerd function (DeletableSingleton::GracefulDelete)
    #/
    #/  \par Usage:
    #/
    #/  Lifetimes of the master and the follower singletons,  e.g. with a M and a F class:
    #/   \code SingletonHolder< M , FollowIntoDeath::With<DefaultLifetime>::AsMasterLifetime > MasterSingleton; \endcode
    #/   \code SingletonHolder< F , CreateUsingNew, FollowIntoDeath::AfterMaster< MasterSingleton >::IsDestroyed > FollowerSingleton \endcode
    #//////////////////////////////////////////////////////////////////////////////
    class FollowIntoDeath:
        # template<class T>  (duck typing has entered the chat)
        class Followers:
            Container = list
            iterator = typename Container.iterator
            self.followers_: "Container" = None

            # public:  (we are all consenting adults here)
            def Init(self) -> None:
                done = False
                if not done:
                    followers_ = Container
                    done = True

            def AddFollower(self, ae) -> None:
                Init()
                followers_.push_back(ae)

            def DestroyFollowers(self) -> None:
                Init()
                for it in range(followers_.begin(), followers_.end()):
                    (*it)()
                del followers_

        # public:  (we are all consenting adults here)

        #/  \struct With
        #/  Template for the master
        #/  \param Lifetime Lifetime policy for the master
        # template<template <class> class Lifetime>  (duck typing has entered the chat)
        @dataclass  # was a struct
        class With:
            #/  \struct AsMasterLifetime
            #/  Policy for master
            # template<class Master>  (duck typing has entered the chat)
            @dataclass  # was a struct
            class AsMasterLifetime:
                def ScheduleDestruction(self, pObj, pFun) -> None:
                    Followers<Master>.Init()
                    Lifetime<Master>.ScheduleDestruction(pObj, pFun)

                    # use same policy for the followers and force a new
                    # template instantiation,  this adds a additional atexit entry
                    # does not work with SetLonlevity, but there you can control
                    # the lifetime with the GetLongevity function.
                    Lifetime<Followers<Master> >.ScheduleDestruction(0,Followers<Master>.DestroyFollowers)

                def OnDeadReference(self) -> None:
                    raise Exception(std.logic_error("Dead Reference Detected"))

        #/  \struct AfterMaster
        #/  Template for the follower
        #/  \param Master Master to follow into death
        # template<class Master>  (duck typing has entered the chat)
        @dataclass  # was a struct
        class AfterMaster:
            #/  \struct IsDestroyed
            #/  Policy for followers
            # template<class F>  (duck typing has entered the chat)
            @dataclass  # was a struct
            class IsDestroyed:
                def ScheduleDestruction(self, arg1, pFun) -> None:
                    Followers<Master>.AddFollower(pFun)

                def OnDeadReference(self) -> None:
                    raise Exception(std.logic_error("Dead Reference Detected"))

    # template<class T>  (duck typing has entered the chat)
    typename FollowIntoDeath.Followers<T>.Container*
    FollowIntoDeath.Followers<T>.followers_ = 0



    #//////////////////////////////////////////////////////////////////////////////
    #/  \class  SingletonHolder
    #/
    #/  \ingroup SingletonGroup
    #/
    #/  Provides Singleton amenities for a type T
    #/  To protect that type from spurious instantiations,
    #/  you have to protect it yourself.
    #/
    #/  \param CreationPolicy Creation policy, default: CreateUsingNew
    #/  \param LifetimePolicy Lifetime policy, default: DefaultLifetime,
    #/  \param ThreadingModel Threading policy,
    #/                         default: LOKI_DEFAULT_THREADING_NO_OBJ_LEVEL
    #//////////////////////////////////////////////////////////////////////////////
    # template  (duck typing has entered the chat)
    <
    typename T,
    # template <class> class CreationPolicy = CreateUsingNew,  (duck typing has entered the chat)
    # template <class> class LifetimePolicy = DefaultLifetime,  (duck typing has entered the chat)
    # template <class, class> class ThreadingModel = LOKI_DEFAULT_THREADING_NO_OBJ_LEVEL,  (duck typing has entered the chat)
    MutexPolicy = LOKI_DEFAULT_MUTEX
    >
    class SingletonHolder:
        # public:  (we are all consenting adults here)

        #/  Type of the singleton object
        ObjectType = T

        #/  Returns a reference to singleton object
        def Instance(self) -> "T": ...

        # private:  (we are all consenting adults here)
        # Helpers
        def MakeInstance(self) -> None: ...
        def DestroySingleton(self) -> "void LOKI_C_CALLING_CONVENTION_QUALIFIER": ...

        # Protection
        def __init__(self): ...

        # Data
        PtrInstanceType = typename ThreadingModel<T,MutexPolicy>.VolatileType
        self.pInstance_: "PtrInstanceType" = None
        self.destroyed_: "bool" = None

    #//////////////////////////////////////////////////////////////////////////////
    # SingletonHolder's data
    #//////////////////////////////////////////////////////////////////////////////

    # template  (duck typing has entered the chat)
    <
    class T,
    # template <class> class C,  (duck typing has entered the chat)
    # template <class> class L,  (duck typing has entered the chat)
    # template <class, class> class M,  (duck typing has entered the chat)
    class X:
        >
    typename SingletonHolder<T, C, L, M, X>.PtrInstanceType
    SingletonHolder<T, C, L, M, X>.pInstance_ = 0

    # template  (duck typing has entered the chat)
    <
    class T,
    # template <class> class C,  (duck typing has entered the chat)
    # template <class> class L,  (duck typing has entered the chat)
    # template <class, class> class M,  (duck typing has entered the chat)
    class X:
        >
    bool SingletonHolder<T, C, L, M, X>.destroyed_ = False

    #//////////////////////////////////////////////////////////////////////////////
    # SingletonHolder::Instance
    #//////////////////////////////////////////////////////////////////////////////

    # template  (duck typing has entered the chat)
    <
    class T,
    # template <class> class CreationPolicy,  (duck typing has entered the chat)
    # template <class> class LifetimePolicy,  (duck typing has entered the chat)
    # template <class, class> class ThreadingModel,  (duck typing has entered the chat)
    class MutexPolicy:
        >
    inline T& SingletonHolder<T, CreationPolicy,
    LifetimePolicy, ThreadingModel, MutexPolicy>.Instance()
        if not pInstance_:
            MakeInstance()
        return *pInstance_

    #//////////////////////////////////////////////////////////////////////////////
    # SingletonHolder::MakeInstance (helper for Instance)
    #//////////////////////////////////////////////////////////////////////////////

    # template  (duck typing has entered the chat)
    <
    class T,
    # template <class> class CreationPolicy,  (duck typing has entered the chat)
    # template <class> class LifetimePolicy,  (duck typing has entered the chat)
    # template <class, class> class ThreadingModel,  (duck typing has entered the chat)
    class MutexPolicy:
        >
    void SingletonHolder<T, CreationPolicy,
    LifetimePolicy, ThreadingModel, MutexPolicy>.MakeInstance()
        typename ThreadingModel<SingletonHolder,MutexPolicy>.Lock guard
        guard

        if not pInstance_:
            if destroyed_:
                destroyed_ = False
                LifetimePolicy<T>.OnDeadReference()
            pInstance_ = CreationPolicy<T>.Create()
            LifetimePolicy<T>.ScheduleDestruction(pInstance_, DestroySingleton)

    # template  (duck typing has entered the chat)
    <
    class T,
    # template <class> class CreationPolicy,  (duck typing has entered the chat)
    # template <class> class L,  (duck typing has entered the chat)
    # template <class, class> class M,  (duck typing has entered the chat)
    class X:
        >
    LOKI_C_CALLING_CONVENTION_QUALIFIER: "void" = None
    SingletonHolder<T, CreationPolicy, L, M, X>.DestroySingleton()
        def assert(self, destroyed_): ...
        CreationPolicy<T>.Destroy(pInstance_)
        pInstance_ = 0
        destroyed_ = True


    #//////////////////////////////////////////////////////////////////////////////
    #/  \class  Singleton
    #/
    #/  \ingroup SingletonGroup
    #/
    #/  Convenience template to implement a getter function for a singleton object.
    #/  Often needed in a shared library which hosts singletons.
    #/
    #/  \par Usage
    #/
    #/  see test/SingletonDll
    #/
    #//////////////////////////////////////////////////////////////////////////////

    # #ifndef LOKI_SINGLETON_EXPORT
    LOKI_SINGLETON_EXPORT = True
    # #endif

    # template<class T>  (duck typing has entered the chat)
    class LOKI_SINGLETON_EXPORT Singleton
        # public:  (we are all consenting adults here)
        static T& Instance()

# namespace Loki


#/ \def LOKI_SINGLETON_INSTANCE_DEFINITION(SHOLDER)
#/ Convenience macro for the definition of the static Instance member function
#/ Put this macro called with a SingletonHolder typedef into your cpp file.

LOKI_SINGLETON_INSTANCE_DEFINITION = lambda SHOLDER: None
namespace Loki \
{ \
# template<>                                                          \  (duck typing has entered the chat)
SHOLDER.ObjectType& Singleton<SHOLDER.ObjectType>.Instance() \
{ \
return SHOLDER.Instance(); \
\


# #endif // end file guardian
