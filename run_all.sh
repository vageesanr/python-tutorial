#!/bin/bash
# Run all Python tutorial lessons

echo "=================================="
echo "Python Tutorial for Java Developers"
echo "=================================="
echo ""

for lesson in lesson_*.py; do
    echo ""
    echo "Running $lesson..."
    echo "----------------------------------"
    python3 "$lesson"
    echo ""
    echo "Press Enter to continue to next lesson (or Ctrl+C to exit)..."
    read
done

echo ""
echo "All lessons completed!"
echo "Check out the exercises in each file and try implementing them."
