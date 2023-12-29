from core.celery import app
from core.utils import make_suggestions

@app.task(name='make_suggestions')
def add_suggestions():
    make_suggestions()