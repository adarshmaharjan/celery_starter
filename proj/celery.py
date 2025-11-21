from celery import Celery

app = Celery(
    "proj",
    broker="amqp://admin:admin_pass@localhost//",
    backend="rpc://",
    include=["proj.tasks"],
)

# Optional configuration, see the application user guide.
app.conf.update(
    result_expires=3600,
    task_ignore_result=False,
    task_track_started=True,
)

if __name__ == "__main__":
    app.start()
