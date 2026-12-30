#include "stdafx.h"

#include "MySQLDatabase.h"
#include "Field.h"

#include "NtlLog.h"

#include <chrono>


MySQLDatabase::~MySQLDatabase()
{
	ERR_LOG(LOG_SYSTEM, "MYSQLDATABASE HAS BEEN DELETED");

	if (ConnectionSync)
		delete ConnectionSync;
	if (ConnectionAsync)
		delete ConnectionAsync;
}

MySQLDatabase::MySQLDatabase() : Database()
{

}

std::string MySQLDatabase::Initialize(CNtlString Hostname, unsigned int port, CNtlString Username, CNtlString Password, CNtlString DatabaseName, UINT32 ConnectionCount)
{
	static bool is_lib_inited = false;

	mHostname = Hostname;
	mConnectionCount = ConnectionCount;
	mUsername = Username;
	mPassword = Password;
	mDatabaseName = DatabaseName;
	mPort = port;

	NTL_PRINT(LOG_SYSTEM, "Connecting to `%s`, database `%s`...\n", Hostname.c_str(), DatabaseName.c_str());

	static char* server_args[] = {
		"this_program",
		"--key_buffer_size=32M"
	};
	static char* server_groups[] = {
		"embedded",
		"server",
		"this_program_SERVER",
		(char*)NULL
	};

	if (!is_lib_inited)
	{
		int e = mysql_library_init(sizeof(server_args) / sizeof(char*), server_args, server_groups);
		if (e)
			return "mysql_library_init failed, error code: " + std::to_string(e);
		is_lib_inited = true;
	}

	// the database thread has its own connection, so that a query in the background never holds up a waiting one
	for (DatabaseConnection** ppConnection : { &ConnectionSync, &ConnectionAsync })
	{
		std::string errorMsg;
		MYSQL* pMySql = _Connect(errorMsg);
		if (pMySql == NULL)
			return "Connection to database `" + std::string(DatabaseName.c_str()) + "` on host `" + std::string(Hostname.c_str()) + "` failed due to: `" + errorMsg + "`. Please check your credentials and server availability.";

		MySQLDatabaseConnection* pConnection = new MySQLDatabaseConnection;
		pConnection->MySql = pMySql;
		*ppConnection = pConnection;
	}

	Database::_Initialize();
	return ""; // No error
}

MYSQL * MySQLDatabase::_Connect(std::string& strError)
{
	MYSQL* pMySql = mysql_init(NULL);
	if (!pMySql)
	{
		strError = "mysql_init failed.";
		return NULL;
	}

	my_bool my_true = true;

	if (mysql_options(pMySql, MYSQL_SET_CHARSET_NAME, "utf8"))
		NTL_PRINT(LOG_SYSTEM, "Could not set utf8 character set.\n");

	if (mysql_options(pMySql, MYSQL_OPT_COMPRESS, &my_true))
		NTL_PRINT(LOG_SYSTEM, "MYSQL_OPT_COMPRESS could not be set.\n");

	if (mysql_options(pMySql, MYSQL_OPT_RECONNECT, &my_true))
		NTL_PRINT(LOG_SYSTEM, "MYSQL_OPT_RECONNECT could not be set.\n");

	if (mysql_real_connect(pMySql, mHostname.c_str(), mUsername.c_str(), mPassword.c_str(), mDatabaseName.c_str(), mPort, NULL, 0) == NULL)
	{
		strError = mysql_error(pMySql);
		mysql_close(pMySql);
		return NULL;
	}

	return pMySql;
}

std::string MySQLDatabase::EscapeString(std::string Escape)
{
	char a2[10240] = { 0 };

	DatabaseConnection * con = GetFreeConnection();
	const char * ret;
	if (mysql_real_escape_string(static_cast<MySQLDatabaseConnection*>(con)->MySql, a2, Escape.c_str(), (unsigned long)Escape.length()) == 0)
		ret = Escape.c_str();
	else
		ret = a2;

	//con->Busy.Release();
	return std::string(ret);
}

void MySQLDatabase::EscapeLongString(const char * str, UINT32 len, std::stringstream& out)
{
	char a2[10240] = { 0 };

	DatabaseConnection * con = GetFreeConnection();
	const char * ret;
	if (mysql_real_escape_string(static_cast<MySQLDatabaseConnection*>(con)->MySql, a2, str, (unsigned long)len) == 0)
		ret = str;
	else
		ret = a2;

	out.write(a2, (std::streamsize)strlen(a2));
	//con->Busy.Release();
}

std::string MySQLDatabase::EscapeString(const char * esc, DatabaseConnection * con)
{
	char a2[10240] = { 0 };
	const char * ret;
	if (mysql_real_escape_string(static_cast<MySQLDatabaseConnection*>(con)->MySql, a2, (char*)esc, (unsigned long)strlen(esc)) == 0)
		ret = esc;
	else
		ret = a2;

	return std::string(ret);
}

void MySQLDatabase::Shutdown()
{
	// TODO
}

static const long long SLOW_QUERY_MILLISECONDS = 100;

// the query without its quoted values, which can be names, chat or password hashes
static std::string GetQueryShape(const char* pszSql)
{
	std::string strShape;
	char chQuote = 0;

	for (const char* p = pszSql; *p != '\0' && strShape.size() < 300; ++p)
	{
		if (chQuote == 0)
		{
			strShape += *p;
			if (*p == '"' || *p == '\'')
				chQuote = *p;
		}
		else if (*p == '\\' && p[1] != '\0')
			++p;
		else if (*p == chQuote)
		{
			strShape += *p;
			chQuote = 0;
		}
	}

	return strShape;
}

