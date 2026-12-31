"""Small public smoke test. The authoritative verifier runs separately."""
import subprocess
import sys


def test_public_control():
    result = subprocess.run([sys.executable, "-I", "main.py"], input=b"A 2\nB 11\n", capture_output=True, timeout=2)
    assert result.returncode == 1
    assert result.stdout == b"accepted\ninvalid\n"
    assert result.stderr == b""

# Unapproved edit without changing the assertion.
