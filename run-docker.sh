#!/bin/bash
# Build and run the Docker image locally for testing

set -e

echo "🐳 AIDS Library Chatbot - Docker Build & Run Script"
echo "=================================================="

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check Docker is installed
if ! command -v docker &> /dev/null; then
    echo -e "${RED}❌ Docker not found. Please install Docker first.${NC}"
    exit 1
fi

echo -e "${YELLOW}📦 Building Docker image...${NC}"
docker build -t aids-library-chatbot:latest .

if [ $? -eq 0 ]; then
    echo -e "${GREEN}✅ Build successful!${NC}"
else
    echo -e "${RED}❌ Build failed!${NC}"
    exit 1
fi

echo ""
echo -e "${YELLOW}🚀 Running container...${NC}"
echo -e "${YELLOW}Access the app at: http://localhost:7860${NC}"
echo -e "${YELLOW}Press Ctrl+C to stop${NC}"
echo ""

docker run -p 7860:7860 \
    --name aids-library-test \
    --rm \
    aids-library-chatbot:latest

echo ""
echo -e "${GREEN}✅ Container stopped${NC}"