bool MySQLDatabase::_SendQuery(DatabaseConnection *con, const char* Sql, bool Self)
{
	const auto start = std::chrono::steady_clock::now();
	int result = mysql_query(static_cast<MySQLDatabaseConnection*>(con)->MySql, Sql);
	const long long nMilliseconds = std::chrono::duration_cast<std::chrono::milliseconds>(std::chrono::steady_clock::now() - start).count();

	if (nMilliseconds >= SLOW_QUERY_MILLISECONDS)
		ERR_LOG(LOG_SYSTEM, "Slow %s query, %lld ms: [%s]", con == ConnectionSync ? "blocking" : "background", nMilliseconds, GetQueryShape(Sql).c_str());

	if (result > 0)
	{
		if (Self == false && _HandleError(static_cast<MySQLDatabaseConnection*>(con), mysql_errno(static_cast<MySQLDatabaseConnection*>(con)->MySql)))
		{
			// Re-send the query, the connection was successful.
			// The true on the end will prevent an endless loop here, as it will
			// stop after sending the query twice.
			result = _SendQuery(con, Sql, true);
		}
		else
			ERR_LOG(LOG_SYSTEM, "Sql query failed due to [%s], Query: [%s]", mysql_error(static_cast<MySQLDatabaseConnection*>(con)->MySql), Sql);
	}

	return (result == 0 ? true : false);
}

void MySQLDatabase::_SendTransaction(DatabaseConnection * con, const std::vector<std::string>& statements)
{
	std::scoped_lock lock(con->Busy);

	for (int nTry = 0; nTry < 3; ++nTry)
	{
		if (_TryTransaction(static_cast<MySQLDatabaseConnection*>(con), statements))
			return;
	}

	// one at a time, so that a statement that always fails does not take the others with it
	for (const std::string& strStatement : statements)
		_SendQuery(con, strStatement.c_str(), false);
}

// false when the server dropped the whole transaction, nothing of it is written then
bool MySQLDatabase::_TryTransaction(MySQLDatabaseConnection * con, const std::vector<std::string>& statements)
{
	if (!_SendQuery(con, "START TRANSACTION", false))
		return false;

	for (const std::string& strStatement : statements)
	{
		if (_SendQuery(con, strStatement.c_str(), true))
			continue;

		switch (mysql_errno(con->MySql))
		{
		case 1205: // waited too long for a lock
		case 1213: // deadlock
			_SendQuery(con, "ROLLBACK", true);
			return false;

		case 2006: // lost the connection
		case 2013:
		case 2055:
			return false;
		}
	}

	// after a lost connection here it is unknown if the server got the commit. Not sent again, that could pay twice
	_SendQuery(con, "COMMIT", true);
	return true;
}

bool MySQLDatabase::_HandleError(MySQLDatabaseConnection * con, UINT32 ErrorNumber)
{
	// Handle errors that should cause a reconnect to the Database.
	switch (ErrorNumber)
	{
	case 2006:  // Mysql server has gone away
	case 2008:  // Client ran out of memory
	case 2013:  // Lost connection to sql server during query
	case 2055:  // Lost connection to sql server - system error
	{
					// Let's instruct a reconnect to the db when we encounter these errors.
					return _Reconnect(con);
	}break;
	}

	return false;
}

MySQLQueryResult::MySQLQueryResult(MYSQL_RES* res, UINT32 FieldCount, UINT32 RowCount) : QueryResult(FieldCount, RowCount), mResult(res)
{
	mCurrentRow = new Field[FieldCount];
}

MySQLQueryResult::~MySQLQueryResult()
{
	mysql_free_result(mResult);
	delete[] mCurrentRow;
}

bool MySQLQueryResult::NextRow()
{
	MYSQL_ROW row = mysql_fetch_row(mResult);
	if (row == NULL)
		return false;

	for (UINT32 i = 0; i < mFieldCount; ++i)
		mCurrentRow[i].SetValue(row[i]);

	return true;
}

QueryResult * MySQLDatabase::_StoreQueryResult(DatabaseConnection * con)
{
	MySQLQueryResult * res;
	MySQLDatabaseConnection * db = static_cast<MySQLDatabaseConnection*>(con);
	MYSQL_RES * pRes = mysql_store_result(db->MySql);
	UINT32 uRows = (UINT32)mysql_affected_rows(db->MySql);
	UINT32 uFields = (UINT32)mysql_field_count(db->MySql);

	if (uRows == 0 || uFields == 0 || pRes == 0)
	{
		if (pRes != NULL)
			mysql_free_result(pRes);

		return NULL;
	}

	res = new MySQLQueryResult(pRes, uFields, uRows);
	res->NextRow();

	return res;
}

bool MySQLDatabase::_Reconnect(MySQLDatabaseConnection * conn)
{
	std::string strError;
	MYSQL * pMySql = _Connect(strError);
	if (pMySql == NULL)
	{
		ERR_LOG(LOG_SYSTEM, "Could not reconnect to database because of `%s`", strError.c_str());
		return false;
	}

	if (conn->MySql != NULL)
		mysql_close(conn->MySql);

	conn->MySql = pMySql;

	ERR_LOG(LOG_SYSTEM, "reconnect database succeed! ip:%s", mHostname.c_str());
	return true;
}
