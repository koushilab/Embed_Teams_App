# Microsoft Teams Embedded Portal - Python POC

> A premium, enterprise-grade Proof of Concept (POC) demonstrating how to embed **Microsoft Teams** chat and identity functionality directly into a custom Python-based dashboard.

![Status: Functional](https://img.shields.io/badge/Status-Functional-emerald?style=for-the-badge)
![Tech: Python/Flask](https://img.shields.io/badge/Tech-Python_Flask-blue?style=for-the-badge&logo=python)
![Graph: Microsoft Graph API](https://img.shields.io/badge/Graph-Microsoft_Graph-0078D4?style=for-the-badge&logo=microsoft)

---

## 📺 Overview

This repository provides a complete template for integrating Microsoft Teams as a native "within-app" experience. It uses the **Microsoft Graph API** for data fetching and the **MSAL (Microsoft Authentication Library)** for secure, enterprise-ready identity management.

### ✨ Key Features
- **MSAL Integration**: Secure, modern OAuth2 login flow with Microsoft Entra ID.
- **Embedded Chat UI**: A high-end, glassmorphic chat interface that looks and feels like Teams but lives in your app.
- **Parent Application Demo**: A full dashboard implementation showing how the Chat widget is embedded within a wider portal.
- **Backend Graph Proxy**: Secure Python backend that interacts with the Graph API to fetch chats and send messages.

---

## 🏗️ Architecture

```mermaid
graph TD
    User([User]) --> Dash[Parent Application /Dashboard]
    Dash -->|Embeds| Widget[Teams Chat Widget]
    Widget -->|Request| Flask[Flask Backend]
    Flask -->|OAuth2| Entra[Microsoft Entra ID]
    Flask -->|API Calls| Graph[Microsoft Graph API]
    Graph -->|Data| Teams[Microsoft Teams Cloud]
```

---

## ⚙️ Prerequisites & Setup

### 1. Register your App (Azure AD)
1. Go to the [Microsoft Azure Portal](https://portal.azure.com/).
2. Create a new **App Registration** (Web).
3. Set your Redirect URI to: `http://localhost:5000/callback`.
4. Under **Certificates & secrets**, generate a new **Client Secret**.
5. Add **API Permissions** (Delegated):
   - `User.Read`
   - `Chat.Read`
   - `Chat.ReadWrite`
   - `ChatMessage.Send`

### 2. Configure Local Environment
Clone the repository and install dependencies:
```bash
# Clone
git clone https://github.com/koushilab/Embed_Teams_App.git
cd Embed_Teams_App

# Install
pip install -r backend/requirements.txt
```

### 3. Setup Secret Keys
Copy the `.env.example` to `.env` and fill in your details:
```env
CLIENT_ID=your_id_here
CLIENT_SECRET=your_secret_here
TENANT_ID=common
SECRET_KEY=your_flask_key
```

---

## 🚀 Running the POC

Start the Flask application:
```bash
python backend/app.py
```
Visit `http://localhost:5000` in your browser. You will be greeted with the main enterprise dashboard, where you can log in and interact with your real Teams chats.

---

## 🎨 Design Philosophy
The UI follows modern enterprise design principles:
- **Rich Aesthetics**: Vibrant, balanced colors and high contrast.
- **Glassmorphism**: Subtle blurs and semi-transparent layers for depth.
- **Micro-animations**: Smooth transitions for clicks and hover states.

---

## 🔮 Future Roadmap
- [ ] **Webhooks Integration**: Real-time push notifications for new messages.
- [ ] **Adaptive Cards Support**: Render interactive Graph payloads.
- [ ] **Shared Channel Support**: Support for external collaboration across organizations.

---

*Built with ❤️ for Teams developers.*
