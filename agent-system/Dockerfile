FROM python:3.12-slim

WORKDIR /app

RUN useradd --create-home --shell /usr/sbin/nologin appuser

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

USER appuser

ENV LLM_PROVIDER=stub
ENV TRADING_MODE=paper
ENV PYTHONUNBUFFERED=1

CMD ["python", "-m", "orchestrator.main", "--demo"]
