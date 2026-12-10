// INI-LONG-VALUE: CNtlIniFile::Read used a 256-byte buffer, so a value longer than 255 chars was cut
// (a long [Navigator] world-id list lost its tail). Checks that a 45-id list is
// read in full, and that short, exactly-255, missing and empty values behave as before.
//
// Windows (from tests/, in a Visual Studio x64 developer prompt):
//   cl /nologo /EHsc /std:c++14 /W3 /DWIN32 /I..\NtlLib\Server\NtlSystem /I..\NtlLib\Shared ini_long_value_regression.cpp
//      ..\NtlLib\Server\NtlSystem\NtlIniFile.cpp ..\NtlLib\Server\NtlSystem\NtlString.cpp
// Linux: built against the CMake tree (NtlSystem + NtlPlatform), see docs/LINUX-SERVER.md.
#include "NtlBase.h"	// NtlSystem (NTL_SUCCESS); not "stdafx.h", which resolves to another folder first on Linux
#include "NtlIniFile.h"
#include <cstdio>
#include <string>

static int g_fail = 0;
static void Check(bool ok, const char* what)
{
	std::printf("%s %s\n", ok ? "ok  " : "FAIL", what);
	if (!ok) ++g_fail;
}

int main()
{
	std::string ids;
	for (int i = 0; i < 45; ++i)
	{
		if (i) ids += ",";
		ids += std::to_string(61071001 + i * 997);	// 8-digit ids, ~400 chars
	}
	const std::string exact255(255, 'x');
	const std::string huge(20000, 'y');
	const char* path = "./ini_long_value_regression.ini";
	FILE* f = std::fopen(path, "wb");
	if (!f) { std::printf("FAIL cannot write %s\n", path); return 1; }
	std::fprintf(f, "[Navigator]\r\nAllowWorldsWithoutNavigation = %s\r\nBackend = detour\r\nEmpty =\r\n", ids.c_str());
	std::fprintf(f, "[Edge]\r\nExact = %s\r\nHuge = %s\r\n", exact255.c_str(), huge.c_str());
	std::fclose(f);

	CNtlIniFile ini;
	Check(ini.Create(path) == NTL_SUCCESS, "Create");
	CNtlString val;
	Check(ini.Read("Navigator", "AllowWorldsWithoutNavigation", val) && val.GetString() == ids, "45-id list read in full");
	std::printf("     length %u (expected %u)\n", (unsigned)val.GetString().size(), (unsigned)ids.size());
	Check(ini.Read("Navigator", "Backend", val) && val.GetString() == "detour", "short value unchanged");
	Check(ini.Read("Edge", "Exact", val) && val.GetString() == exact255, "exactly 255 chars");
	Check(ini.Read("Edge", "Huge", val) && val.GetString() == huge, "20000 chars");
	Check(!ini.Read("Navigator", "Missing", val), "missing key -> false (as before)");
	Check(!ini.Read("Navigator", "Empty", val), "empty value -> false (as before)");
	int n = 0;
	Check(!ini.Read("Navigator", "Missing", n), "missing int -> false");
	std::remove(path);
	std::printf(g_fail ? "ini_long_value_regression: %d FAILED\n" : "ini_long_value_regression: OK\n", g_fail);
	return g_fail ? 1 : 0;
}
