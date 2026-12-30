#include "stdafx.h"
#include "Database.h"
#include "mysql.h"
#include "QueryBuffer.h"
#include "AsyncQuery.h"

#include "NtlLog.h"
#include <functional>

std::list<Database*> Database::s_listDatabase;
volatile bool Database::s_IsQuit = false;
std::thread* Database::s_pThread = nullptr;
volatile long Database::s_qcount = 0;
std::mutex Database::s_mutex;
std::condition_variable_any Database::s_cond;
std::function<void()> Database::s_onResult;


SQLCallbackBase::~SQLCallbackBase()
{

}



Database::Database()
{
	_counter = 0;
	ConnectionSync = NULL;
	ConnectionAsync = NULL;
	mConnectionCount = -1;   // Not connected.
	mPort = 0;
}

Database::~Database()
{
	s_listDatabase.remove(this);

	if (s_listDatabase.size() == 0 && s_pThread)
	{
		s_IsQuit = true;
		s_pThread->join();
		delete s_pThread;
		s_pThread = NULL;
	}
}

void Database::_Initialize()
{
	s_listDatabase.push_back(this);
}


DatabaseConnection * Database::GetFreeConnection(bool bIsSync/* = true*/)
{
	return bIsSync ? ConnectionSync : ConnectionAsync;
}

std::string Database::EscapeWideString(const WCHAR * wszText)
{
	if (wszText == NULL)
		return std::string();

#if defined(_WIN32)
	// "%ls" converts with the CRT locale, as the queries did before, so stored values keep their bytes
	const int nLength = _scprintf("%ls", wszText);
	if (nLength <= 0)
		return std::string();

	std::string strText(static_cast<size_t>(nLength) + 1, '\0');
	sprintf_s(&strText[0], strText.size(), "%ls", wszText);
#else
	// Linux: WCHAR is UTF-16, which "%ls" does not take; convert with the server code page
	const int nLength = WideCharToMultiByte(CP_ACP, 0, wszText, -1, NULL, 0, NULL, NULL) - 1; // without the terminator
	if (nLength <= 0)
		return std::string();

	std::string strText(static_cast<size_t>(nLength) + 1, '\0');
	WideCharToMultiByte(CP_ACP, 0, wszText, -1, &strText[0], nLength + 1, NULL, NULL);
#endif
	strText.resize(static_cast<size_t>(nLength));

	return EscapeString(strText);
}

QueryResult * Database::Query(const char* QueryString, ...)
{
	//ERR_LOG(LOG_SYSTEM, "Direct Query %s", QueryString);
	char sql[4096];
	va_list vlist;
	va_start(vlist, QueryString);
	vsnprintf_s(sql, 4096, QueryString, vlist);
	va_end(vlist);

	// Send the query
	QueryResult * qResult = NULL;
	DatabaseConnection * con = GetFreeConnection();

	qResult = FQuery(sql, con);

	return qResult;
}

QueryResult * Database::QueryNA(const char* QueryString)
{
	// Send the query
	QueryResult * qResult = NULL;
	DatabaseConnection * con = GetFreeConnection();

	qResult = FQuery(QueryString, con);

	return qResult;
}

QueryResult * Database::FQuery(const char * QueryString, DatabaseConnection * con)
{
	// Send the query
	QueryResult * qResult = NULL;

	std::scoped_lock lock(con->Busy);

	if (_SendQuery(con, QueryString, false))
		qResult = _StoreQueryResult(con);

	return qResult;
}

void Database::FWaitExecute(const char * QueryString, DatabaseConnection * con)
{
	// Send the query
	std::scoped_lock lock(con->Busy);
	_SendQuery(con, QueryString, false);
}

bool Database::Execute(const char* QueryString, ...)
{
	char query[4096];
	va_list vlist;
	va_start(vlist, QueryString);
	vsnprintf_s(query, 4096, QueryString, vlist);
	va_end(vlist);
	ExecuteNA(query);
	return true;
}

bool Database::ExecuteNA(const char* QueryString)
{
	Enqueue({ NULL, QueryString });

	return true;
}

