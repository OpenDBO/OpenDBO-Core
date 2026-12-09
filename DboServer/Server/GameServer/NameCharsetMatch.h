#ifndef __SERVER_NAME_CHARSET_MATCH_H__
#define __SERVER_NAME_CHARSET_MATCH_H__

// LINUX-PORT: guild, party and Budokai team names are checked against the character set
// "^[一-龥0-9A-Za-z]*$" (plus ' ' for guild/party names). Windows keeps doing it with std::wregex;
// on Linux WCHAR is char16_t and libstdc++ has no std::regex for char16_t, so the same set is checked here
// code unit by code unit (std::regex_match on a NUL-terminated string compares code units the same way).

inline bool NameCharsetMatch(const WCHAR* pwsz, bool bAllowSpace)
{
	for (; *pwsz; ++pwsz)
	{
		const unsigned int c = (unsigned int)*pwsz;
		if ((c >= 0x4e00 && c <= 0x9fa5) || (c >= '0' && c <= '9') || (c >= 'A' && c <= 'Z') || (c >= 'a' && c <= 'z'))
			continue;
		if (bAllowSpace && c == ' ')
			continue;
		return false;
	}
	return true;
}

#endif
