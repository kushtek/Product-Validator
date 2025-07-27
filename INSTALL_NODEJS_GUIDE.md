# 🚀 Install Node.js and npm - Complete Guide

## 🎯 **Quick Solution: Manual Download (Recommended)**

Since terminal package managers aren't available, here's the fastest way:

### **Step 1: Download Node.js**
1. **Open your web browser**
2. **Go to:** https://nodejs.org/
3. **Click the green "LTS" button** (Long Term Support)
4. **Download will start automatically** (file like `node-v18.19.0-x64.msi`)

### **Step 2: Install Node.js**
1. **Find the downloaded file** (usually in Downloads folder)
2. **Double-click the .msi file**
3. **Follow the installation wizard:**
   - Click "Next" through the steps
   - **IMPORTANT:** Make sure "Add to PATH" is checked ✅
   - Click "Install"
   - Wait for installation to complete

### **Step 3: Restart PowerShell**
**Close and reopen PowerShell** (this is important for PATH to update)

### **Step 4: Verify Installation**
```powershell
node --version
npm --version
```

You should see something like:
```
v18.19.0
9.2.0
```

## 🚀 **Then Run Your React App**

Once Node.js is installed:

```powershell
# Navigate to frontend directory
cd C:\Users\tekri\ONDC\frontend

# Install all React dependencies
npm install

# Start the development server
npm run dev
```

## 🔧 **Alternative Methods (If needed)**

### **Method 1: Direct Download Links**
If the website doesn't work, try these direct links:

**For Windows 64-bit:**
```
https://nodejs.org/dist/v18.19.0/node-v18.19.0-x64.msi
```

**For Windows 32-bit:**
```
https://nodejs.org/dist/v18.19.0/node-v18.19.0-x86.msi
```

### **Method 2: Portable Version**
If you can't install software:
1. Download: https://nodejs.org/dist/v18.19.0/node-v18.19.0-win-x64.zip
2. Extract to a folder (e.g., `C:\nodejs\`)
3. Add to PATH manually:
   - Windows Key + R → type `sysdm.cpl`
   - Advanced → Environment Variables
   - Add `C:\nodejs\` to PATH

### **Method 3: Install Chocolatey First**
If you want package managers:

1. **Open PowerShell as Administrator**
2. **Run this command:**
```powershell
Set-ExecutionPolicy Bypass -Scope Process -Force; [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072; iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))
```
3. **Then install Node.js:**
```powershell
choco install nodejs
```

## ✅ **Success Checklist**

After installation, you should be able to run:
- ✅ `node --version` → Shows version number
- ✅ `npm --version` → Shows version number
- ✅ `cd frontend` → Navigate to frontend folder
- ✅ `npm install` → Installs React dependencies
- ✅ `npm run dev` → Starts React development server

## 🎯 **What Happens Next**

Once Node.js is installed and you run `npm run dev`:

1. **Vite will start** (React development server)
2. **You'll see output like:**
   ```
   VITE v5.0.8  ready in 1234 ms
   ➜  Local:   http://localhost:3000/
   ```
3. **Open browser to:** `http://localhost:3000`
4. **You'll see your beautiful React app!** 🎉

## 🚨 **Troubleshooting**

### **If "node" command not found after installation:**
1. **Restart PowerShell completely**
2. **Check PATH:** `echo $env:PATH`
3. **Look for:** `C:\Program Files\nodejs\`

### **If npm install fails:**
1. **Run PowerShell as Administrator**
2. **Clear cache:** `npm cache clean --force`
3. **Try again:** `npm install`

### **If port 3000 is busy:**
- The React app will automatically use port 3001, 3002, etc.
- Or specify a different port: `npm run dev -- --port 4000`

## 🎉 **Final Result**

After following these steps, you'll have:
- ✅ **Node.js and npm installed**
- ✅ **Beautiful React frontend running**
- ✅ **Complete ML validation system**
- ✅ **Professional portfolio project**

**Just download from https://nodejs.org/ and you'll be running your React app in minutes! 🚀**
