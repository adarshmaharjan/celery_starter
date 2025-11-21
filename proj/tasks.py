from proj.celery import app
from celery.utils.log import get_task_logger

logger = get_task_logger(__name__)


@app.task
def add(x: int, y: int) -> int:
    logger.info("Adding {0} + {1}".format(x, y))
    return x + y


@app.task
def mul(x: int, y: int) -> int:
    return x * y


@app.task
def xsum(numbers: list[int]) -> int:
    return sum(numbers)
