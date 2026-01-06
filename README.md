# 📋 Work Attendance Tracker

A Progressive Web App (PWA) for tracking work attendance on Android 12+ devices.

## ✨ Features

- ✅ **Easy Data Entry**: Input name, date, time in, and time out
- ⏰ **Automatic Calculations**: Automatically computes daily and total hours worked
- ✏️ **Edit Records**: Correct any wrong data input
- 📊 **Export Options**: Export to PDF or Excel files
- 🧹 **Manual Cleanup**: One-tap button to delete records older than 5 months (never auto-deletes)
- 📱 **Mobile-Friendly**: Optimized for Android 12+ devices
- 💾 **Offline Support**: Works without internet connection
- 🎨 **Beautiful UI**: Modern, intuitive interface

## 🚀 Installation on Android

### Method 1: Using Chrome Browser (Recommended)

1. **Open the app** in Chrome browser:
   - Transfer all files to your phone or host on a web server
   - Navigate to `index.html` in Chrome

2. **Install as App**:
   - Tap the menu button (three dots) in Chrome
   - Select "Add to Home screen" or "Install app"
   - The app will appear on your home screen like a native app

### Method 2: Local Testing on Computer

1. **Open in Browser**:
   - Simply double-click `index.html`
   - Or right-click and open with Chrome/Edge/Firefox

2. **Test All Features**:
   - Add attendance records
   - Edit existing records
   - Export to PDF/Excel
   - All data is saved locally in your browser

## 📖 How to Use

### Adding Attendance

1. Enter your **Name**
2. Select the **Date** (defaults to today)
3. Enter **Time In** (when you started work)
4. Enter **Time Out** (when you finished work)
5. Click **"💾 Save Attendance"**

The app will automatically calculate hours worked!

### Viewing Records

- All saved records appear below the form
- Records show: Name, Date, Time In, Time Out, and Hours Worked
- Total hours worked is displayed at the top

### Editing Records

1. Find the record you want to edit
2. Click **"✏️ Edit"** button
3. Make your changes in the popup
4. Click **"Save Changes"**

### Deleting Records

1. Find the record to delete
2. Click **"🗑️ Delete"** button
3. Confirm deletion

### Exporting Data

**Export to PDF:**
- Click **"📄 Export to PDF"**
- PDF file will download automatically
- Includes all records and total hours

**Export to Excel:**
- Click **"📊 Export to Excel"**
- Excel file (.xlsx) will download automatically
- Can be opened in Excel, Google Sheets, etc.

## 🔧 Technical Details

### Technologies Used
- HTML5, CSS3, JavaScript
- PWA (Progressive Web App) technology
- Local Storage for data persistence
- jsPDF for PDF export
- SheetJS (xlsx) for Excel export

### Data Storage
- All data is stored locally on your device
- No internet connection required
- Data persists between sessions
- No automatic deletion; optional manual cleanup button for records older than 5 months

### Compatibility
- ✅ Android 12 and later
- ✅ Chrome, Firefox, Edge browsers
- ✅ Works offline
- ✅ Responsive design for all screen sizes

## 📁 Files Included

- `index.html` - Main app interface
- `app.js` - Application logic
- `manifest.json` - PWA configuration
- `sw.js` - Service worker for offline support
- `icon-192.png` - App icon (192x192)
- `icon-512.png` - App icon (512x512)
- `icon.svg` - Source icon (vector)
- `create_icons.py` - Icon generator script
- `README.md` - This file

## 🔒 Privacy & Security

- **100% Private**: All data stays on your device
- **No Server**: No data is sent to any server
- **No Account Required**: No login or registration needed
- **Secure**: Data is stored in browser's secure local storage

## 💡 Tips

1. **Daily Backup**: Export to Excel regularly to backup your data
2. **Multiple Users**: Each browser/device has separate data
3. **Clear Data**: Clear browser data to reset the app
4. **Time Format**: Use 24-hour format for easier calculations

## 🐛 Troubleshooting

**App won't save data:**
- Check if browser allows local storage
- Try a different browser
- Clear cache and reload

**Can't install on home screen:**
- Use Chrome browser (recommended)
- Make sure you're accessing via HTTPS or localhost
- Check Android version (requires 12+)

**Export not working:**
- Check browser download settings
- Allow downloads when prompted
- Try a different browser

## 📝 License

Free to use for personal and commercial purposes.

## 🎯 Future Enhancements

Potential features for future versions:
- Multiple user accounts
- Break time tracking
- Overtime calculations
- Weekly/Monthly reports
- Dark mode
- Data sync across devices

---

**Made with ❤️ for efficient attendance tracking**

Last Updated: January 2026
