#ifndef _ASYNCQUERY_H
#define _ASYNCQUERY_H

#include <vector>

class QueryResult;
class SQLCallbackBase;
class Database; // the friend declaration below does not declare it outside MSVC permissive mode

struct AsyncQueryResult
{
	QueryResult * result;
	char * query;
};


class AsyncQuery
{
	friend class Database;

	SQLCallbackBase * func;
	std::vector<AsyncQueryResult> queries;
	Database * db;

public:
	AsyncQuery(SQLCallbackBase * f) : func(f), db(NULL) {}
	~AsyncQuery();
	void AddQuery(const char * format, ...);
	void Perform();
	void Callback();
	inline void SetDB(Database * dbb) { db = dbb; }
};

#endif