FROM python:3.8-slim 

WORKDIR /app

RUN pip install --no-cache-dir flask==2.0.1

COPY app.py .

EXPOSE 5000

CMD ["python", "app.py"]


#Triggering DevOpsSec Scan in Webex
