import tempfile
import time\nimport unittest
from pathlib import Path

from mindns.dns import SharedDB
from mindns.storage import Address, Storage
from mindns.utils import validate_ip, versioned_filepath


class AddressAndUtilityTests(unittest.TestCase):
    def test_validate_ipv4_and_ipv6(self):
        self.assertTrue(validate_ip("192.0.2.10"))
        self.assertTrue(validate_ip("2001:db8::1"))
        self.assertFalse(validate_ip("not-an-address"))

    def test_ttl_expiration(self):
        fresh = Address("example.test", "192.0.2.1", "A", "IN", 30, time.time() + 30)
        expired = Address("example.test", "192.0.2.1", "A", "IN", 30, time.time() - 1)
        self.assertTrue(fresh.is_valid())
        self.assertTrue(expired.expired)
        self.assertFalse(expired.is_valid())

    def test_database_path_is_versioned(self):\n        with tempfile.TemporaryDirectory() as directory:\n            original = str(Path(directory) / "cache.sqlite")\n            self.assertEqual(versioned_filepath(original, 3), str(Path(directory) / "cache4.sqlite"))


class SQLiteCacheTests(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.db_path = str(Path(self.tempdir.name) / "cache.sqlite")
        self.db = SharedDB(self.db_path)
        self.storage = Storage(self.db)

    def tearDown(self):
        self.db.conn.close()
        self.tempdir.cleanup()

    def test_add_and_find_unexpired_record(self):
        upstream = type("Upstream", (), {"name": "test-resolver"})()
        self.storage.add("example.test", "192.0.2.8", "A", "IN", 60, upstream)
        result = self.storage.find("example.test")
        self.assertEqual(len(result), 1)
        self.assertEqual(next(iter(result)).ip, "192.0.2.8")

    def test_skip_pattern_prevents_cache_insert(self):
        storage = Storage(self.db, skip_ip_patterns=[r"^192\.0\.2\."])
        upstream = type("Upstream", (), {"name": "test-resolver"})()
        storage.add("example.test", "192.0.2.8", "A", "IN", 60, upstream)
        self.assertEqual(len(storage.find("example.test")), 0)


if __name__ == "__main__":
    unittest.main()


