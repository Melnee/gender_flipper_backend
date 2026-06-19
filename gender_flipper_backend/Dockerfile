FROM python:3.12-alpine

WORKDIR /gender_flipper_backend

RUN apk add --no-cache gcc g++ musl-dev libffi-dev bash

RUN pip install uv

COPY requirements.txt .

RUN uv pip install --system -r requirements.txt

COPY . .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]

