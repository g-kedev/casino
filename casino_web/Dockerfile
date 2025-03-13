#base image
FROM python:3.12

#define work directory
WORKDIR /app

#copy dependencies to workdir
COPY ../casino_web ./casino_web
COPY ../pyproject.toml ./
COPY ../poetry.lock ./

#install flask and werkzeug
RUN pip install --upgrade pip

#install poetry
RUN pip install poetry

#set creation of virtual environment from poetry to false and install dependencies
RUN poetry config virtualenvs.create false

#install dependencies
RUN poetry install

#define port
EXPOSE 5000

#start app
CMD ["python", "casino_web/main.py", "--host=0.0.0.0"]
