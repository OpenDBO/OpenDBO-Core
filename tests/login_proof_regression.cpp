// LOGIN-PROOF: checks NtlLoginProof.h against published vectors (SHA-256: FIPS 180-4, HMAC: RFC 4231, PBKDF2: RFC 7914
// and hashlib), then the record format and the login proof the AuthServer and the client build on it.
//
// Windows (from tests/, in a Visual Studio x64 developer prompt):
//   cl /nologo /O2 /EHsc /std:c++14 /W4 /I..\NtlLib\Shared\Util login_proof_regression.cpp
// Linux: c++ -std=c++14 -O2 -I../NtlLib/Shared/Util login_proof_regression.cpp
#include "NtlLoginProof.h"
#include <chrono>
#include <cstdio>
#include <vector>

using namespace NtlLoginProof;

static int g_fail = 0;
static void Check(bool ok, const char* what)
{
	std::printf("%s %s\n", ok ? "ok  " : "FAIL", what);
	if (!ok) ++g_fail;
}

static std::string Sha(const std::string& s, size_t step)
{
	CSha256 h; uint8_t d[KEY_SIZE];
	for (size_t i = 0; i < s.size(); i += step)
		h.Update(s.data() + i, s.size() - i < step ? s.size() - i : step);
	h.Final(d);
	return Detail::ToHex(d, sizeof(d));
}

static std::string Hmac(const std::string& key, const std::string& s)
{
	CHmacSha256 h(key.data(), key.size()); uint8_t d[KEY_SIZE];
	h.Update(s.data(), s.size());
	h.Final(d);
	return Detail::ToHex(d, sizeof(d));
}

static std::string Pbkdf2(const std::string& pw, const std::string& salt, uint32_t n)
{
	uint8_t d[KEY_SIZE];
	Derive(pw.data(), pw.size(), salt.data(), salt.size(), n, d);
	return Detail::ToHex(d, sizeof(d));
}

int main(int argc, char**)
{
	// "vectors": print derived values for a comparison with another implementation
	if (argc > 1)
	{
		for (size_t n = 0; n < 200; n++)
			std::printf("%s\n", Sha(std::string(n, static_cast<char>('a' + n % 26)), 7).c_str());
		for (uint32_t n = 1; n < 40; n++)
			std::printf("%s\n", Pbkdf2(std::string(n * 3, 'p'), std::string(16, static_cast<char>(n)), n * 50).c_str());
		return 0;
	}

	Check(Sha("abc", 1) == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad", "sha256 abc");
	Check(Sha("", 1) == "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855", "sha256 empty");
	Check(Sha(std::string(1000000, 'a'), 977) == "cdc76e5c9914fb9281a1c7e284d73e67f1809a48a497200e046d39ccc7112cd0", "sha256 one million a");
	Check(Hmac("Jefe", "what do ya want for nothing?") == "5bdcc146bf60754e6a042426089575c75a003f089d2739839dec58b964ec3843", "hmac rfc4231 case 2");
	Check(Hmac(std::string(131, '\xaa'), "Test Using Larger Than Block-Size Key - Hash Key First") == "60e431591ee0b67f0d8a26aacbf5b77f8e0bc6213728c5140546040f0ee37f54", "hmac rfc4231 case 6");
	Check(Pbkdf2("passwd", "salt", 1) == "55ac046e56e3089fec1691c22544b605f94185216dde0465e68b9d57c20dacbc", "pbkdf2 rfc7914, 1 iteration");
	Check(Pbkdf2("Password", "NaCl", 80000) == "4ddcd8f60b98be21830cee5ef22701f9641a4418d04c0414aeff08876b34ab56", "pbkdf2 rfc7914, 80000 iterations");

	const char* hash = "c0067d4af4e87f00dbac63b6156828237059172d1bbeac67427345d6a9fda484";	// sha3-256("password")
	const char* other = "c0067d4af4e87f00dbac63b6156828237059172d1bbeac67427345d6a9fda485";

	sRECORD record, again, parsed;
	Check(MakeRecord(hash, record) && MakeRecord(hash, again), "records are made");
	const std::string text = FormatRecord(record);
	Check(text != FormatRecord(again), "two records of one hash differ");
	Check(text.size() < RECORD_COLUMN_SIZE && text.find(hash) == std::string::npos, "a record fits its column and does not hold the hash");
	Check(ParseRecord(text.c_str(), parsed) && FormatRecord(parsed) == text, "a record survives the database");
	Check(CheckHash(text.c_str(), hash) && !CheckHash(text.c_str(), other), "a hash is checked against a record");
	Check(!CheckHash(text.c_str(), text.c_str()), "a stolen record is not accepted as the hash");
	Check(CheckHash(hash, hash) && !CheckHash(hash, other) && !CheckHash(hash, ""), "a hash is checked against a plain hash");

	bool rejected = true;
	for (size_t n = 0; n < text.size(); n++)	// what a column that is too short would leave
		rejected = rejected && !ParseRecord(text.substr(0, n).c_str(), parsed);
	Check(rejected && !ParseRecord((text + "0").c_str(), parsed) && !ParseRecord(hash, parsed)
		&& !ParseRecord("$dbo1$99999999999$", parsed) && !ParseRecord("$dbo1$-1$", parsed), "damaged records are rejected");

	const char user[34] = "a\0d\0m\0i\0n";
	const char user2[34] = "a\0d\0m\0i\0m";
	uint8_t server[NONCE_SIZE], server2[NONCE_SIZE], client[NONCE_SIZE], proof[KEY_SIZE];
	Check(RandomBytes(server, sizeof(server)) && RandomBytes(server2, sizeof(server2)) && RandomBytes(client, sizeof(client)), "random numbers");
	const sMESSAGE msg = { user, sizeof(user), server, client };
	const sMESSAGE replay = { user, sizeof(user), server2, client };
	const sMESSAGE stranger = { user2, sizeof(user2), server, client };

	MakeProof(hash, record.salt, record.iterations, msg, proof);
	Check(CheckProof(record, msg, proof), "the right password logs in");
	Check(!CheckProof(record, replay, proof), "a sniffed proof fails against the next nonce");
	Check(!CheckProof(record, stranger, proof), "a proof is tied to its user");
	Check(!CheckProof(again, msg, proof), "a proof is tied to its record");
	proof[5] ^= 1;
	Check(!CheckProof(record, msg, proof), "a changed proof fails");
	MakeProof(other, record.salt, record.iterations, msg, proof);
	Check(!CheckProof(record, msg, proof), "a wrong password fails");
	MakeProof(text.c_str(), record.salt, record.iterations, msg, proof);
	Check(!CheckProof(record, msg, proof), "a stolen record does not log in");

	const auto start = std::chrono::steady_clock::now();
	CheckHash(text.c_str(), hash);
	std::printf("one derivation: %lld ms\n", static_cast<long long>(std::chrono::duration_cast<std::chrono::milliseconds>(std::chrono::steady_clock::now() - start).count()));

	std::printf(g_fail ? "%d FAILED\n" : "all passed\n", g_fail);
	return g_fail ? 1 : 0;
}