void Database::Enqueue(QueuedQuery query)
{
	{
		std::scoped_lock lock(m_mutexBP);
		m_queueQueryBeforeProc.push(std::move(query));
	}

	std::scoped_lock lock(s_mutex);
	++s_qcount;
	s_cond.notify_one();
}

//this will wait for completion
bool Database::WaitExecute(const char* QueryString, ...)
{
	//ERR_LOG(LOG_SYSTEM, "Direct Query %s", QueryString);
	char sql[4096];
	va_list vlist;
	va_start(vlist, QueryString);
	vsnprintf_s(sql, 4096, QueryString, vlist);
	va_end(vlist);

	return WaitExecuteNA(sql);
}

bool Database::WaitExecuteNA(const char* QueryString)
{
	DatabaseConnection * con = GetFreeConnection();

	std::scoped_lock lock(con->Busy);

	return _SendQuery(con, QueryString, false);
}

void Database::QueueAsyncQuery(AsyncQuery * query)
{
	query->db = this;
	Enqueue({ query, std::string() });
}

void Database::QueryAsync(std::function<void(QueryResultVector&)> onResult, const char* format, ...)
{
	char sql[4096];
	va_list vlist;
	va_start(vlist, format);
	vsnprintf_s(sql, 4096, format, vlist);
	va_end(vlist);

	AsyncQuery* pQuery = new AsyncQuery(new SQLFunctionCallback(std::move(onResult)));
	pQuery->AddQuery("%s", sql);
	QueueAsyncQuery(pQuery);
}

void Database::SetResultHandler(std::function<void()> onResult)
{
	std::scoped_lock lock(s_mutex);
	s_onResult = std::move(onResult);
}

void Database::QueryTaskRun()
{
	std::queue<AsyncQuery*> q;
	{
		std::scoped_lock lock(m_mutexAP);

		if (!m_queueQueryAfterProc.empty())
			std::swap(q, m_queueQueryAfterProc);
	}
	while (!q.empty())
	{
		AsyncQuery* p = q.front();
		q.pop();

		p->Callback();
	}
}


void Database::QueryThreadRun()
{
	std::queue<QueuedQuery> q;
	{
		std::scoped_lock sl(m_mutexBP);

		if (!m_queueQueryBeforeProc.empty())
			std::swap(q, m_queueQueryBeforeProc);
		else
			return;
	}

	{
		std::scoped_lock lock(s_mutex);
		s_qcount -= (long)q.size();
	}

	DatabaseConnection * con = GetFreeConnection(false);
	std::vector<std::string> writes;

	while (!q.empty())
	{
		QueuedQuery query = std::move(q.front());
		q.pop();

		if (query.pAsyncQuery == NULL)
		{
			if (_strnicmp(query.strStatement.c_str(), "select", 6) == 0)
			{
				ERR_LOG(LOG_SYSTEM, "Execute was called with a select, its result is lost");
			}
			else
			{
				writes.push_back(std::move(query.strStatement));
			}

			continue;
		}

		// the query has to see what was written before it
		if (!writes.empty())
		{
			_SendTransaction(con, writes);
			writes.clear();
		}

		query.pAsyncQuery->Perform();
		{
			std::scoped_lock sl(m_mutexAP);
			m_queueQueryAfterProc.push(query.pAsyncQuery);
		}

		std::scoped_lock lock(s_mutex);
		if (s_onResult)
			s_onResult();
	}

	if (!writes.empty())
		_SendTransaction(con, writes);
}



void Database::StartThread()
{
	if (!s_pThread)
	{
		s_IsQuit = false;
		s_pThread = new std::thread(&Database::DatabaseThreadRun);
	}
}

void Database::DatabaseThreadRun()
{
	mysql_thread_init();

	while (!s_IsQuit)
	{
		{
			std::unique_lock lock(s_mutex);
			if (!s_qcount)
			{
				auto now = std::chrono::system_clock::now();
				if (s_cond.wait_until(lock, now + std::chrono::milliseconds(10)) == std::cv_status::timeout)
					continue;
			}
		}

		std::for_each(s_listDatabase.begin(), s_listDatabase.end(), std::mem_fn(&Database::QueryThreadRun));
	}

	mysql_thread_end();
}