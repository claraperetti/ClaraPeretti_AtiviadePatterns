from legacy_logger import LegacyLogger
from legacy_logger_adapter import LegacyLoggerAdapter
from application import Application


legacy = LegacyLogger()

logger = LegacyLoggerAdapter(legacy)

app = Application(logger)

app.run()