import importlib
import unittest


class PackageSmokeTest(unittest.TestCase):
    def test_can_import_package(self):
        self.assertEqual(importlib.import_module("credential_audit").__name__, "credential_audit")
