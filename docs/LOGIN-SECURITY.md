# Login and connection security

- **Stored passwords.** `accounts.password_hash` and `accounts.del_char_pw` hold a salted record made with PBKDF2-HMAC-SHA256.
  A record can check a login but can't be used to log in.
- **Login proof.** The client doesn't send the password or its hash. The server sends a random nonce and the client answers
  with a proof for that nonce, so a recorded login is worth nothing afterwards (SCRAM, RFC 5802, with SHA-256).
- **Encrypted connection.** Everything between the client and the Auth, Char, Game and Chat servers is encrypted. Both sides
  send a one-time key in their first packet (X25519), and every packet after it is encrypted and checked with
  ChaCha20-Poly1305. That does not make packets bigger. A packet that was changed, repeated or not sent by the client ends the
  connection.
- **Nobody in between.** The login proof only works on the connection it was made for, and the AuthServer proves in turn that it
  has the record of the account. The one-time key for the next server is never sent back: the client sends a proof made from
  the key and the connection, and that server answers with its own. Until that answer is right, the client ignores everything
  else the server sends; when it is wrong, the client disconnects.

The code is in `NtlLoginProof.h` and `NtlSecureChannel.h`, in `NtlLib/Shared/Util`.

## Existing servers

- **Accounts keep working, with the same password.** The columns held `sha3-256(password)`; the AuthServer turns that into a
  record when the account logs in. The table itself does not change.
- **Clients have to update.** A client without the encryption is disconnected at its first packet.
- **Update all servers together.** They pass on the proofs of the one-time keys, and an older CharServer can't read the records.
- **Older servers can't read the records.** Going back to one means resetting the passwords of upgraded accounts, or restoring
  a backup of the `accounts` table.
- **Websites.** Writing `sha3-256(password)` on registration or a password change keeps working. Checking a login by comparing
  with `password_hash` has to change to:

```
hash      = hex(sha3_256(password))              # lowercase; still what the column holds before the first login
data      = base64_decode(record without "$d1$") # no padding; 12 bytes of salt, then 32 bytes of key
salted    = pbkdf2_hmac_sha256(hash, salt, 120000 iterations, 32 bytes)
clientKey = hmac_sha256(key = salted, "Client Key")
valid     = sha256(clientKey) == key
```

## What it does not do

- The connections between the servers are not encrypted. Keep them on a private network, see [LINUX-SERVER.md](LINUX-SERVER.md).
- Someone who copies the table can still guess weak passwords, at 120000 iterations per guess and account. So can someone who
  poses as the AuthServer when a player logs in: the login fails, but the proof the client sent can be guessed against.
