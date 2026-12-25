"""Lock which commands the repository security guard flags.

Samples are assembled from fragments so the guard, which scans every tracked
script, does not report this file. Adapted from upstream PR #317.
"""
import importlib.util
from pathlib import Path
import time
import unittest


GUARD = Path(__file__).resolve().parents[1] / "verify-repository-security.py"
SPEC = importlib.util.spec_from_file_location("verify_repository_security", GUARD)
guard = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(guard)

URL = "https://example.invalid/x"
RM = "r" + "m "
PIPE = "| "
EXECUTE = "." + "execute()"

FLAGGED = {
    "pipe-to-shell": (
        f"curl {URL} {PIPE}sh",
        f"curl {URL} {PIPE}bash",
        f"curl {URL} {PIPE}sudo sh",
        f"wget -qO- {URL} {PIPE}zsh",
    ),
    "root-recursive-delete": (
        RM + "-rf /",
        RM + "-fr /",
        RM + "-r -f /",
        RM + "-rf /*",
        RM + "-rf / # clean",
    ),
    "groovy-command-execute": ('"id"' + EXECUTE, "['id']" + EXECUTE),
    "jvm-runtime-exec": ("Runtime.getRuntime()" + ".exec(cmd)",),
    "jvm-process-builder": ("new " + "ProcessBuilder(cmd)",),
    "gradle-exec-task": ("    exec" + " {",),
}
ALLOWED = {
    "pipe-to-shell": (f"curl {URL} {PIPE}shasum", f"curl {URL} {PIPE}sudo tee f"),
    "root-recursive-delete": (RM + "-rf /tmp/work", RM + "-rf ./build"),
    "groovy-command-execute": ("cursor.execute(sql)",),
}


class PatternContractTests(unittest.TestCase):
    def test_dangerous_commands_are_flagged(self):
        for label, samples in FLAGGED.items():
            for sample in samples:
                with self.subTest(label=label, sample=sample):
                    self.assertRegex(sample, guard.PATTERNS[label])

    def test_benign_lookalikes_are_not_flagged(self):
        for label, samples in ALLOWED.items():
            for sample in samples:
                with self.subTest(label=label, sample=sample):
                    self.assertNotRegex(sample, guard.PATTERNS[label])

    def test_repeated_flags_do_not_backtrack_exponentially(self):
        sample = RM + "-RR\t" * 40
        started = time.perf_counter()
        self.assertNotRegex(sample, guard.PATTERNS["root-recursive-delete"])
        self.assertLess(time.perf_counter() - started, 1.0)

    def test_script_and_binary_types_are_in_scope(self):
        self.assertLessEqual(
            {".psm1", ".psd1", ".gradle"}, guard.EXECUTABLE_SUFFIXES
        )
        self.assertLessEqual(
            {".dex", ".deb", ".aab", ".node", ".pyd"}, guard.BINARY_SUFFIXES
        )


if __name__ == "__main__":
    unittest.main()
