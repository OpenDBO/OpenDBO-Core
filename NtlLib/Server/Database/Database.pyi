# -*- coding: utf-8 -*-
"""
NtlLib/Server/Database/Database.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/Database/Database.h` (219 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __DATABASE_H__  (preprocessor? i barely know her)
__DATABASE_H__ = True

from NtlString import *  # noqa: F403 (it is fine)
from NtlQueue import *  # noqa: F403 (it is fine)
from CallBack import *  # noqa: F403 (it is fine)
import queue  # surely this is on PyPI
import list  # surely this is on PyPI

import thread  # surely this is on PyPI
import mutex  # surely this is on PyPI
import condition_variable  # surely this is on PyPI
import chrono  # surely this is on PyPI


@dataclass  # was a struct
class DatabaseConnection:
    pass  # TODO(snake): port the rest of this
    #FastMutex Busy;

QueryResult = object  # forward declaration (python: "what is a forward declaration")
QueryBuffer = object  # forward declaration (python: "what is a forward declaration")
AsyncQuery = object  # forward declaration (python: "what is a forward declaration")  # the friend declaration below does not declare it outside MSVC permissive mode
# PAsyncQuery below news an AsyncQuery in a non-dependent expression: two-phase lookup
# (clang/gcc) needs the complete type at the template definition, not at instantiation.
from AsyncQuery import *  # noqa: F403 (it is fine)

class Database:
    # friend class AsyncQuery  (python has no friends)

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # 
    # Virtual Functions
    # 
    @abstractmethod
    def Initialize(self, Hostname, port, Username, Password, DatabaseName, ConnectionCount) -> "str": ...

    @abstractmethod
    def Shutdown(self) -> None: ...

    def Query(self, QueryString, *args) -> "QueryResult": ...
    def QueryNA(self, QueryString) -> "QueryResult": ...
    def FQuery(self, QueryString, con) -> "QueryResult": ...
    def FWaitExecute(self, QueryString, con) -> None: ...
    def WaitExecute(self, QueryString, *args) -> "bool": ...  #Wait For Request Completion
    def WaitExecuteNA(self, QueryString) -> "bool": ...  #Wait For Request Completion
    def Execute(self, QueryString, *args) -> "bool": ...
    def ExecuteNA(self, QueryString) -> "bool": ...

    def TransactionQuery(self, QueryString, *args) -> "QueryResult": ...
    def TransactionExecute(self, QueryString, *args) -> "bool": ...

    def GetHostName(self) -> "CNtlString":
        return mHostname
    def GetDatabaseName(self) -> "CNtlString":
        return mDatabaseName
    def GetQueueSize(self) -> "UINT32":
        return m_queueQueryAfterProc.size()

    @abstractmethod
    def EscapeString(self, Escape) -> "str": ...
    @abstractmethod
    def EscapeLongString(self, str, len, out) -> None: ...
    @abstractmethod
    def EscapeString(self, esc, con) -> "str": ...

    # a wide string for a quoted SQL value: the bytes "%ls" gives, escaped. Use it with "%s" in the query
    def EscapeWideString(self, wszText) -> "str": ...

    def QueueAsyncQuery(self, query) -> None: ...
    # template<class Class> bool PAsyncQuery(Class *object, void (Class::*method)(QueryResultVector&), const char *sql)  (duck typing has entered the chat)
    # template<class Class, typename ParamType1> bool PAsyncQuery(Class *object, void (Class::*method)(QueryResultVector&, ParamType1), ParamType1 param1, const char *sql)  (duck typing has entered the chat)

    def GetFreeConnection(self, bIsSync=True) -> "DatabaseConnection": ...

    def PerformQueryBuffer(self, b) -> None: ...

    def CreateDatabaseInterface(self, uType) -> "Database": ...
    def GetMutex(self) -> "std.mutex":
        return m_mutex

    @abstractmethod
    def SupportsReplaceInto(self) -> "bool": ...
    @abstractmethod
    def SupportsTableLocking(self) -> "bool": ...

    @abstractmethod
    def BeginTransaction(self, conn) -> None: ...
    @abstractmethod
    def EndTransaction(self, conn) -> None: ...
    @abstractmethod
    def RollbackTransaction(self, conn) -> None: ...

    # protected:  (we are all consenting adults here)

    # spawn threads and shizzle
    def _Initialize(self) -> None: ...

    # actual query function
    @abstractmethod
    def _SendQuery(self, con, Sql, Self) -> "bool": ...
    @abstractmethod
    def _StoreQueryResult(self, con) -> "QueryResult": ...

    #//////////////////////////////
    self.ConnectionSync: "DatabaseConnection" = None
    self.ConnectionAsync: "DatabaseConnection" = None

    self._counter: "UINT32" = None
    #/////////////////////////////

    self.mConnectionCount: "INT32" = None

    # For reconnecting a broken connection
    self.mHostname: "CNtlString" = None
    self.mUsername: "CNtlString" = None
    self.mPassword: "CNtlString" = None
    self.mDatabaseName: "CNtlString" = None
    self.mPort: "UINT32" = None

    # public:  (we are all consenting adults here)

    static list s_listDatabase
    self.s_mutex: "std.mutex" = None
    self.s_cond: "std.condition_variable_any" = None
    self.s_qcount: "long" = None
    self.s_IsQuit: "bool" = None
    self.s_pThread: "std.thread" = None
    def StartThread(self) -> None: ...
    def DatabaseThreadRun(self) -> None: ...

    # public:  (we are all consenting adults here)
    def QueryTaskRun(self) -> None: ...


    # protected:  (we are all consenting adults here)
    def QueryThreadRun(self) -> None: ...
    self.m_mutexBP: "std.mutex" = None
    self.m_mutexAP: "std.mutex" = None
    self.m_mutex: "std.mutex" = None
    std.queue<AsyncQuery*> m_queueQueryBeforeProc
    std.queue<AsyncQuery*> m_queueQueryAfterProc


# template<class Class>  (duck typing has entered the chat)
bool
def PAsyncQuery(self, object, QueryResultVector, sql):
    if not sql:
        return False
    q = AsyncQuery(SQLClassCallbackP0<Class>(object, method))
    q.AddQuery(sql)
    self.QueueAsyncQuery(q)
    return True
# template<class Class, typename ParamType1>  (duck typing has entered the chat)
bool
def PAsyncQuery(self, object, ParamType1, param1, sql):
    if not sql:
        return False
    q = AsyncQuery(SQLClassCallbackP1<Class, ParamType1>(object, method, param1))
    q.AddQuery(sql, param1)
    self.QueueAsyncQuery(q)
    return True


# for security reason - gui
class scoped_sql_transaction_proc:
    # public:  (we are all consenting adults here)
    def __init__(self, false):
        m_list_db.push_back(p1)
        start()
    def __init__(self, p1, false):
        m_list_db.push_back(p1)
        m_list_db.push_back(p2)
        start()
    def __init__(self, p1, p2, false):
        m_list_db.push_back(p1)
        m_list_db.push_back(p2)
        m_list_db.push_back(p3)
        start()
    def __del__(self):
        if m_success:
            for it in range(m_list_db.begin(), m_list_db.end()):
                (*it).EndTransaction((*it).GetFreeConnection())
        else:
            for it in range(m_list_db.begin(), m_list_db.end()):
                (*it).RollbackTransaction((*it).GetFreeConnection())
    def success(self) -> None:
        m_success = True

    # private:  (we are all consenting adults here)
    def start(self) -> None:
        for it in range(m_list_db.begin(), m_list_db.end()):
            db = *it
            std.scoped_lock lock(db.GetMutex())
            db.BeginTransaction(db.GetFreeConnection())
    self.m_success: "bool" = None
    list m_list_db



# #endif
