# Sign Language Translator - Deployment Guide

## 🚀 Deploy to Streamlit Cloud (FREE!)

### Step 1: Push to GitHub

1. **Go to GitHub** (github.com) and login
2. **Create new repository**:
   - Name: `sign-language-translator`
   - Description: "AI-Based Sign Language Gesture Recognition for Deaf & Mute Communication"
   - Public
   - Don't initialize with README

3. **Push your code**:
   ```bash
   cd "c:\Users\SAVY PC\Videos\College project\Hand Gesture"
   
   # Initialize git
   git init
   
   # Add files
   git add app.py
   git add requirements_streamlit.txt
   git add hand_landmarker.task
   git add README.md
   git add QUICKSTART.md
   
   # Commit
   git commit -m "Initial commit: Sign Language Translator"
   
   # Add remote (replace YOUR_USERNAME)
   git remote add origin https://github.com/YOUR_USERNAME/sign-language-translator.git
   
   # Push
   git branch -M main
   git push -u origin main
   ```

### Step 2: Deploy on Streamlit Cloud

1. **Go to** https://streamlit.io/cloud
2. **Sign in** with GitHub
3. **Click "New app"**
4. **Select**:
   - Repository: `sign-language-translator`
   - Branch: `main`
   - Main file path: `app.py`
5. **Click "Deploy"**
6. **Wait 2-3 minutes** for deployment

### Your app will be live at:
```
https://YOUR_USERNAME-sign-language-translator.streamlit.app
```

---

## 🌐 Alternative: Deploy to Hugging Face Spaces

### Step 1: Create Hugging Face Account
1. Go to https://huggingface.co
2. Sign up for free account

### Step 2: Create New Space
1. Click "New" → "Space"
2. Name: `sign-language-translator`
3. SDK: **Streamlit**
4. Hardware: **CPU basic** (free)
5. Click "Create Space"

### Step 3: Upload Files
Upload these files:
- `app.py` → Rename to `app.py`
- `requirements_streamlit.txt` → Rename to `requirements.txt`
- `hand_landmarker.task`
- `README.md`

### Your app will be live at:
```
https://huggingface.co/spaces/YOUR_USERNAME/sign-language-translator
```

---

## 📱 Alternative: Deploy to Render (with Camera Support)

**Note:** Camera access might be limited on free hosting. Streamlit Cloud is recommended.

### Step 1: Create Render Account
1. Go to https://render.com
2. Sign up with GitHub

### Step 2: New Web Service
1. Click "New" → "Web Service"
2. Connect your GitHub repository
3. Configure:
   - Name: `sign-language-translator`
   - Environment: `Python 3`
   - Build Command: `pip install -r requirements_streamlit.txt`
   - Start Command: `streamlit run app.py --server.port=$PORT --server.address=0.0.0.0`
   - Instance Type: **Free**

---

## 🧪 Test Locally First

Before deploying, test the Streamlit app locally:

```bash
# Install Streamlit
venv\Scripts\pip install streamlit

# Run the app
venv\Scripts\streamlit run app.py
```

This will open in your browser at `http://localhost:8501`

---

## 📝 Important Notes

### Camera Access:
- ✅ **Works:** Streamlit Cloud, local deployment
- ⚠️ **May not work:** Some free hosting platforms
- 🔒 **Requires HTTPS:** Modern browsers require secure connection for camera

### File Size:
- `hand_landmarker.task` is ~8MB
- Most free platforms support this
- GitHub has 100MB limit per file

### Recommended Deployment:
🏆 **Streamlit Cloud** - Best option, completely free, camera works!

---

## 🎯 Quick Deploy Checklist

- [ ] Create GitHub repository
- [ ] Push code to GitHub
- [ ] Sign up for Streamlit Cloud
- [ ] Connect GitHub to Streamlit
- [ ] Deploy app
- [ ] Test camera functionality
- [ ] Share your link!

---

## 🔗 Share Your App

Once deployed, you can share:
- Direct link: `https://your-app.streamlit.app`
- QR code (generate from link)
- Embed in website
- Share on social media

---

## 💡 Pro Tips

1. **Free Tier Limits:**
   - Streamlit Cloud: Unlimited public apps!
   - Hugging Face: 16GB storage
   - Render: 750 hrs/month

2. **Camera Permissions:**
   - Users must grant camera access
   - Works best on HTTPS
   - May not work on all mobile browsers

3. **Performance:**
   - First load might be slow (model loading)
   - Subsequent usage is fast
   - Consider adding loading indicator

---

**Good luck with deployment! 🚀**
