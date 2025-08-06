from faststream import FastStream
from faststream.kafka import KafkaBroker

from src.config import settings
from src.cruds import insert_
from src.schemas import RequestAnalyze

broker = KafkaBroker(settings.kafka_connection)
app = FastStream(broker)


@broker.subscriber("requests-analyze")
async def handle_msg(payload: RequestAnalyze):
    await insert_(payload=payload)
