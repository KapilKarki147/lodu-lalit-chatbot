# 🚀 Deploying to Hugging Face Spaces

This guide explains how to deploy the AIDS Department Smart Library Chatbot to Hugging Face Spaces.

## Prerequisites

1. **Hugging Face Account** - Sign up at [huggingface.co](https://huggingface.co)
2. **Git** - Installed on your machine
3. **Git LFS** - For large file support: `git lfs install`

## Step-by-Step Deployment

### 1. Create a New Space on Hugging Face

- Go to [huggingface.co/new-space](https://huggingface.co/new-space)
- Fill in the form:
  - **Space name**: `aids-library-chatbot` (or your preferred name)
  - **License**: MIT (or your choice)
  - **Space SDK**: Docker
  - **Visibility**: Public (or Private)
- Click **Create Space**

### 2. Clone the Space Repository

```bash
git clone https://huggingface.co/spaces/<your-username>/<space-name>
cd <space-name>
```

### 3. Copy Project Files

Copy all files from your local project to the cloned Space directory:

```bash
# From your project root
cp -r backend ./
cp -r frontend ./
cp Dockerfile ./
cp "Library Book title List 2025-26.xlsx" ./
cp .gitignore ./
```

### 4. Create/Update Files

The Dockerfile is already provided. If needed, create these additional files:

**`README.md`** (for Space landing page):
```markdown
# AIDS Department Smart Library Chatbot

An AI-powered intelligent library chatbot system with modern UI and smart book recommendations.

## Features
- 🤖 Intelligent AI chatbot powered by TF-IDF NLP
- 📚 Smart book recommendations and search
- 💻 Beautiful ChatGPT-style interface
- 📊 Analytics dashboard
- 🎨 Dark mode with glassmorphism design

## Access

Visit the space URL after deployment to start using the chatbot!
```

### 5. Prepare Dependencies

Create or update `backend/requirements.txt`:

```
fastapi==0.104.1
uvicorn==0.24.0
python-multipart==0.0.6
scikit-learn==1.3.2
numpy==1.24.3
pandas==2.0.3
python-dotenv==1.0.0
fastapi-cors==0.0.6
openpyxl==3.1.2
```

### 6. Push to Hugging Face

```bash
# Add all files
git add .
git lfs track "*.xlsx"  # Track Excel file with Git LFS

# Commit
git commit -m "Deploy AIDS Library Chatbot"

# Push to Hugging Face
git push origin main
```

Hugging Face will automatically build and deploy the Docker container!

### 7. Monitor Deployment

- Go to your Space URL: `https://huggingface.co/spaces/<your-username>/<space-name>`
- Click the **Logs** tab to see build progress
- Wait for the build to complete (usually 3-10 minutes)

## After Deployment

### Access the Application

- **Main URL**: `https://huggingface.co/spaces/<your-username>/<space-name>`
- **Backend API**: `https://huggingface.co/spaces/<your-username>/<space-name>/api`
- **Health Check**: `https://huggingface.co/spaces/<your-username>/<space-name>/health`

### Environment Variables (Optional)

If you need to add environment variables in the Space:

1. Go to Space **Settings** → **Repository secrets**
2. Add variables as needed (e.g., API keys)
3. Access in Python: `os.getenv("VARIABLE_NAME")`

### Persistent Storage

By default, Spaces have temporary storage. To persist data:

1. Enable **Persistent Storage** in Space Settings
2. Use the mounted path `/data` for persistent files
3. Update data paths in `data_manager.py` if needed

## Troubleshooting

### Build Fails

- Check logs: Click **Logs** tab in Space settings
- Common issues:
  - Missing dependencies in `requirements.txt`
  - Large file issues (use Git LFS for files >50MB)
  - Dockerfile syntax errors

### Port Issues

- Hugging Face Spaces use port **7860** by default
- The Dockerfile already configures this
- No need to change port numbers

### Memory Limits

- Free tier: ~15GB RAM, ~30GB Storage
- For larger datasets, upgrade to paid tier

### Static Files Not Serving

- Ensure React build is in `/app/static`
- Dockerfile handles this automatically
- Check build logs if issues persist

## Updating Your Space

To push updates:

```bash
# Make changes locally
git add .
git commit -m "Update: [description]"
git push origin main
```

The Space will auto-rebuild!

## Additional Resources

- [Hugging Face Spaces Documentation](https://huggingface.co/docs/hub/spaces)
- [Docker on Hugging Face](https://huggingface.co/docs/hub/spaces-sdks-docker)
- [Persistent Storage Guide](https://huggingface.co/docs/hub/spaces-storage)

---

**Questions?** Check the [Hugging Face Community](https://huggingface.co/community) or the Space Issues tab!
