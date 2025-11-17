#!/bin/bash

echo "========================================"
echo "Starting NL→SQL Terminal"
echo "========================================"
echo ""

echo "Starting Backend API (port 8000)..."
python main.py &
BACKEND_PID=$!

sleep 2

echo "Starting Frontend (port 3000)..."
cd frontend
python serve.py &
FRONTEND_PID=$!
cd ..

echo ""
echo "========================================"
echo "✓ Both servers started!"
echo "========================================"
echo ""
echo "Backend:  http://localhost:8000"
echo "Frontend: http://localhost:3000"
echo "API Docs: http://localhost:8000/docs"
echo ""
echo "Backend PID:  $BACKEND_PID"
echo "Frontend PID: $FRONTEND_PID"
echo ""
echo "Press Ctrl+C to stop both servers"

# Trap Ctrl+C and kill both processes
trap "kill $BACKEND_PID $FRONTEND_PID; exit" INT

# Wait for both processes
wait
