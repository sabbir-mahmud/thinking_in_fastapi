from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

# Create a password hasher with secure defaults
ph = PasswordHasher(
    time_cost=3,  # iterations
    memory_cost=64_000,  # KB (64 MB)
    parallelism=4,  # number of threads
    hash_len=32,  # length of the derived key
    salt_len=16,  # length of random salt
)


def generate_passwd_hash(password: str) -> str:
    """
    Hash a password using Argon2id (modern, secure, future-proof)
    """
    return ph.hash(password)


def verify_password(password: str, hashed: str) -> bool:
    """
    Verify a password against an Argon2 hash
    """
    try:
        return ph.verify(hashed, password)
    except VerifyMismatchError:
        return False
