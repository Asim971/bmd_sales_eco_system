# Google Workspace MCP Server Setup Guide

## 🎯 Quick Setup Checklist

### ✅ Step 1: Google Cloud Project Setup
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing one
3. Enable required APIs:
   - [Google Drive API](https://console.cloud.google.com/flows/enableapi?apiid=drive.googleapis.com)
   - [Google Docs API](https://console.cloud.google.com/flows/enableapi?apiid=docs.googleapis.com)
   - [Google Sheets API](https://console.cloud.google.com/flows/enableapi?apiid=sheets.googleapis.com)
   - [Gmail API](https://console.cloud.google.com/flows/enableapi?apiid=gmail.googleapis.com) (optional)
   - [Google Calendar API](https://console.cloud.google.com/flows/enableapi?apiid=calendar-json.googleapis.com) (optional)

### ✅ Step 2: OAuth Credentials
1. Go to [APIs & Services > Credentials](https://console.cloud.google.com/apis/credentials)
2. Click "Create Credentials" > "OAuth Client ID"
3. Choose "Desktop application" 
4. Name it (e.g., "Google Workspace MCP Client")
5. Copy the Client ID and Client Secret

### ✅ Step 3: Configure OAuth Consent Screen
1. Go to [APIs & Services > OAuth consent screen](https://console.cloud.google.com/apis/credentials/consent)
2. Choose "Internal" (for organization) or "External" (for broader access)
3. Fill required fields:
   - App name: "Google Workspace MCP"
   - User support email: Your email
   - Developer contact: Your email
4. Add required scopes:
   - `https://www.googleapis.com/auth/drive`
   - `https://www.googleapis.com/auth/documents`
   - `https://www.googleapis.com/auth/spreadsheets`
   - `https://www.googleapis.com/auth/gmail.modify` (optional)
   - `https://www.googleapis.com/auth/calendar` (optional)

### ✅ Step 4: Environment Configuration
1. Open `.env` file in this directory
2. Replace placeholders with your actual credentials:
   ```bash
   GOOGLE_OAUTH_CLIENT_ID=your-actual-client-id-here.apps.googleusercontent.com
   GOOGLE_OAUTH_CLIENT_SECRET=your-actual-client-secret-here
   ```
3. Set your email:
   ```bash
   USER_GOOGLE_EMAIL=your.actual.email@gmail.com
   ```

### ✅ Step 5: Claude Desktop Integration

#### Option A: Manual Configuration
1. Open Claude Desktop settings
2. Navigate to Settings → Developer → Edit Config
3. Copy contents from `claude_desktop_config.json`
4. Update the credentials in the JSON with your actual values
5. Save and restart Claude Desktop

#### Option B: Automatic Configuration (Windows)
Claude Desktop config location: `%APPDATA%\Claude\claude_desktop_config.json`

You can copy our configuration file:
```powershell
copy claude_desktop_config.json "%APPDATA%\Claude\claude_desktop_config.json"
```

### ✅ Step 6: Test the Setup

#### Test 1: Server Functionality
```powershell
& "E:/Asim's Scaffold/product/AES_Proect_manage/.venv/Scripts/uvx.exe" workspace-mcp --tool-tier core
```

#### Test 2: Authentication Flow
The first time you run the server, it will:
1. Open your browser for Google OAuth
2. Ask you to sign in to your Google account
3. Grant permissions to the application
4. Save authentication tokens locally

#### Test 3: Claude Integration
1. Restart Claude Desktop
2. Start a new conversation
3. Try commands like:
   - "List my Google Drive files"
   - "Create a new Google Doc"
   - "Read my latest email"

## 🔧 Configuration Options

### Tool Tiers
- `--tool-tier core`: Essential tools only
- `--tool-tier extended`: Core + additional features  
- `--tool-tier complete`: All available tools

### Specific Services
```bash
--tools gmail drive calendar docs sheets
```

### Transport Modes
- `stdio` (default): For Claude Desktop
- `streamable-http`: For web interfaces/debugging

## 📁 File Structure
```
.
├── .env                           # Your credentials (DO NOT COMMIT!)
├── .env.example                   # Template file
├── .gitignore                     # Prevents credential commits
├── claude_desktop_config.json     # Claude Desktop configuration
├── claude_desktop_config_dev.json # Development configuration
└── setup_guide.md                # This file
```

## 🛠️ Troubleshooting

### Issue: "OAuth callback error"
- Ensure `OAUTHLIB_INSECURE_TRANSPORT=1` is set
- Check that port 8000 is not blocked by firewall

### Issue: "API not enabled"
- Verify all required APIs are enabled in Google Cloud Console
- Wait a few minutes after enabling APIs

### Issue: "Insufficient permissions"
- Check OAuth consent screen configuration
- Ensure all required scopes are added
- For external apps, submit for verification if needed

### Issue: "Claude Desktop not detecting server"
- Verify JSON syntax in config file
- Restart Claude Desktop after configuration changes
- Check that uvx path is correct for your system

## 🚀 Advanced Usage

### Custom Credentials Directory
```bash
export GOOGLE_MCP_CREDENTIALS_DIR=./custom-credentials
```

### Multi-User Support
Use OAuth 2.1 mode for multiple users:
```bash
export MCP_ENABLE_OAUTH21=true
```

### HTTP Mode for Debugging
```bash
uvx workspace-mcp --transport streamable-http
```
Then access at: `http://localhost:8000`

## 📞 Support
- GitHub Issues: [taylorwilsdon/google_workspace_mcp](https://github.com/taylorwilsdon/google_workspace_mcp/issues)
- Documentation: [workspacemcp.com](https://workspacemcp.com)