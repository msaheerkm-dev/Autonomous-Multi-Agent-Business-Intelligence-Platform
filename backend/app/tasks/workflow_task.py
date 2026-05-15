from app.core.celery_app import celery
from app.graph.workflow_graph import build_graph


@celery.task(bind=True, max_retries=3)
def run_workflow_task(self, input_data):

    try:
        graph = build_graph()
        result = graph.invoke(input_data)
        return result

    except Exception as e:
        raise self.retry(exc=e, countdown=5)