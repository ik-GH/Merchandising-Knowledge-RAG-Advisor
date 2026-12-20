
#!/bin/sh

echo "Starting FastAPI backend..."

uvicorn api.main:app --host 0.0.0.0 --port 8000 &

echo "Waiting for FastAPI to start..."
sleep 10

echo "Starting Streamlit frontend..."

streamlit run app.py \
    --server.address 0.0.0.0 \
    --server.port 8501 \
    --server.headless true
