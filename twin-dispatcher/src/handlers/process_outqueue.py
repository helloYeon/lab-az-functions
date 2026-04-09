import logging

import azure.functions as func


def handle_outqueue_message(msg: func.QueueMessage) -> None:
    body = msg.get_body().decode("utf-8")
    logging.info("Processed outqueue message: %s", body)
