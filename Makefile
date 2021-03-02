setup:
	pip3 install Django

debug:
	python3 wsgi.py

run:
	gunicorn --bind 0.0.0.0:5000 wsgi:app
