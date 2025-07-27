# 🚀 Frontend Setup Guide - Installing Node.js and npm

## 📋 Prerequisites Installation

Since you're on Windows, you need to install Node.js first (which includes npm automatically).

### **Method 1: Download from Official Website (Recommended)**

1. **Visit Node.js Official Website**
   ```
   https://nodejs.org/
   ```

2. **Download the LTS Version**
   - Click on the **LTS** (Long Term Support) version
   - This will download a `.msi` file (e.g., `node-v18.19.0-x64.msi`)

3. **Run the Installer**
   - Double-click the downloaded `.msi` file
   - Follow the installation wizard
   - **Important**: Make sure "Add to PATH" is checked during installation

4. **Verify Installation**
   Open PowerShell and run:
   ```powershell
   node --version
   npm --version
   ```
   You should see version numbers like:
   ```
   v18.19.0
   9.2.0
   ```

### **Method 2: Using Chocolatey (If you have it)**

If you have Chocolatey package manager installed:
```powershell
choco install nodejs
```

### **Method 3: Using Winget (Windows 10/11)**

```powershell
winget install OpenJS.NodeJS
```

## 🚀 After Installing Node.js and npm

### **1. Navigate to Frontend Directory**
```powershell
cd frontend
```

### **2. Install Dependencies**
```powershell
npm install
```

This will install all the React dependencies including:
- React 18
- TypeScript
- Vite
- Tailwind CSS
- Framer Motion
- Ant Design
- Lucide React
- React Hot Toast
- React Router DOM
- Axios

### **3. Start Development Server**
```powershell
npm run dev
```

### **4. Open in Browser**
The development server will start and show you a URL like:
```
http://localhost:3000
```

## 🔧 Troubleshooting

### **If npm command not found:**
1. Restart your PowerShell/Command Prompt
2. Check if Node.js is in your PATH:
   ```powershell
   echo $env:PATH
   ```
3. If not, add Node.js to PATH manually:
   - Usually installed in: `C:\Program Files\nodejs\`

### **If installation fails:**
1. Run PowerShell as Administrator
2. Clear npm cache:
   ```powershell
   npm cache clean --force
   ```
3. Try installing again

### **Permission Issues:**
If you get permission errors, run PowerShell as Administrator:
```powershell
# Right-click PowerShell → "Run as Administrator"
cd C:\Users\tekri\ONDC\frontend
npm install
```

## 📱 Complete Setup Commands

Once Node.js is installed, run these commands in order:

```powershell
# Navigate to the frontend directory
cd C:\Users\tekri\ONDC\frontend

# Install all dependencies
npm install

# Start the development server
npm run dev
```

## ✅ Success Indicators

You'll know everything is working when:
1. `npm install` completes without errors
2. `npm run dev` starts the server
3. You see output like:
   ```
   VITE v5.0.8  ready in 1234 ms

   ➜  Local:   http://localhost:3000/
   ➜  Network: use --host to expose
   ➜  press h to show help
   ```
4. Opening `http://localhost:3000` shows your React app

## 🎯 Next Steps

After the frontend is running:
1. Make sure your Django backend is running on `http://127.0.0.1:8000`
2. Test the image validation functionality
3. Explore all the pages: Home, Validate, Dashboard, History

## 📞 Need Help?

If you encounter any issues:
1. Check the error messages carefully
2. Make sure you're in the correct directory (`frontend/`)
3. Ensure Django backend is running
4. Try restarting both servers

**Your beautiful React frontend will be running soon! 🚀**
