import json
import os
import time
import uuid

from confluent_kafka import Consumer, Producer


BOOTSTRAP_SERVERS = os.getenv(
    "KAFKA_BOOTSTRAP_SERVERS",
    "localhost:9092",
)
TOPIC = "qa-events"
CONSUMER_TIMEOUT_SECONDS = 15


def test_publish_event_and_consume_it():
    event_id = str(uuid.uuid4())
    event = {
        "eventId": event_id,
        "eventType": "qa.test",
        "message": "Evento de prueba para Kafka",
    }

    delivery_errors = []

    def on_delivery(error, message):
        delivery_errors.append(error)

    producer = Producer(
        {"bootstrap.servers": BOOTSTRAP_SERVERS}
    )
    producer.produce(
        TOPIC,
        key=event_id,
        value=json.dumps(event),
        callback=on_delivery,
    )

    remaining_messages = producer.flush(timeout=10)

    assert remaining_messages == 0
    assert delivery_errors == [None]

    consumer = Consumer(
        {
            "bootstrap.servers": BOOTSTRAP_SERVERS,
            "group.id": f"qa-test-{event_id}",
            "auto.offset.reset": "earliest",
            "enable.auto.commit": False,
        }
    )

    received_event = None
    deadline = time.monotonic() + CONSUMER_TIMEOUT_SECONDS

    try:
        consumer.subscribe([TOPIC])

        while received_event is None:
            remaining_time = deadline - time.monotonic()
            if remaining_time <= 0:
                break

            message = consumer.poll(timeout=min(1.0, remaining_time))

            if message is None:
                continue

            assert message.error() is None

            candidate_event = json.loads(
                message.value().decode("utf-8")
            )

            if candidate_event.get("eventId") == event_id:
                received_event = candidate_event

        assert received_event is not None, (
            "No se recibió el evento de esta ejecución dentro del tiempo esperado"
        )
        assert received_event["eventType"] == "qa.test"
        assert received_event["message"] == "Evento de prueba para Kafka"
    finally:
        consumer.close()