import azure.functions as func
from src.handlers.get_status import handle_get_status
from src.handlers.http_to_queue import handle_http_to_queue
from src.handlers.process_outqueue import handle_outqueue_message

app = func.FunctionApp()


# 接続確認用のシンプルなHTTPレスポンスを返す。
@app.route(route="GetStatus", auth_level=func.AuthLevel.FUNCTION)
def GetStatus(req: func.HttpRequest) -> func.HttpResponse:
    return handle_get_status(req)


# HTTPリクエスト本文を受け取りoutqueueにメッセージを積む。
@app.route(route="HttpToQueue", auth_level=func.AuthLevel.FUNCTION)
@app.queue_output(
    arg_name="msg", queue_name="outqueue", connection="AzureWebJobsStorage"
)
def HttpToQueue(req: func.HttpRequest, msg: func.Out[str]) -> func.HttpResponse:
    return handle_http_to_queue(req, msg)


# outqueueに入ったメッセージを処理する。
@app.queue_trigger(arg_name="msg", queue_name="outqueue", connection="AzureWebJobsStorage")
def ProcessOutqueue(msg: func.QueueMessage) -> None:
    handle_outqueue_message(msg)
