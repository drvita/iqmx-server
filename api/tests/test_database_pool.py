import unittest

from app.db.database import build_engine_kwargs, engine


class TestDatabasePool(unittest.TestCase):
    def test_postgresql_engine_kwargs_enable_pre_ping_and_keepalives(self):
        kwargs = build_engine_kwargs("postgresql")
        self.assertTrue(kwargs["pool_pre_ping"])
        self.assertEqual(kwargs["pool_recycle"], 300)
        self.assertEqual(kwargs["pool_size"], 5)
        self.assertEqual(kwargs["max_overflow"], 10)
        self.assertEqual(kwargs["pool_timeout"], 30)
        self.assertEqual(
            kwargs["connect_args"],
            {
                "connect_timeout": 10,
                "keepalives": 1,
                "keepalives_idle": 30,
                "keepalives_interval": 10,
                "keepalives_count": 5,
            },
        )

    def test_sqlite_engine_kwargs_enable_pre_ping_without_pg_pool_options(self):
        kwargs = build_engine_kwargs("sqlite")
        self.assertTrue(kwargs["pool_pre_ping"])
        self.assertEqual(kwargs["connect_args"], {"check_same_thread": False})
        for pg_only_key in ("pool_size", "max_overflow", "pool_timeout", "pool_recycle"):
            self.assertNotIn(pg_only_key, kwargs)

    def test_active_engine_has_pre_ping_enabled(self):
        self.assertTrue(engine.pool._pre_ping)


if __name__ == "__main__":
    unittest.main()
