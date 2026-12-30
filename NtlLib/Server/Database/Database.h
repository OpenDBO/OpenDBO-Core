#ifndef __DATABASE_H__
#define __DATABASE_H__

#include "NtlString.h"
#include "NtlQueue.h"
#include "CallBack.h"
#include <queue>
#include <list>

#include <thread>
#include <mutex>
#include <condition_variable>
#include <functional>
#include <chrono>


struct DatabaseConnection
{
	virtual ~DatabaseConnection() {}

	std::mutex Busy; // held while a query uses the connection
};

class QueryResult;
class QueryBuffer;
class AsyncQuery; // the friend declaration below does not declare it outside MSVC permissive mode
// PAsyncQuery below news an AsyncQuery in a non-dependent expression: two-phase lookup
// (clang/gcc) needs the complete type at the template definition, not at instantiation.
#include "AsyncQuery.h"

class Database
{
	friend class AsyncQuery;

public:

	Database();
	virtual ~Database();

	/************************************************************************/
	/* Virtual Functions                                                    */
	/************************************************************************/
	virtual std::string Initialize(CNtlString Hostname, unsigned int port,
		CNtlString Username, CNtlString Password, CNtlString DatabaseName,
		UINT32 ConnectionCount) = 0;

	virtual void Shutdown() = 0;

	virtual QueryResult* Query(const char* QueryString, ...);
	virtual QueryResult* QueryNA(const char* QueryString);
	virtual QueryResult * FQuery(const char * QueryString, DatabaseConnection * con);
	virtual void FWaitExecute(const char * QueryString, DatabaseConnection * con);
	virtual bool WaitExecute(const char* QueryString, ...);//Wait For Request Completion
	virtual bool WaitExecuteNA(const char* QueryString);//Wait For Request Completion
	virtual bool Execute(const char* QueryString, ...);
	virtual bool ExecuteNA(const char* QueryString);

	inline CNtlString GetHostName() { return mHostname; }
	inline CNtlString GetDatabaseName() { return mDatabaseName; }
	inline const UINT32 GetQueueSize() { return (UINT32)m_queueQueryAfterProc.size(); }

	virtual std::string EscapeString(std::string Escape) = 0;
	virtual void EscapeLongString(const char * str, UINT32 len, std::stringstream & out) = 0;
	virtual std::string EscapeString(const char * esc, DatabaseConnection * con) = 0;

	// a wide string for a quoted SQL value: the bytes "%ls" gives, escaped. Use it with "%s" in the query
	std::string EscapeWideString(const WCHAR * wszText);

	// Execute, QueueAsyncQuery and QueryAsync run in the order they are called, on the database thread
	void QueueAsyncQuery(AsyncQuery * query);

	// runs one query on the database thread and calls onResult from QueryTaskRun. Whatever onResult needs has to be
	// copied into it, the packet and the player can be gone by then
	void QueryAsync(std::function<void(QueryResultVector&)> onResult, const char* format, ...);

	template<class Class> bool PAsyncQuery(Class *object, void (Class::*method)(QueryResultVector&), const char *sql);
	template<class Class, typename ParamType1> bool PAsyncQuery(Class *object, void (Class::*method)(QueryResultVector&, ParamType1), ParamType1 param1, const char *sql);

	DatabaseConnection * GetFreeConnection(bool bIsSync = true);

	void PerformQueryBuffer(QueryBuffer * b);

	static Database * CreateDatabaseInterface(UINT32 uType);
	virtual bool SupportsReplaceInto() = 0;
	virtual bool SupportsTableLocking() = 0;

protected:

	// spawn threads and shizzle
	void _Initialize();

	// actual query function
	virtual bool _SendQuery(DatabaseConnection *con, const char* Sql, bool Self) = 0;
	virtual QueryResult * _StoreQueryResult(DatabaseConnection * con) = 0;

	// writes all statements in one transaction
	virtual void _SendTransaction(DatabaseConnection * con, const std::vector<std::string>& statements) = 0;

	////////////////////////////////
	DatabaseConnection* ConnectionSync; // queries that the caller waits for
	DatabaseConnection* ConnectionAsync; // the database thread

	UINT32 _counter;
	///////////////////////////////

	INT32 mConnectionCount;

	// For reconnecting a broken connection
	CNtlString mHostname;
	CNtlString mUsername;
	CNtlString mPassword;
	CNtlString mDatabaseName;
	UINT32 mPort;
	
public:

	static std::list<Database*> s_listDatabase;
	static std::mutex s_mutex;
	static std::condition_variable_any s_cond;
	static std::function<void()> s_onResult;
	static volatile long s_qcount;
	static volatile bool s_IsQuit;
	static std::thread* s_pThread;
	static void StartThread();
	static void DatabaseThreadRun();

	// called on the database thread when a result waits for QueryTaskRun, to wake the thread that runs it
	static void SetResultHandler(std::function<void()> onResult);

public:
	void QueryTaskRun();


protected:
	void QueryThreadRun();
	std::mutex m_mutexBP;
	std::mutex m_mutexAP;

	struct QueuedQuery
	{
		AsyncQuery* pAsyncQuery; // NULL for a statement without a result
		std::string strStatement;
	};
	void Enqueue(QueuedQuery query);

	std::queue<QueuedQuery> m_queueQueryBeforeProc;
	std::queue<AsyncQuery*> m_queueQueryAfterProc;

};

template<class Class>
bool
Database::PAsyncQuery(Class *object, void (Class::*method)(QueryResultVector&), const char *sql)
{
	if (!sql) return false;
	AsyncQuery * q = new AsyncQuery(new SQLClassCallbackP0<Class>(object, method));
	q->AddQuery(sql);
	this->QueueAsyncQuery(q);
	return true;
}
template<class Class, typename ParamType1>
bool
Database::PAsyncQuery(Class *object, void (Class::*method)(QueryResultVector&, ParamType1), ParamType1 param1, const char *sql)
{
	if (!sql) return false;
	AsyncQuery * q = new AsyncQuery(new SQLClassCallbackP1<Class, ParamType1>(object, method, param1));
	q->AddQuery(sql, param1);
	this->QueueAsyncQuery(q);
	return true;
}

#endif
