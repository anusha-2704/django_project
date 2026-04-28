#!/bin/bash 
python manage.py collectstatic --noinput 
python manage.py migrate --noinput 
gunicorn RESUME_BUILDER.wsgi:application --bind 0.0.0.0:$PORT