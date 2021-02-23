setup:
	pip3 install gunicorn, flask

debug:
	python3 wsgi.py

run:
	gunicorn --bind 0.0.0.0:5000 wsgi:app
