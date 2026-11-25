FROM mcr.microsoft.com/playwright/python:v1.49.0-noble

# Ubuntu 24.04 ships Python 3.12 (scikit-learn 1.9.1, which model.joblib was pickled with, needs >= 3.11)
ENV PIP_BREAK_SYSTEM_PACKAGES=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ ./app/

RUN python -c "from huggingface_hub import hf_hub_download as d; import shutil, os; \
os.makedirs('app/encoder', exist_ok=True); \
[shutil.copy(d('Xenova/multilingual-e5-small', f), 'app/encoder/' + f.split('/')[-1]) for f in ['onnx/model_quantized.onnx', 'sentencepiece.bpe.model']]"

WORKDIR /app/app
ENV PORT=8000
EXPOSE 8000

CMD ["sh", "-c", "uvicorn main:app --host 0.0.0.0 --port ${PORT}"]
